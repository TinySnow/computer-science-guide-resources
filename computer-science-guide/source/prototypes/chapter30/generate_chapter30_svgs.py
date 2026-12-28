#!/usr/bin/env python3
"""Generate the SVG prototypes for Chapter 30 (控制器 / Control Unit).

Visual baseline: chapter02/从需求到计算机构成.png (overall aesthetic)
and chapter02/冯·诺依曼体系结构信息图.png (bottom key-point bar).
Shared palette, markers and helpers come from chapter26/generate_chapter26_svgs.py
and chapter28/generate_chapter28_svgs.py.

Chapter-wide semantic colours:
  blue   : instruction fetch, PC, step state machine / state register
  green  : opcode decode lines, operand address, registers
  orange : control signal formation, AND/OR gates, write enable W, HALT/stop
  navy   : neutral structure and text

Teaching constraints:
  - The controller (CU) is drawn as one box with its internal blocks visible.
  - No spoiler of 思考题 1 (selector left on PC -> A gets 21) in Figure 1.
  - No spoiler of 思考题 2 (IR still holds STORE on the next fetch -> writes 8
    into cell 4) in Figure 5.
  - Bit order: high 4-bit opcode on the left, low 8-bit operand on the right.
  - Figure 4 omits the HALT wire from (2) back to (1), as the text states.
"""

from __future__ import annotations

import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "chapter26"))
sys.path.insert(0, str(HERE.parent / "chapter28"))
from generate_chapter26_svgs import (  # noqa: E402
    BG, BLUE, BLUE_BG, BLUE_BG_SOFT, BLUE_BORDER, BLUE_DIV, BLUE_MID,
    BLUE_TEXT, GREEN, GREEN_BG, GREEN_BG_SOFT, GREEN_BORDER,
    LINE_DIV, MUTED, NAVY, ORANGE, ORANGE_BG, ORANGE_BG_DEEP,
    ORANGE_TEXT, bit_cell, header_block, hline_hops, pill, svg_open,
)
from generate_chapter28_svgs import (  # noqa: E402
    bit_row, finish, info_card, panel, txt, wire,
)


def badge(cx: float, cy: float, n: str, color: str) -> str:
    return (
        f'  <circle cx="{cx:.1f}" cy="{cy:.1f}" r="17" fill="{color}"/>\n'
        + txt(cx, cy + 7, n, size=20, fill="#FFFFFF", weight="700",
              cls="cn", anchor="middle")
    )


def dot(x: float, y: float, color: str = BLUE, r: float = 4.2) -> str:
    return f'  <circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{color}"/>\n'


def bits8(x: float, cy: float, s: str, *, w: float = 18, h: float = 28,
          pitch: float = 20, size: float = 12.5, style: str = "green") -> str:
    """Eight-bit strip (high bit on the left)."""
    return "".join(
        bit_cell(x + w / 2 + i * pitch, cy, ch, style, w=w, h=h, size=size, rx=6)
        for i, ch in enumerate(s)
    )


def flip_flop(x: float, y: float, w: float, h: float, label: str = "",
              *, color: str = BLUE, fill: str = "#FFFFFF", size: float = 15) -> str:
    """Edge-triggered D flip-flop box: D on the left, Q on the right, clock
    triangle on the bottom edge.  Input / output pins are at (x, y+h/2) and
    (x+w, y+h/2)."""
    cx = x + w / 2
    cy = y + h / 2
    out = [panel(x, y, w, h, fill=fill, stroke=color, sw=2.0, rx=10)]
    if label:
        out.append(txt(cx, y + 22, label, size=size, fill=color, weight="700",
                       anchor="middle"))
    out.append(txt(x + 12, cy + 6, "D", size=15, fill=NAVY, weight="700", cls="mono"))
    out.append(txt(x + w - 12, cy + 6, "Q", size=15, fill=NAVY, weight="700",
                   cls="mono", anchor="end"))
    out.append(
        f'  <path d="M{cx - 9:.1f} {y + h:.1f}L{cx:.1f} {y + h - 14:.1f}'
        f'L{cx + 9:.1f} {y + h:.1f}Z" fill="none" stroke="{color}" stroke-width="1.8"/>\n'
    )
    return "".join(out)


def and_gate_right(x: float, cy: float, w: float = 96, h: float = 96,
                   stroke: str = ORANGE, label: str = "与") -> str:
    """Right-pointing AND gate; inputs at (x, cy±h/4), output at (x+w-2, cy)."""
    y1, y2 = cy - h / 2, cy + h / 2
    r = h / 2
    cx = x + w - r - 2
    d = f"M{x:.1f} {y1:.1f}H{cx:.1f}A{r:.1f} {r:.1f} 0 0 1 {cx:.1f} {y2:.1f}H{x:.1f}Z"
    return (
        f'  <path d="{d}" fill="#FFFFFF" stroke="{stroke}" stroke-width="2.4" '
        f'stroke-linejoin="round"/>\n'
        + txt(x + w * 0.42, cy + 8, label, size=20, fill=ORANGE_TEXT,
              weight="700", anchor="middle")
    )


def and_gate_left(right_x: float, cy: float, w: float = 90, h: float = 72,
                  stroke: str = ORANGE, label: str = "与") -> str:
    """Left-pointing AND gate (signal flows right to left).
    Inputs on the flat right edge at (right_x, cy±h/4); output at (right_x-w, cy)."""
    y1, y2 = cy - h / 2, cy + h / 2
    r = h / 2
    cx = right_x - w + r
    d = (f"M{right_x:.1f} {y1:.1f}H{cx:.1f}"
         f"A{r:.1f} {r:.1f} 0 0 0 {cx:.1f} {y2:.1f}H{right_x:.1f}Z")
    return (
        f'  <path d="{d}" fill="#FFFFFF" stroke="{stroke}" stroke-width="2.2" '
        f'stroke-linejoin="round"/>\n'
        + txt(right_x - w * 0.42, cy + 7, label, size=18, fill=ORANGE_TEXT,
              weight="700", anchor="middle")
    )


def or_gate_left(right_x: float, cy: float, w: float = 90, h: float = 80,
                 stroke: str = ORANGE, label: str = "或") -> str:
    """Left-pointing OR gate; inputs on the right at (right_x, cy±h/4),
    output tip at (right_x-w, cy)."""
    y1, y2 = cy - h / 2, cy + h / 2
    x0 = right_x - w
    d = (
        f"M{x0:.1f} {cy:.1f} "
        f"C{x0 + w * 0.34:.1f} {y1:.1f} {x0 + w * 0.70:.1f} {y1:.1f} {right_x:.1f} {y1:.1f} "
        f"C{right_x - 20:.1f} {cy:.1f} {right_x - 20:.1f} {cy:.1f} {right_x:.1f} {y2:.1f} "
        f"C{x0 + w * 0.70:.1f} {y2:.1f} {x0 + w * 0.34:.1f} {y2:.1f} {x0:.1f} {cy:.1f} Z"
    )
    return (
        f'  <path d="{d}" fill="#FFFFFF" stroke="{stroke}" stroke-width="2.2" '
        f'stroke-linejoin="round"/>\n'
        + txt(right_x - w * 0.40, cy + 7, label, size=18, fill=ORANGE_TEXT,
              weight="700", anchor="middle")
    )


# ---------------------------------------------------------------------------
# 图 1：指令寄存器 IR 与地址二选一（两拍手工流程）
# ---------------------------------------------------------------------------

def build_fig1_ir_mux() -> str:
    parts = [svg_open(
        "指令寄存器 IR 的接线：把整条指令先扣下来",
        "存储器出口 Q 的 12 根线全接到 12 位指令寄存器 IR 的入口 D，低 8 位同时接到 A 和 B 的入口 D；存储器地址口前加地址二选一：一路接 PC，一路接 IR 的低 8 位。第一拍取指选 PC 读地址 0，WE_IR 打开、WE_A 和 WE_B 关着，第一个上升沿 IR 收下 0001 00010100、PC 从 0 加到 1；第二拍执行 WE_IR 关掉，二选一改选 IR 低 8 位 00010100（地址 20），存储器读出 3，译码器认出高 4 位 0001 是读到 A，只打开 WE_A，第二个上升沿 A 收下 3，IR 入口跟着变成 3、出口仍留着整条指令。",
    )]
    parts.append(header_block(
        "指令寄存器 IR 的接线：把整条指令先扣下来",
        "存储器出口 12 根线全接 IR，低 8 根同时接 A、B；地址口前加二选一，取指选 PC，执行选 IR 低 8 位。",
    ))

    # 主接线面板
    parts.append(panel(54, 152, 1126, 638, fill="#FFFFFF", stroke=LINE_DIV, sw=1.6, rx=18))

    # ---- PC ----
    parts.append(panel(76, 172, 170, 92, fill=BLUE_BG_SOFT, stroke=BLUE, sw=2.0, rx=12))
    parts.append(txt(94, 202, "PC（8 位）", size=17, fill=BLUE_TEXT, weight="700"))
    parts.append(txt(96, 238, "0", size=30, fill=BLUE_TEXT, weight="700", cls="mono"))
    parts.append(txt(128, 236, "取指后 → 1", size=14.5, fill=MUTED))

    # ---- 地址二选一 ----
    parts.append(pill(334, 156, 160, 32, "选择端（手拨）", fill="#FFFFFF", stroke=BLUE_BORDER,
                      fg=BLUE_TEXT, size=14))
    parts.append(wire("M414 188V196", BLUE, 2.4, "arrow-blue"))
    parts.append(panel(322, 196, 184, 104, fill=BLUE_BG_SOFT, stroke=BLUE, sw=2.0, rx=12))
    parts.append(txt(414, 224, "地址二选一", size=17, fill=BLUE_TEXT, weight="700", anchor="middle"))
    parts.append(txt(414, 252, "0 → 选 PC", size=15, fill=NAVY, anchor="middle"))
    parts.append(txt(414, 278, "1 → 选 IR 低 8 位", size=15, fill=NAVY, anchor="middle"))

    # PC 出口 → 二选一输入 0
    parts.append(wire("M246 216H282V212H322", BLUE, 2.6, "arrow-blue"))

    # 二选一输出 → 存储器地址口
    parts.append(wire("M506 246H540", BLUE, 2.8, "arrow-blue"))

    # ---- 存储器 ----
    parts.append(panel(540, 176, 240, 300, fill=GREEN_BG_SOFT, stroke=GREEN, sw=2.0, rx=14))
    parts.append(txt(558, 204, "存储器（每格 12 位）", size=17, fill=GREEN, weight="700"))
    parts.append(txt(558, 230, "地址口（8 位）", size=14, fill=MUTED))
    parts.append(panel(556, 240, 208, 54, fill="#FFFFFF", stroke=GREEN_BORDER, sw=1.4, rx=8))
    parts.append(txt(568, 261, "地址 0", size=14.5, fill=MUTED))
    parts.append(txt(568, 285, "0001 00010100", size=15.5, fill=GREEN, weight="700", cls="mono"))
    parts.append(panel(556, 302, 208, 54, fill="#FFFFFF", stroke=GREEN_BORDER, sw=1.4, rx=8))
    parts.append(txt(568, 323, "地址 20 → 数值 3", size=14.5, fill=MUTED))
    parts.append(txt(568, 347, "0000 00000011", size=15.5, fill=GREEN, weight="700", cls="mono"))
    parts.append(txt(558, 392, "第 1 拍读 0，第 2 拍读 20", size=14, fill=NAVY))
    parts.append(txt(558, 420, "出口 Q：整条指令 → IR", size=14, fill=GREEN, weight="700"))
    parts.append(txt(558, 448, "低 8 位也接 A、B 入口 D", size=14, fill=GREEN))

    # ---- 指令寄存器 IR ----
    parts.append(pill(856, 162, 290, 36, "WE_IR：第 1 拍开，第 2 拍关", fill=ORANGE_BG,
                      stroke=ORANGE, fg=ORANGE_TEXT, size=15))
    parts.append(wire("M1001 198V240", ORANGE, 2.6, "arrow-orange"))
    parts.append(panel(824, 240, 320, 190, fill=BLUE_BG, stroke=BLUE, sw=2.2, rx=14))
    parts.append(txt(844, 270, "指令寄存器 IR（12 位）", size=18, fill=BLUE_TEXT, weight="700"))
    parts.append(bit_row(836, 310, "000100010100",
                         w=22, h=32, pitch=24, gap=8,
                         styles=["blue"] * 4 + ["green"] * 8, size=14))
    parts.append(txt(848, 354, "高 4 位 0001 → 译码", size=15, fill=BLUE_TEXT, weight="700"))
    parts.append(txt(848, 384, "低 8 位 00010100 = 20", size=15, fill=GREEN, weight="700"))
    parts.append(txt(834, 345, "D", size=14, fill=MUTED, cls="mono"))

    # 存储器出口 Q → IR 入口 D，并分出低 8 位去 A、B
    parts.append(wire("M780 335H824", GREEN, 2.8, "arrow-green"))
    parts.append(dot(800, 335, GREEN))
    parts.append(wire("M800 335V570", GREEN, 2.4))
    parts.append(wire("M665 570H945", GREEN, 2.4))
    parts.append(dot(800, 570, GREEN))
    parts.append(wire("M665 570V620", GREEN, 2.6, "arrow-green"))
    parts.append(wire("M945 570V620", GREEN, 2.6, "arrow-green"))

    # IR 低 8 位 → 绕底部回到二选一的输入 1（从底部进入，把左下角让给两拍说明卡）
    parts.append(wire("M1144 396H1165V758H520V310H414V300", BLUE, 2.6, "arrow-blue"))
    parts.append(txt(270, 750, "IR 低 8 位 = 20 → 地址二选一", size=14, fill=BLUE_TEXT, weight="700"))

    # ---- 操作码译码 ----
    parts.append(wire("M880 430V456", BLUE, 2.6, "arrow-blue"))
    parts.append(txt(888, 448, "高 4 位", size=13.5, fill=BLUE_TEXT))
    parts.append(panel(824, 456, 320, 96, fill=ORANGE_BG, stroke=ORANGE, sw=1.8, rx=12))
    parts.append(txt(844, 484, "操作码译码（组合逻辑）", size=17, fill=ORANGE_TEXT, weight="700"))
    parts.append(txt(844, 512, "认出 0001 → 读到 A", size=16, fill=NAVY, weight="700"))
    parts.append(txt(844, 536, "输出「读到 A」= 1", size=14.5, fill=MUTED))
    parts.append(wire("M824 512H790", ORANGE, 2.6, "arrow-orange"))
    parts.append(pill(620, 490, 170, 40, "读到 A = 1", fill="#FFFFFF", stroke=ORANGE,
                      fg=ORANGE_TEXT, size=16))
    parts.append(txt(610, 554, "手拨：见 1 开 WE_A", size=14, fill=MUTED))

    # ---- 寄存器 A / B ----
    parts.append(pill(336, 680, 164, 38, "WE_A：第 2 拍开", fill=ORANGE_BG, stroke=ORANGE,
                      fg=ORANGE_TEXT, size=14))
    parts.append(wire("M500 699H540", ORANGE, 2.6, "arrow-orange"))
    parts.append(panel(540, 620, 250, 126, fill=GREEN_BG_SOFT, stroke=GREEN, sw=2.0, rx=12))
    parts.append(txt(560, 650, "寄存器 A（8 位）", size=17, fill=GREEN, weight="700"))
    parts.append(bits8(560, 688, "00000011", w=20, h=30, pitch=22, size=14))
    parts.append(txt(560, 730, "第 2 个上升沿后 = 3", size=14.5, fill=NAVY, weight="700"))

    parts.append(panel(820, 620, 250, 126, fill=GREEN_BG_SOFT, stroke=GREEN, sw=2.0, rx=12))
    parts.append(txt(840, 650, "寄存器 B（8 位）", size=17, fill=GREEN, weight="700"))
    parts.append(bits8(840, 688, "00000000", w=20, h=30, pitch=22, size=14))
    parts.append(txt(840, 730, "WE_B 关着，保持 0", size=14.5, fill=NAVY, weight="700"))
    parts.append(pill(955, 560, 160, 36, "WE_B：关", fill="#FFFFFF", stroke=ORANGE,
                      fg=ORANGE_TEXT, size=15))
    parts.append(wire("M1035 596V620", ORANGE, 2.6, "arrow-orange"))

    # ---- 左下：两拍走一遍（手工拨）----
    parts.append(panel(80, 356, 410, 294, fill="#FFFFFF", stroke=BLUE_BORDER, sw=1.6, rx=14))
    parts.append(txt(102, 392, "两拍走一遍（手工拨）", size=18, fill=BLUE_TEXT, weight="700"))
    parts.append(panel(100, 406, 370, 92, fill=BLUE_BG_SOFT, stroke=BLUE_BORDER, sw=1.4, rx=10))
    parts.append(badge(122, 430, "1", BLUE))
    parts.append(txt(144, 436, "第 1 拍 取指", size=16, fill=BLUE_TEXT, weight="700"))
    parts.append(txt(118, 464, "选择端 0 → 读地址 0", size=15, fill=NAVY))
    parts.append(txt(118, 489, "上升沿：IR ← 整条指令，PC → 1", size=14.5, fill=NAVY))
    parts.append(wire("M285 498V518", BLUE, 2.4, "arrow-blue"))
    parts.append(panel(100, 518, 370, 92, fill=GREEN_BG_SOFT, stroke=GREEN_BORDER, sw=1.4, rx=10))
    parts.append(badge(122, 542, "2", GREEN))
    parts.append(txt(144, 548, "第 2 拍 执行", size=16, fill=GREEN, weight="700"))
    parts.append(txt(118, 576, "选择端 1 → 读地址 20 → 读出 3", size=15, fill=NAVY))
    parts.append(txt(118, 601, "上升沿：只开 WE_A，A ← 3", size=14.5, fill=NAVY))
    parts.append(txt(102, 634, "选择端以后交给控制器自动拨", size=14, fill=MUTED))

    # 统一时钟说明
    parts.append('  <path d="M64 770L80 778L64 786Z" fill="none" stroke="' + NAVY
                 + '" stroke-width="2.0" stroke-linejoin="round"/>\n')
    parts.append(txt(96, 783, "CLK 统一时钟：IR、PC、A、B 在同一上升沿更新；谁收下数据，看谁的写使能开着",
                     size=15, fill=NAVY))

    # 右栏说明卡
    parts.append(info_card(
        1206, 152, 412, 196, "指令寄存器 IR",
        ["12 只触发器并排，装下整条指令",
         "高 4 位送译码，低 8 位送地址二选一",
         "英文：Instruction Register"],
        accent=BLUE, fill=BLUE_BG_SOFT, size=17, title_size=21,
    ))
    parts.append(info_card(
        1206, 368, 412, 200, "存储器出口怎么接",
        ["12 根线全接 IR 的入口 D",
         "低 8 根同时接 A、B 的入口 D",
         "谁收下，看各自的写使能"],
        accent=GREEN, fill=GREEN_BG_SOFT, size=17, title_size=21,
    ))
    parts.append(info_card(
        1206, 588, 412, 202, "两拍里写使能怎么开",
        ["第 1 拍取指：WE_IR 开，A、B 关",
         "第 2 拍执行：WE_IR 关，只开 A",
         "换地址后 IR 入口变 3，出口仍留指令"],
        accent=ORANGE, fill=ORANGE_BG, size=16, title_size=21,
    ))

    return finish(parts, "存储器出口 12 根线全接 IR；取指开 WE_IR 扣下整条指令，执行改选 IR 低 8 位读数、只开 WE_A。")


# ---------------------------------------------------------------------------
# 图 2：从一只触发器到两只触发器（为什么要记住这一拍）
# ---------------------------------------------------------------------------

def build_fig2_step_register() -> str:
    parts = [svg_open(
        "记住这一拍：一只触发器不够，两只才装得下停机",
        "刚取完和刚执行完 LOAD A,[20] 时，PC 都是 1、IR 都是同一条指令，但前者要选 IR 低 8 位去地址 20 读数，后者要选 PC 去地址 1 取下一条指令，所以必须记住上一步做了什么。只用一只触发器：Q 接选择端（0 选 PC、1 选 IR 低 8 位），Q 经非门接回 D，每来一个上升沿就翻转，在取指和执行之间交替。但执行完 HALT 后需要停在停机，一位只有 0、1 装不下取指/执行/停机三个编号，于是添上第二只触发器：两只并排成 2 位状态寄存器，有 00、01、10、11 四种组合。",
    )]
    parts.append(header_block(
        "记住这一拍：一只触发器不够，两只才装得下停机",
        "PC 和 IR 都没变，该选哪一路却取决于上一步做了什么；先给电路留一位记住当前步骤，再加一位装下停机。",
    ))

    # 上带：同样的 PC 和 IR，两种拨法
    parts.append(panel(54, 152, 1564, 148, fill="#FFFFFF", stroke=LINE_DIV, sw=1.6, rx=18))
    parts.append(txt(80, 186, "同样的 PC 和 IR，前后两次却要拨向不同的一边", size=20,
                     fill=NAVY, weight="700"))
    parts.append(panel(80, 200, 740, 92, fill=BLUE_BG_SOFT, stroke=BLUE_BORDER, sw=1.5, rx=12))
    parts.append(txt(102, 228, "刚取完这条指令", size=17, fill=BLUE_TEXT, weight="700"))
    parts.append(txt(250, 228, "PC = 1，IR = LOAD A, [20]", size=17, fill=NAVY, cls="mono"))
    parts.append(txt(102, 280, "→ 选 IR 低 8 位，去地址 20 读数", size=17, fill=BLUE_TEXT, weight="700"))
    parts.append(panel(864, 200, 730, 92, fill=GREEN_BG_SOFT, stroke=GREEN_BORDER, sw=1.5, rx=12))
    parts.append(txt(886, 228, "刚执行完这条指令", size=17, fill=GREEN, weight="700"))
    parts.append(txt(1050, 228, "PC = 1，IR = LOAD A, [20]", size=17, fill=NAVY, cls="mono"))
    parts.append(txt(886, 280, "→ 选 PC，去地址 1 取下一条指令", size=17, fill=GREEN, weight="700"))

    # 中带：一只触发器来回翻转
    parts.append(panel(54, 318, 1564, 230, fill="#FFFFFF", stroke=LINE_DIV, sw=1.6, rx=18))
    parts.append(txt(80, 352, "先只管取指和执行：一只触发器就能来回翻转", size=20,
                     fill=NAVY, weight="700"))
    parts.append(flip_flop(110, 388, 200, 96, "D 触发器", color=BLUE, fill=BLUE_BG_SOFT))
    parts.append(txt(210, 510, "CLK", size=15, fill=BLUE, weight="700", cls="mono",
                     anchor="middle"))
    parts.append(wire("M310 436H430", BLUE, 2.8, "arrow-blue"))
    parts.append(dot(356, 436, BLUE))
    parts.append(txt(368, 424, "选择端", size=14.5, fill=MUTED))
    # Q -> NOT -> D feedback loop
    parts.append(wire("M356 436V522H300", BLUE, 2.2))
    parts.append('  <path d="M300 504L300 540L266 522Z" fill="#FFFFFF" stroke="'
                 + NAVY + '" stroke-width="2.0" stroke-linejoin="round"/>\n')
    parts.append(f'  <circle cx="260" cy="522" r="6" fill="#FFFFFF" stroke="{NAVY}" stroke-width="2.0"/>\n')
    parts.append(wire("M254 522H90V436H110", BLUE, 2.2, "arrow-blue"))
    parts.append(txt(120, 512, "取反", size=15, fill=MUTED))

    parts.append(panel(430, 388, 220, 96, fill="#FFFFFF", stroke=BLUE, sw=1.8, rx=12))
    parts.append(txt(540, 416, "地址二选一", size=18, fill=BLUE_TEXT, weight="700",
                     anchor="middle"))
    parts.append(txt(540, 444, "0 → 选 PC", size=16, fill=NAVY, anchor="middle"))
    parts.append(txt(540, 470, "1 → 选 IR 低 8 位", size=16, fill=NAVY, anchor="middle"))

    parts.append(panel(720, 382, 420, 150, fill=BLUE_BG_SOFT, stroke=BLUE_BORDER, sw=1.6, rx=14))
    parts.append(txt(742, 412, "Q = 0：取指", size=18, fill=BLUE_TEXT, weight="700"))
    parts.append(txt(742, 446, "选择器选 PC", size=17, fill=NAVY))
    parts.append(txt(742, 474, "D 接 Q 的反相，得到 1", size=17, fill=NAVY))
    parts.append(txt(742, 502, "等下一个上升沿，变成 Q = 1", size=17, fill=NAVY))

    parts.append(panel(1160, 382, 434, 150, fill=GREEN_BG_SOFT, stroke=GREEN_BORDER, sw=1.6, rx=14))
    parts.append(txt(1182, 412, "Q = 1：执行", size=18, fill=GREEN, weight="700"))
    parts.append(txt(1182, 446, "选择器选 IR 低 8 位", size=17, fill=NAVY))
    parts.append(txt(1182, 474, "D 接 Q 的反相，得到 0", size=17, fill=NAVY))
    parts.append(txt(1182, 502, "等下一个上升沿，变回 Q = 0", size=17, fill=NAVY))

    # 下带：三个编号，一位装不下
    parts.append(panel(54, 566, 1564, 224, fill="#FFFFFF", stroke=LINE_DIV, sw=1.6, rx=18))
    parts.append(txt(80, 600, "碰上 HALT：三个编号，一位装不下", size=20,
                     fill=NAVY, weight="700"))
    parts.append(panel(80, 618, 380, 150, fill=ORANGE_BG, stroke=ORANGE, sw=1.6, rx=14))
    parts.append(txt(102, 650, "停机停不下来", size=18, fill=ORANGE_TEXT, weight="700"))
    parts.append(txt(102, 684, "执行完 HALT，下一拍又翻回取指", size=17, fill=NAVY))
    parts.append(txt(102, 714, "时钟还在走，机器就停不下来", size=17, fill=NAVY))
    parts.append(txt(102, 744, "一位只有 0、1，装不下 3 个编号", size=17, fill=ORANGE_TEXT,
                     weight="700"))
    parts.append(wire("M460 693H520", ORANGE, 2.8, "arrow-orange"))
    parts.append(panel(520, 618, 440, 150, fill=BLUE_BG_SOFT, stroke=BLUE_BORDER, sw=1.6, rx=14))
    parts.append(txt(542, 650, "添上第二只触发器", size=18, fill=BLUE_TEXT, weight="700"))
    parts.append(txt(542, 684, "一只存低位、一只存高位，合起来 2 位", size=17, fill=NAVY))
    parts.append(txt(542, 714, "四种组合：00 取指 / 01 执行 /", size=17, fill=NAVY))
    parts.append(txt(542, 744, "10 停机 / 11 空着 —— 这就是状态寄存器", size=17, fill=NAVY))

    parts.append(panel(990, 618, 604, 150, fill="#FFFFFF", stroke=BLUE_BORDER, sw=1.6, rx=14))
    parts.append(txt(1012, 650, "两只触发器并排 = 状态寄存器", size=18, fill=BLUE_TEXT, weight="700"))
    parts.append(panel(1020, 668, 150, 64, fill=BLUE_BG_SOFT, stroke=BLUE_BORDER, sw=1.5, rx=10))
    parts.append(txt(1095, 694, "低位触发器", size=16, fill=BLUE_TEXT, weight="700", anchor="middle"))
    parts.append(txt(1095, 720, "Q₀", size=16, fill=NAVY, cls="mono", anchor="middle"))
    parts.append(panel(1210, 668, 150, 64, fill=BLUE_BG_SOFT, stroke=BLUE_BORDER, sw=1.5, rx=10))
    parts.append(txt(1285, 694, "高位触发器", size=16, fill=BLUE_TEXT, weight="700", anchor="middle"))
    parts.append(txt(1285, 720, "Q₁", size=16, fill=NAVY, cls="mono", anchor="middle"))
    parts.append(txt(1392, 698, "→ 2 位编号", size=18, fill=BLUE_TEXT, weight="700"))
    parts.append(txt(1392, 726, "共 4 种组合", size=16, fill=MUTED))

    return finish(parts, "同样的 PC 和 IR，该拨哪一路取决于上一步；两只触发器并排成状态寄存器，才装得下取指、执行、停机。")


# ---------------------------------------------------------------------------
# 图 3：状态译码器与下一状态逻辑（谁来换掉这两位）
# ---------------------------------------------------------------------------

def build_fig3_next_state() -> str:
    parts = [svg_open(
        "谁来换掉这两位：状态译码与下一状态逻辑",
        "状态寄存器两位 Q1 Q0 送进状态译码器，译出正在取指、正在执行、停机三根线。下一状态逻辑：低位 D 直接接正在取指；高位 D 由（正在执行 与 HALT）再或上停机得到。状态表：00 取指到 01 执行；01 执行非 HALT 回 00，执行 HALT 到 10；10 停机保持 10；11 空着。两只触发器与 IR、PC 共用时钟。",
    )]
    parts.append(header_block(
        "谁来换掉这两位：状态译码与下一状态逻辑",
        "状态寄存器两位送译码器，译出正在取指、正在执行、停机；低位 D 接「正在取指」，高位 D 接（正在执行 ∧ HALT）∨ 停机。",
    ))

    parts.append(panel(54, 152, 1126, 638, fill="#FFFFFF", stroke=LINE_DIV, sw=1.6, rx=18))
    parts.append(txt(80, 190, "状态寄存器、状态译码器与下一状态逻辑", size=21,
                     fill=NAVY, weight="700"))

    # 状态寄存器（蓝框里只留两只触发器和各自的 CLK 标记，其余线都走框外）
    parts.append(panel(120, 210, 420, 190, fill=BLUE_BG_SOFT, stroke=BLUE, sw=2.0, rx=16))
    parts.append(txt(142, 242, "状态寄存器（2 只触发器）", size=18, fill=BLUE_TEXT, weight="700"))
    parts.append(flip_flop(144, 268, 150, 88, "高位触发器", color=BLUE, fill="#FFFFFF", size=15))
    parts.append(flip_flop(356, 268, 150, 88, "低位触发器", color=BLUE, fill="#FFFFFF", size=15))
    parts.append(txt(219, 384, "CLK", size=14, fill=BLUE, weight="700", cls="mono", anchor="middle"))
    parts.append(txt(431, 384, "CLK", size=14, fill=BLUE, weight="700", cls="mono", anchor="middle"))
    parts.append(txt(142, 424, "CLK 与 IR、PC 共用", size=13.5, fill=MUTED))
    # 反馈进 D 的线：低位 D 从胶囊左沿走一小段，在 x=340 直接向上进低位触发器
    parts.append(wire("M380 738H340V312H356", BLUE, 2.6, "arrow-blue"))
    # 高位 D 沿左侧上行进高位触发器，在 x=340 处用跨线桥跨过低位反馈竖线
    parts.append(wire("M380 660H348A8 8 0 0 0 332 660H76V312H144", BLUE, 2.6, "arrow-blue"))
    # Q 输出到状态译码器：Q1 在 y=438 处同样用跨线桥跨过低位反馈竖线
    parts.append(wire("M294 312H310V438", BLUE, 2.6))
    parts.append(hline_hops(310, 580, 438, [(340, 312, 738)], stroke=BLUE, sw=2.6,
                            marker="arrow-blue"))
    parts.append(wire("M506 312H580", BLUE, 2.6, "arrow-blue"))

    # 状态译码器
    parts.append(panel(580, 210, 280, 270, fill=BLUE_BG_SOFT, stroke=BLUE_BORDER, sw=1.8, rx=16))
    parts.append(txt(602, 242, "状态译码器", size=18, fill=BLUE_TEXT, weight="700"))
    parts.append(txt(602, 266, "按 2 位编号选一根线", size=14.5, fill=MUTED))
    parts.append(txt(566, 306, "Q₀", size=14, fill=MUTED, cls="mono", anchor="end"))
    parts.append(txt(566, 432, "Q₁", size=14, fill=MUTED, cls="mono", anchor="end"))
    rows = [
        ("00  正在取指", BLUE_TEXT, "700"),
        ("01  正在执行", BLUE_TEXT, "700"),
        ("10  停机", ORANGE_TEXT, "700"),
        ("11  空着", MUTED, "400"),
    ]
    for i, (s, col, wt) in enumerate(rows):
        parts.append(txt(602, 310 + i * 36, s, size=16, fill=col, weight=wt))
    parts.append(wire("M860 260H890", BLUE, 2.6, "arrow-blue"))
    parts.append(wire("M860 330H890", BLUE, 2.6, "arrow-blue"))
    parts.append(wire("M860 400H890", ORANGE, 2.6, "arrow-orange"))

    # 译码输出（右侧三根步骤线）
    parts.append(pill(890, 237, 190, 46, "正在取指", fill=BLUE_BG, stroke=BLUE,
                      fg=BLUE_TEXT, size=17))
    parts.append(pill(890, 307, 190, 46, "正在执行", fill=BLUE_BG, stroke=BLUE,
                      fg=BLUE_TEXT, size=17))
    parts.append(pill(890, 377, 190, 46, "停机", fill=ORANGE_BG, stroke=ORANGE,
                      fg=ORANGE_TEXT, size=17))

    # 下一状态逻辑（不套外框，直接画在底板上）
    parts.append(txt(140, 500, "下一状态逻辑", size=19, fill=BLUE_TEXT, weight="700"))
    parts.append(txt(140, 524, "下一个上升沿写入什么", size=15, fill=MUTED))

    # 三根步骤线直接从状态译码器接过来（正在执行在 x=1115 和 x=1000 两处跨过竖线，用跨线桥）
    parts.append(wire("M1080 260H1165V738H650", BLUE, 2.6, "arrow-blue"))
    parts.append(wire("M1080 330H1140V584H1123A8 8 0 0 0 1107 584H1008A8 8 0 0 0 992 584H930",
                      BLUE, 2.6, "arrow-blue"))
    parts.append(wire("M1080 400H1115V680H760", ORANGE, 2.6, "arrow-orange"))

    # 低位 D = 正在取指
    parts.append(panel(380, 708, 270, 60, fill=BLUE_BG_SOFT, stroke=BLUE_BORDER, sw=1.8, rx=12))
    parts.append(txt(515, 732, "低位 D", size=17, fill=BLUE_TEXT, weight="700", anchor="middle"))
    parts.append(txt(515, 754, "= 正在取指", size=15, fill=NAVY, anchor="middle"))

    # 高位 D = (正在执行 ∧ HALT) ∨ 停机
    parts.append(and_gate_left(930, 602, w=90, h=72))
    parts.append(or_gate_left(760, 660, w=90, h=80))
    parts.append(panel(380, 628, 270, 64, fill=ORANGE_BG, stroke=ORANGE, sw=1.8, rx=12))
    parts.append(txt(515, 654, "高位 D", size=17, fill=ORANGE_TEXT, weight="700", anchor="middle"))
    parts.append(txt(515, 678, "=（正在执行 ∧ HALT）∨ 停机", size=14, fill=NAVY, anchor="middle"))
    parts.append(wire("M840 602H805V640H760", ORANGE, 2.6, "arrow-orange"))
    parts.append(wire("M670 660H650", ORANGE, 2.6, "arrow-orange"))

    # HALT 的输出端：操作码译码器认出 1111 后输出 HALT = 1
    parts.append(panel(890, 458, 210, 96, fill=GREEN_BG_SOFT, stroke=GREEN_BORDER, sw=1.6, rx=12))
    parts.append(txt(910, 486, "操作码译码器", size=16, fill=GREEN, weight="700"))
    parts.append(txt(910, 514, "IR 高 4 位 = 1111", size=14, fill=NAVY))
    parts.append(txt(910, 540, "输出 HALT = 1", size=14, fill=GREEN, weight="700"))
    parts.append(wire("M1000 554V620H930", GREEN, 2.6, "arrow-green"))
    parts.append(txt(680, 778, "HALT 由操作码译码器认出 1111 得到；三根步骤线来自状态译码器", size=14, fill=MUTED))

    # 右栏：状态表与说明
    parts.append(panel(1206, 152, 412, 638, fill="#FFFFFF", stroke=LINE_DIV, sw=1.6, rx=18))
    parts.append(txt(1230, 192, "状态表：下一个上升沿写什么", size=19, fill=NAVY, weight="700"))
    parts.append(panel(1230, 210, 364, 36, fill=BLUE_BG_SOFT, stroke=BLUE_BORDER, sw=1.3, rx=8))
    parts.append(txt(1244, 234, "当前状态", size=16, fill=BLUE_TEXT, weight="700"))
    parts.append(txt(1352, 234, "看什么", size=16, fill=BLUE_TEXT, weight="700"))
    parts.append(txt(1500, 234, "下一状态", size=16, fill=BLUE_TEXT, weight="700"))
    table_rows = [
        ("00 取指", "取回哪条都一样", "01 执行", False),
        ("01 执行", "不是 HALT", "00 取指", False),
        ("01 执行", "HALT", "10 停机", True),
        ("10 停机", "时钟继续走", "10 停机", True),
    ]
    for i, (cur, cond, nxt, hot) in enumerate(table_rows):
        y = 254 + i * 44
        fill = ORANGE_BG if hot else ("#FFFFFF" if i % 2 == 0 else "#FCFDFF")
        parts.append(panel(1230, y, 364, 40, fill=fill, stroke=LINE_DIV, sw=1.0, rx=7))
        parts.append(txt(1244, y + 26, cur, size=15, fill=ORANGE_TEXT if hot else NAVY,
                         weight="700" if hot else "400"))
        cond_col = GREEN if cond == "HALT" else NAVY
        cond_wt = "700" if cond == "HALT" else "400"
        parts.append(txt(1352, y + 26, cond, size=15, fill=cond_col, weight=cond_wt))
        parts.append(txt(1500, y + 26, nxt, size=15, fill=ORANGE_TEXT if hot else BLUE_TEXT,
                         weight="700"))
    parts.append(txt(1230, 460, "11 暂时空着；状态从 00 开始", size=15, fill=MUTED))

    parts.append(panel(1230, 484, 364, 282, fill=BLUE_BG_SOFT, stroke=BLUE_BORDER, sw=1.6, rx=14))
    parts.append(txt(1252, 518, "为什么这样接", size=18, fill=BLUE_TEXT, weight="700"))
    parts.append(txt(1252, 554, "低位：只有第一行是 1", size=17, fill=NAVY))
    parts.append(txt(1252, 582, "→ 直接接「正在取指」", size=17, fill=BLUE_TEXT, weight="700"))
    parts.append(txt(1252, 620, "高位：最后两行是 1", size=17, fill=NAVY))
    parts.append(txt(1252, 648, "→（正在执行 ∧ HALT）∨ 停机", size=17, fill=ORANGE_TEXT, weight="700"))
    parts.append(txt(1252, 686, "上升沿一到，两位一起换", size=17, fill=NAVY))
    parts.append(txt(1252, 714, "两只触发器与 IR、PC 共用时钟", size=17, fill=NAVY))

    return finish(parts, "两位状态送译码器译出三根步骤线：低位接「正在取指」，高位接（正在执行 ∧ HALT）∨ 停机。")


# ---------------------------------------------------------------------------
# 图 4：控制器 CU 盒子与内部结构（本章核心图）
# ---------------------------------------------------------------------------

def build_fig4_cu_box() -> str:
    parts = [svg_open(
        "控制器 CU：把拨开关的手装进盒子",
        "把刚接好的状态机、操作码译码器和产生控制信号的门电路装在一起，就是控制器 CU（Control Unit）。盒内三块：① 步骤状态机，由状态寄存器和状态译码器认出正在取指、正在执行、停机；② 操作码译码器，把 IR 高 4 位译成 0001 LOAD A 等操作码线，认出读到 A；③ 控制信号形成，例如正在执行与 0001 相与得到 A 的写使能 WE_A，JZ 再与零标志 Z 相与。② 译出的 HALT 线通过绿色连线送回 ① 的下一状态逻辑。外部输入为时钟 CLK、IR 高 4 位与零标志 Z；右侧接出地址选择线、PC 加 1 或跳转、各寄存器写使能、ALU 选择与存储器写使能 W。",
    )]
    parts.append(header_block(
        "控制器 CU：把拨开关的手装进盒子",
        "状态机、操作码译码器和控制信号门电路装进一个盒子，合起来就是控制器（CU，Control Unit）。",
    ))

    # ---- 控制器大盒子 ----
    parts.append(panel(360, 152, 820, 638, fill=BLUE_BG_SOFT, stroke=BLUE, sw=2.4, rx=20))
    parts.append(txt(390, 192, "控制器（CU，Control Unit）", size=26, fill=NAVY, weight="700"))
    parts.append(txt(390, 220, "看步骤 + 看操作码（+ 看标志）→ 发出控制线", size=17, fill=MUTED))

    # ① 步骤状态机
    parts.append(panel(390, 252, 360, 220, fill="#FFFFFF", stroke=BLUE_BORDER, sw=1.8, rx=14))
    parts.append(txt(412, 280, "① 步骤状态机", size=18, fill=BLUE_TEXT, weight="700"))
    parts.append(txt(412, 300, "状态寄存器 + 状态译码", size=14.5, fill=MUTED))
    parts.append(panel(412, 310, 150, 52, fill=BLUE_BG_SOFT, stroke=BLUE_BORDER, sw=1.4, rx=8))
    parts.append(txt(487, 334, "状态寄存器", size=15, fill=BLUE_TEXT, weight="700", anchor="middle"))
    parts.append(txt(487, 354, "2 只触发器", size=14, fill=NAVY, anchor="middle"))
    parts.append(wire("M562 336H584", BLUE, 2.2, "arrow-blue"))
    parts.append(panel(584, 310, 142, 52, fill=BLUE_BG, stroke=BLUE, sw=1.5, rx=8))
    parts.append(txt(655, 334, "状态译码器", size=15, fill=BLUE_TEXT, weight="700", anchor="middle"))
    parts.append(txt(655, 354, "选出步骤线", size=14, fill=NAVY, anchor="middle"))
    parts.append(wire("M655 362V372", BLUE, 2.2))
    parts.append(wire("M460 372H672", BLUE, 2.0))
    parts.append(wire("M460 372V384", BLUE, 2.2, "arrow-blue"))
    parts.append(wire("M566 372V384", BLUE, 2.2, "arrow-blue"))
    parts.append(wire("M672 372V384", ORANGE, 2.2, "arrow-orange"))
    parts.append(pill(412, 384, 96, 36, "正在取指", fill=BLUE_BG_SOFT, stroke=BLUE_BORDER,
                      fg=BLUE_TEXT, size=15))
    parts.append(pill(518, 384, 96, 36, "正在执行", fill=BLUE_BG, stroke=BLUE,
                      fg=BLUE_TEXT, size=15))
    parts.append(pill(624, 384, 96, 36, "停机", fill=ORANGE_BG, stroke=ORANGE,
                      fg=ORANGE_TEXT, size=15))
    parts.append(txt(412, 440, "下一状态：低位←正在取指", size=14, fill=NAVY))
    parts.append(txt(412, 458, "高位←(正在执行∧HALT)∨停机", size=14, fill=MUTED))

    # ② 操作码译码器
    parts.append(panel(786, 252, 364, 220, fill="#FFFFFF", stroke=GREEN_BORDER, sw=1.8, rx=14))
    parts.append(txt(808, 280, "② 操作码译码器（组合逻辑）", size=18, fill=GREEN, weight="700"))
    parts.append(txt(808, 304, "IR 高 4 位进来，译成一根根操作码线", size=15, fill=MUTED))
    opcodes_l = ["0001  LOAD A", "0010  LOAD B", "0011  ADD", "0100  STORE"]
    opcodes_r = ["0101  JMP", "0110  JZ", "1111  HALT", "……  留空位"]
    for i in range(4):
        y = 332 + i * 26
        hot = i == 0
        parts.append(txt(808, y, opcodes_l[i], size=16, fill=GREEN if hot else NAVY,
                         cls="mono", weight="700" if hot else "400"))
        halt = "HALT" in opcodes_r[i]
        parts.append(txt(980, y, opcodes_r[i], size=16, fill=GREEN if halt else NAVY,
                         cls="mono", weight="700" if halt else "400"))
    parts.append(txt(808, 448, "同一时刻只有一根线为 1；HALT 送回 ①", size=14, fill=MUTED))

    # ③ 控制信号形成
    parts.append(panel(390, 498, 760, 268, fill="#FFFFFF", stroke=ORANGE, sw=1.8, rx=14))
    parts.append(txt(412, 530, "③ 控制信号形成（步骤 × 操作码，JZ 再与 Z）",
                     size=18, fill=ORANGE_TEXT, weight="700"))
    parts.append(panel(412, 546, 224, 78, fill=BLUE_BG_SOFT, stroke=BLUE_BORDER, sw=1.4, rx=10))
    parts.append(txt(430, 572, "地址与 PC", size=16, fill=BLUE_TEXT, weight="700"))
    parts.append(txt(430, 596, "选 PC / IR 低 8 位", size=15, fill=NAVY))
    parts.append(txt(430, 616, "PC 加 1 或跳转", size=15, fill=NAVY))
    parts.append(panel(652, 546, 224, 78, fill=GREEN_BG_SOFT, stroke=GREEN_BORDER, sw=1.4, rx=10))
    parts.append(txt(670, 572, "寄存器写使能", size=16, fill=GREEN, weight="700"))
    parts.append(txt(670, 596, "IR 写使能、WE_A", size=14.5, fill=NAVY))
    parts.append(txt(670, 616, "WE_B、WE_R", size=14.5, fill=NAVY, cls="mono"))
    parts.append(panel(892, 546, 236, 78, fill=ORANGE_BG, stroke=ORANGE, sw=1.4, rx=10))
    parts.append(txt(910, 572, "运算与存储", size=16, fill=ORANGE_TEXT, weight="700"))
    parts.append(txt(910, 596, "ALU 运算选择", size=15, fill=NAVY))
    parts.append(txt(910, 616, "存储器写使能 W", size=15, fill=NAVY))
    # 例：正在执行 ∧ 0001 -> WE_A（小与门）
    parts.append(panel(412, 642, 716, 106, fill=ORANGE_BG_DEEP, stroke=ORANGE, sw=1.5, rx=10))
    parts.append(pill(428, 656, 120, 34, "正在执行", fill=BLUE_BG, stroke=BLUE,
                      fg=BLUE_TEXT, size=16))
    parts.append(pill(428, 693, 160, 34, "0001（读到 A）", fill=GREEN_BG, stroke=GREEN,
                      fg=GREEN, size=15))
    parts.append(wire("M548 673H572V678H600", BLUE, 2.4, "arrow-blue"))
    parts.append(wire("M588 710H600", GREEN, 2.4, "arrow-green"))
    parts.append(and_gate_right(600, 694, w=64, h=64))
    parts.append(wire("M664 694H690", ORANGE, 2.4, "arrow-orange"))
    parts.append(pill(690, 677, 150, 34, "打开 WE_A", fill="#FFFFFF", stroke=ORANGE,
                      fg=ORANGE_TEXT, size=16))
    parts.append(txt(862, 690, "步骤 ∧ 操作码", size=17, fill=NAVY, weight="700"))
    parts.append(txt(862, 716, "JZ 再 ∧ 零标志 Z", size=15, fill=MUTED))

    # 盒子内部连接：① → ③，② → ③，② 的 HALT 线 → ①
    parts.append(wire("M570 472V498", BLUE, 2.6, "arrow-blue"))
    parts.append(wire("M968 472V498", GREEN, 2.6, "arrow-green"))
    parts.append(wire("M980 418V430H750", GREEN, 2.6, "arrow-green"))
    parts.append(txt(768, 422, "HALT", size=12.5, fill=GREEN, weight="700", anchor="middle"))

    # ---- 左侧输入 ----
    parts.append(info_card(
        54, 252, 256, 88, "时钟 CLK",
        ["给状态寄存器统一的节拍"],
        accent=BLUE, fill=BLUE_BG_SOFT, size=16, title_size=19,
    ))
    parts.append(info_card(
        54, 368, 256, 88, "IR 高 4 位",
        ["把当前操作码送进译码器"],
        accent=GREEN, fill=GREEN_BG_SOFT, size=16, title_size=19,
    ))
    parts.append(info_card(
        54, 484, 256, 88, "零标志 Z",
        ["条件跳转 JZ 时一起判断"],
        accent=ORANGE, fill=ORANGE_BG, size=16, title_size=19,
    ))
    parts.append(info_card(
        54, 598, 256, 192, "状态寄存器",
        ["2 只触发器记 2 位编号",
         "00 取指、01 执行、10 停机",
         "11 暂时空着"],
        accent=BLUE, fill="#FFFFFF", size=16, title_size=18,
    ))
    parts.append(wire("M310 296H390", NAVY, 2.4, "arrow-navy"))
    parts.append(wire("M310 412H374V236H968V252", GREEN, 2.6, "arrow-green"))
    parts.append(wire("M310 528H382V620H390", ORANGE, 2.6, "arrow-orange"))

    # ---- 右侧：控制线去往哪里 ----
    parts.append(panel(1206, 152, 412, 638, fill="#FFFFFF", stroke=LINE_DIV, sw=1.6, rx=18))
    parts.append(txt(1230, 192, "控制线从盒子右侧接出去", size=21, fill=NAVY, weight="700"))
    parts.append(txt(1230, 224, "它们决定哪路线接通、哪个部件写入", size=17, fill=MUTED))
    rows = [
        ("地址二选一", "选 PC 还是 IR 低 8 位", BLUE, BLUE_BG_SOFT, BLUE_BORDER),
        ("PC", "取指加 1；跳转时改写", BLUE, BLUE_BG_SOFT, BLUE_BORDER),
        ("IR、A、B、R", "各自的写使能", GREEN, GREEN_BG_SOFT, GREEN_BORDER),
        ("ALU", "选加法等运算", ORANGE, ORANGE_BG, ORANGE),
        ("存储器", "写使能 W（STORE 时打开）", ORANGE, ORANGE_BG, ORANGE),
    ]
    for i, (head, desc, fg, fill, stroke) in enumerate(rows):
        y = 252 + i * 80
        parts.append(panel(1230, y, 364, 66, fill=fill, stroke=stroke, sw=1.4, rx=10))
        parts.append(txt(1250, y + 27, head, size=18, fill=fg, weight="700"))
        parts.append(txt(1250, y + 52, desc, size=16, fill=NAVY))
    parts.append(panel(1230, 660, 364, 104, fill=BLUE_BG_SOFT, stroke=BLUE_BORDER, sw=1.4, rx=10))
    parts.append(txt(1250, 694, "WE = Write Enable（写使能）", size=16,
                     fill=BLUE_TEXT, weight="700"))
    parts.append(txt(1250, 726, "每条线只在允许的那一拍、", size=17, fill=NAVY))
    parts.append(txt(1250, 750, "那条指令下才接通。", size=17, fill=NAVY))
    parts.append(wire("M1150 630H1206", ORANGE, 2.8, "arrow-orange"))

    return finish(parts, "控制器把步骤状态机、操作码译码与控制信号形成装进一个盒子：认出当前步骤与操作码，再决定哪根线接通。")


# ---------------------------------------------------------------------------
# 图 5：存储器写使能 W 的与门接法（STORE [22], R）
# ---------------------------------------------------------------------------

def build_fig5_store_w() -> str:
    parts = [svg_open(
        "再给存储器接写使能：0100 与「正在执行」相与",
        "沿用上一章的程序：地址 3 是 STORE [22], R（0100 00010110），地址 4 是 HALT，R 里已经是 8。IR 高 4 位 0100 送进操作码译码器，绿色那根代表 0100 的线输出 1；步骤状态机当前编号是 01 正在执行，蓝色那根线也输出 1。两路接到与门上，出口接存储器总写使能 W（Write Enable，写使能），上升沿一到就把 8 写进第 22 格。",
    )]
    parts.append(header_block(
        "再给存储器接写使能：0100 与「正在执行」相与",
        "沿用上一章的程序：地址 3 是 STORE [22], R，地址 4 是 HALT；R 里已经是 8，W 打开后把 8 写进第 22 格。",
    ))

    parts.append(panel(54, 152, 1126, 638, fill="#FFFFFF", stroke=LINE_DIV, sw=1.6, rx=18))
    parts.append(txt(80, 190, "存储器写使能 W 的接法（以 STORE [22], R 为例）",
                     size=21, fill=NAVY, weight="700"))

    # 上路：操作码译码（绿色线）
    parts.append(panel(80, 222, 300, 130, fill=BLUE_BG_SOFT, stroke=BLUE_BORDER, sw=1.6, rx=12))
    parts.append(txt(100, 252, "指令寄存器 IR（12 位）", size=17, fill=BLUE_TEXT, weight="700"))
    parts.append(bit_row(100, 298, "010000010110",
                         w=19, h=30, pitch=21, gap=8,
                         styles=["blue"] * 4 + ["green"] * 8, size=13))
    parts.append(txt(100, 336, "高 4 位 0100 = STORE，低 8 位 22", size=15, fill=MUTED))
    parts.append(wire("M380 287H420", BLUE, 2.8, "arrow-blue"))
    parts.append(panel(420, 222, 240, 130, fill=BLUE_BG, stroke=BLUE, sw=1.8, rx=12))
    parts.append(txt(540, 258, "操作码译码器", size=19, fill=BLUE_TEXT, weight="700",
                     anchor="middle"))
    parts.append(txt(540, 292, "取出代表 0100", size=16, fill=NAVY, anchor="middle"))
    parts.append(txt(540, 320, "的那根线", size=16, fill=NAVY, anchor="middle"))
    parts.append(wire("M660 287H690", GREEN, 2.8, "arrow-green"))
    parts.append(pill(690, 244, 180, 86, "0100（STORE）= 1",
                      fill=GREEN_BG, stroke=GREEN, fg=GREEN, size=17))

    # 下路：步骤状态机（蓝色线）
    parts.append(panel(80, 418, 300, 114, fill=BLUE_BG_SOFT, stroke=BLUE, sw=1.8, rx=12))
    parts.append(txt(100, 450, "步骤状态机（状态寄存器）", size=17, fill=BLUE_TEXT, weight="700"))
    parts.append(txt(100, 482, "当前编号：01（执行）", size=18, fill=NAVY, weight="700"))
    parts.append(txt(100, 512, "00 取指 / 01 执行 / 10 停机", size=14, fill=MUTED))
    parts.append(wire("M380 475H690", BLUE, 2.8, "arrow-blue"))
    parts.append(pill(690, 430, 180, 86, "正在执行 = 1",
                      fill=BLUE_BG, stroke=BLUE, fg=BLUE_TEXT, size=19))

    # 与门与输出
    parts.append(wire("M870 287H895V352H920", GREEN, 2.8, "arrow-green"))
    parts.append(wire("M870 473H895V408H920", BLUE, 2.8, "arrow-blue"))
    parts.append(and_gate_right(920, 380, w=96, h=96))
    parts.append(wire("M1014 380H1050", ORANGE, 2.8, "arrow-orange"))
    parts.append(pill(1050, 340, 110, 80, "W = 1",
                      fill=ORANGE_BG_DEEP, stroke=ORANGE, fg=ORANGE_TEXT,
                      size=24, cls="mono"))
    parts.append(wire("M1105 420V578", ORANGE, 2.8, "arrow-orange"))
    parts.append(panel(876, 578, 278, 126, fill=ORANGE_BG, stroke=ORANGE, sw=1.8, rx=12))
    parts.append(txt(896, 612, "存储器写使能端 W", size=18, fill=ORANGE_TEXT, weight="700"))
    parts.append(txt(896, 644, "Write Enable，写使能", size=16, fill=MUTED))
    parts.append(txt(896, 676, "把 R 里的 8 写进 [22]", size=16, fill=NAVY))

    # 左下：公式与其余控制线
    parts.append(panel(80, 578, 752, 126, fill=BLUE_BG_SOFT, stroke=BLUE_BORDER, sw=1.5, rx=12))
    parts.append(txt(102, 612, "W = 0100（STORE 译码线） ∧ 正在执行", size=20,
                     fill=BLUE_TEXT, weight="700"))
    parts.append(txt(102, 648, "照这个办法把其余控制线也接好：地址选择、IR 写使能、WE_A、WE_B、",
                     size=17, fill=NAVY))
    parts.append(txt(102, 676, "WE_R、ALU 选择、PC 加 1 或跳转写入……", size=17, fill=NAVY))

    # 右栏说明卡
    parts.append(info_card(
        1206, 152, 412, 262, "与门的两路输入",
        ["绿色一路来自操作码译码：认出 0100",
         "蓝色一路来自状态机：编号 01 正在执行",
         "两路都为 1，输出才打开 W",
         "步骤编号由状态寄存器记住"],
        accent=ORANGE, fill=ORANGE_BG, size=17, title_size=21,
    ))
    parts.append(info_card(
        1206, 434, 412, 356, "控制线都从盒子里来",
        ["地址二选一的选择线、各寄存器的",
         "写使能、ALU 的选择、存储器的 W，",
         "本质都是「步骤 × 指令」的组合。",
         "",
         "下一章找一条不用读写存储器的指令，",
         "看控制器怎样让 R 收下这个 8。"],
        accent=BLUE, fill=BLUE_BG_SOFT, size=17, title_size=21,
    ))

    return finish(parts, "写使能 W 由「0100 译码线」与「正在执行」相与产生；每条控制线都要同时看步骤和当前指令。")


def main() -> None:
    figures = [
        ("指令寄存器IR与地址二选一.svg", build_fig1_ir_mux()),
        ("从一只触发器到两只触发器.svg", build_fig2_step_register()),
        ("状态寄存器与下一状态逻辑.svg", build_fig3_next_state()),
        ("控制器CU的内部结构.svg", build_fig4_cu_box()),
        ("STORE写使能的与门接法.svg", build_fig5_store_w()),
    ]
    for name, content in figures:
        path = HERE / name
        path.write_text(content, encoding="utf-8")
        print("SVG:", path)


if __name__ == "__main__":
    main()
