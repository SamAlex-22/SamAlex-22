#!/usr/bin/env python3
"""Transforms github_dark profile summary cards into a custom Red Team Crimson palette."""

from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC_DIR = ROOT / "profile-summary-card-output" / "github_dark"
DST_DIR = ROOT / "profile-summary-card-output" / "redteam"


def build() -> None:
    if not SRC_DIR.exists():
        raise SystemExit(f"Source directory not found: {SRC_DIR}")

    DST_DIR.mkdir(parents=True, exist_ok=True)
    for svg_file in sorted(SRC_DIR.glob("*.svg")):
        content = svg_file.read_text(encoding="utf-8")
        content = (
            content.replace('stroke="#2e343b"', 'stroke="#2d141d"')
            .replace("fill: #0366d6;", "fill: #f43f5e; font-weight: 700;")
            .replace("#40c463", "#e11d48")
            .replace('style="fill: #8b949e;"', 'style="fill: #1c2128;"')
            .replace('fill="#8b949e"', 'fill="#f43f5e"')
            .replace("fill: #77909c;", "fill: #c9d1d9;")
            .replace('color="#77909c"', 'color="#8b949e"')
        )
        (DST_DIR / svg_file.name).write_text(content, encoding="utf-8")


if __name__ == "__main__":
    build()
