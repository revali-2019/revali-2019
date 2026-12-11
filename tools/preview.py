#!/usr/bin/env python3
"""Local preview of the profile README, styled like GitHub's profile column.

Run:  python3 tools/preview.py   then open preview.html (it is git-ignored).
Rebuilds the cards first, so edits to build_cards.py show on refresh.
"""
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
subprocess.run([sys.executable, str(ROOT / "tools" / "build_cards.py")], check=True)

md = (ROOT / "README.md").read_text()
html = re.sub(r"^### (.+)$", r"<h3>\1</h3>", md, flags=re.M)

page = f"""<!doctype html><meta charset="utf-8"><title>Profile preview: revali-2019</title>
<style>
 body {{ margin:0; font:14px -apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif; }}
 body.dark {{ background:#0d1117; color:#e6edf3; }} body.light {{ background:#fff; color:#1f2328; }}
 .bar {{ position:sticky; top:0; padding:10px 16px; display:flex; gap:12px; align-items:center;
        background:#161b22; color:#e6edf3; border-bottom:1px solid #30363d; z-index:1; }}
 .bar button {{ background:#21262d; color:#e6edf3; border:1px solid #30363d; border-radius:6px; padding:5px 12px; cursor:pointer; }}
 .wrap {{ max-width:896px; margin:24px auto; padding:24px; border:1px solid #30363d; border-radius:6px; }}
 .wrap img {{ display:block; margin:0 0 8px; max-width:100%; }}
 .wrap img[width="49%"] {{ display:inline-block; width:49%; }}
 details summary {{ cursor:pointer; margin:16px 0 4px; }}
 h3 {{ margin:28px 0 12px; font-size:16px; }} a {{ color:#4493f8; }}
 .tag {{ font:12px ui-monospace,Menlo,monospace; color:#8b949e; }}
</style>
<body class="dark">
<div class="bar"><b>revali-2019 / README.md</b><span class="tag">local preview · not pushed</span>
 <span style="flex:1"></span>
 <button onclick="document.body.className=document.body.className=='dark'?'light':'dark'">Light / dark</button>
 <button onclick="document.querySelector('.wrap').style.maxWidth=document.querySelector('.wrap').style.maxWidth=='420px'?'896px':'420px'">Phone width</button>
</div>
<div class="wrap">{html}</div>"""
(ROOT / "preview.html").write_text(page)
print("open", ROOT / "preview.html")
