#!/usr/bin/env python3
"""Generate the SVG prototypes for Chapter 31 (中央处理器 / CPU).

Visual baseline: chapter02/从需求到计算机构成.png (overall aesthetic)
and chapter02/冯·诺依曼体系结构信息图.png (bottom key-point bar).
Shared palette, markers and helpers come from chapter26/generate_chapter26_svgs.py
and chapter28/generate_chapter28_svgs.py.

Chapter-wide semantic colours:
  blue   : data path (A, B, ALU, R, lamp rows, PC / IR data lines)
  green  : opcode decode lines and main memory (storage)
  orange : control path (write enable WE_R, AND gate, clock edge, control signals)
  navy   : neutral structure and text

Teaching constraints:
  - Bit order: high bit on the left, least significant bit on the right.
  - No spoiler of 思考题 1 (3 AND 5 = 1, WE_R opened one beat early) before its question.
  - No spoiler of 思考题 2 (adding SUB needs no new lamps / R).
  - ALU output appearing 8 and register R sampling 8 are carefully distinguished.
"""

from __future__ import annotations

import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "chapter26"))
sys.path.insert(0, str(HERE.parent / "chapter28"))
from generate_chapter26_svgs import (  # noqa: E402
    BG, BLUE, BLUE_BG, BLUE_BG_SOFT, BLUE_BORDER, BLUE_DIV, BLUE_MID,
    BLUE_TEXT, GREEN, GREEN_BG, GREEN_BG_SOFT, GREEN_BORDER, LINE_DIV,
    MUTED, NAVY, ORANGE, ORANGE_BG, ORANGE_BG_DEEP, ORANGE_TEXT,
    bit_cell, header_block, hline_hops, keypoint_bar, pill, svg_open,
)
from generate_chapter28_svgs import (  # noqa: E402
    bit_row, finish, info_card, panel, txt, wire,
)


# ---------------------------------------------------------------------------
# Shared drawing helpers
# ---------------------------------------------------------------------------

def badge(cx: float, cy: float, n: str, color: str) -> str:
    return (
        f'  <circle cx="{cx:.1f}" cy="{cy:.1f}" r="16" fill="{color}"/>\n'
        + txt(cx, cy + 6.5, n, size=19, fill="#FFFFFF", weight="700",
              cls="cn", anchor="middle")
    )


def dot(x: float, y: float, color: str = BLUE, r: float = 4.2) -> str:
    return f'  <circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{color}"/>\n'


def lamp_row(x: float, cy: float, bits: str, *, pitch: float = 14.5,
             r: float = 5.8) -> str:
    """Eight indicator lamps, high bit on the left, minimum bit on the right."""
    assert len(bits) == 8, bits
    out: list[str] = []
    for i, ch in enumerate(bits):
        cx = x + i * pitch + r
        lit = ch == "1"
        out.append(
            f'  <circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" '
            f'fill="{BLUE_MID if lit else "#FFFFFF"}" '
            f'stroke="{BLUE if lit else BLUE_BORDER}" stroke-width="{1.8 if lit else 1.4}"/>\n'
        )
    return "".join(out)


def and_gate_right(x: float, cy: float, w: float = 92, h: float = 86,
                   stroke: str = ORANGE, label: str = "与") -> str:
    """Right-pointing AND gate; inputs at (x, cy±h/4), output at (x+w-2, cy)."""
    y1, y2 = cy - h / 2, cy + h / 2
    r = h / 2
    cx = x + w - r - 2
    d = f"M{x:.1f} {y1:.1f}H{cx:.1f}A{r:.1f} {r:.1f} 0 0 1 {cx:.1f} {y2:.1f}H{x:.1f}Z"
    return (
        f'  <path d="{d}" fill="#FFFFFF" stroke="{stroke}" stroke-width="2.4" '
        f'stroke-linejoin="round"/>\n'
        + txt(x + w * 0.40, cy + 8, label, size=20, fill=ORANGE_TEXT,
              weight="700", anchor="middle")
    )


def clock_triangle(cx: float, bottom_y: float, color: str = ORANGE) -> str:
    return (
        f'  <path d="M{cx - 8:.1f} {bottom_y:.1f}L{cx:.1f} {bottom_y - 13:.1f}'
        f'L{cx + 8:.1f} {bottom_y:.1f}Z" fill="none" stroke="{color}" '
        f'stroke-width="1.8" stroke-linejoin="round"/>\n'
    )


# ---------------------------------------------------------------------------
# 图 1：ALU 出口是 8，R 出口还是 99
# ---------------------------------------------------------------------------

def build_fig1_lamps() -> str:
    parts = [svg_open(
        "ALU 出口已经是 8，R 出口为什么还是 99",
        "给 R 先放 99，在 ALU 出口和 R 出口各接一排灯。A = 3、B = 5，ALU 选加法，左排灯显示 00001000（8），这 8 已经送到 R 的入口 D；但刚执行的是 LOAD B, [21]，打开的是 B 的写使能，WE_R 一直关着，R 不采样，右排灯仍显示 01100011（99）。若此刻直接执行 STORE [22], R，第 22 格收到的是 99 而不是 8。",
    )]
    parts.append(header_block(
        "ALU 出口已经是 8，R 出口为什么还是 99",
        "8 已经送到 R 的入口，可刚执行的 LOAD B, [21] 打开的是 B 的写使能，R 一直留着 99。",
    ))

    parts.append(panel(54, 152, 1146, 638, fill="#FFFFFF", stroke=LINE_DIV, sw=1.6, rx=18))
    parts.append(txt(78, 187, "顺着 8 走过的路（蓝色承载数值）", size=17,
                     fill=BLUE_TEXT, weight="700"))

    # A / B
    parts.append(panel(78, 226, 120, 82, fill=GREEN_BG_SOFT, stroke=GREEN, sw=2.0, rx=12))
    parts.append(txt(94, 255, "寄存器 A", size=16, fill=GREEN, weight="700"))
    parts.append(txt(94, 293, "3", size=28, fill=BLUE_TEXT, weight="700", cls="mono"))

    parts.append(panel(78, 338, 120, 82, fill=GREEN_BG_SOFT, stroke=GREEN, sw=2.0, rx=12))
    parts.append(txt(94, 367, "寄存器 B", size=16, fill=GREEN, weight="700"))
    parts.append(txt(94, 405, "5", size=28, fill=BLUE_TEXT, weight="700", cls="mono"))

    # ALU
    parts.append(panel(232, 246, 130, 154, fill=BLUE_BG_SOFT, stroke=BLUE, sw=2.2, rx=14))
    parts.append(txt(248, 278, "ALU", size=21, fill=BLUE_TEXT, weight="700"))
    parts.append(txt(248, 308, "当前选：加法", size=14.5, fill=NAVY, weight="700"))
    parts.append(txt(248, 344, "3 + 5", size=18, fill=BLUE_TEXT, weight="700", cls="mono"))
    parts.append(txt(248, 378, "组合逻辑", size=13.5, fill=MUTED))
    parts.append(wire("M198 267H214V286H232", BLUE, 2.6, "arrow-blue"))
    parts.append(wire("M198 379H214V360H232", BLUE, 2.6, "arrow-blue"))

    # 左排灯
    parts.append(panel(396, 240, 145, 166, fill="#FFFFFF", stroke=BLUE, sw=1.8, rx=12))
    parts.append(txt(410, 268, "左排灯", size=16, fill=BLUE_TEXT, weight="700"))
    parts.append(txt(410, 290, "ALU 出口", size=13.5, fill=MUTED))
    parts.append(txt(410, 332, "8", size=30, fill=BLUE_TEXT, weight="700", cls="mono"))
    parts.append(txt(438, 328, "（十进制）", size=13, fill=MUTED))
    parts.append(lamp_row(410, 366, "00001000"))
    parts.append(txt(410, 396, "00001000", size=12.5, fill=MUTED, cls="mono"))
    parts.append(wire("M362 323H396", BLUE, 2.8, "arrow-blue"))

    # 寄存器 R
    parts.append(panel(571, 250, 165, 146, fill=GREEN_BG_SOFT, stroke=GREEN, sw=2.2, rx=14))
    parts.append(txt(587, 280, "寄存器 R（8 位）", size=16, fill=GREEN, weight="700"))
    parts.append(txt(587, 316, "入口 D ← 8", size=15.5, fill=BLUE_TEXT, weight="700"))
    parts.append(txt(587, 354, "出口 Q = 99", size=16, fill=NAVY, weight="700"))
    parts.append(txt(562, 313, "D", size=13, fill=MUTED, cls="mono", anchor="end"))
    parts.append(txt(745, 313, "Q", size=13, fill=MUTED, cls="mono"))
    parts.append(wire("M541 323H571", BLUE, 2.8, "arrow-blue"))
    parts.append(clock_triangle(675, 396, ORANGE))
    parts.append(pill(566, 444, 132, 38, "WE_R：关（0）", fill=ORANGE_BG,
                      stroke=ORANGE, fg=ORANGE_TEXT, size=14.5))
    parts.append(wire("M600 444V396", ORANGE, 2.4, "arrow-orange"))
    parts.append(txt(718, 470, "8 停在入口，触发器不采样", size=14.5, fill=MUTED))

    # 右排灯
    parts.append(panel(766, 240, 140, 166, fill="#FFFFFF", stroke=BLUE, sw=1.8, rx=12))
    parts.append(txt(780, 268, "右排灯", size=16, fill=BLUE_TEXT, weight="700"))
    parts.append(txt(780, 290, "R 出口", size=13.5, fill=MUTED))
    parts.append(txt(780, 332, "99", size=30, fill=BLUE_TEXT, weight="700", cls="mono"))
    parts.append(lamp_row(780, 366, "01100011", pitch=14.0, r=5.5))
    parts.append(txt(780, 396, "01100011", size=12.5, fill=MUTED, cls="mono"))
    parts.append(wire("M736 323H766", BLUE, 2.8, "arrow-blue"))

    # 主存写入端
    parts.append(panel(936, 226, 240, 194, fill=GREEN_BG_SOFT, stroke=GREEN, sw=2.0, rx=14))
    parts.append(txt(954, 256, "主存的写入端", size=17, fill=GREEN, weight="700"))
    parts.append(txt(954, 286, "地址 22（STORE [22], R）", size=14.5, fill=NAVY))
    parts.append(txt(954, 326, "若现在就写：", size=15, fill=MUTED))
    parts.append(txt(954, 362, "第 22 格 ← 99", size=20, fill=ORANGE_TEXT, weight="700"))
    parts.append(txt(954, 394, "不是 ALU 出口的 8", size=15, fill=ORANGE_TEXT, weight="700"))
    parts.append(wire("M906 323H936", BLUE, 2.8, "arrow-blue"))

    # 底部三步说明
    parts.append(panel(78, 510, 1098, 254, fill=BLUE_BG_SOFT, stroke=BLUE_BORDER, sw=1.4, rx=14))
    parts.append(txt(98, 542, "这一刻到底发生了什么", size=18, fill=BLUE_TEXT, weight="700"))
    cards = [
        (96, BLUE, BLUE_BORDER, "#FFFFFF", "① 上一个上升沿",
         ["刚执行完 LOAD B, [21]", "打开的是 WE_B，B ← 5", "WE_R 一直关着"]),
        (456, ORANGE, ORANGE, ORANGE_BG, "② 此刻的 ALU 与 R",
         ["ALU 出口 = 8（随时跟着输入变）", "8 只到了 R 的入口 D", "R 出口仍是原来的 99"]),
        (816, GREEN, GREEN_BORDER, "#FFFFFF", "③ 跳过 ADD 会怎样",
         ["STORE 用 R 的出口往外送", "第 22 格收到 99", "ADD R, A, B 不能省"]),
    ]
    for x, accent, stroke, fill, title, lines in cards:
        parts.append(panel(x, 560, 340, 182, fill=fill, stroke=stroke, sw=1.6, rx=12))
        parts.append(txt(x + 18, 592, title, size=16.5, fill=accent, weight="700"))
        for j, line in enumerate(lines):
            parts.append(txt(x + 18, 630 + j * 34, line, size=15, fill=NAVY))
    parts.append(wire("M436 651H456", BLUE_MID, 2.2, "arrow-mid"))
    parts.append(wire("M796 651H816", BLUE_MID, 2.2, "arrow-mid"))

    # 右栏说明卡
    parts.append(info_card(
        1220, 152, 398, 202, "两排灯各看什么",
        ["左排灯接 ALU 出口：", "输入一稳定就显示 8", "右排灯接 R 出口：", "只在允许写入时更新（99）"],
        accent=BLUE, fill=BLUE_BG_SOFT, size=16, title_size=19,
    ))
    parts.append(info_card(
        1220, 374, 398, 202, "差在写使能",
        ["WE_R = 0，8 进不了触发器", "上一条 LOAD B 开的是 WE_B", "入口有值，不等于寄存器存了值"],
        accent=ORANGE, fill=ORANGE_BG, size=16, title_size=19,
    ))
    parts.append(info_card(
        1220, 596, 398, 194, "灯怎么读",
        ["每排 8 盏灯对应 8 位", "高位在左、最低位在右", "正文为省事直接写成十进制"],
        accent=GREEN, fill=GREEN_BG_SOFT, size=16, title_size=19,
    ))

    return finish(parts, "ALU 出口出现 8 只是组合逻辑的结果；R 只在写使能打开的上升沿采样，此刻写出去的是 99。")


# ---------------------------------------------------------------------------
# 图 2：给 R 接上写使能，两拍让 R 收下 8
# ---------------------------------------------------------------------------

def build_fig2_we_r() -> str:
    parts = [svg_open(
        "给 R 接上写使能：执行拍才把 8 记进去",
        "把 ADD R, A, B（0011 00000000）放回去。第 1 拍取指：IR 收下整条指令，PC 从 2 加到 3，WE_R 关着，R 仍为 99。第 2 拍执行：操作码译码器认出 0011，与「正在执行」相与后打开 WE_R，控制器让 ALU 选加法；上升沿 R 收下 8，零标志触发器因 8 各位不全为 0 而存下 0。表中只有执行完加法指令后的 R 出口是 8。",
    )]
    parts.append(header_block(
        "给 R 接上写使能：执行拍才把 8 记进去",
        "WE_R = 正在执行 ∧ 0011 译码线；先让 ALU 出口稳定，再等执行拍的上升沿。",
    ))

    parts.append(panel(54, 152, 1146, 420, fill="#FFFFFF", stroke=LINE_DIV, sw=1.6, rx=18))
    parts.append(txt(78, 184, "两拍接线与控制信号", size=17, fill=BLUE_TEXT, weight="700"))

    # 第 1 拍 / 第 2 拍
    parts.append(panel(78, 202, 290, 148, fill=BLUE_BG_SOFT, stroke=BLUE_BORDER, sw=1.6, rx=12))
    parts.append(badge(100, 226, "1", BLUE))
    parts.append(txt(126, 233, "第 1 拍  取指", size=17, fill=BLUE_TEXT, weight="700"))
    parts.append(txt(96, 264, "IR ← 0011 00000000", size=15, fill=NAVY, cls="mono"))
    parts.append(txt(96, 292, "PC：2 → 3", size=15, fill=NAVY))
    parts.append(txt(96, 322, "WE_R 关，R 出口仍是 99", size=15, fill=MUTED))
    parts.append(wire("M223 350V378", BLUE, 2.4, "arrow-blue"))

    parts.append(panel(78, 380, 290, 168, fill=ORANGE_BG, stroke=ORANGE, sw=1.8, rx=12))
    parts.append(badge(100, 404, "2", ORANGE))
    parts.append(txt(126, 411, "第 2 拍  执行", size=17, fill=ORANGE_TEXT, weight="700"))
    parts.append(txt(96, 444, "0011 译码线 = 1", size=15.5, fill=GREEN, weight="700"))
    parts.append(txt(96, 472, "「正在执行」= 1", size=15.5, fill=BLUE_TEXT, weight="700"))
    parts.append(txt(96, 500, "WE_R 开，ALU 选加法", size=15.5, fill=ORANGE_TEXT, weight="700"))
    parts.append(txt(96, 528, "上升沿：R ← 8，Z ← 0", size=15.5, fill=NAVY, weight="700"))

    # 操作码译码器
    parts.append(panel(410, 204, 205, 92, fill=GREEN_BG_SOFT, stroke=GREEN, sw=1.8, rx=12))
    parts.append(txt(428, 234, "操作码译码器", size=17, fill=GREEN, weight="700"))
    parts.append(txt(428, 262, "IR 高 4 位 = 0011", size=14.5, fill=NAVY))
    parts.append(txt(428, 286, "0011（ADD）= 1", size=14.5, fill=GREEN, weight="700"))

    # ALU 与译码 -> ALU 选择
    parts.append(panel(690, 204, 190, 92, fill=BLUE_BG_SOFT, stroke=BLUE, sw=1.8, rx=12))
    parts.append(txt(708, 234, "ALU：选加法", size=17, fill=BLUE_TEXT, weight="700"))
    parts.append(txt(708, 262, "A = 3，B = 5", size=14.5, fill=NAVY))
    parts.append(txt(708, 286, "出口 = 8（已稳定）", size=14.5, fill=BLUE_TEXT, weight="700"))
    parts.append(dot(640, 250, GREEN))
    parts.append(wire("M615 250H690", GREEN, 2.4, "arrow-green"))
    parts.append(txt(652, 238, "选加法", size=13, fill=GREEN, weight="700", anchor="middle"))
    parts.append(wire("M640 250V357H690", GREEN, 2.6, "arrow-green"))

    # 正在执行 -> 与门
    parts.append(pill(410, 456, 205, 50, "正在执行 = 1", fill=BLUE_BG,
                      stroke=BLUE, fg=BLUE_TEXT, size=16))
    parts.append(wire("M615 481H660V403H690", BLUE, 2.6, "arrow-blue"))
    parts.append(and_gate_right(690, 380))
    parts.append(txt(800, 358, "WE_R = 1", size=15, fill=ORANGE_TEXT, weight="700"))

    # R 寄存器
    parts.append(panel(940, 300, 160, 160, fill=GREEN_BG_SOFT, stroke=GREEN, sw=2.2, rx=14))
    parts.append(txt(956, 330, "寄存器 R（8 位）", size=16, fill=GREEN, weight="700"))
    parts.append(txt(956, 366, "入口 D ← 8", size=15.5, fill=BLUE_TEXT, weight="700"))
    parts.append(txt(956, 402, "出口：99 → 8", size=15.5, fill=ORANGE_TEXT, weight="700"))
    parts.append(txt(956, 436, "上升沿写入", size=14, fill=MUTED))
    parts.append(clock_triangle(1020, 460, ORANGE))
    parts.append(wire("M880 250H908V340H940", BLUE, 2.8, "arrow-blue"))
    parts.append(wire("M782 380H940", ORANGE, 2.6, "arrow-orange"))

    # 零标志 Z
    parts.append(panel(940, 492, 234, 62, fill=BLUE_BG_SOFT, stroke=BLUE_BORDER, sw=1.6, rx=10))
    parts.append(txt(956, 518, "零标志 Z 触发器", size=16, fill=BLUE_TEXT, weight="700"))
    parts.append(txt(956, 542, "8 各位不全为 0 → 存下 Z = 0", size=14, fill=NAVY))
    parts.append(wire("M1060 460V492", ORANGE, 2.4, "arrow-orange"))

    # 底部对照表
    parts.append(panel(54, 592, 1146, 198, fill="#FFFFFF", stroke=LINE_DIV, sw=1.6, rx=14))
    cols = [78, 374, 454, 704, 964]
    heads = ["等哪一步结束再看", "PC", "IR 里的指令", "ALU 出口（一直选加法）", "R 的出口"]
    parts.append(f'  <rect x="70" y="604" width="1114" height="44" rx="8" fill="{BLUE_BG}"/>\n')
    for x, h in zip(cols, heads):
        parts.append(txt(x, 632, h, size=16, fill=BLUE_TEXT, weight="700"))
    rows = [
        ("读完第二个加数", "2", "LOAD B, [21]", "8", "99"),
        ("取完加法指令", "3", "ADD R, A, B", "8", "99"),
        ("执行完加法指令", "3", "ADD R, A, B", "8", "8"),
    ]
    for i, row in enumerate(rows):
        y = 648 + i * 42
        if i == 2:
            parts.append(f'  <rect x="70" y="{y}" width="1114" height="42" rx="6" fill="{ORANGE_BG}"/>\n')
        for j, (x, cell) in enumerate(zip(cols, row)):
            col = ORANGE_TEXT if (i == 2 and j == 4) else NAVY
            wt = "700" if (i == 2 and j in (0, 4)) else "400"
            cls = "mono" if (j == 1 or cell.isdigit()) and j != 0 else "cn"
            if j == 2:
                cls = "cn"
            parts.append(txt(x, y + 28, cell, size=16, fill=col, weight=wt, cls=cls))
        if i < 2:
            parts.append(f'  <line x1="70" y1="{y + 42}" x2="1184" y2="{y + 42}" stroke="{LINE_DIV}" stroke-width="1.4"/>\n')
    for x in cols[1:]:
        parts.append(f'  <line x1="{x - 12}" y1="604" x2="{x - 12}" y2="774" stroke="{LINE_DIV}" stroke-width="1.2"/>\n')

    # 右栏
    parts.append(info_card(
        1220, 152, 398, 196, "与门的两路输入",
        ["绿色：0011（ADD）译码线", "蓝色：状态机的「正在执行」", "都为 1 时才打开 WE_R"],
        accent=ORANGE, fill=ORANGE_BG, size=16, title_size=19,
    ))
    parts.append(info_card(
        1220, 368, 398, 196, "取指拍 / 执行拍",
        ["取指：IR 收下指令，PC 2→3", "这一拍 WE_R 关，R 仍是 99", "执行：ALU 选加法，WE_R 开"],
        accent=BLUE, fill=BLUE_BG_SOFT, size=16, title_size=19,
    ))
    parts.append(info_card(
        1220, 584, 398, 206, "为什么看最右一列",
        ["ALU 出口一直显示 8", "只有执行完 ADD，R 才变成 8", "STORE 写的是 R 的出口"],
        accent=GREEN, fill=GREEN_BG_SOFT, size=16, title_size=19,
    ))

    return finish(parts, "ALU 出口出现 8 和 R 收下 8 是两件事：执行拍 WE_R 打开后的上升沿，R 才更新为 8，零标志同时记下 0。")


# ---------------------------------------------------------------------------
# 图 3：顺着两排灯往回找：数据通路与控制通路
# ---------------------------------------------------------------------------

def build_fig3_datapath_control() -> str:
    parts = [svg_open(
        "顺着两排灯往回找：算错还是写错",
        "若右排灯（R 出口）不对，先看左排灯（ALU 出口）：左排灯也不对，就沿 A、B 与 ALU 运算往回查，属于算错；左排灯已经是 8，就去查执行拍的 WE_R 与时钟上升沿，属于写错。数经过的寄存器、选择器、运算器和连线合称数据通路（datapath）；写使能往回追到的与门、状态寄存器和操作码译码器构成控制通路。",
    )]
    parts.append(header_block(
        "顺着两排灯往回找：算错还是写错",
        "右排灯错就先看左排灯；左排灯对却没写进 R，再去查写使能与时钟。",
    ))

    parts.append(panel(54, 152, 1000, 638, fill="#FFFFFF", stroke=LINE_DIV, sw=1.6, rx=18))
    parts.append(txt(78, 186, "两排灯的排查顺序", size=17, fill=BLUE_TEXT, weight="700"))

    # 起点
    parts.append(panel(170, 204, 768, 76, fill=BLUE_BG_SOFT, stroke=BLUE, sw=2.0, rx=14))
    parts.append(txt(554, 250, "起点：右排灯（R 出口）不是预期的 8", size=20,
                     fill=BLUE_TEXT, weight="700", anchor="middle"))
    parts.append(wire("M554 280V312", BLUE, 2.6, "arrow-blue"))

    # 判断
    parts.append(pill(354, 314, 400, 48, "左排灯（ALU 出口）是几？",
                      fill="#FFFFFF", stroke=BLUE_BORDER, fg=NAVY, size=18))
    parts.append(dot(554, 384, BLUE))
    parts.append(wire("M554 362V384", BLUE, 2.4))
    parts.append(wire("M554 384H301V420", BLUE, 2.6, "arrow-blue"))
    parts.append(wire("M554 384H765V420", ORANGE, 2.6, "arrow-orange"))
    parts.append(txt(238, 408, "也不对", size=15, fill=BLUE_TEXT, weight="700", anchor="end"))
    parts.append(txt(830, 408, "已经是 8", size=15, fill=ORANGE_TEXT, weight="700"))

    # 左分支：算错
    parts.append(panel(86, 420, 430, 290, fill=BLUE_BG_SOFT, stroke=BLUE, sw=2.0, rx=14))
    parts.append(txt(108, 458, "左排灯也不对：沿数据往回查", size=18, fill=BLUE_TEXT, weight="700"))
    for i, line in enumerate([
        "① A 里是几？B 里是几？",
        "② ALU 选的是哪种运算？",
        "③ 顺着入口找回两个加数",
        "④ 数值、选择器与连线都要核对",
    ]):
        parts.append(txt(108, 504 + i * 40, line, size=16, fill=NAVY))
    parts.append(pill(108, 660, 150, 34, "结论：算错了", fill=BLUE_BG,
                      stroke=BLUE, fg=BLUE_TEXT, size=15, anchor="middle"))

    # 右分支：写错
    parts.append(panel(550, 420, 430, 290, fill=ORANGE_BG, stroke=ORANGE, sw=2.0, rx=14))
    parts.append(txt(572, 458, "左排灯已经是 8：查写入条件", size=18, fill=ORANGE_TEXT, weight="700"))
    for i, line in enumerate([
        "① 执行那一拍 WE_R 开了吗？",
        "② 0011 与「正在执行」都为 1 吗？",
        "③ 时钟上升沿送到 R 了吗？",
        "④ 这些信号都来自控制通路",
    ]):
        parts.append(txt(572, 504 + i * 40, line, size=15.5, fill=NAVY))
    parts.append(pill(572, 660, 190, 34, "结论：算对，没写进去", fill=ORANGE_BG_DEEP,
                      stroke=ORANGE, fg=ORANGE_TEXT, size=15, anchor="middle"))

    parts.append(panel(86, 732, 894, 34, fill="#FFFFFF", stroke=LINE_DIV, sw=1.2, rx=8))
    parts.append(txt(104, 755, "蓝色一路追数值，橙色一路追命令；沿数据输入和写使能分别回查。",
                     size=15, fill=MUTED))

    # 右栏：两条通路的定义
    parts.append(info_card(
        1076, 152, 542, 196, "两排灯为什么能分开查",
        ["右排灯看 R 里真正存下的数", "左排灯看 ALU 此刻算出的数", "一比就知道问题出在哪一段"],
        accent=NAVY, fill=BLUE_BG_SOFT, size=17, title_size=20,
    ))
    parts.append(info_card(
        1076, 368, 542, 200, "数据通路（datapath）",
        ["数值流过与被保存的通道", "A、B、ALU、R、选择器与连线", "顺着 8 往前找到加数，往后找到去路"],
        accent=BLUE, fill=BLUE_BG, size=17, title_size=20,
    ))
    parts.append(info_card(
        1076, 588, 542, 202, "控制通路",
        ["管哪一路接通、哪一拍允许写入", "状态寄存器、译码器与写使能与门", "沿写使能往回找，就追到发令的电路"],
        accent=ORANGE, fill=ORANGE_BG, size=17, title_size=20,
    ))

    return finish(parts, "右灯错先看左灯：左灯也错就沿数据输入查运算，左灯对就沿写使能查写入——算错与写错要分开找。")


# ---------------------------------------------------------------------------
# 图 4：把部件装进盒子：CPU 与主存的分界
# ---------------------------------------------------------------------------

def build_fig4_cpu_box() -> str:
    title = "把部件装进盒子：CPU 与主存的分界"
    parts = [svg_open(
        title,
        "主存放在 CPU 外。图中刚执行完 ADD，PC 为 3，R 为 8，Z 为 0。"
        "主存读出端 Q 接 IR，低 8 位也接 A 和 B。IR 的高 4 位送操作码译码器。"
        "控制器由步骤状态机、操作码译码器和控制门电路组成。取指时 PC 加 1，IR 收下指令。"
        "执行时各条操作码线分别控制读数、加法、跳转、写主存和停机。虚线表示下一条 STORE 的数据去向。",
    ), header_block(title, "刚执行完 ADD，R 里是 8，PC 指向地址 3。下一条 STORE 要把 8 送到主存的第 22 格。")]
    add = parts.append

    def label(x, y, s, color=NAVY, size=18, *, anchor="middle", mono=False, bold=True):
        add(txt(x, y, s, size=size, fill=color, anchor=anchor,
                cls="mono" if mono else "cn", weight="700" if bold else "400"))

    def line(d, color=BLUE, *, arrow=True, dash=""):
        markers = {BLUE: "arrow-blue", GREEN: "arrow-green", ORANGE: "arrow-orange-s"}
        add(wire(d, color, 2.4, markers[color] if arrow else "", dash=dash))

    def block(x, y, w, h, storage=False):
        add(panel(x, y, w, h, fill=GREEN_BG if storage else BLUE_BG_SOFT,
                  stroke=GREEN if storage else BLUE, sw=1.9, rx=11))

    def gate(x, y, op="与"):
        # Control flows left towards the registers. Two inputs at y ± 11.
        if op == "与":
            shape = f"M{x + 54} {y - 19}h-35a19 19 0 0 0 0 38h35Z"
        else:
            shape = f"M{x} {y}q16 -24 60 -22q-12 22 0 44q-44 2 -60 -22Z"
        add(f'  <path d="{shape}" fill="#FFFFFF" stroke="{ORANGE}" '
            'stroke-width="2.2" stroke-linejoin="round"/>\n')
        label(x + 29, y + 7, op, ORANGE_TEXT, 19)

    # 在图例中示范同一根线分支，以及跨过另一根线。
    add(wire("M1170 111H1220M1195 111V129", BLUE, 2.4))
    add(dot(1195, 111))
    label(1234, 118, "相连", NAVY, 20, anchor="start", bold=False)
    add(wire("M1324 94V128", BLUE, 2.4))
    add(wire("M1299 111H1317a7 7 0 0 1 14 0H1349", ORANGE, 2.4))
    label(1362, 118, "跨线不相连", NAVY, 20, anchor="start", bold=False)

    # 主存把指令和数据按地址列出，橙色标出下一条指令和目标地址。
    add(panel(50, 152, 224, 640, fill=GREEN_BG_SOFT, stroke=GREEN, sw=2.2, rx=17))
    label(70, 189, "主存", GREEN, 25, anchor="start")
    label(249, 188, "CPU 外", GREEN, 18, anchor="end")
    add(panel(64, 211, 196, 337, stroke=GREEN_BORDER, rx=11, sw=1.4))
    label(88, 243, "地址", MUTED, bold=False)
    label(184, 243, "指令", MUTED, bold=False)
    for i, ins in enumerate(("LOAD A, [20]", "LOAD B, [21]", "ADD R, A, B", "STORE [22], R", "HALT")):
        y = 258 + i * 58
        if i == 3:
            add(panel(66, y + 1, 192, 56, fill=ORANGE_BG, stroke="none", rx=0))
        add(wire(f"M65 {y}H259", LINE_DIV, 1.4))
        color = ORANGE_TEXT if i == 3 else GREEN
        label(88, y + 35, str(i), color, 19, mono=True)
        label(111, y + 35, ins, color, 18, anchor="start", mono=True)
    add(panel(64, 564, 196, 148, stroke=GREEN_BORDER, rx=11, sw=1.4))
    label(88, 592, "地址", MUTED, bold=False)
    label(184, 592, "数据", MUTED, bold=False)
    for i, data in enumerate(("3", "5", "待写入")):
        y = 603 + 36 * i
        add(wire(f"M65 {y}H259", LINE_DIV, 1.3))
        color = ORANGE_TEXT if i == 2 else NAVY
        label(88, y + 25, str(20 + i), color, 19, mono=True)
        label(184, y + 25, data, color, 19)
    label(253, 743, "写使能 W", ORANGE_TEXT, anchor="end")
    label(253, 777, "写入端 D", BLUE_TEXT, anchor="end")

    add(panel(353, 152, 1269, 640, stroke=BLUE, sw=2.5, rx=18))
    label(376, 189, "中央处理器 CPU", BLUE_TEXT, 25, anchor="start")
    add(panel(687, 171, 915, 589, stroke=ORANGE, sw=2.3, rx=16))
    label(708, 201, "控制器 CU", ORANGE_TEXT, 24, anchor="start")
    label(1130, 201, "① 步骤状态机", BLUE_TEXT, 21, anchor="start")
    label(1576, 200, "上升沿更新状态", MUTED, anchor="end", bold=False)

    # PC 和 IR 各有独立的地址路径。IR 低 8 位也提供跳转目标。
    block(372, 234, 152, 68)
    label(448, 261, "地址二选一", BLUE_TEXT, 20)
    label(448, 288, "0 选 PC   1 选 IR", NAVY, 17)
    block(548, 234, 107, 68)
    label(601, 261, "PC = 3", BLUE_TEXT, 21)
    label(601, 288, "8 位", MUTED, bold=False)
    line("M548 258H524")
    line("M372 270H274")
    label(312, 258, "地址", BLUE_TEXT)
    block(405, 345, 250, 62)
    label(530, 370, "指令寄存器 IR（12 位）", BLUE_TEXT, 19)
    label(530, 396, "0011 00000000", GREEN, 20, mono=True)
    line("M428 345V302")
    line("M428 317H629V302")
    add(dot(428, 317))
    label(525, 339, "IR 低 8 位", BLUE_TEXT)

    # Q 的 12 位进入 IR，只有低 8 位分给两个操作数寄存器。
    line("M274 383H405")
    label(313, 344, "读出 Q", BLUE_TEXT)
    label(313, 371, "12 位", BLUE_TEXT)
    line("M328 383V437H575V473")
    line("M430 437V473")
    for x, y in ((328, 383), (430, 437)):
        add(dot(x, y))
    label(473, 430, "低 8 位", BLUE_TEXT)
    for x, s, n in ((405, "A", 3), (547, "B", 5)):
        block(x, 473, 108, 67, storage=True)
        label(x + 54, 496, "寄存器 " + s, GREEN, 19)
        label(x + 54, 527, str(n), NAVY, 23, mono=True)
        line(f"M{x + 54} 540V559")
    block(405, 559, 250, 48)
    label(457, 590, "ALU", BLUE_TEXT, 21)
    label(571, 590, "3 + 5 = 8", NAVY, 20, mono=True)
    line("M434 607V645")
    line("M576 607V645")
    label(616, 637, "判零", BLUE_TEXT)
    for x, s in ((405, "R = 8"), (547, "Z = 0")):
        block(x, 645, 108, 51, storage=True)
        label(x + 54, 678, s, GREEN, 21)
    line("M405 672H379V770H274", dash="7 6")
    label(398, 779, "虚线表示下一条 STORE 的数据去向", BLUE_TEXT, anchor="start", bold=False)

    # 状态机从右向左译码。反馈线分别回到 D₀、D₁，跨线处不相连。
    block(1109, 238, 169, 118)
    for y, s in ((258, "00   取指"), (294, "01   执行"), (336, "10   停机")):
        label(1160, y + 7, s, BLUE_TEXT, 19)
    add(wire("M1212 250V344", BLUE_DIV, 1.6))
    label(1245, 288, "状态", BLUE_TEXT)
    label(1245, 313, "译码", BLUE_TEXT)
    for i, y in enumerate((258, 326)):
        block(1330, y - 21, 111, 42)
        label(1352, y + 6, ("Q₀", "Q₁")[i], BLUE_TEXT, 20)
        label(1419, y + 6, ("D₀", "D₁")[i], ORANGE_TEXT, 20)
        add(clock_triangle(1385, y + 21))
        line(f"M1330 {y}H1278")
    label(1540, 300, "CLK", NAVY, 19, mono=True)
    add(wire("M1510 293H1385V279", NAVY, 2, "arrow-navy"))
    add(wire("M1474 293V361H1385V347", NAVY, 2, "arrow-navy"))
    add(dot(1474, 293, NAVY, 3.5))
    line("M1300 258V215H450V234", ORANGE)
    add(dot(1300, 258))
    label(882, 201, "地址选择 Q₀", ORANGE_TEXT, anchor="start")
    line("M1109 258H655", ORANGE)
    label(730, 249, "PC + 1", ORANGE_TEXT)
    label(722, 312, "跳转", ORANGE_TEXT)
    line("M779 258V359H760a6 6 0 0 0 -12 0H655", ORANGE)
    add(dot(779, 258, ORANGE))
    label(721, 348, "WE_IR", ORANGE_TEXT, mono=True)
    line("M1020 258V231H1294a6 6 0 0 1 12 0H1500V258H1441", ORANGE)
    add(dot(1020, 258, ORANGE))
    line("M1109 294H1000")
    line("M1109 336H1081a6 6 0 0 0 -12 0H1038a6 6 0 0 0 -12 0H889")
    gate(946, 305)
    line("M946 305H920V314H889", ORANGE)
    gate(835, 325, "或")
    line("M835 325H811V375H1026a6 6 0 0 1 12 0H1069a6 6 0 0 1 12 0H1500V326H1480a6 6 0 0 0 -12 0H1441", ORANGE)

    # 操作码各占一根线，HALT 只参与状态反馈。绿色为译码器的输入和输出。
    line("M655 393H748a6 6 0 0 1 12 0H1026a6 6 0 0 1 12 0H1069a6 6 0 0 1 12 0H1430V407", GREEN)
    label(1251, 417, "IR 高 4 位", GREEN)
    block(1312, 407, 266, 340, storage=True)
    label(1445, 433, "② 操作码译码器  4 → 16", GREEN, 20)
    opcodes = [(452, "1111", "HALT"), (488, "0001", "LOAD A"), (536, "0010", "LOAD B"),
               (584, "0011", "ADD"), (628, "0101", "JMP"), (662, "0110", "JZ"),
               (730, "0100", "STORE")]
    add(wire("M1420 445V736", "#B9DEC9", 1.5))
    for y, code, name in opcodes:
        label(1368, y + 7, code, GREEN, 19, mono=True)
        label(1453, y + 7, name, NAVY, 19, mono=True, anchor="start")
    line("M1312 452H1081a6 6 0 0 0 -12 0H1032V316H1000", GREEN)
    label(1150, 444, "HALT", GREEN, mono=True)

    # “执行”逐行分支，只有同一信号的分接处才画实心点。
    label(790, 432, "③ 控制信号形成", ORANGE_TEXT, 21, anchor="start")
    line("M1075 294V708", arrow=False)
    add(dot(1075, 294))
    label(1100, 419, "执行", BLUE_TEXT, anchor="start")
    for y in (477, 525, 573, 643, 719):
        gate(946, y)
        line(f"M1075 {y - 11}H1000")
        if y != 719:
            add(dot(1075, y - 11))
        if y in (477, 525, 573):
            line(f"M1312 {y + 11}H1081a6 6 0 0 0 -12 0H1000", GREEN)
    line("M946 477H790V454H760a6 6 0 0 0 -12 0H581a6 6 0 0 0 -12 0H490V473", ORANGE)
    line("M946 525H760a6 6 0 0 0 -12 0H655", ORANGE)
    line("M946 573H760a6 6 0 0 0 -12 0H655", ORANGE)
    for y, s in ((477, "WE_A"), (525, "WE_B"), (573, "选加法")):
        label(855, y - 9, s, ORANGE_TEXT, mono=s.startswith("WE"))
    line("M787 573V619H760a6 6 0 0 0 -12 0H582a6 6 0 0 0 -12 0H488V645", ORANGE)
    add(dot(787, 573, ORANGE))
    line("M787 619V662H655", ORANGE)
    add(dot(787, 619, ORANGE))
    label(719, 610, "WE_R", ORANGE_TEXT, mono=True)
    label(718, 653, "写 Z", ORANGE_TEXT)

    # 执行 ∧ (JMP ∨ (JZ ∧ Z))。Z 从已保存的零标志返回。
    gate(1210, 673)
    line("M1312 662H1264", GREEN)
    line("M655 684H1069a6 6 0 0 1 12 0H1170V704H1285V684H1264")
    label(858, 675, "零标志 Z", BLUE_TEXT)
    gate(1099, 654, "或")
    line("M1312 628H1184V643H1153", GREEN)
    line("M1210 673H1184V665H1153", ORANGE)
    line("M1099 654H1081a6 6 0 0 0 -12 0H1000", ORANGE)
    line("M946 643H793a6 6 0 0 0 -12 0H754V288H655", ORANGE)
    label(857, 634, "跳转写 PC", ORANGE_TEXT)
    line("M1312 730H1000", GREEN)
    line("M946 719H823V737H385a6 6 0 0 0 -12 0H274", ORANGE)
    label(618, 729, "主存写使能 W", ORANGE_TEXT)
    return finish(parts, "CPU 里，数据通路负责送数，控制器决定哪一拍写到哪里。存放程序和数据的主存留在 CPU 外。")


TARGETS = [
    ("ALU出口是8_R出口还是99.svg", build_fig1_lamps),
    ("给R接上写使能_两拍让R收下8.svg", build_fig2_we_r),
    ("顺着两排灯往回找_数据通路与控制通路.svg", build_fig3_datapath_control),
    ("把部件装进盒子_CPU与主存的分界.svg", build_fig4_cpu_box),
]


def main() -> None:
    for name, builder in TARGETS:
        out = HERE / name
        out.write_text(builder(), encoding="utf-8")
        print("SVG:", out)


if __name__ == "__main__":
    main()
