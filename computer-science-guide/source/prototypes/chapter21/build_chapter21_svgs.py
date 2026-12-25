#!/usr/bin/env python3
"""Build Chapter 21 (Register) teaching infographics as SVG and render PNGs."""

from __future__ import annotations

import shutil
import subprocess
from pathlib import Path


HERE = Path(__file__).resolve().parent
CONTENT_DIR = HERE.parents[2] / "content"

NAVY = "#0B2855"
BLUE = "#1568E0"
BLUE_MID = "#6C9FE8"
BLUE_SOFT = "#EFF7FE"
BLUE_PALE = "#F5F8FE"
GREEN = "#087F3F"
GREEN_LINE = "#259A5E"
GREEN_BG = "#F0FAF3"
ORANGE = "#E46420"
ORANGE_HOT = "#F85C0C"
ORANGE_BG = "#FEF7F0"
ORANGE_PILL = "#FEF2E5"
MUTED = "#65748D"
LINE_GRAY = "#D9E2F0"
MUTED_WIRE = "#C4D4E9"
BG = "#FFFEFF"


def esc(text: str) -> str:
    return (
        text.replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace('"', "&quot;")
    )


def text(x: float, y: float, s: str, size: float = 22, fill: str = NAVY,
         weight: int | None = None, anchor: str | None = None,
         mono: bool = False, spacing: float | None = None) -> str:
    attrs = [f'x="{x}"', f'y="{y}"', f'font-size="{size}"', f'fill="{fill}"']
    if mono:
        attrs.append('class="mono"')
    else:
        attrs.append('class="cn"')
    if weight is not None:
        attrs.append(f'font-weight="{weight}"')
    if anchor:
        attrs.append(f'text-anchor="{anchor}"')
    if spacing is not None:
        attrs.append(f'letter-spacing="{spacing}"')
    return f'<text {" ".join(attrs)}>{esc(s)}</text>'


def svg_doc(title: str, desc: str, body: str) -> str:
    return f'''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" width="1672" height="941" viewBox="0 0 1672 941" role="img" aria-labelledby="title desc">
  <title id="title">{esc(title)}</title>
  <desc id="desc">{esc(desc)}</desc>
  <defs>
    <style>
      .cn{{font-family:"PingFang SC","Microsoft YaHei","Noto Sans CJK SC",sans-serif}}
      .mono{{font-family:"SFMono-Regular",Menlo,Consolas,monospace}}
      .wire{{fill:none;stroke-linecap:round;stroke-linejoin:round}}
    </style>
    <marker id="arr-navy" viewBox="0 0 10 10" refX="8.6" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto">
      <path d="M0 0L10 5L0 10Z" fill="{NAVY}"/>
    </marker>
    <marker id="arr-blue" viewBox="0 0 10 10" refX="8.6" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto">
      <path d="M0 0L10 5L0 10Z" fill="{BLUE}"/>
    </marker>
    <marker id="arr-green" viewBox="0 0 10 10" refX="8.6" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto">
      <path d="M0 0L10 5L0 10Z" fill="{GREEN_LINE}"/>
    </marker>
    <marker id="arr-orange" viewBox="0 0 10 10" refX="8.6" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto">
      <path d="M0 0L10 5L0 10Z" fill="{ORANGE}"/>
    </marker>
    <marker id="arr-muted" viewBox="0 0 10 10" refX="8.6" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto">
      <path d="M0 0L10 5L0 10Z" fill="{MUTED_WIRE}"/>
    </marker>
  </defs>
  <rect width="1672" height="941" fill="{BG}"/>
{body}
</svg>
'''


def keypoint_box(sentence: str, label: str = "关键点：") -> str:
    y0 = 818
    parts = [
        f'<rect x="52" y="{y0}" width="1568" height="96" rx="18" fill="#FFFFFF" stroke="{BLUE_MID}" stroke-width="2.2" stroke-dasharray="10 8"/>',
        f'<g transform="translate(86 {y0 + 6})" fill="none" stroke="{BLUE}" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round">',
        '<path d="M28 10C13 10 4 20 4 33C4 42 10 48 15 53C18 56 18 58 18 59H38C38 58 38 56 41 53C46 48 52 42 52 33C52 20 43 10 28 10Z" fill="#FFFFFF"/>',
        '<path d="M23 58V42C23 34 33 34 33 42V58"/>',
        '<path d="M19 65H37M21 70H35M24 75H32"/>',
        '<path d="M28 3V-3M7 11L2 6M49 11L54 6M-3 33H-9M59 33H65"/>',
        '</g>',
        f'<line x1="164" y1="{y0 + 20}" x2="164" y2="{y0 + 76}" stroke="{BLUE_MID}" stroke-width="2"/>',
        text(194, y0 + 56, label, 27, BLUE, 700),
        text(298, y0 + 56, sentence, 25, NAVY, 400),
    ]
    return "\n".join(parts)


def bit_cells(x: float, y: float, bits: str, w: float = 44, h: float = 48,
              gap: float = 8, fill: str = "#FFFFFF", stroke: str = BLUE_MID,
              digit_fill: str = NAVY, size: float = 26) -> str:
    out = []
    for i, ch in enumerate(bits):
        cx = x + i * (w + gap)
        out.append(f'<rect x="{cx}" y="{y}" width="{w}" height="{h}" rx="8" fill="{fill}" stroke="{stroke}" stroke-width="1.6"/>')
        out.append(text(cx + w / 2, y + h / 2 + size * 0.36, ch, size, digit_fill, 700, "middle", mono=True))
    return "\n".join(out)


# ---------------------------------------------------------------------------
# Figure 1: 8 flip-flops sharing one clock
# ---------------------------------------------------------------------------
def build_fig1() -> str:
    b: list[str] = []
    b.append(text(56, 74, "八只触发器怎样存住一个 8 位数？", 54, NAVY, 700))
    b.append(text(56, 120, "8 只 D 触发器并排接收 D7～D0，共用同一根时钟线：上升沿一到，8 位在同一个瞬间一起更新。", 26, NAVY, 400))

    bits = "00101101"
    pitch = 164
    box_w, box_h, box_y = 104, 118, 300

    # Group dashed boundary around the 8 DFFs
    b.append(f'<rect x="280" y="288" width="1284" height="142" rx="18" fill="none" stroke="#8FB8EE" stroke-width="2" stroke-dasharray="9 8"/>')

    # Left labels for group / input / output
    b.append(text(56, 342, "8 位寄存器", 26, BLUE, 700))
    b.append(text(56, 374, "Register", 19, MUTED, 400, mono=True))
    b.append(text(56, 234, "输入", 22, NAVY, 700))
    b.append(text(56, 260, "D7–D0", 19, MUTED, 400, mono=True))
    b.append(text(56, 490, "输出", 22, GREEN, 700))
    b.append(text(56, 516, "Q7–Q0", 19, GREEN, 400, mono=True))

    for i in range(8):
        bx = 296 + i * pitch
        cx = bx + box_w / 2
        branch_x = bx - 24
        b.append(text(cx, 198, f"D{7 - i}", 19, NAVY, 700, "middle", mono=True))
        # D chip
        b.append(f'<rect x="{bx}" y="210" width="{box_w}" height="50" rx="12" fill="{BLUE_SOFT}" stroke="{BLUE_MID}" stroke-width="1.8"/>')
        b.append(text(cx, 245, bits[i], 30, BLUE, 700, "middle", mono=True))
        # Arrow into DFF top
        b.append(f'<path d="M{cx} 260V{box_y - 5}" class="wire" stroke="{BLUE}" stroke-width="3" marker-end="url(#arr-blue)"/>')
        # DFF box
        b.append(f'<rect x="{bx}" y="{box_y}" width="{box_w}" height="{box_h}" rx="14" fill="{BLUE_PALE}" stroke="{NAVY}" stroke-width="2.2"/>')
        b.append(text(bx + 70, 327, "D", 18, NAVY, 700, mono=True))
        b.append(text(bx + 70, 409, "Q", 18, GREEN, 700, mono=True))
        b.append(text(bx + 58, 369, "触发器", 20, NAVY, 700, "middle"))
        # Clock triangle on left edge
        b.append(f'<path d="M{bx} 376V400L{bx + 18} 388Z" fill="#FFFFFF" stroke="{NAVY}" stroke-width="2" stroke-linejoin="round"/>')
        # Clock branch
        b.append(f'<path d="M{branch_x} 574V388H{bx - 5}" class="wire" stroke="{NAVY}" stroke-width="2.6" marker-end="url(#arr-navy)"/>')
        # Q arrow and chip
        b.append(f'<path d="M{cx} {box_y + box_h}V459" class="wire" stroke="{GREEN_LINE}" stroke-width="3" marker-end="url(#arr-green)"/>')
        b.append(f'<rect x="{bx}" y="464" width="{box_w}" height="50" rx="12" fill="{GREEN_BG}" stroke="{GREEN_LINE}" stroke-width="1.8"/>')
        b.append(text(cx, 499, bits[i], 30, GREEN, 700, "middle", mono=True))
        b.append(text(cx, 540, f"Q{7 - i}", 18, GREEN, 700, "middle", mono=True))

    # Shared clock trunk and source badge
    b.append(f'<rect x="56" y="548" width="108" height="52" rx="12" fill="#FFFFFF" stroke="{NAVY}" stroke-width="2.2"/>')
    b.append(text(110, 581, "CLK", 23, NAVY, 700, "middle", mono=True))
    b.append(f'<path d="M164 574H1560" class="wire" stroke="{NAVY}" stroke-width="3"/>')
    for i in range(8):
        branch_x = 296 + i * pitch - 24
        b.append(f'<circle cx="{branch_x}" cy="574" r="4.5" fill="{NAVY}"/>')
    b.append(text(864, 614, "同一根时钟线：每个上升沿都同时送到 8 只触发器的时钟端", 19, NAVY, 400, "middle"))

    # Bottom comparison panels
    # Left: shared clock works
    b.append(f'<rect x="56" y="632" width="756" height="158" rx="18" fill="{GREEN_BG}" stroke="{GREEN_LINE}" stroke-width="1.8"/>')
    b.append(f'<circle cx="88" cy="665" r="12" fill="none" stroke="{GREEN}" stroke-width="2.4"/>')
    b.append(f'<path d="M82 665L87 670L95 660" class="wire" stroke="{GREEN}" stroke-width="2.4"/>')
    b.append(text(112, 674, "共用同一时钟：8 位同一瞬间换值", 23, GREEN, 700))
    b.append(text(88, 720, "上升沿后 Q =", 22, NAVY, 400))
    b.append(text(248, 721, bits, 27, GREEN, 700, mono=True))
    b.append(text(392, 720, "（与输入 D 完全一致）", 21, NAVY, 400))
    b.append(text(88, 760, "8 只保存 8 位，32 只保存 32 位——要几位就并排几只。", 20, MUTED, 400))

    # Right: separate clocks mix old and new
    b.append(f'<rect x="852" y="632" width="764" height="158" rx="18" fill="{ORANGE_BG}" stroke="{ORANGE}" stroke-width="1.8"/>')
    b.append(f'<path d="M886 651L873 675H899Z" fill="none" stroke="{ORANGE}" stroke-width="2.4" stroke-linejoin="round"/>')
    b.append(text(886, 671, "!", 16, ORANGE, 700, "middle", mono=True))
    b.append(text(914, 674, "若各用各的时钟：新旧值混成一团", 23, ORANGE, 700))
    b.append(text(886, 720, "设原 Q 全为 0，新 D = 00101101（45）", 20, NAVY, 400))
    b.append(
        f'<text x="886" y="760" class="cn" font-size="20" fill="{NAVY}">读到 '
        f'<tspan class="mono" font-size="25" font-weight="700" fill="{MUTED}">0000</tspan>'
        f'<tspan class="mono" font-size="25" font-weight="700" fill="{ORANGE}">1101</tspan>'
        f'（13）：高 4 位还没换，低 4 位已换新</text>'
    )

    b.append(keypoint_box("多只触发器排成队就是寄存器；共用同一时钟边沿，多位数据才不会新旧混杂。"))

    return svg_doc(
        "八只触发器怎样存住一个 8 位数？",
        "8 只 D 触发器 D7 到 D0 接收 00101101，共用同一根 CLK 时钟线的上升沿，同时更新输出 Q7 到 Q0；对比共用同一时钟与各自为政导致新旧位混杂的情况。",
        "\n".join(b),
    )


# ---------------------------------------------------------------------------
# Figure 2: Write-enable LOAD and 2-to-1 MUX feedback
# ---------------------------------------------------------------------------
def mux_panel(x0: float, mode: str) -> str:
    is_write = mode == "write"
    color = BLUE if is_write else GREEN
    light_bg = BLUE_PALE if is_write else GREEN_BG
    y0, w, h = 158, 756, 406
    my = 332
    mx = x0 + 168
    p: list[str] = []

    p.append(f'<rect x="{x0}" y="{y0}" width="{w}" height="{h}" rx="18" fill="#FFFFFF" stroke="{color}" stroke-width="2"/>')
    p.append(f'<rect x="{x0 + 24}" y="{y0 + 20}" width="156" height="46" rx="12" fill="{light_bg}" stroke="{color}" stroke-width="1.8"/>')
    p.append(text(x0 + 102, y0 + 51, "LOAD = 1" if is_write else "LOAD = 0", 23, color, 700, "middle", mono=True))
    p.append(text(x0 + 198, y0 + 53, "写入：收下新输入 D" if is_write else "保持：继续保存旧 Q", 25, color, 700))
    p.append(text(x0 + 732, y0 + 51, "上升沿到来时", 19, MUTED, 400, "end"))

    # MUX label
    p.append(text(mx + 40, my - 86, "多路选择器", 19, NAVY, 700, "middle"))

    # Feedback geometry (draw wires before blocks so lines tuck cleanly under borders)
    fb_top_x = x0 + 556
    fb_bot_y = 510
    fb_left_x = mx - 40
    fb_color = MUTED_WIRE if is_write else GREEN_LINE
    fb_marker = "arr-muted" if is_write else "arr-green"
    p.append(
        f'<path d="M{fb_top_x} {my}L{fb_top_x} {fb_bot_y}L{fb_left_x} {fb_bot_y}L{fb_left_x} {my + 38}L{mx - 4} {my + 38}" '
        f'class="wire" stroke="{fb_color}" stroke-width="{2.8 if is_write else 3.4}" marker-end="url(#{fb_marker})"/>'
    )
    # Feedback line label sits well below the horizontal wire (30px clear)
    fb_label = "旧 Q 反馈回路（本次不选）" if is_write else "旧 Q 反馈回路（送回 D 口）"
    p.append(text(x0 + 360, fb_bot_y + 30, fb_label, 18, MUTED if is_write else GREEN, 400, "middle"))

    # D input wire (top MUX input)
    d_color = BLUE if is_write else MUTED_WIRE
    d_marker = "arr-blue" if is_write else "arr-muted"
    p.append(f'<path d="M{x0 + 26} {my - 38}H{mx - 4}" class="wire" stroke="{d_color}" stroke-width="{3.4 if is_write else 2.8}" marker-end="url(#{d_marker})"/>')
    p.append(text(x0 + 26, my - 50, "新输入 D", 20, BLUE if is_write else MUTED, 700))
    p.append(text(x0 + 68, my - 6, "选通" if is_write else "不选", 18, BLUE if is_write else MUTED, 700, "middle"))
    # Feedback branch status sits left of the vertical riser with 18px horizontal gap
    p.append(text(fb_left_x - 18, 436, "不选" if is_write else "选通", 18, MUTED if is_write else GREEN, 700, "end"))

    # MUX trapezoid
    poly = f"{mx},{my - 74} {mx},{my + 74} {mx + 110},{my + 38} {mx + 110},{my - 38}"
    p.append(f'<polygon points="{poly}" fill="{BLUE_PALE}" stroke="{NAVY}" stroke-width="2.2" stroke-linejoin="round"/>')
    p.append(text(mx + 50, my + 8, "MUX", 21, NAVY, 700, "middle", mono=True))

    # Select pin: LOAD signal flows upward from LOAD label into MUX select pin
    sx = mx + 38
    sy = (my + 74) + (38 / 110) * (-36)
    p.append(f'<path d="M{sx} 432V{sy + 4}" class="wire" stroke="{ORANGE}" stroke-width="2.8" marker-end="url(#arr-orange)"/>')
    p.append(f'<rect x="{sx - 46}" y="434" width="92" height="42" rx="10" fill="{ORANGE_PILL}" stroke="{ORANGE}" stroke-width="1.8"/>')
    p.append(text(sx, 462, "LOAD", 20, ORANGE, 700, "middle", mono=True))
    p.append(text(sx + 56, 461, "选择端", 18, ORANGE, 400))

    # MUX -> DFF wire: label shows the signal value carried on the wire
    ff_l = mx + 188
    ff_r = ff_l + 120
    p.append(f'<path d="M{mx + 110} {my}H{ff_l - 5}" class="wire" stroke="{color}" stroke-width="3.4" marker-end="url(#{"arr-blue" if is_write else "arr-green"})"/>')
    wire_label = "新 D" if is_write else "旧 Q"
    p.append(text(mx + 144, my - 26, wire_label, 19, color, 700, "middle"))

    # DFF box
    p.append(f'<rect x="{ff_l}" y="{my - 58}" width="120" height="116" rx="14" fill="{BLUE_PALE}" stroke="{NAVY}" stroke-width="2.2"/>')
    p.append(text(ff_l + 14, my - 8, "D", 18, NAVY, 700, mono=True))
    p.append(text(ff_r - 26, my - 8, "Q", 18, NAVY, 700, mono=True))
    p.append(text(ff_l + 64, my + 24, "触发器", 20, NAVY, 700, "middle"))
    # Clock triangle pointing up on bottom edge + CLK stub
    p.append(f'<path d="M{ff_l + 38} {my + 58}H{ff_l + 62}L{ff_l + 50} {my + 42}Z" fill="#FFFFFF" stroke="{NAVY}" stroke-width="2" stroke-linejoin="round"/>')
    p.append(f'<line x1="{ff_l + 50}" y1="{my + 58}" x2="{ff_l + 50}" y2="{my + 88}" stroke="{NAVY}" stroke-width="2.4" stroke-linecap="round"/>')
    p.append(text(ff_l + 64, my + 92, "CLK", 18, NAVY, 700, mono=True))

    # Q output and junction dot for feedback tap
    p.append(f'<path d="M{ff_r} {my}H{ff_r + 96}" class="wire" stroke="{color}" stroke-width="3.4" marker-end="url(#{"arr-blue" if is_write else "arr-green"})"/>')
    p.append(f'<circle cx="{fb_top_x}" cy="{my}" r="4.8" fill="{color}"/>')
    p.append(text(ff_r + 110, my + 10, "Q", 28, color, 700, mono=True))
    p.append(text(ff_r + 108, my + 36, "输出", 18, MUTED, 400))

    return "\n".join(p)


def build_fig2() -> str:
    b: list[str] = []
    b.append(text(56, 74, "写使能 LOAD：怎样控制这一拍写不写？", 54, NAVY, 700))
    b.append(text(56, 120, "秘诀还是在触发器前面加一只多路选择器（MUX）：在“新输入 D”和“旧输出 Q”之间二选一。", 26, NAVY, 400))

    b.append(mux_panel(56, "write"))
    b.append(mux_panel(860, "hold"))

    # Bottom concrete example strip (Thinking question 1)
    # Card 1: conditions
    b.append(f'<rect x="56" y="592" width="372" height="198" rx="18" fill="{BLUE_PALE}" stroke="{MUTED_WIRE}" stroke-width="1.8"/>')
    b.append(text(80, 630, "代入例子（思考题 1）", 23, NAVY, 700))
    b.append(text(80, 676, "原值 Q", 20, MUTED, 400))
    b.append(bit_cells(176, 650, "0101", w=40, h=44, gap=6, digit_fill=NAVY, size=25))
    b.append(text(80, 738, "新入 D", 20, MUTED, 400))
    b.append(bit_cells(176, 712, "1010", w=40, h=44, gap=6, fill=BLUE_SOFT, stroke=BLUE_MID, digit_fill=BLUE, size=25))

    # Card 2: LOAD = 1
    b.append(f'<rect x="460" y="592" width="552" height="198" rx="18" fill="{BLUE_PALE}" stroke="{BLUE}" stroke-width="1.8"/>')
    b.append(f'<rect x="484" y="610" width="134" height="40" rx="10" fill="#FFFFFF" stroke="{BLUE}" stroke-width="1.6"/>')
    b.append(text(551, 637, "LOAD = 1", 20, BLUE, 700, "middle", mono=True))
    b.append(text(634, 639, "写入新值", 23, BLUE, 700))
    b.append(bit_cells(488, 668, "0101", w=44, h=48, gap=8, digit_fill=NAVY, size=26))
    b.append(f'<path d="M704 692H770" class="wire" stroke="{BLUE}" stroke-width="3" marker-end="url(#arr-blue)"/>')
    b.append(text(737, 676, "上升沿", 18, MUTED, 400, "middle"))
    b.append(bit_cells(792, 668, "1010", w=44, h=48, gap=8, fill="#FFFFFF", stroke=BLUE, digit_fill=BLUE, size=26))
    b.append(text(488, 756, "选择器接通 D：Q 被改写成 1010。", 20, NAVY, 400))

    # Card 3: LOAD = 0
    b.append(f'<rect x="1044" y="592" width="572" height="198" rx="18" fill="{GREEN_BG}" stroke="{GREEN_LINE}" stroke-width="1.8"/>')
    b.append(f'<rect x="1068" y="610" width="134" height="40" rx="10" fill="#FFFFFF" stroke="{GREEN_LINE}" stroke-width="1.6"/>')
    b.append(text(1135, 637, "LOAD = 0", 20, GREEN, 700, "middle", mono=True))
    b.append(text(1218, 639, "保持旧值", 23, GREEN, 700))
    b.append(bit_cells(1076, 668, "0101", w=44, h=48, gap=8, digit_fill=NAVY, size=26))
    b.append(f'<path d="M1292 692H1358" class="wire" stroke="{GREEN_LINE}" stroke-width="3" marker-end="url(#arr-green)"/>')
    b.append(text(1325, 676, "上升沿", 18, MUTED, 400, "middle"))
    b.append(bit_cells(1376, 668, "0101", w=44, h=48, gap=8, fill="#FFFFFF", stroke=GREEN_LINE, digit_fill=GREEN, size=26))
    b.append(text(1076, 756, "选择器送回旧 Q：1010 被挡在门外。", 20, NAVY, 400))

    b.append(keypoint_box("写使能没有改动触发器，只在外面加一层选择：LOAD = 1 写入新 D，LOAD = 0 送回旧 Q 保持。"))

    return svg_doc(
        "写使能 LOAD：怎样控制这一拍写不写？",
        "多路选择器在 LOAD 等于 1 时把新输入 D 送进 D 触发器，在 LOAD 等于 0 时把旧输出 Q 反馈回触发器。原值 0101、新输入 1010 时，LOAD 等于 1 更新为 1010，LOAD 等于 0 保持 0101。",
        "\n".join(b),
    )


# ---------------------------------------------------------------------------
# Figure 3: Register next to ALU (closed loop + register vs memory)
# ---------------------------------------------------------------------------
def chip_icon(cx: float, cy: float) -> str:
    x0, y0 = cx - 18, cy - 18
    p = [f'<g fill="none" stroke="{NAVY}" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round">',
         f'<rect x="{x0}" y="{y0}" width="36" height="36" rx="6" fill="#FFFFFF"/>',
         f'<rect x="{cx - 7}" y="{cy - 7}" width="14" height="14" rx="3"/>']
    for off in (-11, 0, 11):
        p.append(f'<line x1="{cx + off}" y1="{y0}" x2="{cx + off}" y2="{y0 - 7}"/>')
        p.append(f'<line x1="{cx + off}" y1="{y0 + 36}" x2="{cx + off}" y2="{y0 + 43}"/>')
        p.append(f'<line x1="{x0}" y1="{cy + off}" x2="{x0 - 7}" y2="{cy + off}"/>')
        p.append(f'<line x1="{x0 + 36}" y1="{cy + off}" x2="{x0 + 43}" y2="{cy + off}"/>')
    p.append("</g>")
    return "\n".join(p)


def clock_icon(cx: float, cy: float) -> str:
    return (
        f'<circle cx="{cx}" cy="{cy}" r="23" fill="#FFFFFF" stroke="{NAVY}" stroke-width="2.4"/>'
        f'<path d="M{cx} {cy - 12}V{cy}L{cx + 10} {cy + 6}" class="wire" stroke="{NAVY}" stroke-width="2.6"/>'
        f'<path d="M{cx - 7} {cy - 27}H{cx + 7}" class="wire" stroke="{NAVY}" stroke-width="2.4"/>'
    )


def notebook_icon(cx: float, cy: float) -> str:
    return (
        f'<g fill="none" stroke="{NAVY}" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round">'
        f'<rect x="{cx - 19}" y="{cy - 23}" width="38" height="46" rx="5" fill="#FFFFFF"/>'
        f'<line x1="{cx - 9}" y1="{cy - 23}" x2="{cx - 9}" y2="{cy + 23}"/>'
        f'<line x1="{cx - 2}" y1="{cy - 9}" x2="{cx + 12}" y2="{cy - 9}"/>'
        f'<line x1="{cx - 2}" y1="{cy + 1}" x2="{cx + 12}" y2="{cy + 1}"/>'
        f'<line x1="{cx - 2}" y1="{cy + 11}" x2="{cx + 8}" y2="{cy + 11}"/>'
        f'</g>'
    )


def right_info_card(y: float, h: float, color: str, bg: str, icon_svg: str,
                    title_s: str, line1: str, line2: str) -> str:
    x, w = 1124, 492
    return "\n".join([
        f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="18" fill="{bg}" stroke="{color}" stroke-width="1.8"/>',
        icon_svg,
        f'<line x1="1216" y1="{y + 30}" x2="1216" y2="{y + h - 30}" stroke="{MUTED_WIRE}" stroke-width="1.6"/>',
        text(1236, y + 52, title_s, 23, color if color != GREEN_LINE else GREEN, 700),
        text(1236, y + 98, line1, 20, NAVY, 400),
        text(1236, y + 136, line2, 20, NAVY, 400),
    ])


def build_fig3() -> str:
    b: list[str] = []
    b.append(text(56, 74, "寄存器怎样让 ALU 接着上一拍继续算？", 54, NAVY, 700))
    b.append(text(56, 120, "把寄存器接在 ALU 的输出后面，再把寄存器的输出绕回 ALU 的输入——结果留住了，下一拍直接接着用。", 26, NAVY, 400))

    # Legend on upper-left
    b.append(f'<line x1="56" y1="172" x2="96" y2="172" stroke="{BLUE}" stroke-width="3.5" stroke-linecap="round"/>')
    b.append(text(108, 179, "数据通路", 20, NAVY, 400))
    b.append(f'<line x1="238" y1="172" x2="278" y2="172" stroke="{ORANGE}" stroke-width="3" stroke-linecap="round"/>')
    b.append(text(290, 179, "写使能控制", 20, NAVY, 400))

    # LOAD control pill above register
    b.append(f'<rect x="800" y="146" width="210" height="44" rx="12" fill="{ORANGE_PILL}" stroke="{ORANGE}" stroke-width="1.8"/>')
    b.append(text(905, 175, "写使能 LOAD", 20, ORANGE, 700, "middle"))
    b.append(f'<path d="M905 190V226" class="wire" stroke="{ORANGE}" stroke-width="3" marker-end="url(#arr-orange)"/>')

    # Feedback loop from register Q (right) down, left, up into ALU A
    b.append(f'<path d="M1004 308H1048V496H196V340H233" class="wire" stroke="{BLUE}" stroke-width="3.6" marker-end="url(#arr-blue)"/>')
    b.append(f'<path d="M964 496H940" class="wire" stroke="{BLUE}" stroke-width="3.6" marker-end="url(#arr-blue)"/>')
    b.append(text(622, 480, "旧结果绕回 A 端：上一拍留下的值直接参与下一拍", 21, BLUE, 700, "middle"))
    b.append(text(622, 528, "边沿之间寄存器输出不变，ALU 的输入稳得住", 19, MUTED, 400, "middle"))

    # Input B card on left
    b.append(f'<rect x="64" y="234" width="100" height="58" rx="12" fill="{BLUE_SOFT}" stroke="{BLUE_MID}" stroke-width="1.8"/>')
    b.append(text(114, 271, "B", 28, BLUE, 700, "middle", mono=True))
    b.append(text(114, 318, "新加数", 19, NAVY, 400, "middle"))
    b.append(f'<path d="M164 263H234" class="wire" stroke="{BLUE}" stroke-width="3.4" marker-end="url(#arr-blue)"/>')

    # ALU block
    b.append(f'<rect x="240" y="232" width="260" height="144" rx="20" fill="{ORANGE_BG}" stroke="{ORANGE}" stroke-width="2.2"/>')
    b.append(text(258, 270, "B", 19, NAVY, 700, mono=True))
    b.append(text(258, 346, "A", 19, NAVY, 700, mono=True))
    b.append(text(376, 292, "ALU", 38, ORANGE, 700, "middle", mono=True))
    b.append(text(376, 336, "负责运算", 21, NAVY, 400, "middle"))

    # ALU -> Register D data wire
    b.append(f'<path d="M500 304H728" class="wire" stroke="{BLUE}" stroke-width="3.6" marker-end="url(#arr-blue)"/>')
    b.append(text(614, 286, "本拍算出的新结果", 21, BLUE, 700, "middle"))

    # Register block
    b.append(f'<rect x="734" y="232" width="270" height="152" rx="20" fill="{GREEN_BG}" stroke="{GREEN_LINE}" stroke-width="2.2"/>')
    b.append(text(752, 311, "D", 19, NAVY, 700, mono=True))
    b.append(text(980, 311, "Q", 19, GREEN, 700, mono=True))
    b.append(text(869, 286, "寄存器", 32, GREEN, 700, "middle"))
    b.append(text(869, 332, "触发器组成 · 负责记", 20, NAVY, 400, "middle"))
    # Clock stub into bottom of register
    b.append(f'<path d="M787 384H811L799 369Z" fill="#FFFFFF" stroke="{NAVY}" stroke-width="2" stroke-linejoin="round"/>')
    b.append(f'<line x1="799" y1="384" x2="799" y2="418" stroke="{NAVY}" stroke-width="2.4" stroke-linecap="round"/>')
    b.append(text(814, 420, "CLK", 18, NAVY, 700, mono=True))

    # Preview strip: 2 + 3 + 4 next chapter
    b.append(f'<rect x="56" y="556" width="1036" height="234" rx="18" fill="{BLUE_PALE}" stroke="{BLUE_MID}" stroke-width="1.8"/>')
    b.append(text(82, 594, "下一章预告：从 0 开始，让 2 + 3 + 4 不靠人抄写中间结果", 22, NAVY, 700))

    steps = [
        ("第 1 拍", "ALU：0 + 2", "2"),
        ("第 2 拍", "ALU：2 + 3", "5"),
        ("第 3 拍", "ALU：5 + 4", "9"),
    ]
    for idx, (label, formula, val) in enumerate(steps):
        cx = 82 + idx * 342
        b.append(f'<rect x="{cx}" y="614" width="296" height="154" rx="14" fill="#FFFFFF" stroke="{MUTED_WIRE}" stroke-width="1.6"/>')
        b.append(text(cx + 22, 650, label, 21, BLUE, 700))
        b.append(text(cx + 274, 648, "上升沿", 18, MUTED, 400, "end"))
        b.append(text(cx + 148, 700, formula, 24, NAVY, 700, "middle"))
        b.append(text(cx + 82, 744, "寄存器存下", 20, NAVY, 400))
        b.append(text(cx + 192, 745, val, 28, GREEN, 700, mono=True))
        if idx < 2:
            ax = cx + 304
            b.append(f'<path d="M{ax} 691H{ax + 30}" class="wire" stroke="{BLUE}" stroke-width="3" marker-end="url(#arr-blue)"/>')

    # Right column: why next to ALU
    b.append(text(1124, 182, "为什么叫“离 ALU 最近的记事本”？", 23, NAVY, 700))
    b.append(right_info_card(
        204, 180, BLUE, BLUE_PALE, clock_icon(1176, 294),
        "快：直接由触发器拼成",
        "只在边沿动作，一拍一交接。",
        "算出的结果下一拍就能接着用。",
    ))
    b.append(right_info_card(
        404, 180, ORANGE, ORANGE_BG, chip_icon(1176, 494),
        "代价：每一位都花电路",
        "每一位都要花掉不少电路，",
        "不适合保存成千上万份文件。",
    ))
    b.append(right_info_card(
        604, 186, GREEN_LINE, GREEN_BG, notebook_icon(1176, 697),
        "分工：就近暂存",
        "寄存器：放眼前马上要用的数据。",
        "成千上万份文件交给后面的存储器。",
    ))

    b.append(keypoint_box("ALU 负责算，寄存器负责记：输出绕回输入，中间结果留在手边，运算就能一拍接一拍地推进。"))

    return svg_doc(
        "寄存器怎样让 ALU 接着上一拍继续算？",
        "ALU 输出接到寄存器 D 端，寄存器 Q 端绕回 ALU 的 A 端，写使能 LOAD 控制写入。寄存器快但每位成本高，适合就近暂存眼前数据；下一章可用三拍完成 2+3+4。",
        "\n".join(b),
    )


FIGURES = {
    "八只触发器共用一个时钟": build_fig1,
    "写使能LOAD与多路选择器": build_fig2,
    "寄存器与ALU的闭环": build_fig3,
}


def main() -> None:
    renderer = shutil.which("rsvg-convert")
    if renderer is None:
        raise SystemExit("缺少 rsvg-convert")
    CONTENT_DIR.mkdir(parents=True, exist_ok=True)
    for name, builder in FIGURES.items():
        svg_path = HERE / f"{name}.svg"
        svg_path.write_text(builder(), encoding="utf-8")
        subprocess.run(["xmllint", "--noout", str(svg_path)], check=True)
        out_png = CONTENT_DIR / f"{name}.png"
        subprocess.run(
            [renderer, "--width", "1672", "--height", "941", "--keep-aspect-ratio",
             str(svg_path), "--output", str(out_png)],
            check=True,
        )
        print(f"Built {name}.svg and {out_png}")


if __name__ == "__main__":
    main()
