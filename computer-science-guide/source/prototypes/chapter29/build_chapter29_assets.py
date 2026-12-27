#!/usr/bin/env python3
"""Render Chapter 29 PNGs and audit SVG layout."""

from __future__ import annotations

import shutil
import subprocess
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

import generate_chapter29_svgs as gen

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "chapter26"))
import build_chapter26_assets as b26  # noqa: E402

CONTENT = HERE.parents[2] / "content" / "计算机组成原理" / "chapter29"

STATIC_TARGETS = [
    "程序计数器PC保存下一次取指的地址.svg",
    "跳转怎样改写下一次取指的地址.svg",
    "条件跳转JZ5与零标志Z.svg",
]


def require(name: str) -> str:
    command = shutil.which(name)
    if command is None:
        raise SystemExit(f"缺少命令：{name}")
    return command


def main() -> int:
    gen.main()
    renderer = require("rsvg-convert")
    xmllint = require("xmllint")
    CONTENT.mkdir(parents=True, exist_ok=True)

    total_warnings = 0
    for svg_name in STATIC_TARGETS:
        p = HERE / svg_name
        subprocess.run([xmllint, "--noout", str(p)], check=True)
        total_warnings += b26.audit_root(ET.parse(p).getroot(), svg_name)
        out_path = CONTENT / (p.stem + ".png")
        b26.render_svg_file(p, out_path, renderer)
        print("PNG:", out_path)

    print("Total layout warnings:", total_warnings)
    return 0


if __name__ == "__main__":
    sys.exit(main())
