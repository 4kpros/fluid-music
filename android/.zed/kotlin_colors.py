"""Provide Zed with inline ARGB swatches for the project's Kotlin palette files."""
import re
from urllib.parse import unquote, urlsplit


PALETTE_FILES = {"Color.kt", "ColorStatus.kt"}
ARGB_LITERAL = re.compile(r"\bColor\s*\(\s*(0[xX]([0-9A-Fa-f]{8}))\s*\)")
POSITION_ENCODINGS = {
    "utf-8": ("utf-8", 1),
    "utf-16": ("utf-16-le", 2),
    "utf-32": ("utf-32-le", 4),
}


class KotlinColors:
    def __init__(self):
        self.documents = {}
        self.encoding = "utf-16"

    def offset(self, text, position):
        codec, width = POSITION_ENCODINGS[self.encoding]
        lines = text.split("\n")
        index = position["line"]
        column = position["character"] * width
        prefix = lines[index].encode(codec)[:column].decode(codec)
        return sum(len(line) + 1 for line in lines[:index]) + len(prefix)

    def handle(self, message):
        method = message.get("method")
        params = message.get("params") or {}
        document = params.get("textDocument") or {}
        uri = document.get("uri", "")
        is_palette = unquote(urlsplit(uri).path).rsplit("/", 1)[-1] in PALETTE_FILES

        if method == "textDocument/didOpen" and is_palette:
            self.documents[uri] = document["text"]
        elif method == "textDocument/didClose":
            self.documents.pop(uri, None)
        elif method == "textDocument/didChange" and uri in self.documents:
            text = self.documents[uri]
            for change in params["contentChanges"]:
                span = change.get("range")
                if span is None:
                    text = change["text"]
                else:
                    start = self.offset(text, span["start"])
                    end = self.offset(text, span["end"])
                    text = text[:start] + change["text"] + text[end:]
            self.documents[uri] = text
        elif method == "textDocument/documentColor":
            return self.swatches(self.documents.get(uri, ""))
        elif method == "textDocument/colorPresentation" and is_palette:
            color = params["color"]
            argb = "".join(f"{round(color[channel] * 255):02X}" for channel in ("alpha", "red", "green", "blue"))
            return [{"label": f"0x{argb}"}]

    def swatches(self, text):
        codec, width = POSITION_ENCODINGS[self.encoding]
        results = []
        for row, line in enumerate(text.split("\n")):
            for match in ARGB_LITERAL.finditer(line):
                start = len(line[:match.start(1)].encode(codec)) // width
                end = start + len(match[1])
                alpha, red, green, blue = bytes.fromhex(match[2])
                results.append({
                    "range": {
                        "start": {"line": row, "character": start},
                        "end": {"line": row, "character": end},
                    },
                    "color": {"red": red / 255, "green": green / 255, "blue": blue / 255, "alpha": alpha / 255},
                })
        return results
