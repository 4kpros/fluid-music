"""Open an explicitly imported AndroidX symbol from Gradle's local source JARs."""
import os
from pathlib import Path
import re
import subprocess
import sys
from zipfile import BadZipFile, ZipFile


def find_sources(package, name):
    gradle = Path(os.getenv("GRADLE_USER_HOME", Path.home() / ".gradle"))
    cache = gradle / "caches/modules-2/files-2.1"
    prefix = package.replace(".", "/") + "/"
    declaration = re.compile(
        rf"\b(?:class|interface|object|fun|typealias|val|var)\s+(?:<[^>]+>\s+)?(?:\w+\.)?{name}\b(?![.?])"
    )
    for jar in sorted(cache.glob("androidx.*/*/*/*/*-sources.jar")):
        if "samples-sources" in jar.name:
            continue
        try:
            with ZipFile(jar) as archive:
                for member in archive.namelist():
                    if not member.endswith((".kt", ".java")):
                        continue
                    folder, filename = member.rsplit("/", 1) if "/" in member else ("", member)
                    if not ("/" + folder + "/").endswith("/" + prefix):
                        continue
                    if not re.fullmatch(r"[\w.-]+", filename):
                        continue
                    data = archive.read(member)
                    match = declaration.search(data.decode("utf-8", errors="replace"))
                    if match:
                        yield jar, member, data, match.string.count("\n", 0, match.start()) + 1
        except BadZipFile:
            continue


def main():
    name = os.getenv("ZED_SELECTED_TEXT", "").strip()
    source = Path(os.getenv("ZED_FILE", ""))
    if source.suffix not in (".kt", ".java") or not source.is_file():
        source = Path(__file__).resolve().parents[1] / "app/src/main/java/app/fluidmusic/player/MainActivity.kt"
    imports = {}
    if source.is_file():
        code = source.read_text(encoding="utf-8")
        imports = {item.rsplit(".", 1)[1]: item for item in
                   re.findall(r"(?m)^import (androidx[.\w]+)\s*;?$", code)}
    if name not in imports:
        print("Imports AndroidX de", source.name, ":", ", ".join(imports) or "aucun")
        name = input("Nom de la classe ou fonction [ComponentActivity] : ").strip() or "ComponentActivity"
    qualified = imports.get(name, name)
    if name == "ComponentActivity":
        qualified = "androidx.activity.ComponentActivity"
    if not re.fullmatch(r"androidx(?:\.\w+){2,}", qualified):
        sys.exit("Indique le nom complet, par exemple androidx.activity.ComponentActivity.")
    package, name = qualified.rsplit(".", 1)
    matches = list(find_sources(package, name))
    if not matches:
        sys.exit("Déclaration introuvable dans les sources AndroidX en cache pour " + name)
    choice = 1
    if len(matches) > 1:
        for i, (jar, member, _, line) in enumerate(matches, 1):
            print(f"{i}. {jar.name} — {member}:{line}")
        while True:
            answer = input("Numéro de la source [1], q pour annuler : ").strip() or "1"
            if answer.lower() == "q":
                return
            if answer in {str(i) for i in range(1, len(matches) + 1)}:
                choice = int(answer)
                break
            print(f"Choisis un numéro entre 1 et {len(matches)}.")
    jar, member, data, line = matches[choice - 1]
    folder = Path(__file__).resolve().parents[1] / ".gradle/zed-sources" / jar.parent.name
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / Path(member).name
    if not target.exists() or target.read_bytes() != data:
        target.unlink(missing_ok=True)
        target.write_bytes(data)
        target.chmod(0o444)
    location = f"{target}:{line}"
    print(location)
    if "--print-only" not in sys.argv:
        subprocess.run(["zed", location], check=True)


if __name__ == "__main__":
    main()
