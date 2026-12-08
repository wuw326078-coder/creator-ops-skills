#!/usr/bin/env python3
"""Render pixel-perfect HD promo posters (1000x1000, 1080x1350, 1200x900) via headless Chrome."""
from __future__ import annotations

import argparse
import html
import json
import shutil
import subprocess
import tempfile
from pathlib import Path

PRESETS = {
    "square": (1000, 1000),
    "feed": (1080, 1350),
    "banner": (1200, 900),
}

THEMES = {
    "navy_gold": ("#0b132b", "#1c2541", "#ffcf40", "#f8fafc", "#cbd5e1"),
    "slate_cyan": ("#0f172a", "#1e293b", "#38e2ff", "#f8fafc", "#94a3b8"),
    "emerald_dark": ("#062019", "#0f3328", "#34d399", "#f8fafc", "#a7f3d0"),
}


def find_chrome() -> str:
    candidates = [
        "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
        "/Applications/Chromium.app/Contents/MacOS/Chromium",
        shutil.which("google-chrome") or "",
        shutil.which("chromium") or "",
        shutil.which("chromium-browser") or "",
    ]
    for c in candidates:
        if c and Path(c).exists():
            return c
    raise FileNotFoundError("Chrome/Chromium not found. Install Chrome or set path in PATH.")


def build_html(spec: dict, width: int, height: int) -> str:
    bg1, bg2, accent, fg, muted = THEMES.get(spec.get("theme", "navy_gold"), THEMES["navy_gold"])
    badge = html.escape(str(spec.get("badge", "")))
    title = html.escape(str(spec.get("title", "Untitled Offer")))
    subtitle = html.escape(str(spec.get("subtitle", "")))
    footer = html.escape(str(spec.get("footer", "")))
    items = spec.get("items", [])

    cards_html = ""
    for item in items[:6]:
        lbl = html.escape(str(item.get("label", "")))
        val = html.escape(str(item.get("value", "")))
        cards_html += f"""
        <div class="row">
          <div class="lbl">{lbl}</div>
          <div class="val">{val}</div>
        </div>"""

    return f"""<!DOCTYPE html>
<html>
<head>
<meta charset="UTF-8" />
<style>
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  html, body {{
    width: {width}px; height: {height}px; overflow: hidden;
    font-family: -apple-system, BlinkMacSystemFont, "PingFang SC", "Hiragino Sans GB", "Segoe UI", sans-serif;
    background: radial-gradient(circle at 80% 10%, {bg2} 0%, {bg1} 70%);
    color: {fg};
  }}
  .canvas {{
    width: 100%; height: 100%; padding: 64px 68px;
    display: flex; flex-direction: column; justify-content: space-between;
  }}
  .badge {{
    display: inline-block; align-self: flex-start;
    padding: 10px 22px; border-radius: 999px;
    background: rgba(255,255,255,0.08); border: 2px solid {accent};
    color: {accent}; font-weight: 800; font-size: 24px; letter-spacing: 0.06em;
  }}
  h1 {{ font-size: 64px; line-height: 1.16; font-weight: 900; margin-top: 26px; letter-spacing: -0.02em; }}
  .sub {{ font-size: 28px; color: {muted}; margin-top: 16px; line-height: 1.45; }}
  .list {{ display: flex; flex-direction: column; gap: 18px; margin: 28px 0; }}
  .row {{
    display: flex; justify-content: space-between; align-items: center;
    padding: 24px 30px; border-radius: 18px;
    background: rgba(255,255,255,0.06); border: 1px solid rgba(255,255,255,0.12);
  }}
  .lbl {{ font-size: 30px; font-weight: 700; }}
  .val {{ font-size: 30px; font-weight: 900; color: {accent}; }}
  .footer {{
    font-size: 23px; color: {muted}; padding-top: 20px;
    border-top: 1px solid rgba(255,255,255,0.12); text-align: center;
  }}
</style>
</head>
<body>
  <div class="canvas">
    <div>
      {f'<div class="badge">{badge}</div>' if badge else ''}
      <h1>{title}</h1>
      {f'<div class="sub">{subtitle}</div>' if subtitle else ''}
    </div>
    <div class="list">{cards_html}</div>
    <div class="footer">{footer}</div>
  </div>
</body>
</html>"""


def main() -> int:
    parser = argparse.ArgumentParser(description="Render HD promo poster PNG from JSON spec.")
    parser.add_argument("--spec", required=True, help="Path to JSON poster specification")
    parser.add_argument("--preset", choices=list(PRESETS.keys()), default="square")
    parser.add_argument("--output", required=True, help="Output PNG path")
    args = parser.parse_args()

    spec = json.loads(Path(args.spec).read_text(encoding="utf-8"))
    w, h = PRESETS[args.preset]
    chrome = find_chrome()
    out_path = Path(args.output).resolve()
    out_path.parent.mkdir(parents=True, exist_ok=True)

    with tempfile.NamedTemporaryFile("w", suffix=".html", delete=False, encoding="utf-8") as tf:
        tf.write(build_html(spec, w, h))
        html_path = Path(tf.name)

    try:
        cmd = [
            chrome,
            "--headless=new",
            "--disable-gpu",
            "--hide-scrollbars",
            f"--window-size={w},{h}",
            f"--screenshot={out_path}",
            html_path.as_uri(),
        ]
        proc = subprocess.run(cmd, capture_output=True, text=True, timeout=30)
        if proc.returncode != 0 or not out_path.exists():
            print(json.dumps({"ok": False, "error": proc.stderr[:400]}))
            return 1
    finally:
        html_path.unlink(missing_ok=True)

    print(json.dumps({"ok": True, "output": str(out_path), "width": w, "height": h}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
