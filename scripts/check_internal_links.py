#!/usr/bin/env python3
"""Check internal links in a built Hugo site (default: public/).

Every href/src starting with '/' must resolve to a file in the build output
('/x/' -> '/x/index.html'). Query strings and anchors are stripped. Paths
served by other GitHub Pages repos under this domain are listed in KNOWN_EXTERNAL
and skipped.
"""
import os
import re
import sys
from html.parser import HTMLParser

ROOT = sys.argv[1] if len(sys.argv) > 1 else "public"

# Paths served by sibling GitHub Pages repos (not this build)
KNOWN_EXTERNAL_PREFIXES = (
    "/webai-badge/",
    "/GDE-ML-Artifacts/",
    "/context-contamination-usenix26/",
    "/houstonpujo/",
)

ATTRS = ("href", "src")


class LinkParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []

    def handle_starttag(self, tag, attrs):
        for k, v in attrs:
            if k in ATTRS and v and v.startswith("/") and not v.startswith("//"):
                self.links.append(v)


def main():
    broken = {}
    checked = 0
    for dirpath, _dirs, files in os.walk(ROOT):
        for fn in files:
            if not fn.endswith(".html"):
                continue
            path = os.path.join(dirpath, fn)
            parser = LinkParser()
            try:
                parser.feed(open(path, encoding="utf-8", errors="ignore").read())
            except Exception:
                continue
            for link in parser.links:
                url = link.split("#")[0].split("?")[0]
                if not url or url.startswith(KNOWN_EXTERNAL_PREFIXES):
                    continue
                checked += 1
                if url.endswith("/"):
                    target = os.path.join(ROOT, url.lstrip("/"), "index.html")
                else:
                    target = os.path.join(ROOT, url.lstrip("/"))
                if not os.path.isfile(target):
                    broken.setdefault(url, []).append(path)
    for url, pages in sorted(broken.items()):
        print(f"BROKEN {url}  (referenced by {len(pages)} page(s), e.g. {pages[0]})")
    print(f"checked {checked} internal links, {len(broken)} broken")
    sys.exit(1 if broken else 0)


if __name__ == "__main__":
    main()
