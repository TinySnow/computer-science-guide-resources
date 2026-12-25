#!/usr/bin/env python3
"""Render Chapter 22 PNG diagrams and build the 2+3+4 accumulator GIF."""

from __future__ import annotations

import shutil
import subprocess
import tempfile
import xml.etree.ElementTree as ET
from pathlib import Path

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
ORANGE = "#E46420"
ORANGE_TEXT = "#C84500"
ORANGE_BG_DEEP = "#FEF2E5"
ORANGE_BG_SOFT = "#FEF7F0"
BG = "#FFFEFF"

SVG_NS = "http://www.w3.org/2000/svg"
ET.register_namespace("", SVG_NS)

STATIC_TARGETS = [
    ("累加器把结果接回来.svg", "累加器把结果接回来.png"),
    ("同样的输入为什么结果不同.svg", "同样的输入为什么结果不同.png"),
]

# kind: "init" | "before" | "after"
STATES = [
    dict(
        kind="init", beat=0, q=0, b=None, alu_out=None, next_q=0,
        pill="准备清 0", banner="先把累加器清成 0，之后每一拍送进一个加数",
        alu_expr="等待加数", alu_cn=True, alu_note="先清 0，再开始加",
        result_text="目标：2 + 3 + 4 = 9",
    ),
    dict(
        kind="before", beat=1, q=0, b=2, alu_out=2, next_q=2,
        pill="第 1 拍 · 边沿前", banner="送入加数 2：ALU 用稳定旧和 0 算出 0 + 2 = 2，结果在门口等边沿",
        alu_expr="0 + 2 = 2", alu_cn=False, alu_note="新结果已算稳，等待边沿",
        result_text="正在算第 1 步：旧和 0 + 加数 2",
    ),
    dict(
        kind="after", beat=1, q=2, b=2, alu_out=2, next_q=2,
        pill="第 1 拍 · 上升沿", banner="上升沿把 2 收进累加器：总和从 0 变成 2，旧结果不会在半路消失",
        alu_expr="锁存 2 ✓", alu_cn=True, alu_note="结果已入库，不在本拍绕圈",
        result_text="第 1 拍完成：当前总和 Q = 2",
    ),
    dict(
        kind="before", beat=2, q=2, b=3, alu_out=5, next_q=5,
        pill="第 2 拍 · 边沿前", banner="换入加数 3：ALU 用旧和 2 算出 2 + 3 = 5，而累加器暂时仍是 2",
        alu_expr="2 + 3 = 5", alu_cn=False, alu_note="新结果已算稳，等待边沿",
        result_text="正在算第 2 步：旧和 2 + 加数 3",
    ),
    dict(
        kind="after", beat=2, q=5, b=3, alu_out=5, next_q=5,
        pill="第 2 拍 · 上升沿", banner="上升沿收下 5：中间结果 5 终于有了安身之处，存进累加器",
        alu_expr="锁存 5 ✓", alu_cn=True, alu_note="结果已入库，不在本拍绕圈",
        result_text="前两拍完成：当前总和 Q = 5",
    ),
    dict(
        kind="before", beat=3, q=5, b=4, alu_out=9, next_q=9,
        pill="第 3 拍 · 边沿前", banner="换入加数 4：ALU 用旧和 5 算出 5 + 4 = 9，准备最后一次交接",
        alu_expr="5 + 4 = 9", alu_cn=False, alu_note="新结果已算稳，等待边沿",
        result_text="正在算第 3 步：旧和 5 + 加数 4",
    ),
    dict(
        kind="after", beat=3, q=9, b=4, alu_out=9, next_q=9,
        pill="三拍完成", banner="三拍全部完成：2 + 3 + 4 = 9，中间结果全程由累加器自动接力",
        alu_expr="锁存 9 ✓", alu_cn=True, alu_note="最终结果 9 已稳稳保存",
        result_text="最终答案：2 + 3 + 4 = 9 ✓",
    ),
]

# 自检：确认算术与状态推进完全吻合正文
assert STATES[0]["q"] == 0
expected_q = 0
for s in STATES[1:]:
    if s["kind"] == "before":
        assert s["q"] == expected_q, s
        assert s["b"] is not None and s["q"] + s["b"] == s["alu_out"], s
        assert s["next_q"] == s["alu_out"], s
    else:
        assert s["next_q"] == expected_q + s["b"], s
        assert s["q"] == s["next_q"], s
        expected_q = s["next_q"]
assert expected_q == 9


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


def set_text(root: ET.Element, element_id: str, text: str, cls: str | None = None) -> None:
    el = find(root, element_id)
    el.text = text
    if cls is not None:
        el.set("class", cls)


def render_svg_file(source: Path, destination: Path, renderer: str) -> None:
    subprocess.run(
        [renderer, "--width", "1672", "--height", "941", "--keep-aspect-ratio",
         str(source), "--output", str(destination)],
        check=True,
    )


def render_gif_state(index: int, destination: Path, renderer: str) -> None:
    s = STATES[index]
    tree = ET.parse(HERE / "累加器三拍算出9.svg")
    root = tree.getroot()

    find(root, "desc").text = s["pill"] + "。" + s["banner"] + "。"

    is_after = s["kind"] == "after"
    accent = GREEN if is_after else BLUE

    # 顶部说明条
    find(root, "banner-bg").set("fill", GREEN_BG if is_after else BLUE_BG_SOFT)
    find(root, "banner-bg").set("stroke", GREEN_BORDER if is_after else BLUE_BORDER)
    find(root, "banner-pill-bg").set("fill", accent)
    set_text(root, "banner-pill", s["pill"])
    set_text(root, "banner-text", s["banner"])

    # B 与 ALU 数值
    b_text = "—" if s["b"] is None else str(s["b"])
    set_text(root, "b-value", b_text, "mono navy")
    set_text(root, "b-wire-label", f"B = {b_text}", "mono")
    set_text(
        root, "alu-expr", s["alu_expr"],
        ("cn navy" if s["alu_cn"] else "mono navy") + "",
    )
    alu_expr_el = find(root, "alu-expr")
    alu_expr_el.set("font-size", "23" if s["alu_cn"] else "24")
    set_text(root, "alu-note", s["alu_note"])

    # 结果到 D 连线标签
    find(root, "d-wire").set("stroke-width", "4.6" if s["kind"] == "before" else "3.2")
    d_text = "—" if s["alu_out"] is None else str(s["alu_out"])
    set_text(root, "d-wire-label", f"D = {d_text}", "mono")

    # 时钟状态
    if is_after:
        set_text(root, "clk-label", "↑ 上升沿采样！")
        find(root, "clk-wave").set("d", "M784 291H794V273H808")
        find(root, "clk-pill-bg").set("stroke-width", "2.4")
    elif s["kind"] == "init":
        set_text(root, "clk-label", "CLK 清 0 复位")
        find(root, "clk-wave").set("d", "M784 279H796V291H808")
        find(root, "clk-pill-bg").set("stroke-width", "1.6")
    else:
        set_text(root, "clk-label", "CLK 低电平 · 保持")
        find(root, "clk-wave").set("d", "M784 291H808")
        find(root, "clk-pill-bg").set("stroke-width", "1.6")

    # 累加器 Q 显示
    set_text(root, "acc-q", f"Q = {s['q']}", "mono")
    find(root, "acc-q").set("fill", GREEN if is_after else NAVY)
    find(root, "acc-value-bg").set("stroke-width", "3.4" if is_after else "1.8")
    find(root, "acc-box").set("stroke-width", "3" if is_after else "2.4")

    # 反馈标签
    fb_note = "当前总和" if s["kind"] == "init" else ("新总和" if is_after else "旧和稳定")
    set_text(root, "fb-label", f"A = {s['q']}（{fb_note}）", "cn navy")

    # 进度胶囊：0 清0, 1..3 三拍
    current_prog = s["beat"]
    for i in range(4):
        bg_el = find(root, f"prog-bg-{i}")
        txt_el = find(root, f"prog-text-{i}")
        if s["kind"] == "init":
            completed = False
            active = i == 0
        elif is_after:
            completed = i <= s["beat"]
            active = i == s["beat"]
        else:
            completed = i < s["beat"]
            active = i == s["beat"]

        if active and is_after or (completed and i > 0):
            bg_el.set("fill", GREEN_BG)
            bg_el.set("stroke", GREEN_BORDER)
            bg_el.set("stroke-width", "2.4" if active else "1.8")
            txt_el.set("fill", GREEN)
        elif active:
            bg_el.set("fill", BLUE_BG)
            bg_el.set("stroke", BLUE)
            bg_el.set("stroke-width", "2.6")
            txt_el.set("fill", BLUE_TEXT)
        elif completed:
            bg_el.set("fill", GREEN_BG)
            bg_el.set("stroke", GREEN_BORDER)
            bg_el.set("stroke-width", "1.8")
            txt_el.set("fill", GREEN)
        else:
            bg_el.set("fill", "#FFFFFF")
            bg_el.set("stroke", BLUE_DIV)
            bg_el.set("stroke-width", "1.8")
            txt_el.set("fill", NAVY)

    # 右侧交接记录表
    init_bg = find(root, "init-row-bg")
    init_bg.set("stroke-width", "2.6" if s["kind"] == "init" else "1.5")
    init_bg.set("fill", GREEN_BG if s["kind"] == "init" or s["beat"] >= 1 else BG)
    init_bg.set("stroke", GREEN_BORDER if s["kind"] == "init" or s["beat"] >= 1 else BLUE_DIV)
    set_text(
        root, "init-row-text",
        "起始：累加器已清成 0（Q = 0）" if s["kind"] != "init" else "当前：累加器已清成 0（Q = 0）",
    )

    for beat in (1, 2, 3):
        row_bg = find(root, f"row-bg-{beat}")
        row_q = find(root, f"row-q-{beat}")
        row_expr = find(root, f"row-expr-{beat}")
        is_current = s["beat"] == beat
        beat_done = (s["kind"] == "after" and s["beat"] >= beat) or (s["kind"] == "before" and s["beat"] > beat)

        if is_current and is_after:
            row_bg.set("fill", GREEN_BG)
            row_bg.set("stroke", GREEN_BORDER)
            row_bg.set("stroke-width", "2.6")
        elif is_current:
            row_bg.set("fill", BLUE_BG)
            row_bg.set("stroke", BLUE)
            row_bg.set("stroke-width", "2.6")
        elif beat_done:
            row_bg.set("fill", GREEN_BG)
            row_bg.set("stroke", GREEN_BORDER)
            row_bg.set("stroke-width", "1.5")
        else:
            row_bg.set("fill", BG)
            row_bg.set("stroke", BLUE_DIV)
            row_bg.set("stroke-width", "1.6")

        row_q.set("fill", GREEN if beat_done else NAVY)
        row_q.set("font-weight", "750" if (is_current or beat_done) else "600")
        row_expr.set("fill", ORANGE_TEXT if (is_current and not is_after) else NAVY)

    # 底部目标/结果框
    res_bg = find(root, "result-box")
    if s["beat"] == 3 and is_after:
        res_bg.set("fill", GREEN_BG)
        res_bg.set("stroke", GREEN_BORDER)
        res_bg.set("stroke-width", "2.4")
        find(root, "result-text").set("fill", GREEN)
    else:
        res_bg.set("fill", BLUE_BG_SOFT)
        res_bg.set("stroke", BLUE_DIV)
        res_bg.set("stroke-width", "1.6")
        find(root, "result-text").set("fill", NAVY)
    set_text(root, "result-text", s["result_text"])

    with tempfile.NamedTemporaryFile(suffix=".svg", delete=False) as handle:
        temp_svg = Path(handle.name)
    try:
        tree.write(temp_svg, encoding="utf-8", xml_declaration=True)
        render_svg_file(temp_svg, destination, renderer)
    finally:
        temp_svg.unlink(missing_ok=True)


def main() -> None:
    renderer = require("rsvg-convert")
    encoder = require("gifski")

    for src_name, out_name in STATIC_TARGETS:
        out_path = CONTENT / out_name
        render_svg_file(HERE / src_name, out_path, renderer)
        print("PNG:", out_path)

    with tempfile.TemporaryDirectory(prefix="acc-gif-") as temp_name:
        temp = Path(temp_name)
        frames: list[Path] = []
        for index in range(len(STATES)):
            frame = temp / f"frame-{index:02d}.png"
            render_gif_state(index, frame, renderer)
            frames.append(frame)
        # 最后一帧多停留 2 秒，便于读清最终结果 9
        for extra in range(2):
            dup = temp / f"frame-final-hold-{extra}.png"
            shutil.copyfile(frames[-1], dup)
            frames.append(dup)

        gif_out = CONTENT / "累加器三拍算出9.gif"
        subprocess.run(
            [encoder, "--fps", "1", "--quality", "92", "--width", "1672", "--height", "941",
             "--repeat", "0", "--no-sort", "--output", str(gif_out), *map(str, frames)],
            check=True,
        )
        shutil.copyfile(gif_out, HERE / "累加器三拍算出9.gif")
        print("GIF:", gif_out)


if __name__ == "__main__":
    main()
