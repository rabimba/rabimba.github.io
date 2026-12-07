#!/usr/bin/env bash
# publish_cv.sh — build the PUBLIC CV variant from the cv-studio master and
# publish it to the website as static/uploads/resume.pdf.
#
# Source of truth: ../CV_Rabimba_Academic/cv-studio/master/cv.tex
# (override with CV_REPO env var). The public variant (cv-public.tex) strips
# phone numbers, personal emails and referee contacts; this script refuses to
# publish if any phone/email pattern survives in the built PDF.
#
# Also stamps data/cv.yaml (version = md5 of the PDF) and rewrites the
# ?v=<hash> cache-busters in content/_index.md and content/cv.md so visitors
# always fetch the latest file.
set -euo pipefail

SITE_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
CV_REPO="${CV_REPO:-$HOME/Documents/GitHub/CV_Rabimba_Academic/cv-studio/master}"
DEST="$SITE_ROOT/static/uploads/resume.pdf"

command -v latexmk >/dev/null || { echo "error: latexmk not found (install MacTeX/TeX Live)"; exit 1; }
[[ -f "$CV_REPO/cv-public.tex" ]] || { echo "error: $CV_REPO/cv-public.tex not found"; exit 1; }

echo "==> Building public CV variant in $CV_REPO"
(cd "$CV_REPO" && latexmk -pdf -interaction=nonstopmode cv-public.tex >/dev/null)

echo "==> Privacy guard: scanning PDF text for phone numbers / emails"
python3 - "$CV_REPO/cv-public.pdf" <<'PY'
import re, sys
import pypdf
path = sys.argv[1]
text = ''.join(p.extract_text() or '' for p in pypdf.PdfReader(path).pages)
leaks = sorted(set(re.findall(r'\(\d{3}\)\s?\d{3}-\d{4}|\b\d{3}-\d{3}-\d{4}\b|[\w.+-]+@[\w-]+\.[\w.]+', text)))
if leaks:
    print('REFUSING TO PUBLISH — contact details found in public PDF:')
    for leak in leaks:
        print('  -', leak)
    sys.exit(1)
print('clean: no phone numbers or emails in PDF text')
PY

cp "$CV_REPO/cv-public.pdf" "$DEST"

HASH="$(md5 -q "$DEST")"
STAMP="$(date +%Y-%m-%d)"
printf 'v: "%s"\ndate: "%s"\n' "$HASH" "$STAMP" > "$SITE_ROOT/data/cv.yaml"

# Rewrite cache-busters wherever the PDF is linked
for f in "$SITE_ROOT/content/_index.md" "$SITE_ROOT/content/cv.md"; do
  sed -i '' -E "s#uploads/resume\.pdf\?v=[A-Za-z0-9]+#uploads/resume.pdf?v=$HASH#g" "$f"
done

echo "==> Published $(du -h "$DEST" | cut -f1) to $DEST"
echo "==> data/cv.yaml: v=$HASH date=$STAMP"
