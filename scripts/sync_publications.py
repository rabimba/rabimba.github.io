#!/usr/bin/env python3
"""Sync new publications from OpenAlex + DBLP into content/publication/.

Fetches works for Rabimba Karanjai from both sources, skips anything already
on the site (fuzzy title match), and generates new publication pages using
the site's front-matter template. Run with --dry-run to preview.

Designed for a scheduled GitHub Action: new pages are committed to a branch
and opened as a PR for human review before publishing.
"""

import argparse
import difflib
import os
import re
import sys
import unicodedata
import xml.etree.ElementTree as ET
from datetime import date

import requests

OPENALEX_IDS = ["A5016852422", "A5100493788", "A5137309728", "A5163124800"]
SEMANTICSCHOLAR_AUTHOR_IDS = ["74167114", "2335666645", "2536764178"]
DBLP_PID = "283/5555"
PUB_DIR = os.path.join(os.path.dirname(__file__), "..", "content", "publication")

HEADERS = {"User-Agent": "rabimba-site-pub-sync/1.0 (+https://rabimba.fyi)"}

TAG_KEYWORDS = [
    ("LLMs", ["llm", "large language", "gpt", "language model"]),
    ("AI Agents", ["agent"]),
    ("Security", ["secur", "phishing", "ransomware", "vulnerab", "attack"]),
    ("Blockchain", ["blockchain", "smart contract", "defi", "web3", "on-chain", "move", "solidity"]),
    ("Quantum Computing", ["quantum"]),
    ("Code Generation", ["code generation", "code translation", "program repair", "unit test"]),
    ("Privacy", ["privacy", "zero-knowledge", "confidential"]),
    ("Healthcare", ["medical", "diagnos", "health", "microbiota"]),
    ("TPU", ["tpu", "xla", "openxla"]),
]


INSECURE = False


def http_get(url, **kwargs):
    """Make requests.get with sensible defaults and headers. TLS errors fail loudly
    (pass --insecure to bypass behind TLS-intercepting proxies)."""
    kwargs.setdefault("headers", HEADERS)
    kwargs.setdefault("timeout", 60)
    if INSECURE:
        kwargs["verify"] = False
    return requests.get(url, **kwargs)


def norm_title(t):
    s = unicodedata.normalize("NFKD", t or "").lower()
    return re.sub(r"[^a-z0-9]+", "", s)


def make_slug(t):
    s = unicodedata.normalize("NFKD", t).lower()
    s = re.sub(r"[^a-z0-9]+", "-", s).strip("-")
    return s[:60].rstrip("-")


def existing_index():
    """Collect normalized titles, raw titles, DOIs and arXiv IDs from existing pages."""
    titles, titles_raw, dois, arxivs = set(), [], set(), set()
    if os.path.isdir(PUB_DIR):
        for d in os.listdir(PUB_DIR):
            f = os.path.join(PUB_DIR, d, "index.md")
            if os.path.isfile(f):
                s = open(f, encoding="utf-8").read()
                m = re.search(r"^title:\s*'?(.+?)'?\s*$", s, re.M)
                if m:
                    raw = m.group(1).strip()
                    titles.add(norm_title(raw))
                    titles_raw.append(raw)
                for dm in re.findall(r'10\.\d{4,9}/[^\s\'"\n]+', s):
                    dois.add(dm.rstrip('.,)').lower())
                for am in re.findall(r"arxiv\.org/(?:abs|pdf)/([0-9]{4}\.[0-9]{4,5})", s):
                    arxivs.add(am)
                for dm in re.findall(r"10\.48550/arXiv\.([0-9]{4}\.[0-9]{4,5})", s, re.I):
                    arxivs.add(dm)
    return titles, titles_raw, dois, arxivs


def work_arxiv_id(w):
    m = (re.search(r"arxiv\.org/(?:abs|pdf)/([0-9]{4}\.[0-9]{4,5})", w.get("url") or "")
         or re.search(r"10\.48550/arXiv\.([0-9]{4}\.[0-9]{4,5})", (w.get("doi") or "") + " " + (w.get("url") or ""), re.I))
    return m.group(1) if m else None


def is_known(w, titles, titles_raw, dois, arxivs):
    if norm_title(w["title"]) in titles:
        return True
    if w.get("doi") and w["doi"].lower() in dois:
        return True
    ax = work_arxiv_id(w)
    if ax and ax in arxivs:
        return True
    nt = norm_title(w["title"])
    for t in titles:
        if abs(len(nt) - len(t)) <= max(len(nt), len(t)) * 0.25 and difflib.SequenceMatcher(None, nt, t).ratio() >= 0.90:
            return True
        # Match if one title is a prefix/substring of the other (e.g. before subtitle / colon)
        if (len(nt) >= 20 and nt in t) or (len(t) >= 20 and t in nt):
            return True
    words_w = set(re.findall(r'[a-zA-Z]{4,}', w["title"].lower())) - {'large', 'based', 'using', 'framework', 'towards', 'study', 'empirical', 'overview'}
    if len(words_w) >= 3:
        for raw_t in titles_raw:
            wt = set(re.findall(r'[a-zA-Z]{4,}', raw_t.lower())) - {'large', 'based', 'using', 'framework', 'towards', 'study', 'empirical', 'overview'}
            if len(wt) >= 3:
                overlap = len(words_w & wt) / min(len(words_w), len(wt))
                if overlap >= 0.80:
                    return True
    return False


def fetch_openalex():
    works = {}
    for aid in OPENALEX_IDS:
        cursor = "*"
        while cursor:
            r = http_get(
                "https://api.openalex.org/works",
                params={
                    "filter": f"author.id:{aid}",
                    "per-page": 200,
                    "cursor": cursor,
                    "select": "id,doi,title,display_name,publication_date,publication_year,type,"
                              "authorships,primary_location,abstract_inverted_index",
                },
                timeout=60,
            )
            r.raise_for_status()
            data = r.json()
            for w in data.get("results", []):
                works[w["id"]] = w
            cursor = data.get("meta", {}).get("next_cursor")
    out = []
    for w in works.values():
        src = ((w.get("primary_location") or {}).get("source") or {}).get("display_name") or ""
        authors = [a["author"]["display_name"] for a in w.get("authorships", [])]
        abstract = reconstruct_abstract(w.get("abstract_inverted_index"))
        landing = (w.get("primary_location") or {}).get("landing_page_url") or ""
        out.append({
            "title": w.get("display_name") or w.get("title") or "",
            "date": w.get("publication_date") or f"{w.get('publication_year') or 2000}-01-01",
            "authors": authors,
            "venue": src,
            "wtype": w.get("type") or "article",
            "doi": (w.get("doi") or "").replace("https://doi.org/", ""),
            "abstract": abstract,
            "url": landing if "arxiv.org" in landing else "",
            "source": "OpenAlex",
        })
    return out


def doi_belongs_to_author(doi, surname="karanjai"):
    """Verify via Crossref that a DOI's author list contains the given surname.

    Returns True only on a positive match; returns False on any error or
    non-match (fail closed). Prevents assigning publisher DOIs of same-titled
    works by other authors (observed: OpenAlex merged-record mismatch).
    """
    try:
        r = http_get(f"https://api.crossref.org/works/{doi}", timeout=30)
        if r.status_code != 200:
            return False
        authors = r.json().get("message", {}).get("author", [])
        return any(surname in (a.get("family") or "").lower() for a in authors)
    except Exception:
        return False


def reconstruct_abstract(inv):
    if not inv:
        return ""
    pos = {}
    for word, idxs in inv.items():
        for i in idxs:
            pos[i] = word
    return " ".join(pos[i] for i in sorted(pos))[:1200]


def fetch_dblp():
    try:
        r = http_get(f"https://dblp.org/pid/{DBLP_PID}.xml", timeout=30)
        r.raise_for_status()
        content = r.content.strip()
        # DBLP often serves Cloudflare anti-bot HTML challenges to automated requests
        if not content.startswith(b"<?xml") and not content.startswith(b"<dblpperson"):
            print("DBLP returned non-XML response (likely bot challenge). Falling back gracefully.")
            return []
        root = ET.fromstring(content)
    except Exception as e:
        print(f"DBLP fetch unavailable ({e}); skipping DBLP feed.")
        return []

    out = []
    for rec in root.findall(".//r/*"):
        t = rec.find("title")
        if t is None:
            continue
        title = "".join(t.itertext()).rstrip(".")
        authors = [a.text for a in rec.findall("author") if a.text]
        venue = rec.find("venue")
        booktitle = rec.find("booktitle")
        year = rec.find("year")
        doi = rec.find("doi")
        ee = rec.find("ee")
        ptype = rec.get("type", "")
        out.append({
            "title": title,
            "date": f"{(year.text if year is not None else 2000)}-01-01",
            "authors": authors,
            "venue": (booktitle.text if booktitle is not None else venue.text if venue is not None else ""),
            "wtype": "journal-article" if "Journal" in ptype else ("preprint" if "Informal" in ptype else "conference-paper"),
            "doi": doi.text if doi is not None else "",
            "abstract": "",
            "url": ee.text if ee is not None else "",
            "source": "DBLP",
        })
    return out


def fetch_semanticscholar():
    out = []
    for aid in SEMANTICSCHOLAR_AUTHOR_IDS:
        try:
            r = http_get(
                f"https://api.semanticscholar.org/graph/v1/author/{aid}/papers?fields=title,year,authors,venue,externalIds,abstract&limit=100",
                timeout=30,
            )
            if r.status_code != 200:
                continue
            for p in r.json().get("data", []):
                t = (p.get("title") or "").strip().rstrip(".")
                if not t:
                    continue
                authors = [a.get("name") for a in p.get("authors", []) if a.get("name")]
                ext = p.get("externalIds") or {}
                doi = ext.get("DOI", "")
                arxiv = ext.get("ArXiv", "")
                out.append({
                    "title": t,
                    "date": f"{p.get('year') or 2000}-01-01",
                    "authors": authors,
                    "venue": p.get("venue") or "",
                    "wtype": "conference-paper" if p.get("venue") else "preprint",
                    "doi": doi,
                    "abstract": p.get("abstract") or "",
                    "url": f"https://arxiv.org/abs/{arxiv}" if arxiv else (f"https://doi.org/{doi}" if doi else ""),
                    "source": "SemanticScholar",
                })
        except Exception as e:
            print(f"Semantic Scholar fetch notice: {e}")
    return out


def fetch_arxiv():
    out = []
    try:
        r = http_get(
            "https://export.arxiv.org/api/query",
            params={
                "search_query": "au:Karanjai",
                "sortBy": "submittedDate",
                "sortOrder": "descending",
                "max_results": 60,
            },
            timeout=30,
        )
        r.raise_for_status()
        root = ET.fromstring(r.content)
        ns = {"atom": "http://www.w3.org/2005/Atom"}
        for entry in root.findall("atom:entry", ns):
            authors = [
                (a.find("atom:name", ns).text or "").strip()
                for a in entry.findall("atom:author", ns)
                if a.find("atom:name", ns) is not None
            ]
            if not any("rabimba" in a.lower() and "karanjai" in a.lower() for a in authors):
                continue
            title_el = entry.find("atom:title", ns)
            summary_el = entry.find("atom:summary", ns)
            pub_el = entry.find("atom:published", ns)
            id_el = entry.find("atom:id", ns)
            title = " ".join((title_el.text if title_el is not None else "").split()).rstrip(".")
            if not title:
                continue
            abstract = " ".join((summary_el.text if summary_el is not None else "").split())
            published = (pub_el.text if pub_el is not None else "2000-01-01")[:10]
            raw_id = id_el.text if id_el is not None else ""
            m = re.search(r"([0-9]{4}\.[0-9]{4,5})", raw_id)
            arxiv_id = m.group(1) if m else ""
            out.append({
                "title": title,
                "date": published,
                "authors": authors,
                "venue": f"arXiv preprint arXiv:{arxiv_id}" if arxiv_id else "arXiv preprint",
                "wtype": "preprint",
                "doi": f"10.48550/arXiv.{arxiv_id}" if arxiv_id else "",
                "abstract": abstract,
                "url": f"https://arxiv.org/abs/{arxiv_id}" if arxiv_id else raw_id,
                "source": "arXiv",
            })
    except Exception as e:
        print(f"arXiv fetch notice: {e}")
    return out


def enrich_existing(feed_works, dry_run=False):
    """Enrich existing publication pages with newly available arXiv links, DOIs, and full abstracts."""
    if not os.path.isdir(PUB_DIR):
        return 0
    enriched_count = 0
    for d in sorted(os.listdir(PUB_DIR)):
        f = os.path.join(PUB_DIR, d, "index.md")
        if not os.path.isfile(f):
            continue
        text = open(f, encoding="utf-8").read()
        m = re.search(r"^title:\s*'?(.+?)'?\s*$", text, re.M)
        if not m:
            continue
        raw_title = m.group(1).strip()
        nt = norm_title(raw_title)

        # Find best matching feed work(s)
        matches = [
            w for w in feed_works
            if is_known(w, {nt}, [raw_title], set(), set())
        ]
        if not matches:
            continue

        updated = text
        changes = []

        # 1. Enrich missing publisher DOI link (keep top-level doi: '' to avoid Hugo Blox deprecation warning)
        if "name: doi" not in updated.lower() and "doi.org/" not in updated.lower():
            best_doi = next(
                (w["doi"] for w in matches if w.get("doi") and not w["doi"].lower().startswith("10.48550/arxiv")),
                "",
            )
            if best_doi:
                doi_url = f"https://doi.org/{best_doi}"
                if not doi_belongs_to_author(best_doi):
                    print(f"  SKIP-DOI [{d}] {best_doi} (not authored by site owner per Crossref)")
                else:
                    if re.search(r"^links:\s*\n", updated, re.M):
                        updated = re.sub(
                            r"^(links:\s*\n)",
                            f"\\1- name: DOI\n  url: {doi_url}\n",
                            updated,
                            count=1,
                            flags=re.M,
                        )
                    else:
                        updated = re.sub(
                            r"\n---\s*$",
                            f"\nlinks:\n- name: DOI\n  url: {doi_url}\n---\n",
                            updated,
                            count=1,
                        )
                    changes.append(f"DOI={best_doi}")

        # 2. Enrich missing arXiv link
        if "arxiv.org" not in updated.lower():
            ax_id = next((work_arxiv_id(w) for w in matches if work_arxiv_id(w)), None)
            if ax_id:
                arxiv_url = f"https://arxiv.org/pdf/{ax_id}"
                if re.search(r"^links:\s*\n", updated, re.M):
                    updated = re.sub(
                        r"^(links:\s*\n)",
                        f"\\1- name: arXiv\n  url: {arxiv_url}\n",
                        updated,
                        count=1,
                        flags=re.M,
                    )
                else:
                    updated = re.sub(
                        r"\n---\s*$",
                        f"\nlinks:\n- name: arXiv\n  url: {arxiv_url}\n---\n",
                        updated,
                        count=1,
                    )
                changes.append(f"arXiv={ax_id}")

        # 3. Enrich placeholder abstract
        abs_m = re.search(r"^abstract:\s*'([^']*)'\s*$", updated, re.M)
        if abs_m:
            cur_abs = abs_m.group(1).strip()
            if cur_abs.startswith("Preprint:") or "Added automatically from publication feeds" in cur_abs or len(cur_abs) < 120:
                best_abs = next((w["abstract"] for w in matches if len(w.get("abstract") or "") >= 180), "")
                if best_abs:
                    clean_abs = re.sub(r"\s+", " ", best_abs).strip()[:1200].replace("'", "''")
                    updated = re.sub(
                        r"^abstract:\s*'[^']*'\s*$",
                        f"abstract: '{clean_abs}'",
                        updated,
                        count=1,
                        flags=re.M,
                    )
                    changes.append("full-abstract")

        if updated != text:
            enriched_count += 1
            print(f"  ENRICH [{d}] ({', '.join(changes)})")
            if not dry_run:
                with open(f, "w", encoding="utf-8") as out_f:
                    out_f.write(updated)
    return enriched_count


def pick(works, key, default=""):
    for w in works:
        if w.get(key):
            return w[key]
    return default


def derive_tags(title, first_author):
    tags = []
    tl = title.lower()
    for tag, kws in TAG_KEYWORDS:
        if any(k in tl for k in kws):
            tags.append(tag)
    if first_author == "Rabimba Karanjai":
        tags.append("First Author")
    return tags or ["Research"]


def pub_type(wtype):
    if wtype in ("preprint", "report", "editorial"):
        return "3"
    if wtype == "journal-article":
        return "2"
    return "1"


def gen_page(w, slug):
    authors = w["authors"] or ["Rabimba Karanjai"]
    first = authors[0] if authors else ""
    ptype = pub_type(w["wtype"])
    venue = w["venue"] or ("arXiv preprint" if ptype == "3" else "Preprint")
    ymd = w["date"][:10]
    links = []
    if w.get("doi"):
        links.append(("DOI", f"https://doi.org/{w['doi']}"))
    if "arxiv.org" in (w.get("url") or ""):
        links.append(("arXiv", w["url"].replace("/abs/", "/pdf/")))
    links_yaml = ""
    if links:
        links_yaml = "links:\n" + "".join(f"- name: {n}\n  url: {u}\n" for n, u in links)
    ax = work_arxiv_id(w)
    bibkey = re.sub(r"[^a-z]", "", (authors[0].split()[-1] if authors else "work")).lower() + w["date"][:4]
    bibtype = "article" if ptype == "2" else ("misc" if ptype == "3" else "inproceedings")
    bib_fields = [
        f"  title={{ {w['title']} }}",
        f"  author={{ { ' and '.join(authors) } }}",
    ]
    if bibtype == "inproceedings":
        bib_fields.append(f"  booktitle={{ {venue} }}")
    elif ptype == "2":
        bib_fields.append(f"  journal={{ {venue} }}")
    else:
        bib_fields.append(f"  howpublished={{ {venue} }}")
    bib_fields.append(f"  year={{ {w['date'][:4]} }}")
    if w.get("doi"):
        bib_fields.append(f"  doi={{ {w['doi']} }}")
    if ax:
        bib_fields.append(f"  eprint={{ {ax} }}")
        bib_fields.append("  archivePrefix={{arXiv}}")
    bib = f"@{bibtype}{{{bibkey},\n" + ",\n".join(bib_fields) + "\n}"
    abstract = (w["abstract"] or "Added automatically from publication feeds — see links for details.").replace('"', "'")
    abstract = re.sub(r"\s+", " ", abstract).strip()
    fm_doi = w.get("doi") or ""
    fm = (
        "---\n"
        f"title: '{w['title'].replace(chr(39), chr(39)*2)}'\n"
        "authors:\n" + "".join(f"- {a}\n" for a in authors) +
        f"date: '{ymd}T00:00:00Z'\n"
        f"doi: '{fm_doi}'\n"
        f"publishDate: '{ymd}T00:00:00Z'\n"
        "publication_types:\n"
        f"- '{ptype}'\n"
        f"publication: '{venue.replace(chr(39), chr(39)*2)}'\n"
        f"publication_short: '{venue.replace(chr(39), chr(39)*2)[:40]}'\n"
        f"abstract: '{abstract[:900].replace(chr(39), chr(39)*2)}'\n"
        "tags:\n" + "".join(f"- {t}\n" for t in derive_tags(w['title'], first)) +
        "featured: false\n"
        "draft: false\n" +
        links_yaml +
        'bibtex: "' + bib.replace('"', '\\"').replace("\n", "\\n") + '"\n'
        "---\n\n"
    )
    return fm


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--insecure", action="store_true",
                    help="Disable TLS verification (only for local runs behind intercepting proxies)")
    args = ap.parse_args()

    if args.insecure:
        import urllib3
        urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)
        global INSECURE
        INSECURE = True
        print("WARNING: TLS verification disabled (--insecure). Never use in CI.")

    titles, titles_raw, dois, arxivs = existing_index()
    feed = fetch_openalex() + fetch_arxiv() + fetch_semanticscholar() + fetch_dblp()

    # dedupe within feed by normalized title; prefer published over preprint, more metadata over less
    def score(w):
        return (w["wtype"] != "preprint", len(w.get("abstract") or "") >= 180, bool(w["doi"]), bool(w.get("url")), w["source"] == "OpenAlex")
    by_title = {}
    for w in feed:
        k = norm_title(w["title"])
        if not k or len(k) < 15:
            continue
        if k not in by_title or score(w) > score(by_title[k]):
            by_title[k] = w

    enriched = enrich_existing(feed, dry_run=args.dry_run)
    # Refresh index after enrichments
    titles, titles_raw, dois, arxivs = existing_index()

    new = [w for k, w in by_title.items() if k not in titles and not is_known(w, titles, titles_raw, dois, arxivs)
           and not w["title"].lower().startswith("artifacts for")]
    new.sort(key=lambda w: w["date"], reverse=True)

    print(f"feed works: {len(feed)}, unique: {len(by_title)}, enriched: {enriched}, new: {len(new)}")
    used_slugs = set(os.listdir(PUB_DIR)) if os.path.isdir(PUB_DIR) else set()
    for w in new:
        slug = make_slug(w["title"]) or "publication"
        base, i = slug, 2
        while slug in used_slugs:
            slug = f"{base}-{i}"; i += 1
        used_slugs.add(slug)
        print(f"  NEW [{w['source']}] {w['date']} {w['title'][:70]}")
        if not args.dry_run:
            d = os.path.join(PUB_DIR, slug)
            os.makedirs(d, exist_ok=True)
            with open(os.path.join(d, "index.md"), "w", encoding="utf-8") as f:
                f.write(gen_page(w, slug))

    if not new and not enriched:
        print("No new or enriched publications.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
