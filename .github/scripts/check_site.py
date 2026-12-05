#!/usr/bin/env python3
"""Fast, dependency-free smoke checks for the NEURO AI static site."""
from pathlib import Path
import re
import sys

html_path = Path("index.html")
if not html_path.exists():
    sys.exit("FAIL: index.html is missing")

html = html_path.read_text(encoding="utf-8")
required = [
    '<html lang="ru">',
    '<meta name="viewport"',
    'id="q"',
    'id="form"',
    'id="log"',
    "animatePrompt",
    "promptIdeas",
    "Deploy a static site",
]
missing = [item for item in required if item not in html]
if missing:
    sys.exit("FAIL: missing required site elements: " + ", ".join(missing))

scripts = re.findall(r"<script(?:\\s[^>]*)?>([\\s\\S]*?)</script>", html, re.I)
if not scripts:
    sys.exit("FAIL: no inline JavaScript found")

Path("/tmp/neuro-ai-inline.js").write_text("\\n".join(scripts), encoding="utf-8")
print(f"PASS: basic HTML smoke checks; extracted {len(scripts)} inline script(s)")
