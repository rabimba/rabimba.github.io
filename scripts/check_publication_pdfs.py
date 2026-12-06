#!/usr/bin/env python3
"""Verify every publication page's local PDF actually contains the paper the
page describes. Compares normalized title tokens from the page front matter
with the first page text of static/uploads/publications/<slug>.pdf.

Exit 1 if any mismatch is found. Used as a regression gate after PDF swaps.
"""
import os
import re
import sys

import pypdf
import yaml

PUB_DIR = os.path.join(os.path.dirname(__file__), "..", "content", "publication")
PDF_DIR = os.path.join(os.path.dirname(__file__), "..", "static", "uploads", "publications")

STOP = {"the", "a", "an", "of", "in", "on", "for", "and", "with", "to", "as",
        "using", "via", "by", "from", "is", "are", "at", "your", "you"}


def tokens(s):
    words = re.findall(r"[a-z0-9]+", s.lower())
    return {w for w in words if len(w) > 2 and w not in STOP}


def main():
    failures = []
    checked = 0
    for slug in sorted(os.listdir(PUB_DIR)):
        page = os.path.join(PUB_DIR, slug, "index.md")
        if not os.path.isfile(page):
            continue
        pdf = os.path.join(PDF_DIR, f"{slug}.pdf")
        if not os.path.isfile(pdf):
            continue
        txt = open(page, encoding="utf-8").read()
        m = re.match(r"^---\n(.*?)\n---\n", txt, re.S)
        if not m:
            failures.append((slug, "unparseable front matter"))
            continue
        title = (yaml.safe_load(m.group(1)) or {}).get("title", "")
        want = tokens(title)
        if not want:
            failures.append((slug, "empty title"))
            continue
        try:
            reader = pypdf.PdfReader(pdf)
            first = " ".join((reader.pages[i].extract_text() or "")
                             for i in range(min(3, len(reader.pages))))
        except Exception as exc:  # noqa: BLE001
            failures.append((slug, f"unreadable PDF: {exc}"))
            continue
        got = tokens(first)
        overlap = len(want & got) / len(want)
        checked += 1
        if overlap < 0.6:
            failures.append((slug, f"title/PDF overlap {overlap:.0%} — likely wrong PDF"))

    for slug, why in failures:
        print(f"MISMATCH {slug}: {why}")
    print(f"checked {checked} page/PDF pairs, {len(failures)} mismatches")
    sys.exit(1 if failures else 0)


if __name__ == "__main__":
    main()
