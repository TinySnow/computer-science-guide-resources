#!/usr/bin/env python3
"""Generate the SVG prototypes for Chapter 27 (一台会记事的小计算机).

Visual baseline: chapter02/从需求到计算机构成.png (overall aesthetic)
and chapter02/冯·诺依曼体系结构信息图.png (bottom key-point bar).
Shared drawing helpers and palette come from chapter26/generate_chapter26_svgs.py.

Chapter-wide semantic colours:
  blue   : address / read selection
  green  : storage (memory cells, register-held values)
  purple : shared data path (memory Q, register inputs, ALU/R data wires)
  orange : write enables (WE_A, WE_B, WE_R, W) and write actions
  navy   : clock CLK and neutral structure

Teaching constraints:
  - No spoiler of either 思考题 answer before its question in the text.
  - Bit order: high bit on the left, least significant bit on the right.
"""

from __future__ import annotations

import sys
from html import escape
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "chapter26"))
import generate_chapter26_svgs as base  # noqa: E402
from generate_chapter26_svgs import (  # noqa: E402
    BG, BLUE, BLUE_BG, BLUE_BG_SOFT, BLUE_BORDER, BLUE_DIV, BLUE_MID,
    BLUE_TEXT, GREEN, GREEN_BG, GREEN_BG_SOFT, GREEN_BORDER, LINE_DIV,
    MUTED, NAVY, ORANGE, ORANGE_BG, ORANGE_BG_DEEP, ORANGE_TEXT,
    PURPLE, PURPLE_BG, bit_cell, bits_strip, header_block, keypoint_bar,
    pill, svg_open,
)


# ---------------------------------------------------------------------------
# Shared text / wire helpers
# ---------------------------------------------------------------------------

def txt(x: float, y: float, s: str, *, size: float = 20, fill: str = NAVY,
        weight: str = "400", cls: str = "cn", anchor: str = "start") -> str:
    return (
        f'  <text x="{x:.1f}" y="{y:.1f}" class="{cls}" fill="{fill}" '
        f'font-size="{size}" font-weight="{weight}" text-anchor="{anchor}">'
        f'{escape(s)}</text>\n'
    )


def wire(d: str, stroke: str = BLUE, sw: float = 2.6, marker: str = "",
         dash: str = "") -> str:
    m = f' marker-end="url(#{marker})"' if marker else ""
    ds = f' stroke-dasharray="{dash}"' if dash else ""
    return (
        f'  <path d="{d}" fill="none" stroke="{stroke}" stroke-width="{sw}" '
        f'stroke-linecap="round" stroke-linejoin="round"{ds}{m}/>\n'
    )


def dot(x: float, y: float, fill: str = PURPLE, r: float = 5) -> str:
    return f'  <circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{fill}"/>\n'


def bits8(n: int | str) -> str:
    if isinstance(n, str):
        return n
    return f"{n:08b}"


def bdec(s: str) -> int:
    return int(s.replace(" ", ""), 2)


def info_card(x: float, y: float, w: float, h: float, title: str, lines: list[str],
              *, accent: str = BLUE, fill: str = BLUE_BG_SOFT,
              size: float = 18, title_size: float = 19,
              body_fills: list[str] | None = None) -> str:
    """Right-column explanatory card with title and short wrapped lines."""
    out = [
        f'  <rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="18" '
        f'fill="{fill}" stroke="{accent}" stroke-width="1.8"/>\n',
        txt(x + 24, y + 38, title, size=title_size, fill=accent, weight="700"),
    ]
    for i, line in enumerate(lines):
        col = body_fills[i] if body_fills and i < len(body_fills) else NAVY
        bold = "700" if (body_fills and i < len(body_fills) and col != NAVY) else "400"
        out.append(txt(x + 24, y + 76 + i * 32, line, size=size, fill=col, weight=bold))
    return "".join(out)


def panel(x: float, y: float, w: float, h: float, *, fill: str = "#FFFFFF",
          stroke: str = LINE_DIV, sw: float = 1.8, rx: float = 20) -> str:
    return (
        f'  <rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" '
        f'rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>\n'
    )


def byte_cells(cx0: float, cy: float, value: str | int, *, pitch: float = 30,
               w: float = 26, h: float = 28, size: float = 15,
               style: str = "plain-green", gap_after: int = 4) -> str:
    """8 bit cells, high bit on left; a small visual gap between the two nibbles."""
    s = bits8(value).replace(" ", "")
    out: list[str] = []
    for i, ch in enumerate(s):
        x = cx0 + i * pitch + (gap_after if i >= gap_after else 0)
        out.append(bit_cell(x, cy, ch, style, w=w, h=h, size=size, rx=6))
    return "".join(out)


def we_pill(x: float, y: float, label: str, on: bool, *, w: float = 132,
            h: float = 34, size: float = 16) -> str:
    fill = ORANGE_BG_DEEP if on else "#FFFFFF"
    stroke = ORANGE if on else LINE_DIV
    fg = ORANGE_TEXT if on else MUTED
    return pill(x, y, w, h, label, fill=fill, stroke=stroke, fg=fg,
                size=size, rx=10, sw=2.0 if on else 1.5)


def register_card(x: float, y: float, w: float, bits: str | int, dec: str,
                  name: str, *, we_on: bool = True, we_name: str = "WE",
                  value_style: str = "plain-green", header: str = "",
                  h: float = 112, size: float = 15) -> str:
    """A compact 8-bit register with write-enable badge and bit cells."""
    s = bits8(bits)
    out = [
        panel(x, y, w, h, fill=GREEN_BG_SOFT, stroke=GREEN_BORDER, sw=1.8, rx=16),
        txt(x + 18, y + 30, name, size=19, fill=GREEN, weight="700"),
        we_pill(x + w - 150, y + 10, f"{we_name} = {1 if we_on else 0}",
                we_on, w=132, h=30, size=15),
    ]
    pitch = (w - 74) / 8
    cx0 = x + 22 + pitch / 2
    out.append(byte_cells(cx0, y + 70, s, pitch=pitch, w=pitch - 4, h=30,
                          size=size, style=value_style))
    if dec:
        out.append(txt(x + w - 18, y + h - 10, dec, size=16, fill=NAVY,
                       weight="700", anchor="end"))
    if header:
        out.append(txt(x + 18, y + h - 10, header, size=15, fill=MUTED))
    return "".join(out)


def table(x: float, y: float, col_w: list[float], headers: list[str],
          rows: list[list[str]], *, row_h: float = 42, head_h: float = 40,
          head_size: float = 18, cell_size: float = 19,
          highlight_rows: set[int] | None = None) -> str:
    """Strictly aligned table with a light-blue header and horizontal rules."""
    total_w = sum(col_w)
    out = [
        f'  <rect x="{x:.1f}" y="{y:.1f}" width="{total_w:.1f}" '
        f'height="{head_h + row_h * len(rows):.1f}" rx="12" fill="#FFFFFF" '
        f'stroke="{BLUE_BORDER}" stroke-width="1.6"/>\n',
        f'  <path d="M{x:.1f} {y + head_h:.1f}H{x + total_w:.1f}" '
        f'stroke="{BLUE_BORDER}" stroke-width="1.6"/>\n',
    ]
    cx = x
    for cw, htxt in zip(col_w, headers):
        out.append(txt(cx + cw / 2, y + head_h * 0.68, htxt, size=head_size,
                       fill=BLUE_TEXT, weight="700", anchor="middle"))
        cx += cw
    for r, row in enumerate(rows):
        ry = y + head_h + r * row_h
        if highlight_rows and r in highlight_rows:
            out.append(
                f'  <rect x="{x + 1:.1f}" y="{ry:.1f}" width="{total_w - 2:.1f}" '
                f'height="{row_h:.1f}" fill="{BLUE_BG_SOFT}"/>\n'
            )
        if r > 0:
            out.append(
                f'  <line x1="{x + 1:.1f}" y1="{ry:.1f}" x2="{x + total_w - 1:.1f}" '
                f'y2="{ry:.1f}" stroke="{LINE_DIV}" stroke-width="1.2"/>\n'
            )
        cx = x
        for cw, cell in zip(col_w, row):
            cls = "mono" if cell.isdigit() else "cn"
            out.append(txt(cx + cw / 2, ry + row_h * 0.68, cell, size=cell_size,
                           fill=NAVY, cls=cls, anchor="middle"))
            cx += cw
    return "".join(out)


def step_pill(x: float, y: float, n: int, label: str, *, fill: str = ORANGE,
              w: float = 34) -> str:
    return (
        f'  <circle cx="{x + w / 2:.1f}" cy="{y + w / 2:.1f}" r="{w / 2:.1f}" fill="{fill}"/>\n'
        + txt(x + w / 2, y + w * 0.68, str(n), size=18, fill="#FFFFFF",
              weight="700", cls="mono", anchor="middle")
        + txt(x + w + 12, y + w * 0.70, label, size=20, fill=NAVY, weight="700")
    )


def finish(parts: list[str]) -> str:
    parts.append("</svg>\n")
    return "".join(parts)


# ---------------------------------------------------------------------------
# 图 1：一个读口分两路，为什么算不对？
# ---------------------------------------------------------------------------

def split_row(y: float, addr: int, value: int, result: int, tag: str) -> str:
    """One address scenario: memory -> one Q wire split into two -> ALU -> sum."""
    accent = BLUE if addr == 20 else BLUE_MID
    out = [
        panel(78, y, 1128, 190, fill="#FFFFFF", stroke=LINE_DIV, sw=1.6, rx=16),
        step_pill(98, y + 16, 1 if addr == 20 else 2, f"地址拨到 {addr}",
                  fill=accent, w=30),
        pill(98, y + 70, 132, 48, f"地址 {addr}", fill=BLUE_BG,
             stroke=BLUE, fg=BLUE_TEXT, size=19, rx=12),
        wire(f"M230 {y + 94}H262", BLUE, 2.8, "arrow-blue"),
        # Memory mini card
        panel(268, y + 24, 236, 142, fill=GREEN_BG_SOFT, stroke=GREEN_BORDER, rx=14),
        txt(288, y + 52, "存储器", size=18, fill=GREEN, weight="700"),
        txt(288, y + 82, "[20] = 3", size=17, fill=ORANGE_TEXT if addr == 20 else MUTED,
            weight="700" if addr == 20 else "400", cls="mono"),
        txt(288, y + 108, "[21] = 5", size=17, fill=ORANGE_TEXT if addr == 21 else MUTED,
            weight="700" if addr == 21 else "400", cls="mono"),
        pill(378, y + 130, 108, 28, f"出口 Q = {value}", fill=PURPLE_BG,
             stroke=PURPLE, fg=PURPLE, size=14, rx=8, sw=1.5),
        # One Q wire splitting to two inputs
        wire(f"M504 {y + 144}H548", PURPLE, 3.0),
        wire(f"M548 {y + 106}V{y + 144}", PURPLE, 3.0),
        dot(548, y + 144, PURPLE, 5),
        wire(f"M548 {y + 106}H730", PURPLE, 2.8, "arrow-purple"),
        wire(f"M548 {y + 144}H730", PURPLE, 2.8, "arrow-purple"),
        txt(566, y + 96, f"左入口 {value}", size=15, fill=PURPLE, weight="700"),
        txt(566, y + 174, f"右入口 {value}", size=15, fill=PURPLE, weight="700"),
        # ALU
        panel(736, y + 46, 230, 118, fill=ORANGE_BG, stroke=ORANGE, rx=16),
        txt(851, y + 76, "加法器（选择 00）", size=17, fill=ORANGE_TEXT,
            weight="700", anchor="middle"),
        txt(851, y + 112, f"{value} + {value}", size=28, fill=NAVY,
            weight="700", cls="mono", anchor="middle"),
        txt(851, y + 146, "两个入口拿到同一个数", size=14, fill=MUTED, anchor="middle"),
        wire(f"M966 {y + 105}H1004", ORANGE, 2.8, "arrow-orange"),
        pill(1010, y + 72, 170, 66, f"= {result}", fill=ORANGE_BG_DEEP,
             stroke=ORANGE, fg=ORANGE_TEXT, size=26, rx=14, sw=2.2),
        txt(98, y + 168, tag, size=16, fill=MUTED),
    ]
    return "".join(out)


def build_fig1_split_wire() -> str:
    parts = [svg_open(
        "一个读口分两路，为什么算不对？",
        "上一章把 3 存在地址 20、5 存在地址 21。存储器只有一个数据出口，把这一组线分成两路接加法器的两个入口：地址 20 时两路都是 3，得到 3+3=6；地址 21 时两路都是 5，得到 5+5=10。表格逐项列出拨到的地址、两格内容、出口与两个入口的值。结论：分线只能把同一个数送到两个地方，出口一换，两路一起换。",
    )]
    parts.append(header_block(
        "一个读口分两路，为什么算不对？",
        "存储器只有一个数据出口；把出口的线一分为二，加法器两个入口永远拿到同一个数。",
    ))
    parts.append(panel(54, 150, 1156, 640))
    parts.append(txt(80, 188, "上一章留下的两个数：[20] = 3，[21] = 5，现在来算 3 + 5",
                     size=21, fill=NAVY, weight="700"))
    parts.append(txt(80, 214, "先把存储器的同一根出口线分给加法器的左、右入口，看看会发生什么",
                     size=17, fill=MUTED))
    parts.append(split_row(230, 20, 3, 6, "两路都拿到 3"))
    parts.append(split_row(434, 21, 5, 10, "两路都换成 5"))
    parts.append(table(
        78, 640, [180, 180, 180, 180, 193, 193],
        ["拨到的地址", "第 20 格", "第 21 格", "存储器出口", "加法器左入口", "加法器右入口"],
        [["20", "3", "5", "3", "3", "3"], ["21", "3", "5", "5", "5", "5"]],
        head_h=36, row_h=40, head_size=17, cell_size=20,
    ))

    parts.append(info_card(
        1232, 150, 386, 198, "存储器只有一个出口",
        ["地址译码器按地址选中一格，", "8 位数据统一从 Q 口送出来。", "一次只读得出一个数。"],
        accent=BLUE, fill=BLUE_BG_SOFT,
    ))
    parts.append(info_card(
        1232, 368, 386, 236, "分线只能复制，不能记忆",
        ["把一组线分成两路，只能把", "同一个数送到两个地方。", "出口一换，两路跟着一起换。",
         "先读到的 3 根本留不住。"],
        accent=ORANGE, fill=ORANGE_BG,
        body_fills=[NAVY, NAVY, ORANGE_TEXT, ORANGE_TEXT],
    ))
    parts.append(info_card(
        1232, 624, 386, 166, "加法器需要两个不同的数",
        ["可这一根出口一次只给得出一个；", "得先想办法把第一个数存下来。"],
        accent=PURPLE, fill=PURPLE_BG,
    ))
    parts.append(keypoint_bar(
        "把一组线分成两路，只能把同一个数送到两个地方；存储器出口一换，两路跟着一起换，先读到的 3 留不住。"
    ))
    return finish(parts)


# ---------------------------------------------------------------------------
# 图 2：给加法器两个入口各加一只寄存器
# ---------------------------------------------------------------------------

def build_fig2_input_registers() -> str:
    parts = [svg_open(
        "给加法器两个入口各加一只寄存器",
        "在 ALU 的左右入口各加一只 8 位寄存器 A、B。两只寄存器的入口仍接在存储器同一个读出口 Q 上，但各有各的写使能 WE_A、WE_B。先把两只寄存器清零，第一拍地址拨到 20：A、B 入口都有 3，只打开 WE_A，上升沿到来后 A 记下 3，B 里仍是 0。",
    )]
    parts.append(header_block(
        "给加法器两个入口各加一只寄存器",
        "A、B 的入口都接存储器同一个读出口，但写使能各管各的；第一拍只让 A 收下 3。",
    ))
    parts.append(panel(54, 150, 1150, 640))

    # Address + memory
    parts.append(pill(80, 196, 148, 52, "地址 20", fill=BLUE_BG,
                      stroke=BLUE, fg=BLUE_TEXT, size=20, rx=12))
    parts.append(wire("M228 222H258", BLUE, 2.8, "arrow-blue"))
    parts.append(panel(264, 174, 240, 168, fill=GREEN_BG_SOFT, stroke=GREEN_BORDER, rx=16))
    parts.append(txt(284, 204, "存储器", size=19, fill=GREEN, weight="700"))
    parts.append(txt(284, 236, "[20] = 0000 0011 (3)", size=15, fill=ORANGE_TEXT,
                     weight="700", cls="mono"))
    parts.append(txt(284, 264, "[21] = 0000 0101 (5)", size=15, fill=MUTED, cls="mono"))
    parts.append(pill(284, 290, 200, 36, "读出口 Q = 3", fill=PURPLE_BG,
                      stroke=PURPLE, fg=PURPLE, size=16, rx=10))
    parts.append(txt(80, 290, "起点：A、B 先清零", size=17, fill=MUTED))
    parts.append(txt(80, 320, "A = 0，B = 0", size=19, fill=NAVY, weight="700", cls="mono"))

    # Shared purple Q bus to both register inputs
    parts.append(wire("M504 308H548", PURPLE, 3.0))
    parts.append(wire("M548 308V336", PURPLE, 3.0))
    parts.append(wire("M548 336V610", PURPLE, 3.0))
    parts.append(txt(510, 292, "同一根 Q", size=15, fill=PURPLE, weight="700"))
    parts.append(wire("M548 336H610", PURPLE, 2.8, "arrow-purple"))
    parts.append(wire("M548 610H610", PURPLE, 2.8, "arrow-purple"))
    parts.append(dot(548, 336, PURPLE, 5))

    # Register A (written) and B (held)
    parts.append(register_card(616, 280, 326, "0000 0011", "A = 3", "寄存器 A",
                               we_on=True, we_name="WE_A",
                               value_style="green-cell", header="入口 D = 3"))
    parts.append(register_card(616, 554, 326, "0000 0000", "B = 0", "寄存器 B",
                               we_on=False, we_name="WE_B",
                               value_style="muted", header="入口 D = 3"))
    parts.append(txt(622, 270, "上升沿后：出口 Q = 3", size=16, fill=GREEN, weight="700"))
    parts.append(txt(622, 544, "上升沿后：出口 Q 仍是 0", size=16, fill=MUTED))

    # ALU on the right
    parts.append(wire("M942 336H976V412H1002", PURPLE, 2.6, "arrow-purple"))
    parts.append(wire("M942 610H976V472H1002", PURPLE, 2.6, "arrow-purple"))
    parts.append(panel(1002, 366, 178, 154, fill=ORANGE_BG, stroke=ORANGE, rx=16))
    parts.append(txt(1091, 400, "加法器 ALU", size=18, fill=ORANGE_TEXT,
                     weight="700", anchor="middle"))
    parts.append(txt(1091, 432, "选择 00", size=16, fill=MUTED, anchor="middle"))
    parts.append(txt(1091, 468, "A + B", size=24, fill=NAVY, weight="700",
                     cls="mono", anchor="middle"))
    parts.append(txt(1091, 500, "等两个数凑齐", size=14, fill=MUTED, anchor="middle"))

    # Clock line
    parts.append(wire("M80 728H1140", NAVY, 2.4, "arrow-navy"))
    parts.append(wire("M100 728L112 708L124 728", ORANGE, 2.8))
    parts.append(txt(140, 722, "CLK 上升沿：只打开 WE_A，A 收下 3；WE_B 关着，B 保持 0",
                     size=18, fill=ORANGE_TEXT, weight="700"))

    parts.append(info_card(
        1226, 150, 392, 196, "入口共用同一根线",
        ["拨到地址 20 时，存储器出口", "是 3；A、B 的入口 D 都看到 3。", "分线本身并没有把数存住。"],
        accent=BLUE, fill=BLUE_BG_SOFT,
    ))
    parts.append(info_card(
        1226, 366, 392, 210, "写使能各管各的",
        ["WE_A = 1：打开 A 的写入门", "WE_B = 0：关住 B 的写入门",
         "上升沿一到，只有 A 记下 3，", "B 里还是原来的 0。"],
        accent=ORANGE, fill=ORANGE_BG,
        body_fills=[ORANGE_TEXT, NAVY, NAVY, NAVY],
    ))
    parts.append(info_card(
        1226, 596, 392, 194, "寄存器把数留住了",
        ["只有上升沿才更新出口 Q；", "过了这一沿，A 的出口保持 3，", "不管入口后来变成什么。"],
        accent=GREEN, fill=GREEN_BG,
    ))
    parts.append(keypoint_bar(
        "两只寄存器的入口接同一个读出出口，靠各自独立的写使能决定这一拍谁把数留下来：第一拍只让 A 收下 3。"
    ))
    return finish(parts)


# ---------------------------------------------------------------------------
# 图 3：先别按时钟，看看 A 的两头
# ---------------------------------------------------------------------------

def build_fig3_two_sides() -> str:
    parts = [svg_open(
        "先别按时钟，看看 A 的两头",
        "关掉 WE_A 后把地址从 20 拨到 21，先不按时钟：存储器出口立刻变成 5，所以 A 的入口 D 已是 5；但上一个上升沿存进去的是 3，A 的出口 Q 仍是 3。加法器左边接的恰好是 A 的出口，下一拍只需打开 WE_B 收下 5，就能同时得到两个不同的数。",
    )]
    parts.append(header_block(
        "先别按时钟，看看 A 的两头",
        "关掉 WE_A、把地址拨到 21：入口已经变成 5，出口却还留着上一个上升沿收下的 3。",
    ))

    # Left: address 21 -> memory Q = 5
    parts.append(panel(54, 174, 320, 496, fill=BLUE_BG_SOFT, stroke=BLUE_BORDER, rx=18))
    parts.append(step_pill(78, 196, 1, "把地址拨到 21", fill=BLUE, w=30))
    parts.append(pill(78, 258, 168, 50, "地址 21", fill=BLUE_BG,
                      stroke=BLUE, fg=BLUE_TEXT, size=20, rx=12))
    parts.append(panel(78, 330, 272, 172, fill=GREEN_BG_SOFT, stroke=GREEN_BORDER, rx=14))
    parts.append(txt(98, 360, "存储器", size=18, fill=GREEN, weight="700"))
    parts.append(txt(98, 394, "[20] = 3", size=17, fill=MUTED, cls="mono"))
    parts.append(txt(98, 424, "[21] = 5", size=17, fill=ORANGE_TEXT, weight="700", cls="mono"))
    parts.append(pill(98, 448, 232, 38, "出口 Q = 5（立刻变）", fill=PURPLE_BG,
                      stroke=PURPLE, fg=PURPLE, size=16, rx=10))
    parts.append(txt(78, 550, "地址一拨，选择器就改送", size=17, fill=NAVY))
    parts.append(txt(78, 582, "第 21 格的 5；这是组合", size=17, fill=NAVY))
    parts.append(txt(78, 614, "逻辑，不用等时钟。", size=17, fill=NAVY))
    parts.append(wire("M374 467H426", PURPLE, 3.0, "arrow-purple"))

    # Middle: magnified register A
    parts.append(panel(432, 174, 690, 496, fill=GREEN_BG_SOFT, stroke=GREEN_BORDER, sw=2.2, rx=20))
    parts.append(txt(777, 216, "寄存器 A", size=24, fill=GREEN, weight="700", anchor="middle"))
    parts.append(we_pill(622, 238, "WE_A = 0（关）", False, w=186, h=36, size=17))
    parts.append(txt(777, 296, "写使能已经关掉，入口再变也写不进去", size=16,
                     fill=MUTED, anchor="middle"))

    # two halves inside A
    parts.append(panel(458, 320, 286, 214, fill="#FFFFFF", stroke=PURPLE, sw=2.0, rx=14))
    parts.append(txt(601, 354, "入口 D（这一刻）", size=18, fill=PURPLE,
                     weight="700", anchor="middle"))
    parts.append(byte_cells(490.5, 404, "0000 0101", pitch=31, w=27, h=30, size=16,
                            style="purple-cell"))
    parts.append(txt(601, 462, "0000 0101 = 5", size=21, fill=PURPLE,
                     weight="700", cls="mono", anchor="middle"))
    parts.append(txt(601, 502, "来自存储器新出口", size=16, fill=MUTED, anchor="middle"))

    parts.append(panel(810, 320, 286, 214, fill="#FFFFFF", stroke=GREEN_BORDER, sw=2.0, rx=14))
    parts.append(txt(953, 354, "出口 Q（上一个上升沿）", size=18, fill=GREEN,
                     weight="700", anchor="middle"))
    parts.append(byte_cells(842.5, 404, "0000 0011", pitch=31, w=27, h=30, size=16,
                            style="green-cell"))
    parts.append(txt(953, 462, "0000 0011 = 3", size=21, fill=GREEN,
                     weight="700", cls="mono", anchor="middle"))
    parts.append(txt(953, 502, "上一拍锁存的旧值", size=16, fill=MUTED, anchor="middle"))

    parts.append(wire("M744 427H810", NAVY, 2.0, "arrow-navy", dash="6 6"))
    parts.append(wire("M458 582H1096", NAVY, 2.2))
    parts.append(txt(777, 622, "先别按时钟：CLK 没有上升沿，出口 Q 不会更新", size=18,
                     fill=ORANGE_TEXT, weight="700", anchor="middle"))
    parts.append(wire("M1122 427H1160", GREEN, 3.0, "arrow-green"))

    # Right: ALU left input
    parts.append(panel(1166, 174, 452, 496, fill=ORANGE_BG, stroke=ORANGE, rx=18))
    parts.append(step_pill(1190, 196, 2, "看看加法器左边", fill=ORANGE, w=30))
    parts.append(txt(1190, 280, "ALU 的左入口接的是", size=20, fill=NAVY))
    parts.append(txt(1190, 318, "A 的出口 Q，不是入口 D", size=20, fill=ORANGE_TEXT, weight="700"))
    parts.append(panel(1190, 350, 404, 122, fill="#FFFFFF", stroke=ORANGE, rx=14))
    parts.append(txt(1212, 384, "左入口（来自 A 出口）", size=17, fill=MUTED))
    parts.append(txt(1212, 426, "3", size=34, fill=GREEN, weight="700", cls="mono"))
    parts.append(txt(1250, 424, "旧的 3 还稳稳留着", size=17, fill=NAVY))
    parts.append(panel(1190, 492, 404, 122, fill="#FFFFFF", stroke=LINE_DIV, rx=14))
    parts.append(txt(1212, 526, "右入口（B 尚未写入）", size=17, fill=MUTED))
    parts.append(txt(1212, 568, "0", size=34, fill=MUTED, weight="700", cls="mono"))
    parts.append(txt(1250, 566, "下一拍再让 B 收下 5", size=17, fill=NAVY))
    parts.append(txt(1190, 646, "于是下一拍两个入口能同时拿到 3 和 5", size=17,
                     fill=ORANGE_TEXT, weight="700"))

    # Bottom comparison strip
    parts.append(panel(54, 694, 1564, 96, fill="#FFFFFF", stroke=BLUE_BORDER, rx=16))
    parts.append(txt(82, 730, "入口 D = 5", size=21, fill=PURPLE, weight="700"))
    parts.append(txt(82, 764, "随存储器出口立刻变", size=17, fill=MUTED))
    parts.append(txt(410, 748, "≠", size=32, fill=NAVY, weight="700", anchor="middle"))
    parts.append(txt(470, 730, "出口 Q = 3", size=21, fill=GREEN, weight="700"))
    parts.append(txt(470, 764, "只在上升沿才更新，留给加法器", size=17, fill=MUTED))
    parts.append(txt(1588, 748, "一头新、一头旧，正是寄存器能留住先读的数的原因",
                     size=19, fill=BLUE_TEXT, weight="700", anchor="end"))

    parts.append(keypoint_bar(
        "换地址只改变寄存器的入口；出口要等上升沿才更新。WE_A 关着时，A 的两头可以一边是 5、一边是 3。"
    ))
    return finish(parts)


# ---------------------------------------------------------------------------
# 图 4：四拍算出 3 + 5，再把 8 存回 22
# ---------------------------------------------------------------------------

def beat_card(x: float, n: int, addr: str, action: str, we: str, write: str,
              *, detail: str = "") -> str:
    y, w, h = 150, 374, 288
    out = [
        panel(x, y, w, h, fill="#FFFFFF", stroke=BLUE_BORDER, sw=1.8, rx=18),
        f'  <rect x="{x + 1:.1f}" y="{y + 1:.1f}" width="{w - 2:.1f}" height="56" '
        f'rx="17" fill="{BLUE_BG_SOFT}"/>\n',
        step_pill(x + 20, y + 14, n, f"第 {n} 拍", fill=BLUE, w=32),
        txt(x + w - 20, y + 48, f"地址 {addr}", size=18, fill=BLUE_TEXT,
            weight="700", anchor="end"),
        txt(x + 22, y + 94, action, size=19, fill=NAVY, weight="700"),
        txt(x + 22, y + 128, detail, size=16, fill=MUTED),
        we_pill(x + 22, y + 152, we, True, w=178, h=36, size=16),
        txt(x + 22, y + 216, "上升沿写进", size=16, fill=MUTED),
        pill(x + 22, y + 228, w - 44, 44, write, fill=ORANGE_BG_DEEP,
             stroke=ORANGE, fg=ORANGE_TEXT, size=21, rx=11, sw=2.0),
    ]
    return "".join(out)


def build_fig4_four_beats() -> str:
    parts = [svg_open(
        "四拍算出 3 + 5，再把 8 存回 22",
        "给 ALU 出口配一只寄存器 R，把 R 的输出接回存储器的写入端。四拍依次为：第 1 拍地址 20 读出 3，只开 WE_A 写进 A；第 2 拍地址 21 读出 5，只开 WE_B 写进 B；第 3 拍地址无关、ALU 选 00 算 3+5=8，只开 WE_R 写进 R；第 4 拍地址 22、打开 W 把 R 的 8 写进 [22]。第三拍不能直接写存储器，因为存储器入口接的是 R 的出口，而那时 R 里还是旧值。",
    )]
    parts.append(header_block(
        "四拍算出 3 + 5，再把 8 存回 22",
        "ALU 出口配一只寄存器 R，R 的输出接回存储器的写入端；每行只打开最后一列所列部件的写使能。",
    ))
    parts.append(beat_card(54, 1, "20", "读出 3", "只开 WE_A", "A ← 3",
                           detail="A、B 入口都是 3"))
    parts.append(beat_card(448, 2, "21", "读出 5", "只开 WE_B", "B ← 5",
                           detail="A 的出口仍留着 3"))
    parts.append(beat_card(842, 3, "无关", "ALU 选 00，算 3 + 5", "只开 WE_R", "R ← 8",
                           detail="ALU 出口已经是 8"))
    parts.append(beat_card(1236, 4, "22", "把 R 送到存储器入口", "只开 W", "[22] ← 8",
                           detail="R 出口现在是 8"))

    # Bottom-left: why beat 4
    parts.append(panel(54, 462, 928, 328, fill=ORANGE_BG, stroke=ORANGE, rx=18))
    parts.append(txt(80, 502, "为什么还要第四拍？", size=22, fill=ORANGE_TEXT, weight="700"))
    parts.append(txt(80, 534, "存储器入口接的是 R 的出口，不是 ALU 的出口", size=17, fill=NAVY))

    # stage 1
    parts.append(panel(80, 558, 410, 204, fill="#FFFFFF", stroke=LINE_DIV, rx=14))
    parts.append(txt(100, 588, "第 3 拍上升沿之前", size=17, fill=ORANGE_TEXT, weight="700"))
    parts.append(pill(100, 602, 154, 38, "ALU 出口 = 8", fill=PURPLE_BG,
                      stroke=PURPLE, fg=PURPLE, size=15, rx=10))
    parts.append(wire("M254 621H288", PURPLE, 2.4, "arrow-purple"))
    parts.append(pill(294, 602, 176, 38, "R 出口 = 旧值", fill="#FFFFFF",
                      stroke=LINE_DIV, fg=MUTED, size=15, rx=10))
    parts.append(wire("M382 640V662", LINE_DIV, 2.4, "arrow-grey"))
    parts.append(pill(150, 668, 314, 40, "D 入口仍是旧值（W = 0，不写）",
                      fill="#FFFFFF", stroke=LINE_DIV, fg=MUTED, size=15, rx=10))
    parts.append(txt(100, 740, "先让 R 在上升沿收下 8", size=16, fill=NAVY, weight="700"))

    parts.append(wire("M496 660H532", ORANGE, 2.8, "arrow-orange"))

    # stage 2
    parts.append(panel(538, 558, 416, 204, fill="#FFFFFF", stroke=GREEN_BORDER, rx=14))
    parts.append(txt(558, 588, "第 4 拍：地址 22，W = 1", size=17, fill=GREEN, weight="700"))
    parts.append(pill(558, 606, 166, 40, "R 出口 = 8", fill=GREEN_BG,
                      stroke=GREEN_BORDER, fg=GREEN, size=16, rx=10))
    parts.append(wire("M724 626H760", PURPLE, 2.4, "arrow-purple"))
    parts.append(pill(766, 606, 166, 40, "D 入口 = 8", fill=PURPLE_BG,
                      stroke=PURPLE, fg=PURPLE, size=16, rx=10))
    parts.append(wire("M766 680H930", GREEN, 2.6, "arrow-green"))
    parts.append(txt(766, 668, "上升沿写入第 22 格", size=15, fill=GREEN))
    parts.append(txt(558, 738, "于是 [22] = 8", size=17, fill=GREEN, weight="700", cls="cn"))

    # Bottom-right: notation
    parts.append(info_card(
        1006, 462, 612, 328, "方括号与写使能的约定",
        ["用 [22] 表示地址 22 里的内容；现在 [22] = 8。",
         "22 是地址，[22] 是这一格里存的数。",
         "每行只打开最后一列所列部件的写使能：",
         "WE_A、WE_B、WE_R、W 中其余的都关着。",
         "一拍只写一处，不会把别的寄存器改掉。"],
        accent=BLUE, fill=BLUE_BG_SOFT,
        size=18, title_size=21,
        body_fills=[NAVY, NAVY, NAVY, BLUE_TEXT, ORANGE_TEXT],
    ))
    parts.append(keypoint_bar(
        "第三拍让 R 收下 ALU 算出的 8；第四拍把地址拨到 22 并打开 W，才把 R 的 8 写进 [22]。"
    ))
    return finish(parts)


# ---------------------------------------------------------------------------
# 图 5：一台会记事的小计算机：完整数据通路
# ---------------------------------------------------------------------------

def build_fig5_full_datapath() -> str:
    parts = [svg_open(
        "一台会记事的小计算机：完整数据通路",
        "地址译码选中存储器的一格，8 位读出口 Q 同时接到寄存器 A、B 的入口；A、B 各有独立的写使能 WE_A、WE_B，出口接 ALU（选择 00）；ALU 出口接寄存器 R（写使能 WE_R），R 的出口绕回存储器的写入口 D，总写使能 W 管住存储器写入；存储器、A、B、R 共用时钟 CLK。",
    )]
    parts.append(header_block(
        "一台会记事的小计算机：完整数据通路",
        "一个读出口配 A、B 两只入口寄存器，ALU 出口配 R，R 接回存储器写入端；四条写路径各由一个写使能管住。",
    ))
    parts.append(panel(54, 150, 1150, 640))

    # Address and memory
    parts.append(pill(76, 216, 152, 58, "地址（拨盘）", fill=BLUE_BG,
                      stroke=BLUE, fg=BLUE_TEXT, size=18, rx=12))
    parts.append(txt(152, 296, "20 / 21 / 22", size=16, fill=BLUE_TEXT,
                     weight="700", cls="mono", anchor="middle"))
    parts.append(wire("M228 245H264", BLUE, 2.8, "arrow-blue"))
    parts.append(txt(236, 234, "地址", size=14, fill=BLUE_TEXT, weight="700"))

    parts.append(panel(270, 178, 326, 436, fill=GREEN_BG_SOFT, stroke=GREEN_BORDER, sw=2.0, rx=18))
    parts.append(txt(292, 212, "存储器（8 位 / 格）", size=19, fill=GREEN, weight="700"))
    for i, (addr, val) in enumerate([("20", "0000 0011"), ("21", "0000 0101"), ("22", "0000 1000")]):
        ry = 228 + i * 64
        parts.append(panel(290, ry, 286, 54, fill="#FFFFFF", stroke=LINE_DIV, rx=10, sw=1.4))
        parts.append(txt(298, ry + 35, f"[{addr}]", size=16, fill=BLUE_TEXT,
                         weight="700", cls="mono"))
        parts.append(byte_cells(356, ry + 27, val, pitch=20, w=17, h=24, size=11,
                                style="green-cell", gap_after=4))
        parts.append(txt(566, ry + 35, f"({bdec(val)})", size=15, fill=NAVY,
                         cls="mono", anchor="end"))
    parts.append(pill(456, 432, 130, 36, "读出口 Q", fill=PURPLE_BG,
                      stroke=PURPLE, fg=PURPLE, size=15, rx=10))
    parts.append(pill(456, 486, 130, 36, "写入口 D", fill=PURPLE_BG,
                      stroke=PURPLE, fg=PURPLE, size=15, rx=10))
    parts.append(txt(292, 560, "地址给稳即可读", size=15, fill=MUTED))
    parts.append(txt(292, 588, "写入要 W = 1 且等上升沿", size=15, fill=ORANGE_TEXT, weight="700"))

    # Shared read bus Q -> A and B
    parts.append(wire("M596 450H622V276", PURPLE, 3.0))
    parts.append(wire("M622 276V456", PURPLE, 3.0))
    parts.append(dot(622, 450, PURPLE, 5))
    parts.append(txt(636, 368, "Q 分两路", size=14, fill=PURPLE, weight="700"))
    parts.append(wire("M622 276H674", PURPLE, 2.8, "arrow-purple"))
    parts.append(wire("M622 456H674", PURPLE, 2.8, "arrow-purple"))

    # Registers A and B
    parts.append(register_card(674, 220, 276, "0000 0011", "A = 3", "寄存器 A",
                               we_on=True, we_name="WE_A", value_style="green-cell"))
    parts.append(register_card(674, 400, 276, "0000 0101", "B = 5", "寄存器 B",
                               we_on=True, we_name="WE_B", value_style="green-cell"))
    parts.append(txt(680, 212, "入口 D", size=14, fill=PURPLE))
    parts.append(txt(680, 392, "入口 D", size=14, fill=PURPLE))

    # A/B -> ALU
    parts.append(wire("M950 276H974V342H994", PURPLE, 2.6, "arrow-purple"))
    parts.append(wire("M950 456H974V402H994", PURPLE, 2.6, "arrow-purple"))
    parts.append(panel(1000, 288, 174, 168, fill=ORANGE_BG, stroke=ORANGE, rx=16))
    parts.append(txt(1087, 322, "ALU", size=20, fill=ORANGE_TEXT, weight="700", anchor="middle"))
    parts.append(txt(1087, 352, "选择 00：加法", size=15, fill=MUTED, anchor="middle"))
    parts.append(txt(1087, 396, "3 + 5", size=25, fill=NAVY, weight="700",
                     cls="mono", anchor="middle"))
    parts.append(txt(1087, 432, "= 8", size=22, fill=ORANGE_TEXT, weight="700",
                     cls="mono", anchor="middle"))

    # ALU -> R
    parts.append(wire("M1087 456V480H1055V516", PURPLE, 2.8, "arrow-purple"))
    parts.append(register_card(930, 522, 250, "0000 1000", "R = 8", "寄存器 R",
                               we_on=True, we_name="WE_R", value_style="green-cell"))

    # R -> memory D (route below B, no crossings)
    parts.append(wire("M1055 634V690H640V504H596", PURPLE, 3.0, "arrow-purple"))
    parts.append(txt(860, 680, "R 的出口绕回存储器的写入口 D", size=16,
                     fill=PURPLE, weight="700", anchor="middle"))

    # W write enable
    parts.append(we_pill(76, 476, "W = 1（写）", True, w=152, h=38, size=16))
    parts.append(wire("M228 495H264", ORANGE, 2.8, "arrow-orange"))
    parts.append(txt(78, 536, "总写使能 W", size=15, fill=ORANGE_TEXT, weight="700"))

    # Shared clock
    parts.append(wire("M76 734H1160", NAVY, 2.4))
    parts.append(wire("M96 734L108 714L120 734", ORANGE, 2.8))
    parts.append(txt(136, 728, "CLK 统一时钟：存储器、A、B、R 在同一上升沿更新，下游按沿前的输入采样",
                     size=17, fill=NAVY))

    # Right column
    parts.append(info_card(
        1226, 150, 392, 190, "读：地址给稳即可",
        ["译码器按地址选中一格，", "Q 立刻有效；同一根 Q 线", "同时送到 A、B 的入口。"],
        accent=BLUE, fill=BLUE_BG_SOFT,
    ))
    parts.append(info_card(
        1226, 360, 392, 218, "写：各看各的写使能",
        ["WE_A、WE_B、WE_R 分别", "管住 A、B、R；W 管住", "存储器的写入。",
         "每一步只打开其中一个。"],
        accent=ORANGE, fill=ORANGE_BG,
        body_fills=[NAVY, NAVY, NAVY, ORANGE_TEXT],
    ))
    parts.append(info_card(
        1226, 598, 392, 192, "R 为什么接回 D？",
        ["R 先收下 ALU 的结果，", "下一拍由地址 22 把 R 的 8", "送进存储器的写入口 D。"],
        accent=GREEN, fill=GREEN_BG,
    ))
    parts.append(keypoint_bar(
        "一个读出口靠 A、B 各自的写使能变成两个入口；ALU 的结果先存进 R，再经 D 口写回存储器。"
    ))
    return finish(parts)


# ---------------------------------------------------------------------------
# 图 6：还得留一个人拨开关
# ---------------------------------------------------------------------------

def build_fig6_hardwire_vs_stored() -> str:
    parts = [svg_open(
        "四步能交给状态机，可换题目还得改线",
        "第 27 章的四拍顺序可以像乘法器、除法器一样交给状态机，把地址 20、21、22 接成固定值；但明天要算 [36]+[37] 并写回 36，就得改线。把表里的每一行也写成一个数放进存储器，换题目时只改存储器里的几个数，线就不用再动。",
    )]
    parts.append(header_block(
        "四步能交给状态机，可换题目还得改线",
        "把 20、21、22 接成固定值只能算这一道题；把表里的每一行也写成一个数，换题就不必动线了。",
    ))

    # Left: hard-wired state machine
    parts.append(panel(54, 150, 730, 640, fill="#FFFFFF", stroke=BLUE_BORDER, rx=20))
    parts.append(txt(80, 190, "① 固定接线：只适合 [20] + [21] 这一题", size=21,
                     fill=BLUE_TEXT, weight="700"))
    parts.append(pill(80, 216, 168, 50, "状态机", fill=BLUE_BG,
                      stroke=BLUE, fg=BLUE_TEXT, size=20, rx=12))
    items = [
        ("第 1 拍", "地址 20，只开 WE_A", "A ← [20] = 3"),
        ("第 2 拍", "地址 21，只开 WE_B", "B ← [21] = 5"),
        ("第 3 拍", "ALU 选 00，只开 WE_R", "R ← 8"),
        ("第 4 拍", "地址 22，只开 W", "[22] ← 8"),
    ]
    for i, (beat, ctrl, res) in enumerate(items):
        yy = 288 + i * 82
        parts.append(panel(80, yy, 678, 64, fill=BLUE_BG_SOFT, stroke=LINE_DIV, rx=12, sw=1.4))
        parts.append(txt(100, yy + 40, beat, size=18, fill=BLUE_TEXT, weight="700"))
        parts.append(txt(220, yy + 40, ctrl, size=17, fill=NAVY))
        parts.append(txt(738, yy + 40, res, size=17, fill=GREEN, weight="700", anchor="end"))
    parts.append(panel(80, 626, 678, 138, fill=ORANGE_BG, stroke=ORANGE, rx=14))
    parts.append(txt(102, 662, "明天要算 [36] + [37]，写回 36……", size=18,
                     fill=ORANGE_TEXT, weight="700"))
    parts.append(txt(102, 698, "20、21、22 是接死在电路里的，", size=17, fill=NAVY))
    parts.append(txt(102, 732, "每换一道题都得重新改线。", size=17, fill=NAVY))

    # Right: store each row as a number
    parts.append(panel(808, 150, 810, 640, fill=GREEN_BG_SOFT, stroke=GREEN_BORDER, rx=20))
    parts.append(txt(834, 190, "② 把表里的每一行也写成一个数", size=21,
                     fill=GREEN, weight="700"))
    parts.append(txt(834, 220, "换题目时，改掉存储器里的几个数，线就不用再动了",
                     size=17, fill=MUTED))
    rows = ["读 [20] → A", "读 [21] → B", "相加 → R", "写 R → [22]"]
    for i, label in enumerate(rows):
        yy = 262 + i * 86
        parts.append(panel(834, yy, 272, 62, fill="#FFFFFF", stroke=LINE_DIV, rx=12, sw=1.4))
        parts.append(txt(854, yy + 39, f"第 {i + 1} 行：{label}", size=17, fill=NAVY))
        parts.append(wire("M1106 " + f"{yy + 31:.0f}H1178", ORANGE, 2.6, "arrow-orange"))
        parts.append(panel(1184, yy, 398, 62, fill="#FFFFFF", stroke=GREEN_BORDER, rx=12, sw=1.6))
        parts.append(txt(1204, yy + 39, f"写成第 {i + 1} 个数", size=17, fill=GREEN, weight="700"))
        parts.append(pill(1450, yy + 12, 112, 38, f"第 {i + 1} 格", fill=GREEN_BG,
                          stroke=GREEN_BORDER, fg=GREEN, size=15, rx=10, sw=1.5))
    parts.append(panel(834, 618, 748, 148, fill="#FFFFFF", stroke=BLUE_BORDER, rx=14))
    parts.append(txt(856, 654, "换题目时改什么？", size=18, fill=BLUE_TEXT, weight="700"))
    parts.append(txt(856, 688, "只改存储器里这几个数：把 20、21、22 换成新的地址，",
                     size=17, fill=NAVY))
    parts.append(txt(856, 722, "操作顺序的一行行数照旧，电路接线完全不动。",
                     size=17, fill=NAVY))
    parts.append(txt(856, 752, "这些数怎样表示每一步，下一章再定。",
                     size=15, fill=MUTED))

    parts.append(keypoint_bar(
        "固定的操作顺序可以交给状态机；常换的地址和动作另存成数放进存储器，换题目就不用改线。"
    ))
    return finish(parts)


# ---------------------------------------------------------------------------
# 四拍动画 GIF 的 4 帧
# ---------------------------------------------------------------------------

GIF_STEPS = [
    "第 1 拍：地址 20，读出 3，只开 WE_A → A ← 3",
    "第 2 拍：地址 21，读出 5，只开 WE_B → B ← 5",
    "第 3 拍：ALU 算 3+5=8，只开 WE_R → R ← 8",
    "第 4 拍：地址 22，打开 W → [22] ← 8",
]

GIF_FRAMES = [
    {"step": 0, "addr": "20", "q": "0000 0011", "a": "0000 0011", "b": "0000 0000",
     "alu": "0000 0011", "r": "0000 0000", "m22": "0000 0000",
     "we_a": 1, "we_b": 0, "we_r": 0, "w": 0, "write": "A ← 3",
     "note": ["地址 20：出口 Q = 3；", "只打开 WE_A，上升沿", "让 A 收下 3，B 保持 0。"],
     "sub": "这一拍先把先读到的 3 留在寄存器 A 里"},
    {"step": 1, "addr": "21", "q": "0000 0101", "a": "0000 0011", "b": "0000 0101",
     "alu": "0000 1000", "r": "0000 0000", "m22": "0000 0000",
     "we_a": 0, "we_b": 1, "we_r": 0, "w": 0, "write": "B ← 5",
     "note": ["地址 21：A 的入口换成 5，", "出口仍留着 3；只打开", "WE_B，上升沿让 B 收下 5。"],
     "sub": "两个入口终于同时拿到 3 和 5，ALU 出口已是 8"},
    {"step": 2, "addr": "无关", "q": "", "a": "0000 0011", "b": "0000 0101",
     "alu": "0000 1000", "r": "0000 1000", "m22": "0000 0000",
     "we_a": 0, "we_b": 0, "we_r": 1, "w": 0, "write": "R ← 8",
     "note": ["ALU 选 00 算出 8；只打开", "WE_R，上升沿让 R 收下 8。", "W 仍为 0，存储器没动。"],
     "sub": "第三拍先把结果 8 留在 R 里"},
    {"step": 3, "addr": "22", "q": "", "a": "0000 0011", "b": "0000 0101",
     "alu": "0000 1000", "r": "0000 1000", "m22": "0000 1000",
     "we_a": 0, "we_b": 0, "we_r": 0, "w": 1, "write": "[22] ← 8",
     "note": ["地址拨到 22，打开 W：", "R 的 8 经 D 口送入，", "上升沿写进第 22 格。"],
     "sub": "第四拍才把 8 存回存储器的地址 22"},
]


def build_gif_svg(state: dict) -> str:
    step = state["step"]
    active_fill = ORANGE_BG_DEEP if step < 3 else GREEN_BG
    active_stroke = ORANGE if step < 3 else GREEN_BORDER
    active_fg = ORANGE_TEXT if step < 3 else GREEN

    parts = [svg_open(
        "四拍算出 3 + 5，再把 8 存回 22",
        f"动画第 {step + 1} 拍：{GIF_STEPS[step]}。A、B、R 与存储器的写使能一拍只开一个，所有寄存器共用同一时钟 CLK。",
    )]
    parts.append(header_block(
        "四拍算出 3 + 5，再把 8 存回 22",
        state["sub"],
    ))
    parts.append(panel(54, 148, 1150, 642))

    # Address pill
    addr_fill = BLUE_BG if state["addr"] != "无关" else "#FFFFFF"
    addr_stroke = BLUE if state["addr"] != "无关" else LINE_DIV
    addr_fg = BLUE_TEXT if state["addr"] != "无关" else MUTED
    parts.append(pill(76, 200, 146, 52, f"地址 {state['addr']}", fill=addr_fill,
                      stroke=addr_stroke, fg=addr_fg, size=18, rx=12))
    parts.append(wire("M222 226H254", BLUE, 2.6, "arrow-blue"))

    # Memory
    parts.append(panel(260, 168, 300, 420, fill=GREEN_BG_SOFT, stroke=GREEN_BORDER, rx=16))
    parts.append(txt(280, 200, "存储器", size=19, fill=GREEN, weight="700"))
    for i, (addr, val) in enumerate([("20", "0000 0011"), ("21", "0000 0101"),
                                     ("22", state["m22"])]):
        ry = 214 + i * 62
        hot = (step == 3 and addr == "22")
        parts.append(panel(278, ry, 264, 50, fill=GREEN_BG if hot else "#FFFFFF",
                           stroke=GREEN if hot else LINE_DIV,
                           sw=2.2 if hot else 1.4, rx=10))
        parts.append(txt(290, ry + 32, f"[{addr}]", size=16, fill=BLUE_TEXT,
                         weight="700", cls="mono"))
        parts.append(byte_cells(344, ry + 25, val, pitch=19, w=16, h=22, size=10,
                                style="orange" if hot else "green-cell", gap_after=4))
        parts.append(txt(534, ry + 32, f"({bdec(val)})", size=15,
                         fill=ORANGE_TEXT if hot else NAVY, cls="mono", anchor="end"))
    parts.append(pill(418, 408, 132, 34, "读出口 Q", fill=PURPLE_BG,
                      stroke=PURPLE, fg=PURPLE, size=14, rx=9))
    parts.append(pill(418, 462, 132, 34, "写入口 D", fill=PURPLE_BG,
                      stroke=PURPLE, fg=PURPLE, size=14, rx=9))
    parts.append(txt(280, 526, "W = 1 且上升沿才写", size=15,
                     fill=ORANGE_TEXT if state["w"] else MUTED,
                     weight="700" if state["w"] else "400"))

    # W badge
    parts.append(we_pill(76, 446, f"W = {state['w']}", bool(state["w"]),
                         w=146, h=38, size=16))
    parts.append(wire("M222 465H254", ORANGE, 2.6, "arrow-orange"))

    # Q bus (muted when unused); Q pill centre y = 425
    q_col = PURPLE if state["q"] else LINE_DIV
    q_marker = "arrow-purple" if state["q"] else "arrow-grey"
    parts.append(wire("M560 425H592V258", q_col, 2.8))
    parts.append(wire("M592 258V440", q_col, 2.8))
    parts.append(dot(592, 425, q_col, 5))
    parts.append(wire("M592 258H640", q_col, 2.6, q_marker))
    parts.append(wire("M592 440H640", q_col, 2.6, q_marker))
    if state["q"]:
        parts.append(txt(566, 240, "Q = " + str(bdec(state["q"])), size=15,
                         fill=PURPLE, weight="700"))
    else:
        parts.append(txt(566, 240, "本拍不读", size=14, fill=MUTED))

    # Register A / B / R —— R 与 ALU 同中心 x=1041，保证上下连线垂直落在端口上
    for rx, ry, name, bits, we_on, we_name, style in [
        (640, 206, "寄存器 A", state["a"], state["we_a"], "WE_A",
         "orange" if state["we_a"] else "green-cell"),
        (640, 388, "寄存器 B", state["b"], state["we_b"], "WE_B",
         "orange" if state["we_b"] else "green-cell"),
        (907, 520, "寄存器 R", state["r"], state["we_r"], "WE_R",
         "orange" if state["we_r"] else "green-cell"),
    ]:
        parts.append(register_card(rx, ry, 268, bits, f"({bdec(bits)})", name,
                                   we_on=bool(we_on), we_name=we_name,
                                   value_style=style, h=104, size=14))
        if we_on:
            parts.append(txt(rx + 12, ry + 124, "↑ 上升沿写入", size=14,
                             fill=ORANGE_TEXT, weight="700"))

    # A/B -> ALU
    parts.append(wire("M908 258H932V316H952", PURPLE, 2.6, "arrow-purple"))
    parts.append(wire("M908 440H932V376H952", PURPLE, 2.6, "arrow-purple"))
    parts.append(panel(958, 278, 166, 136, fill=ORANGE_BG, stroke=ORANGE, rx=14))
    parts.append(txt(1041, 310, "ALU（00）", size=17, fill=ORANGE_TEXT,
                     weight="700", anchor="middle"))
    parts.append(txt(1041, 350, f"{bdec(state['a'])} + {bdec(state['b'])}",
                     size=22, fill=NAVY, weight="700", cls="mono", anchor="middle"))
    parts.append(txt(1041, 388, f"= {bdec(state['alu'])}", size=21,
                     fill=ORANGE_TEXT, weight="700", cls="mono", anchor="middle"))
    parts.append(wire("M1041 414V520", PURPLE, 2.6, "arrow-purple"))

    # R -> D
    parts.append(wire("M1041 624V678H610V479H560", PURPLE, 2.8, "arrow-purple"))
    parts.append(txt(830, 668, "R 出口 → 存储器写入口 D", size=15,
                     fill=PURPLE, weight="700", anchor="middle"))

    # CLK
    parts.append(wire("M76 744H1160", NAVY, 2.2))
    parts.append(wire("M96 744L108 724L120 744", ORANGE, 2.6))
    parts.append(txt(136, 738, "CLK 共用时钟：每拍只打开一个写使能，其余保持",
                     size=16, fill=NAVY))

    # Right column: step list
    parts.append(panel(1226, 148, 392, 306, fill="#FFFFFF", stroke=BLUE_BORDER, rx=18))
    parts.append(txt(1250, 186, "四拍顺序", size=19, fill=BLUE_TEXT, weight="700"))
    for i, label in enumerate(GIF_STEPS):
        yy = 208 + i * 58
        if i == step:
            parts.append(f'  <rect x="1240" y="{yy}" width="364" height="48" rx="11" '
                         f'fill="{active_fill}" stroke="{active_stroke}" stroke-width="1.6"/>\n')
            parts.append(f'  <circle cx="1262" cy="{yy + 24}" r="13" fill="{active_stroke}"/>\n')
            parts.append(txt(1262, yy + 29, str(i + 1), size=15, fill="#FFFFFF",
                             weight="700", cls="mono", anchor="middle"))
            parts.append(txt(1286, yy + 30, label[3:], size=14, fill=active_fg, weight="700"))
        else:
            parts.append(f'  <circle cx="1262" cy="{yy + 24}" r="13" fill="#FFFFFF" '
                         f'stroke="{BLUE_DIV}" stroke-width="1.5"/>\n')
            parts.append(txt(1262, yy + 29, str(i + 1), size=15, fill=MUTED,
                             cls="mono", anchor="middle"))
            parts.append(txt(1286, yy + 30, label[3:], size=14, fill=NAVY))

    parts.append(panel(1226, 474, 392, 316, fill=active_fill,
                       stroke=active_stroke, rx=18))
    parts.append(txt(1250, 514, f"第 {step + 1} 拍发生了什么", size=19,
                     fill=active_fg, weight="700"))
    parts.append(pill(1250, 534, 200, 42, f"上升沿：{state['write']}",
                      fill="#FFFFFF", stroke=active_stroke, fg=active_fg,
                      size=18, rx=10, sw=2.0))
    for i, ln in enumerate(state["note"]):
        parts.append(txt(1250, 616 + i * 34, ln, size=16, fill=NAVY))
    if step == 2:
        parts.append(txt(1250, 748, "R 收下 8 后，下一拍才写得进 [22]",
                         size=15, fill=ORANGE_TEXT, weight="700"))
    elif step == 3:
        parts.append(txt(1250, 748, "现在 [22] = 8，结果存住了",
                         size=15, fill=GREEN, weight="700"))

    parts.append(keypoint_bar(
        "第三拍让 R 收下 ALU 算出的 8；第四拍把地址拨到 22 并打开 W，才把 R 的 8 写进 [22]。"
    ))
    return finish(parts)


def build_gif_frames() -> list[dict]:
    return GIF_FRAMES


FIGURES = {
    "一个读口分两路为什么不行.svg": build_fig1_split_wire,
    "给两个入口各加一只寄存器.svg": build_fig2_input_registers,
    "换地址时A的两头不一样.svg": build_fig3_two_sides,
    "四拍把8写回22.svg": build_fig4_four_beats,
    "小计算机的完整数据通路.svg": build_fig5_full_datapath,
    "还得留一个人拨开关.svg": build_fig6_hardwire_vs_stored,
}


def main() -> None:
    for name, builder in FIGURES.items():
        (HERE / name).write_text(builder(), encoding="utf-8")
        print("SVG:", HERE / name)
    (HERE / "四拍算出3加5并存回22.svg").write_text(
        build_gif_svg(GIF_FRAMES[3]), encoding="utf-8"
    )


if __name__ == "__main__":
    main()
