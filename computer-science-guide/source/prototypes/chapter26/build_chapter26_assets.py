#!/usr/bin/env python3
"""Render Chapter 26 PNGs, build the write/read GIF, and audit SVG layout."""

from __future__ import annotations

import shutil
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ET
from pathlib import Path

from PIL import ImageFont

import generate_chapter26_svgs as gen

HERE = Path(__file__).resolve().parent
CONTENT = HERE.parents[2] / "content" / "计算机组成原理" / "chapter26"

STATIC_TARGETS = [
    ("给四十格编号.svg", "给四十格编号.png"),
    ("两位地址怎样选中一格.svg", "两位地址怎样选中一格.png"),
    ("总写使能W与LOAD.svg", "总写使能W与LOAD.png"),
    ("八个四选一怎样读出8位.svg", "八个四选一怎样读出8位.png"),
    ("存储器的完整接线.svg", "存储器的完整接线.png"),
    ("地址线越多能找到的格子越多.svg", "地址线越多能找到的格子越多.png"),
    ("随机存取与断电以后.svg", "随机存取与断电以后.png"),
]
GIF_BASENAME = "存储器一次写与一次读"
GIF_SVG = f"{GIF_BASENAME}.svg"
GIF_NAME = f"{GIF_BASENAME}.gif"

MENLO_PATH = "/System/Library/Fonts/Menlo.ttc"
PINGFANG_PATH = "/System/Library/AssetsV2/com_apple_MobileAsset_Font8/86ba2c91f017a3749571a82f2c6d890ac7ffb2fb.asset/AssetData/PingFang.ttc"
_FONT_CACHE: dict[tuple[str, int], ImageFont.FreeTypeFont] = {}


def require(name: str) -> str:
    command = shutil.which(name)
    if command is None:
        raise SystemExit(f"缺少命令：{name}")
    return command


def font_for(cls: str, size: int) -> ImageFont.FreeTypeFont:
    key = ("mono" if "mono" in cls else "cn", size)
    if key not in _FONT_CACHE:
        path = MENLO_PATH if key[0] == "mono" else PINGFANG_PATH
        index = 0 if key[0] == "mono" else 3
        _FONT_CACHE[key] = ImageFont.truetype(path, size, index=index)
    return _FONT_CACHE[key]


def text_width(text: str, cls: str, size: int, bold: bool) -> float:
    if not text:
        return 0.0
    w = font_for(cls, size).getlength(text)
    return w * 1.06 if (bold and "mono" not in cls) else (w * 1.02 if bold else w)


def audit_root(root: ET.Element, label: str, strict_overlap: bool = True,
               quiet: bool = False) -> int:
    ns = "{http://www.w3.org/2000/svg}"
    warnings: list[str] = []

    seen_ids: set[str] = set()
    for el in root.iter():
        eid = el.get("id")
        if eid:
            if eid in seen_ids:
                warnings.append(f"重复 id：{eid}")
            seen_ids.add(eid)

    boxes: list[tuple[float, float, float, float, str]] = []
    for el in root.iter(f"{ns}text"):
        x = float(el.get("x", "0"))
        y = float(el.get("y", "0"))
        cls = el.get("class", "")
        size = float(el.get("font-size", "20"))
        weight = el.get("font-weight", "400")
        bold = weight in ("700", "750") or (weight.isdigit() and int(weight) >= 600)
        anchor = el.get("text-anchor", "start")
        tspans = el.findall(f"{ns}tspan")
        if tspans:
            # 关键点条：标签 + 正文
            label_txt = "".join(tspans[0].itertext())
            body_txt = "".join(tspans[1].itertext()) if len(tspans) > 1 else ""
            dx = float(tspans[1].get("dx", "0")) if len(tspans) > 1 else 0.0
            w1 = text_width(label_txt, cls, size, True)
            w2 = text_width(body_txt, cls, size, False)
            left = x
            right = x + w1 + dx + w2
            content = label_txt + body_txt
            if right > 1600:
                warnings.append(f"关键点文字过宽 right={right:.1f}: {body_txt}")
        else:
            content = "".join(el.itertext()).strip()
            w = text_width(content, cls, size, bold)
            if anchor == "middle":
                left, right = x - w / 2, x + w / 2
            elif anchor == "end":
                left, right = x - w, x
            else:
                left, right = x, x + w
        if not content:
            continue
        top = y - 0.80 * size
        bottom = y + 0.20 * size
        if left < 38 or right > 1634 or top < 12 or bottom > 924:
            warnings.append(f"文字越出安全区 [{left:.0f},{top:.0f},{right:.0f},{bottom:.0f}]: {content}")
        boxes.append((left, top, right, bottom, content))

    if strict_overlap:
        for i in range(len(boxes)):
            l1, t1, r1, b1, s1 = boxes[i]
            for j in range(i + 1, len(boxes)):
                l2, t2, r2, b2, s2 = boxes[j]
                ox = min(r1, r2) - max(l1, l2)
                oy = min(b1, b2) - max(t1, t2)
                if ox > 3 and oy > 3:
                    warnings.append(f"文字重叠 ({ox:.0f}x{oy:.0f}px): [{s1}] <-> [{s2}]")

    if not quiet:
        for w in warnings:
            print(f"[WARN] ({label}) {w}")
        print(f"Audit {label}: {len(warnings)} warning(s), {len(boxes)} text nodes")
    return len(warnings)


def render_svg_file(source: Path, destination: Path, renderer: str) -> None:
    subprocess.run(
        [renderer, "--width", "1672", "--height", "941", "--keep-aspect-ratio",
         str(source), "--output", str(destination)],
        check=True,
    )


def audit_svg_text(text: str, label: str, strict_overlap: bool = True, quiet: bool = False) -> int:
    root = ET.fromstring(text)
    return audit_root(root, label, strict_overlap=strict_overlap, quiet=quiet)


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
        total_warnings += audit_root(ET.parse(p).getroot(), svg_name)
        out_path = CONTENT / out_name
        render_svg_file(p, out_path, renderer)
        print("PNG:", out_path)

    print("Total layout warnings:", total_warnings)

    if not only or "GIF" in only or "一次写" in only:
        total_warnings += build_gif(renderer, xmllint)
        print("Total layout warnings (with GIF):", total_warnings)


def build_gif(renderer: str, xmllint: str) -> int:
    encoder = require("gifski")
    frames = gen.build_gif_frames()
    assert len(frames) == 6
    assert frames[1]["regs"][2] == "0000 1101" and frames[1]["q"] == "0000 1101"
    assert frames[4]["q"] == "0000 0000" and frames[5]["q"] == "0000 1101"
    assert frames[3]["regs"][2] == "0000 1101"  # W=0 时换数据也写不进
    warnings = 0
    preview_dir = Path("/tmp/ch26_frames")
    if preview_dir.exists():
        shutil.rmtree(preview_dir)
    preview_dir.mkdir(parents=True)

    with tempfile.TemporaryDirectory(prefix="ch26-mem-gif-") as temp_name:
        temp = Path(temp_name)
        frame_paths: list[Path] = []
        for i, state in enumerate(frames):
            svg_text = gen.build_gif_svg(state)
            svg_path = temp / f"frame-{i:02d}.svg"
            svg_path.write_text(svg_text, encoding="utf-8")
            subprocess.run([xmllint, "--noout", str(svg_path)], check=True)
            warnings += audit_svg_text(svg_text, f"GIF frame {i} ({state['pill']})")
            png_path = temp / f"frame-{i:02d}.png"
            render_svg_file(svg_path, png_path, renderer)
            frame_paths.append(png_path)
            shutil.copyfile(png_path, preview_dir / f"check-{i:02d}-step{state['step'] + 1}.png")
            if i == 0:
                (HERE / GIF_SVG).write_text(svg_text, encoding="utf-8")
        subprocess.run(
            [encoder, "--fps", "0.5", "--quality", "90", "--width", "1672", "--height", "941",
             "--repeat", "0", "--no-sort", "--output", str(CONTENT / GIF_NAME), *map(str, frame_paths)],
            check=True,
        )
        print("GIF:", CONTENT / GIF_NAME, "size:", (CONTENT / GIF_NAME).stat().st_size)
        print("Preview frames in:", preview_dir)
    return warnings


if __name__ == "__main__":
    sys.exit(main())
