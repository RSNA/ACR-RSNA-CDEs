#!/bin/bash
# Build the whole site that is deployed (tour/wrangler.jsonc serves it): .preview/tour-site/.
#
# Usage: tools/lung_page/build_site.sh
#
# The folder is emptied first, then holds only: index.html, the seven section figures and two partial views (SVG),
# background.html, _headers, and assets/. Nothing is deployed from here.
set -euo pipefail
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
NG="$(cd "$HERE/../.." && pwd)"
SITE="$NG/.preview/tour-site"
rm -rf "$SITE"
mkdir -p "$SITE"
"$HERE/build.sh" "$SITE"
cd "$NG"
uv run -q tools/render_doc_html.py tour/lung-staging-background.md "$SITE/background.html" --outside
# A link back to the two-plane page, at the top of the background page.
python3 - "$SITE/background.html" <<'PY'
import re, sys
p = sys.argv[1]
t = open(p).read()
link = ('<p style="margin:0;padding:10px 16px;font:14px system-ui,sans-serif;border-bottom:1px solid #d8dee8">'
        '<a href="index.html" style="color:#2563eb;text-decoration:none">&larr; Back to the two-plane page</a></p>')
t, n = re.subn(r"(<body[^>]*>)", lambda m: m.group(1) + link, t, count=1)
if n != 1:
    sys.exit("build_site.sh: no <body> in background.html")
open(p, "w").write(t)
PY
cp "$NG/tour/_headers" "$SITE/_headers"
cp -r "$NG/tour/assets" "$SITE/assets"
echo "site: $SITE"
(cd "$SITE" && find . -type f | sort | sed 's|^\./||')
