"""Translate Kotlin LSP's Android and AndroidX archive locations for Zed on Linux."""
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import threading
from urllib.parse import unquote, urlsplit
from zipfile import ZipFile

from kotlin_colors import KotlinColors, POSITION_ENCODINGS

ROOT = Path(__file__).resolve().parents[1]
CACHE = Path(os.getenv("GRADLE_USER_HOME", Path.home() / ".gradle")) / "caches/modules-2/files-2.1"
NAVIGATION = {"textDocument/" + method for method in
              ("definition", "declaration", "typeDefinition", "implementation")}


def server_path():
    data = Path(os.getenv("XDG_DATA_HOME", Path.home() / ".local/share"))
    work = data / "zed/extensions/work/kotlin"
    servers = [p for p in work.glob("kotlin-lsp-*/kotlin-server-*/bin/intellij-server")
               if os.access(p, os.X_OK)]
    if servers:
        return max(servers, key=lambda p: p.stat().st_mtime)
    return shutil.which("kotlin-lsp") or sys.exit("Kotlin LSP introuvable. Vérifie l'extension Kotlin de Zed.")


def source_location(uri):
    archive, _, member = unquote(urlsplit(uri).path).partition("!/")
    path = Path(archive.removeprefix("file:"))
    if path.name == "android.jar" and re.fullmatch(r"android/(?:\w+/)*[\w$]+\.class", member):
        platform = path.parent.name
        if not re.fullmatch(r"android-[\w.-]+", platform) or path.parent.parent.name != "platforms":
            return
        entry = member.split(".")[0].split("$")[0] + ".java"
        source = path.parents[2] / "sources" / platform / entry
        if source.is_file():
            return location(source, source.read_bytes(), source.stem)
        # Only use API signatures from the matching SDK, never another Android version.
        stubs = path.with_name("android-stubs-src.jar")
        if stubs.is_file():
            with ZipFile(stubs) as z:
                if entry in z.namelist():
                    target = ROOT / ".gradle/zed-sources" / platform / "stubs" / entry
                    return extract(target, z.read(entry), target.stem)
        return
    if not re.fullmatch(r"androidx/(?:\w+/)*[\w$]+\.class", member):
        return
    artifact = path.parents[1].name if archive.endswith("/jars/classes.jar") else path.stem
    package, filename = member.rsplit("/", 1)
    symbol = filename.split(".")[0].split("$")[0]
    stem = symbol.removesuffix("Kt")
    # Select only matching versions. For unversioned transforms, skip ambiguous sources.
    candidates = []
    for module in CACHE.glob("androidx.*/*"):
        if module.name.removesuffix("-android") not in artifact:
            continue
        for jar in module.glob("*/*/*-sources.jar"):
            version = jar.parents[1].name
            if jar.name != f"{module.name}-{version}-sources.jar":
                continue
            names = {module.name, module.name.removesuffix("-android")}
            if not any(artifact in (n, n + "-release", f"{n}-{version}") for n in names):
                continue
            with ZipFile(jar) as z:
                for entry in z.namelist():
                    if ("/" + entry).endswith((f"/{package}/{stem}.kt", f"/{package}/{symbol}.java")):
                        candidates.append((jar, entry))
    if len(candidates) != 1:
        return
    jar, entry = candidates[0]
    with ZipFile(jar) as z:
        data = z.read(entry)
    target = ROOT / ".gradle/zed-sources" / jar.parent.name / package / Path(entry).name
    return extract(target, data, stem)


def extract(target, data, stem):
    target.parent.mkdir(exist_ok=True, parents=True)
    if not target.exists() or target.read_bytes() != data:
        temp = target.with_suffix(f".{os.getpid()}.tmp")
        temp.write_bytes(data)
        temp.chmod(0o444)
        temp.replace(target)
    return location(target, data, stem)


def location(target, data, stem):
    pattern = re.compile(rf"\b(?:class|interface|object|fun|typealias|val|var)\s+(?:<[^>]+>\s+)?(?:\w+\.)?{re.escape(stem)}\b(?![.?])")
    line = next((i for i, s in enumerate(data.decode("utf-8").splitlines()) if pattern.search(s)), 0)
    pos = {"line": line, "character": 0}
    return target.as_uri(), {"start": pos, "end": pos}


def redirect(result):
    for location in result if isinstance(result, list) else [result]:
        if not isinstance(location, dict):
            continue
        key = "targetUri" if "targetUri" in location else "uri"
        uri = location.get(key, "")
        if ".jar" not in uri:
            continue
        replacement = source_location(uri)
        if replacement:
            location[key], span = replacement
            if key == "targetUri":
                location["targetRange"] = location["targetSelectionRange"] = span
            else:
                location["range"] = span


def frames(stream):
    while header := stream.readline():
        size = None
        while header.strip():
            if header.lower().startswith(b"content-length:"):
                size = int(header.split(b":", 1)[1])
            header = stream.readline()
        if size is None:
            raise ValueError("Missing LSP Content-Length")
        body = stream.read(size)
        if len(body) != size:
            break
        yield body


def send(stream, body):
    stream.write(b"Content-Length: %d\r\n\r\n" % len(body))
    stream.write(body)
    stream.flush()


def bridge(server):
    pending = set()
    colors = KotlinColors()
    initialize_id = None
    provide_colors = False
    output_lock = threading.Lock()

    def send_client(body):
        with output_lock:
            send(sys.stdout.buffer, body)

    def forward():
        nonlocal initialize_id
        try:
            for body in frames(os.fdopen(os.dup(0), "rb")):
                if b'"initialize"' in body or b'"textDocument/' in body:
                    message = json.loads(body)
                    method = message.get("method")
                    if method == "initialize":
                        initialize_id = message["id"]
                    if method in NAVIGATION:
                        pending.add(message["id"])
                    if provide_colors:
                        try:
                            result = colors.handle(message)
                        except (KeyError, IndexError, UnicodeError, ValueError) as exc:
                            print(f"Kotlin color preview: {exc}", file=sys.stderr)
                            result = None
                        if result is not None and "id" in message:
                            reply = {"jsonrpc": "2.0", "id": message["id"], "result": result}
                            send_client(json.dumps(reply).encode())
                            continue
                send(server.stdin, body)
        except BrokenPipeError:
            pass
        finally:
            server.stdin.close()

    threading.Thread(target=forward, daemon=True).start()
    for body in frames(server.stdout):
        if pending or initialize_id is not None:
            message = json.loads(body)
            if "method" not in message and message.get("id") == initialize_id and initialize_id is not None:
                initialize_id = None
                capabilities = (message.get("result") or {}).get("capabilities")
                if isinstance(capabilities, dict) and not capabilities.get("colorProvider"):
                    encoding = capabilities.get("positionEncoding", "utf-16")
                    if encoding in POSITION_ENCODINGS:
                        colors.encoding = encoding
                        provide_colors = True
                        capabilities["colorProvider"] = True
                        body = json.dumps(message).encode()
            elif "method" not in message and message.get("id") in pending:
                pending.remove(message["id"])
                try:
                    redirect(message.get("result"))
                    body = json.dumps(message, ensure_ascii=False).encode()
                except Exception as exc:
                    print(f"AndroidX navigation: {exc}", file=sys.stderr)
        send_client(body)
    return server.wait()


if __name__ == "__main__":
    with subprocess.Popen([server_path(), "--stdio"], stdin=subprocess.PIPE, stdout=subprocess.PIPE) as child:
        sys.exit(bridge(child))
