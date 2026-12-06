#!/usr/bin/env python3
"""Tests for DOI author verification in sync_publications (network-dependent).

Run: python3 scripts/test_sync_publications.py
"""
import sys

sys.path.insert(0, "scripts")
from sync_publications import doi_belongs_to_author  # noqa: E402


def main():
    # Known-good: SynBio paper authored by Karanjai
    assert doi_belongs_to_author("10.3390/synbio3010002", "karanjai") is True
    # Known-bad: PAAMS 2019 chapter with the same title, no Karanjai on it
    assert doi_belongs_to_author("10.1007/978-3-030-24299-2_11", "karanjai") is False
    # Unknown DOI must fail closed (None treated as not belonging)
    assert doi_belongs_to_author("10.0000/definitely-not-a-doi", "karanjai") is False
    print("OK: 3/3 doi_belongs_to_author checks passed")


if __name__ == "__main__":
    main()
