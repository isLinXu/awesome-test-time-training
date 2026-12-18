"""
tests/test_html_output.py
Validates the generated HTML files in docs/.
Run: python tests/test_html_output.py
"""
import re
import sys
from pathlib import Path

DOCS = Path(__file__).parent.parent / "docs"
ERRORS = []


def err(msg):
    ERRORS.append(msg)
    print(f"  ✗ {msg}")


def ok(msg):
    print(f"  ✓ {msg}")


# ─── Check file existence ──────────────────────────────────────────────────
print("\n── Checking file existence ──────────────────────────────────────────")
live_json = DOCS / "data" / "live-papers.json"
if live_json.exists():
    ok(f"data/live-papers.json  ({live_json.stat().st_size // 1024} KB)")
else:
    err("data/live-papers.json NOT FOUND in docs/")

for fname in ("index.html", "papers.html", "digest.html", "repos.html", "taxonomy.html", "timeline.html"):
    path = DOCS / fname
    if path.exists():
        size_kb = path.stat().st_size // 1024
        ok(f"{fname}  ({size_kb} KB)")
        min_size = 3 if fname in ("index.html", "digest.html", "repos.html", "papers.html") else 10
        if size_kb < min_size:
            err(f"{fname} seems too small ({size_kb} KB)!")
    else:
        err(f"{fname} NOT FOUND in docs/")

# ─── Content checks ────────────────────────────────────────────────────────
checks = {
    "index.html": [
        ("Title present", "Awesome Test-Time Training"),
        ("Observatory nav", "观测台"),
        ("Papers link", "papers.html"),
        ("Taxonomy link", "taxonomy.html"),
        ("Timeline link", "timeline.html"),
        ("Live GitHub URL", "github.com/isLinXu/awesome-test-time-training"),
        ("Trend chart", "assets/trend-dark.svg"),
        ("Ranking chart", "assets/ranking-dark.svg"),
        ("Landmarks", "Titans"),
        ("Digest link", "digest.html"),
        ("Repos link", "repos.html"),
        ("D3 credit", "d3js.org"),
    ],
    "digest.html": [
        ("Weekly heading", "周报"),
        ("Track section", "TTT"),
        ("GitHub URL", "github.com/isLinXu/awesome-test-time-training"),
    ],
    "repos.html": [
        ("Live JSON", "data/live-repos.json"),
        ("Search box", 'id="q"'),
        ("Speed sort", "按 7 日增速"),
        ("GitHub URL", "github.com/isLinXu/awesome-test-time-training"),
    ],
    "papers.html": [
        ("Live JSON", "data/live-papers.json"),
        ("Search box", 'id="q"'),
        ("Track chips", "ttt-sequence"),
        ("Pager", 'id="next"'),
        ("GitHub URL", "github.com/isLinXu/awesome-test-time-training"),
    ],
    "taxonomy.html": [
        ("D3 import", "d3js.org"),
        ("Tree data", "RAW_TREE"),
        ("initTree function", "function update("),
        ("Tooltip element", 'id="tooltip"'),
        ("Titans entry", "Titans"),
        ("TTRL entry", "TTRL"),
        ("Search input", 'id="search"'),
        ("Expand button", "expandAll()"),
    ],
    "timeline.html": [
        ("D3 import", "d3js.org"),
        ("Data array", "const DATA ="),
        ("CAT_META config", "CAT_META"),
        ("assignLanes func", "function assignLanes("),
        ("Minimap SVG", 'id="mini-svg"'),
        ("Tooltip element", 'id="tooltip"'),
        ("Category filter", 'id="cat-filters"'),
        ("Titans entry", "Titans"),
        ("TTRL entry", "TTRL"),
        ("TTT-Video entry", "TTT-Video"),
        ("Today line", "Dec 2026"),
        ("Year jump buttons", "jumpYear("),
    ],
}

for fname, tests in checks.items():
    path = DOCS / fname
    if not path.exists():
        continue
    content = path.read_text(encoding="utf-8")
    print(f"\n── {fname} ────────────────────────────────────────────────────────")
    for label, needle in tests:
        if needle in content:
            ok(label)
        else:
            err(f"{label}: '{needle}' not found in {fname}")

# ─── Model count check ────────────────────────────────────────────────────
print("\n── Model count heuristics ───────────────────────────────────────────")
tl_path = DOCS / "timeline.html"
if tl_path.exists():
    content = tl_path.read_text()
    hits = len(re.findall(r'"name":', content))
    ok(f"Model 'name' entries in timeline.html: {hits}")
    if hits < 25:
        err(f"Too few models in timeline.html: {hits}")

# ─── Summary ──────────────────────────────────────────────────────────────
print("\n── Summary ──────────────────────────────────────────────────────────")
if ERRORS:
    print(f"❌ {len(ERRORS)} error(s):")
    for e in ERRORS:
        print(f"   • {e}")
    sys.exit(1)
else:
    print("✅ All HTML output checks passed!")
