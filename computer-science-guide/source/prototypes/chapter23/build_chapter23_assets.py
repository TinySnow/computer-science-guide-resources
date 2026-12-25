#!/usr/bin/env python3
"""Render Chapter 23 PNG diagrams and build the FSM loop/reset GIF."""

from __future__ import annotations

import shutil
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ET
from pathlib import Path

from PIL import ImageFont

import generate_chapter23_svgs as gen

HERE = Path(__file__).resolve().parent
CONTENT = HERE.parents[2] / "content"

NAVY = "#0B2855"
BLUE = "#1568E0"
BLUE_TEXT = "#155ECF"
BLUE_BORDER = "#6C9FE8"
BLUE_BG = "#EFF7FE"
BLUE_BG_SOFT = "#F5F8FE"
BLUE_DIV = "#C4D4E9"
GREEN = "#087F3F"
GREEN_BORDER = "#259A5E"
GREEN_BG = "#F0FAF3"
GREEN_BG_SOFT = "#EDF9F1"
ORANGE = "#E46420"
ORANGE_TEXT = "#C84500"
ORANGE_BG = "#FEF7F0"
ORANGE_BG_DEEP = "#FEF2E5"

SVG_NS = "http://www.w3.org/2000/svg"
ET.register_namespace("", SVG_NS)

STATIC_TARGETS = [
    ("状态寄存器记住步骤编号.svg", "状态寄存器记住步骤编号.png"),
    ("从真值表推出控制电路.svg", "从真值表推出控制电路.png"),
]
GIF_BASENAME = "有限状态机的循环与重启"
GIF_SVG = f"{GIF_BASENAME}.svg"
GIF_NAME = f"{GIF_BASENAME}.gif"

# ---------------------------------------------------------------------------
# GIF 分帧定义（由真实状态机模型驱动并用 assert 核对）
# ---------------------------------------------------------------------------

FRAMES = [
    dict(
        pill="起点：状态 00", s=0, acc=0, start=0, highlight="start",
        banner="编号 00 选中加数 2，LOAD = 1：ALU 算好 0 + 2 = 2 等上升沿",
    ),
    dict(
        pill="第 1 拍完成", s=1, acc=2, start=0, highlight="node",
        banner="第 1 个上升沿：累加器收下 2，状态同时从 00 走到 01（选 3）",
    ),
    dict(
        pill="第 2 拍完成", s=2, acc=5, start=0, highlight="node",
        banner="第 2 个上升沿：选中加数 3 已加进去，总和变 5，编号走到 10",
    ),
    dict(
        pill="三拍加完", s=3, acc=9, start=0, highlight="done",
        banner="第 3 个上升沿：最后的 4 已加上得 9；进入 11 后 LOAD 立即关闭",
    ),
    dict(
        pill="停在 11 · 保持", s=3, acc=9, start=0, highlight="hold",
        banner="时钟还在走，但 LOAD = 0 关掉写使能：再怎么按节拍也不会多写",
    ),
    dict(
        pill="START=0 · 原地等", s=3, acc=9, start=0, highlight="self",
        banner="没人按开始按钮：11 的下一状态仍是 11（自循环），总和保持 9",
    ),
    dict(
        pill="START=1 · 已按下", s=3, acc=9, start=1, highlight="press",
        banner="按钮送来一拍 1：此刻还没清零，等下一个上升沿统一清零",
    ),
    dict(
        pill="上升沿 · 同步清零", s=0, acc=0, start=0, highlight="reset",
        banner="上升沿到来，清零优先于保持：编号归 00、累加器归 0，可以重算",
    ),
]


def next_state_model(s: int, acc: int, start: int) -> tuple[int, int]:
    if s == 3:
        if start == 1:
            return 0, 0  # 同步清零优先于保持
        return 3, acc      # LOAD = 0 保持
    addend = (2, 3, 4)[s]
    return s + 1, acc + addend


def verify_model() -> None:
    codes = ["00", "01", "10", "11"]
    # 前 7 帧相邻帧的状态衔接全部符合转移规则
    for a, b in zip(FRAMES, FRAMES[1:]):
        # F6->F7 时 START 在边沿前为 1；其余帧间推进取帧自身的 START（F6 之前的帧 start 均为 0）
        start_at_edge = a["start"]
        ns, na = next_state_model(a["s"], a["acc"], start_at_edge)
        assert (ns, na) == (b["s"], b["acc"]), f"转移不符：{a} -> {b} (算得 {ns},{na})"
    # 关键事实断言
    assert FRAMES[2]["s"] == 2 and FRAMES[2]["acc"] == 5
    assert FRAMES[3]["s"] == 3 and FRAMES[3]["acc"] == 9  # 最后的 4 没有少加
    assert FRAMES[5]["s"] == 3 and FRAMES[5]["acc"] == 9  # START=0 自循环
    assert FRAMES[6]["s"] == 3 and FRAMES[6]["acc"] == 9  # 按下瞬间尚未清零
    assert FRAMES[7]["s"] == 0 and FRAMES[7]["acc"] == 0  # 上升沿后同步清零


def require(name: str) -> str:
    command = shutil.which(name)
    if command is None:
        raise SystemExit(f"缺少命令：{name}")
    return command


def find(root: ET.Element, element_id: str) -> ET.Element:
    element = root.find(f".//*[@id='{element_id}']")
    if element is None:
        raise RuntimeError(f"SVG 中找不到元素：{element_id}")
    return element


def set_text(root: ET.Element, element_id: str, text: str) -> None:
    find(root, element_id).text = text


def render_svg_file(source: Path, destination: Path, renderer: str) -> None:
    subprocess.run(
        [renderer, "--width", "1672", "--height", "941", "--keep-aspect-ratio",
         str(source), "--output", str(destination)],
        check=True,
    )


def render_gif_state(index: int, destination: Path, renderer: str) -> None:
    s = FRAMES[index]
    tree = ET.parse(HERE / GIF_SVG)
    root = tree.getroot()

    find(root, "desc").text = s["pill"] + "。" + s["banner"] + "。"

    # 顶部说明条
    is_reset_state = s["highlight"] == "reset"
    is_hold_state = s["highlight"] in ("hold", "self", "press")
    accent = GREEN if is_reset_state or (s["s"] < 3 and index > 0) else (ORANGE if s["start"] == 1 else BLUE)
    if s["highlight"] == "start":
        accent = BLUE
    find(root, "banner-bg").set("fill", GREEN_BG_SOFT if accent == GREEN else (ORANGE_BG if accent == ORANGE else BLUE_BG_SOFT))
    find(root, "banner-bg").set("stroke", GREEN_BORDER if accent == GREEN else (ORANGE if accent == ORANGE else BLUE_BORDER))
    find(root, "banner-pill-bg").set("fill", accent)
    set_text(root, "banner-pill", s["pill"])
    set_text(root, "banner-text", s["banner"])

    # 四个状态节点：当前状态绿色高亮
    for i in range(4):
        active = i == s["s"]
        bg = find(root, f"node-bg-{i}")
        code = find(root, f"node-code-{i}")
        if active:
            bg.set("fill", GREEN_BG_SOFT if s["highlight"] != "press" else BLUE_BG)
            bg.set("stroke", GREEN_BORDER if s["highlight"] != "press" else BLUE)
            bg.set("stroke-width", "3.4")
            code.set("fill", GREEN if s["highlight"] != "press" else BLUE_TEXT)
        else:
            bg.set("fill", BLUE_BG_SOFT)
            bg.set("stroke", BLUE_BORDER)
            bg.set("stroke-width", "2")
            code.set("fill", NAVY)

    # 自动前进箭头高亮（刚走过的那一根：F1 高亮 0，F2 高亮 1，F3/F4 高亮 2）
    active_auto = None
    if s["s"] == 1:
        active_auto = 0
    elif s["s"] == 2:
        active_auto = 1
    elif s["s"] == 3 and s["highlight"] in ("done",):
        active_auto = 2
    elif s["highlight"] in ("start",):
        active_auto = 0
    for i in range(3):
        el = find(root, f"auto-arrow-{i}")
        on = i == active_auto and s["highlight"] not in ("self", "press", "hold")
        el.set("stroke", BLUE if on else "#B4C6DD")
        el.set("stroke-width", "4" if on else "2.6")
        el.set("marker-end", "url(#arrow-blue)" if on else "url(#arrow-grey)")

    # 自循环强调
    self_on = s["highlight"] == "self"
    sl = find(root, "self-loop")
    sl.set("stroke", BLUE if self_on else "#B4C6DD")
    sl.set("stroke-width", "4" if self_on else "2.6")
    sl.set("marker-end", "url(#arrow-blue)" if self_on else "url(#arrow-grey)")
    find(root, "self-pill-bg").set("fill", BLUE_BG if self_on else "#FFFFFF")
    sl_lbl = find(root, "self-label")
    sl_lbl.set("fill", BLUE_TEXT if self_on else "#65748D")

    # 重启清零弧线强调
    arc_on = s["highlight"] in ("press", "reset")
    arc = find(root, "reset-arc")
    arc.set("stroke", ORANGE if arc_on else "#B4C6DD")
    arc.set("stroke-width", "4" if arc_on else "2.8")
    arc.set("marker-end", "url(#arrow-orange)" if arc_on else "url(#arrow-grey)")
    arc.set("opacity", "1")
    find(root, "reset-pill-bg").set("stroke", ORANGE if arc_on else BLUE_DIV)
    find(root, "reset-pill-bg").set("fill", ORANGE_BG if arc_on else "#FFFFFF")
    find(root, "reset-label").set("fill", ORANGE_TEXT if arc_on else "#65748D")

    # 右侧面板数值
    codes = ["00", "01", "10", "11"]
    set_text(root, "reg1-q", f"Q₁Q₀ = {codes[s['s']]}")
    set_text(root, "reg2-q", f"总和 = {s['acc']}")
    load_text = "LOAD = 0（保持停写）" if s["s"] == 3 else "LOAD = 1（允许写入）"
    load_el = find(root, "reg2-load")
    load_el.text = load_text
    load_el.set("fill", ORANGE_TEXT if s["s"] == 3 else GREEN)
    find(root, "reg2-box").set("stroke-width", "3.4" if s["highlight"] == "hold" else "2.2")

    # START 按钮状态
    pressed = s["start"] == 1
    sp_bg = find(root, "start-pill-bg")
    sp_txt = find(root, "start-pill")
    if pressed:
        sp_bg.set("fill", ORANGE)
        sp_txt.set("fill", "#FFFFFF")
        sp_txt.text = "按下中（START = 1）"
        find(root, "start-box").set("stroke-width", "3.2")
        set_text(root, "clr-note", "同步清零请求已就绪，下一上升沿生效")
        find(root, "clr-note").set("fill", ORANGE_TEXT)
    else:
        sp_bg.set("fill", "#FFFFFF")
        sp_txt.set("fill", ORANGE_TEXT)
        sp_txt.text = "未按下（START = 0）"
        find(root, "start-box").set("stroke-width", "1.8")
        set_text(root, "clr-note", "两个寄存器清零优先于保持，一起回零")
        find(root, "clr-note").set("fill", "#65748D")

    with tempfile.NamedTemporaryFile(suffix=".svg", delete=False) as handle:
        temp_svg = Path(handle.name)
    try:
        tree.write(temp_svg, encoding="utf-8", xml_declaration=True)
        render_svg_file(temp_svg, destination, renderer)
    finally:
        temp_svg.unlink(missing_ok=True)


# ---------------------------------------------------------------------------
# 文字宽度自检：确保标题、公式、表格与关键点不越界
# ---------------------------------------------------------------------------

MENLO_PATH = "/System/Library/Fonts/Menlo.ttc"
PINGFANG_PATH = "/System/Library/AssetsV2/com_apple_MobileAsset_Font8/86ba2c91f017a3749571a82f2c6d890ac7ffb2fb.asset/AssetData/PingFang.ttc"
_FONT_CACHE: dict[tuple[str, int], ImageFont.FreeTypeFont] = {}


def font_for(cls: str, size: int) -> ImageFont.FreeTypeFont:
    key = ("mono" if "mono" in cls else "cn", size)
    if key not in _FONT_CACHE:
        path = MENLO_PATH if key[0] == "mono" else PINGFANG_PATH
        index = 0 if key[0] == "mono" else 3  # PingFang SC Regular
        _FONT_CACHE[key] = ImageFont.truetype(path, size, index=index)
    return _FONT_CACHE[key]


def text_width(text: str, cls: str, size: int, bold: bool) -> float:
    if not text:
        return 0.0
    w = font_for(cls, size).getlength(text)
    return w * 1.03 if bold else w


def audit_svg(svg_path: Path) -> None:
    tree = ET.parse(svg_path)
    root = tree.getroot()
    ns = "{http://www.w3.org/2000/svg}"
    warnings = 0
    for el in root.iter(f"{ns}text"):
        x = float(el.get("x", "0"))
        cls = el.get("class", "")
        size = int(float(el.get("font-size", "20")))
        bold = el.get("font-weight") in ("700", "750")
        anchor = el.get("text-anchor", "start")
        tspans = el.findall(f"{ns}tspan")
        if tspans:
            # 关键点提示框：标签 + dx + 正文
            label = "".join(tspans[0].itertext())
            body = "".join(tspans[1].itertext()) if len(tspans) > 1 else ""
            dx = float(tspans[1].get("dx", "0")) if len(tspans) > 1 else 0.0
            w1 = text_width(label, cls, size, True)
            w2 = text_width(body, cls, size, False)
            right = x + w1 + dx + w2
            if right > 1596:
                print(f"[WARN] 关键点文字过宽 right={right:.1f} in {svg_path.name}: {body}")
                warnings += 1
            continue
        content = "".join(el.itertext())
        w = text_width(content, cls, size, bold)
        if anchor == "middle":
            left, right = x - w / 2, x + w / 2
        elif anchor == "end":
            left, right = x - w, x
        else:
            left, right = x, x + w
        if left < 40 or right > 1632:
            print(f"[WARN] 文字越界 [{left:.1f}, {right:.1f}] in {svg_path.name}: {content}")
            warnings += 1
    print(f"Text bounds audit {svg_path.name}: {warnings} warning(s)")


def main() -> None:
    gen.main()
    renderer = require("rsvg-convert")
    encoder = require("gifski")
    xmllint = require("xmllint")

    all_svgs = [name for name, _ in STATIC_TARGETS] + [GIF_SVG]
    for svg_name in all_svgs:
        p = HERE / svg_name
        subprocess.run([xmllint, "--noout", str(p)], check=True)
        audit_svg(p)

    verify_model()

    for src_name, out_name in STATIC_TARGETS:
        out_path = CONTENT / out_name
        render_svg_file(HERE / src_name, out_path, renderer)
        print("PNG:", out_path)

    preview_dir = Path("/tmp/ch23_frames")
    if preview_dir.exists():
        shutil.rmtree(preview_dir)
    preview_dir.mkdir(parents=True)

    with tempfile.TemporaryDirectory(prefix="ch23-fsm-gif-") as temp_name:
        temp = Path(temp_name)
        frames: list[Path] = []
        for index in range(len(FRAMES)):
            frame = temp / f"frame-{index:02d}.png"
            render_gif_state(index, frame, renderer)
            frames.append(frame)
            # 留两份用于查看（起始、第三拍后、自循环、按下、清零后）
            if index in (0, 3, 5, 6, 7):
                shutil.copyfile(frame, preview_dir / f"check-{index:02d}.png")

        # 每帧 0.5 fps = 2 秒停留，便于读完每句说明
        gif_out = CONTENT / GIF_NAME
        subprocess.run(
            [encoder, "--fps", "0.5", "--quality", "90", "--width", "1672", "--height", "941",
             "--repeat", "0", "--no-sort", "--output", str(gif_out), *map(str, frames)],
            check=True,
        )
        shutil.copyfile(gif_out, HERE / GIF_NAME)
        print("GIF:", gif_out, "size:", gif_out.stat().st_size)
        print("Preview frames in:", preview_dir)


if __name__ == "__main__":
    sys.exit(main())
