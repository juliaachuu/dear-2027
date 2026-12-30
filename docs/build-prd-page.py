# Rebuilds prd.html from PRD.md. Run: python3 docs/build-prd-page.py
from pathlib import Path
here = Path(__file__).parent
md = (here / "PRD.md").read_text()
assert "</script" not in md.lower()
page = (here / "prd-page.template.html").read_text().replace("__PRD_MARKDOWN__", md)
(here / "prd.html").write_text(page)
print("wrote", here / "prd.html")
