#!/usr/bin/env python3
"""Render Chapter 27 PNGs, build the four-beat GIF, and audit SVG layout."""

from __future__ import annotations

import shutil
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ET
from pathlib import Path

import generate_chapter27_svgs as gen

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "chapter26"))
import build_chapter26_assets as b26  # noqa: E402

HERE = Path(__file__).resolve().parent
CONTENT = HERE.parents[2] / "content" / "计算机组成原理" / "chapter27"

STATIC_TARGETS = [
    ("一个读口分两路为什么不行.svg", "一个读口分两路为什么不行.png"),
    ("给两个入口各加一只寄存器.svg", "给两个入口各加一只寄存器.png"),
    ("换地址时A的两头不一样.svg", "换地址时A的两头不一样.png"),
    ("四拍把8写回22.svg", "四拍把8写回22.png"),
    ("小计算机的完整数据通路.svg", "小计算机的完整数据通路.png"),
    ("还得留一个人拨开关.svg", "还得留一个人拨开关.png"),
]
GIF_BASENAME = "四拍算出3加5并存回22"
GIF_SVG = f"{GIF_BASENAME}.svg"
GIF_NAME = f"{GIF_BASENAME}.gif"


def require(name: str) -> str:
    command = shutil.which(name)
    if command is None:
        raise SystemExit(f"缺少命令：{name}")
    return command


def render_svg_file(source: Path, destination: Path, renderer: str) -> None:
    subprocess.run(
        [renderer, "--width", "1672", "--height", "941", "--keep-aspect-ratio",
         str(source), "--output", str(destination)],
        check=True,
    )


def build_gif(renderer: str, xmllint: str) -> int:
    encoder = require("gifski")
    frames = gen.build_gif_frames()
    assert len(frames) == 4
    assert frames[0]["a"] == "0000 0011" and frames[0]["b"] == "0000 0000"
    assert frames[1]["a"] == "0000 0011" and frames[1]["b"] == "0000 0101"
    assert frames[2]["r"] == "0000 1000" and frames[2]["m22"] == "0000 0000"
    assert frames[3]["m22"] == "0000 1000" and frames[3]["w"] == 1
    warnings = 0
    preview_dir = Path("/tmp/ch27_frames")
    if preview_dir.exists():
        shutil.rmtree(preview_dir)
    preview_dir.mkdir(parents=True)

    with tempfile.TemporaryDirectory(prefix="ch27-beats-") as temp_name:
        temp = Path(temp_name)
        frame_paths: list[Path] = []
        for i, state in enumerate(frames):
            svg_text = gen.build_gif_svg(state)
            svg_path = temp / f"frame-{i:02d}.svg"
            svg_path.write_text(svg_text, encoding="utf-8")
            subprocess.run([xmllint, "--noout", str(svg_path)], check=True)
            warnings += b26.audit_svg_text(svg_text, f"GIF frame {i}")
            png_path = temp / f"frame-{i:02d}.png"
            render_svg_file(svg_path, png_path, renderer)
            frame_paths.append(png_path)
            shutil.copyfile(png_path, preview_dir / f"check-{i:02d}-beat{i + 1}.png")
            if i == 3:
                (HERE / GIF_SVG).write_text(svg_text, encoding="utf-8")
        subprocess.run(
            [encoder, "--fps", "0.6", "--quality", "90", "--width", "1672",
             "--height", "941", "--repeat", "0", "--no-sort",
             "--output", str(CONTENT / GIF_NAME), *map(str, frame_paths)],
            check=True,
        )
        print("GIF:", CONTENT / GIF_NAME, "size:", (CONTENT / GIF_NAME).stat().st_size)
        print("Preview frames in:", preview_dir)
    return warnings


def main() -> None:
    only = set(sys.argv[1:])
    gen.main()
    renderer = require("rsvg-convert")
    xmllint = require("xmllint")
    CONTENT.mkdir(parents=True, exist_ok=True)

    total_warnings = 0
    for svg_name, out_name in STATIC_TARGETS:
        if only and not any(o in svg_name for o in only):
            continue
        p = HERE / svg_name
        if not p.exists():
            continue
        subprocess.run([xmllint, "--noout", str(p)], check=True)
        total_warnings += b26.audit_root(ET.parse(p).getroot(), svg_name)
        out_path = CONTENT / out_name
        render_svg_file(p, out_path, renderer)
        print("PNG:", out_path)

    print("Total layout warnings:", total_warnings)

    if not only or "GIF" in only:
        total_warnings += build_gif(renderer, xmllint)
        print("Total layout warnings (with GIF):", total_warnings)


if __name__ == "__main__":
    sys.exit(main())
