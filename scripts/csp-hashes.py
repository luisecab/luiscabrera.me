#!/usr/bin/env python3
"""Compute CSP sha256 hashes for inline executable <script> tags in index.html."""

import base64
import hashlib
import sys
from html.parser import HTMLParser
from pathlib import Path

EXECUTABLE_TYPES = {"", "text/javascript", "application/javascript", "module"}


class InlineScriptExtractor(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=False)
        self.scripts = []
        self._capturing = False
        self._chunks = []

    def handle_starttag(self, tag, attrs):
        if tag.lower() != "script":
            return
        attr_map = {k.lower(): (v or "") for k, v in attrs}
        if "src" in attr_map:
            return
        script_type = attr_map.get("type", "").strip().lower()
        if script_type in EXECUTABLE_TYPES:
            self._capturing = True
            self._chunks = []

    def handle_data(self, data):
        if self._capturing:
            self._chunks.append(data)

    def handle_endtag(self, tag):
        if tag.lower() == "script" and self._capturing:
            self.scripts.append("".join(self._chunks))
            self._capturing = False
            self._chunks = []


def main():
    default_path = Path(__file__).resolve().parent.parent / "index.html"
    target = Path(sys.argv[1]) if len(sys.argv) > 1 else default_path
    html = target.read_text(encoding="utf-8")

    parser = InlineScriptExtractor()
    parser.feed(html)

    for idx, content in enumerate(parser.scripts, start=1):
        digest = hashlib.sha256(content.encode("utf-8")).digest()
        b64 = base64.b64encode(digest).decode("ascii")
        first_line = next((line.strip() for line in content.splitlines() if line.strip()), "")
        print(f"{idx}. 'sha256-{b64}'  # {first_line[:60]}")


if __name__ == "__main__":
    main()
