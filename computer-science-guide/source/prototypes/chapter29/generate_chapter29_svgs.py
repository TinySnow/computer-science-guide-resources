#!/usr/bin/env python3
"""Generate the SVG prototypes for Chapter 29 (程序与程序计数器).

Visual baseline: chapter02/从需求到计算机构成.png (overall aesthetic)
and chapter02/冯·诺依曼体系结构信息图.png (bottom key-point bar).
Shared palette, markers and helpers come from chapter26/generate_chapter26_svgs.py
and chapter28/generate_chapter28_svgs.py.

Chapter-wide semantic colours:
  blue   : PC, instruction fetch, +1 sequential advance
  green  : data address / execution / loop continuation
  orange : jump, PC overwrite, conditional check
  navy   : neutral structure and text

Teaching constraints:
  - Extra emphasis on jumps: fetch-time PC+1 vs execute-time PC overwrite,
    and the fact that the next fetch uses the PC left behind by execution.
  - No spoiler of 思考题 1 (8-bit / two-cell instruction length) or
    思考题 2 (the 0+0 traversal) in any figure.
  - Bit order: high 4-bit opcode on the left, low 8-bit operand on the right.
"""

from __future__ import annotations

import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "chapter26"))
sys.path.insert(0, str(HERE.parent / "chapter28"))
from generate_chapter26_svgs import (  # noqa: E402
    BLUE, BLUE_BG, BLUE_BG_SOFT, BLUE_BORDER, BLUE_TEXT, GREEN, GREEN_BG,
    GREEN_BG_SOFT, GREEN_BORDER, LINE_DIV, MUTED, NAVY, ORANGE, ORANGE_BG,
    ORANGE_BG_DEEP, ORANGE_TEXT, header_block, keypoint_bar, pill, svg_open,
)
from generate_chapter28_svgs import (  # noqa: E402
    finish, info_card, panel, txt, wire,
)


def badge(cx: float, cy: float, n: str, color: str) -> str:
    return (
        f'  <circle cx="{cx:.1f}" cy="{cy:.1f}" r="17" fill="{color}"/>\n'
        + txt(cx, cy + 7, n, size=20, fill="#FFFFFF", weight="700",
              cls="cn", anchor="middle")
    )


# ---------------------------------------------------------------------------
# 图 1：PC 保存下一次取指的地址（含 0~4 程序表）
# ---------------------------------------------------------------------------

def build_fig1_pc_sequential() -> str:
    parts = [svg_open(
        "PC 保存下一次取指的地址",
        "8 位程序计数器 PC 专记下次取指的地址。取指时 PC 指向地址 0，读回 LOAD A,[20] 后 PC 加 1 变成 1；执行时另访地址 20 读出 3 送进 A，PC 保持 1 不动。地址 0~4 的五条指令依次执行，其中 1111 00000000 表示 HALT 停机。",
    )]
    parts.append(header_block(
        "PC 保存下一次取指的地址",
        "8 位程序计数器（PC，Program Counter）专记下次取指的地址；取完加 1，执行时另访数据地址不动它。",
    ))

    # 上半部：一个地址口，轮流接两处地址
    parts.append(panel(54, 152, 1066, 310, fill="#FFFFFF", stroke=LINE_DIV, sw=1.6, rx=18))
    parts.append(txt(80, 190, "一个地址口，轮流接两处地址", size=21, fill=NAVY, weight="700"))

    # 取指（蓝）来源
    parts.append(panel(80, 216, 240, 84, fill=BLUE_BG_SOFT, stroke=BLUE_BORDER, rx=12))
    parts.append(txt(100, 248, "取指：看 PC", size=19, fill=BLUE_TEXT, weight="700"))
    parts.append(txt(100, 282, "PC = 0", size=24, fill=BLUE_TEXT, weight="700", cls="mono"))
    parts.append(wire("M320 258H356V276H396", BLUE, 2.8, "arrow-blue"))

    # 执行（绿）来源
    parts.append(panel(80, 340, 240, 84, fill=GREEN_BG_SOFT, stroke=GREEN_BORDER, rx=12))
    parts.append(txt(100, 372, "执行：看指令低 8 位", size=18, fill=GREEN, weight="700"))
    parts.append(txt(100, 406, "地址 = 20", size=24, fill=GREEN, weight="700", cls="mono"))
    parts.append(wire("M320 382H356V358H396", GREEN, 2.8, "arrow-green"))

    # 共享地址口
    parts.append(panel(396, 258, 164, 118, fill="#FFFFFF", stroke=NAVY, sw=1.8, rx=14))
    parts.append(txt(478, 302, "同一个", size=19, fill=NAVY, weight="700", anchor="middle"))
    parts.append(txt(478, 334, "存储器地址口", size=19, fill=NAVY, weight="700", anchor="middle"))
    parts.append(txt(478, 362, "轮流送地址", size=16, fill=MUTED, anchor="middle"))
    parts.append(wire("M560 317H600", NAVY, 2.6, "arrow-navy"))

    # 存储器中两格
    parts.append(panel(600, 204, 270, 240, fill=GREEN_BG_SOFT, stroke=GREEN_BORDER, sw=1.6, rx=14))
    parts.append(txt(624, 238, "存储器（每格 12 位）", size=19, fill=GREEN, weight="700"))
    parts.append(panel(618, 254, 234, 70, fill="#FFFFFF", stroke=BLUE_BORDER, sw=1.6, rx=10))
    parts.append(txt(632, 280, "地址 0：0001 00010100", size=16, fill=BLUE_TEXT, weight="700", cls="mono"))
    parts.append(txt(632, 308, "LOAD A, [20]", size=17, fill=NAVY, cls="mono"))
    parts.append(panel(618, 340, 234, 76, fill="#FFFFFF", stroke=GREEN_BORDER, sw=1.6, rx=10))
    parts.append(txt(632, 368, "地址 20：0000 00000011", size=16, fill=GREEN, weight="700", cls="mono"))
    parts.append(txt(632, 396, "数值 3 → 送进 A", size=17, fill=NAVY))
    parts.append(wire("M870 289H902V258H924", BLUE, 2.8, "arrow-blue"))
    parts.append(wire("M870 378H902V382H924", GREEN, 2.8, "arrow-green"))

    # 取指/执行结果
    parts.append(panel(924, 216, 172, 84, fill=BLUE_BG, stroke=BLUE, sw=1.8, rx=12))
    parts.append(txt(1010, 248, "取回指令", size=19, fill=BLUE_TEXT, weight="700", anchor="middle"))
    parts.append(txt(1010, 282, "PC 加 1 → 1", size=18, fill=BLUE_TEXT, weight="700",
                     cls="mono", anchor="middle"))
    parts.append(panel(924, 340, 172, 84, fill=GREEN_BG, stroke=GREEN_BORDER, sw=1.8, rx=12))
    parts.append(txt(1010, 372, "读出 3 → A", size=19, fill=GREEN, weight="700", anchor="middle"))
    parts.append(txt(1010, 406, "PC 保持 1", size=18, fill=GREEN, weight="700", anchor="middle"))

    # 右侧概念卡
    parts.append(info_card(
        1146, 152, 472, 148, "程序计数器 PC",
        ["8 位寄存器，保存下一次取指的地址",
         "开机先拨成 0，取完一条就加 1"],
        accent=BLUE, fill=BLUE_BG_SOFT, size=18, title_size=21,
    ))
    parts.append(info_card(
        1146, 314, 472, 148, "为什么加 HALT",
        ["约定 1111 00000000 表示停机",
         "否则算完还会把后面的数当指令读"],
        accent=ORANGE, fill=ORANGE_BG, size=18, title_size=21,
    ))

    # 下半部：程序表
    parts.append(panel(54, 484, 1564, 306, fill="#FFFFFF", stroke=LINE_DIV, sw=1.6, rx=18))
    parts.append(txt(80, 522, "取指、取完加 1、执行时另访地址", size=22, fill=NAVY, weight="700"))
    parts.append(panel(80, 538, 1512, 44, fill=BLUE_BG_SOFT, stroke=BLUE_BORDER, sw=1.4, rx=10))
    parts.append(txt(104, 567, "取指用的地址", size=18, fill=BLUE_TEXT, weight="700"))
    parts.append(txt(300, 567, "取回来的指令（简记 / 12 位编码）", size=18, fill=BLUE_TEXT, weight="700"))
    parts.append(txt(820, 567, "取完后的 PC", size=18, fill=BLUE_TEXT, weight="700"))
    parts.append(txt(1100, 567, "执行时另访问的地址", size=18, fill=BLUE_TEXT, weight="700"))

    rows = [
        ("0", "LOAD A, [20]", "0001 00010100", "1", "读 20", False),
        ("1", "LOAD B, [21]", "0010 00010101", "2", "读 21", False),
        ("2", "ADD R, A, B", "0011 00000000", "3", "无", False),
        ("3", "STORE [22], R", "0100 00010110", "4", "写 22", False),
        ("4", "HALT", "1111 00000000", "5", "停止取指", True),
    ]
    y0, rh = 584, 39
    for i, (addr, asm, bits, pc, extra, is_halt) in enumerate(rows):
        y = y0 + i * rh
        fill = ORANGE_BG if is_halt else ("#FFFFFF" if i % 2 == 0 else "#FCFDFF")
        parts.append(panel(80, y, 1512, rh - 3, fill=fill, stroke=LINE_DIV, sw=1.0, rx=6))
        base = y + 26
        parts.append(txt(104, base, addr, size=19, fill=NAVY, weight="700", cls="mono"))
        parts.append(txt(300, base, asm, size=19, fill=ORANGE_TEXT if is_halt else NAVY,
                         weight="700" if is_halt else "400", cls="mono"))
        parts.append(txt(560, base, bits, size=17, fill=ORANGE_TEXT if is_halt else MUTED, cls="mono"))
        parts.append(txt(820, base, pc, size=20, fill=BLUE_TEXT, weight="700", cls="mono"))
        parts.append(txt(1100, base, extra, size=19,
                         fill=ORANGE_TEXT if is_halt else NAVY,
                         weight="700" if is_halt else "400"))

    return finish(parts, "取指看 PC，取完 PC 加 1；执行时另访数据地址，PC 不动；HALT 让机器不再取指。")


# ---------------------------------------------------------------------------
# 图 2：跳转如何改写 PC（重点图）
# ---------------------------------------------------------------------------

def build_fig2_jump_pc() -> str:
    parts = [svg_open(
        "跳转：执行时改写 PC，把下次取指拉回开头",
        "把地址 4 的 HALT 换成 JMP 0（0101 00000000）。取指阶段按 PC=4 读回 JMP 0，PC 照常加 1 变成 5；执行阶段把指令低 8 位的目标地址 0 写进 PC，覆盖 5；再次取指按执行之后留下的 PC=0 读回 LOAD A,[20]，于是每轮从地址 0 走到 4 又回到 0。",
    )]
    parts.append(header_block(
        "跳转：执行时改写 PC，把下次取指拉回开头",
        "把地址 4 换成 JMP 0：取指照常让 PC 加 1，执行时把低 8 位写进 PC；下次取指用的是执行之后留下的 PC。",
    ))

    # 卡片 1：取指
    parts.append(panel(54, 152, 492, 360, fill=BLUE_BG_SOFT, stroke=BLUE, sw=1.8, rx=18))
    parts.append(badge(100, 194, "1", BLUE))
    parts.append(txt(132, 201, "取指（从地址 4）", size=22, fill=BLUE_TEXT, weight="700"))
    parts.append(txt(80, 246, "按 PC 指向的格子读指令", size=18, fill=NAVY))
    parts.append(pill(80, 266, 180, 58, "PC = 4", fill="#FFFFFF", stroke=BLUE,
                      fg=BLUE_TEXT, size=28, cls="mono"))
    parts.append(wire("M260 295H296", BLUE, 2.6, "arrow-blue"))
    parts.append(panel(302, 266, 222, 58, fill="#FFFFFF", stroke=BLUE_BORDER, sw=1.6, rx=10))
    parts.append(txt(413, 290, "0101 00000000", size=17, fill=NAVY, weight="700",
                     cls="mono", anchor="middle"))
    parts.append(txt(413, 314, "取回 JMP 0", size=17, fill=BLUE_TEXT, weight="700",
                     anchor="middle"))
    parts.append(wire("M170 324V366", BLUE, 2.6, "arrow-blue"))
    parts.append(panel(80, 370, 444, 58, fill=BLUE_BG, stroke=BLUE_BORDER, sw=1.6, rx=10))
    parts.append(txt(302, 406, "小加法器 +1 → PC = 5（取指留下的顺序地址）",
                     size=18, fill=BLUE_TEXT, weight="700", anchor="middle"))
    parts.append(txt(80, 474, "和顺序执行完全一样，这一步先留下 5", size=17, fill=MUTED))

    # 卡片间箭头
    parts.append(wire("M546 332H590", ORANGE, 3.0, "arrow-orange"))

    # 卡片 2：执行覆盖 PC（重点）
    parts.append(panel(590, 152, 492, 360, fill=ORANGE_BG, stroke=ORANGE, sw=2.2, rx=18))
    parts.append(badge(636, 194, "2", ORANGE))
    parts.append(txt(668, 201, "执行 JMP 0（覆盖 PC）", size=22, fill=ORANGE_TEXT, weight="700"))
    parts.append(txt(616, 246, "取指令低 8 位作为目标地址", size=18, fill=NAVY))
    parts.append(pill(616, 266, 196, 58, "00000000 = 0", fill="#FFFFFF", stroke=ORANGE,
                      fg=ORANGE_TEXT, size=21, cls="mono"))
    parts.append(wire("M812 295H848", ORANGE, 2.8, "arrow-orange"))
    parts.append(panel(854, 266, 206, 58, fill="#FFFFFF", stroke=ORANGE, sw=1.6, rx=10))
    parts.append(txt(957, 290, "写进 PC", size=18, fill=ORANGE_TEXT, weight="700", anchor="middle"))
    parts.append(txt(957, 314, "原来的 5 被覆盖", size=17, fill=MUTED, anchor="middle"))
    parts.append(wire("M957 324V366", ORANGE, 3.0, "arrow-orange"))
    parts.append(pill(780, 370, 260, 58, "PC = 0", fill=ORANGE_BG_DEEP, stroke=ORANGE,
                      fg=ORANGE_TEXT, size=30, cls="mono"))
    parts.append(txt(616, 474, "关键：下一次取指不看 5，而看这里的 0", size=17,
                     fill=ORANGE_TEXT, weight="700"))

    parts.append(wire("M1082 332H1126", GREEN, 3.0, "arrow-green"))

    # 卡片 3：再次取指
    parts.append(panel(1126, 152, 492, 360, fill=GREEN_BG_SOFT, stroke=GREEN_BORDER, sw=1.8, rx=18))
    parts.append(badge(1172, 194, "3", GREEN))
    parts.append(txt(1204, 201, "再次取指（按 PC = 0）", size=22, fill=GREEN, weight="700"))
    parts.append(txt(1152, 246, "机器从地址 0 读回第一条指令", size=18, fill=NAVY))
    parts.append(pill(1152, 266, 180, 58, "PC = 0", fill="#FFFFFF", stroke=GREEN_BORDER,
                      fg=GREEN, size=28, cls="mono"))
    parts.append(wire("M1332 295H1368", GREEN, 2.6, "arrow-green"))
    parts.append(panel(1374, 266, 222, 58, fill="#FFFFFF", stroke=GREEN_BORDER, sw=1.6, rx=10))
    parts.append(txt(1485, 290, "LOAD A, [20]", size=17, fill=GREEN, weight="700",
                     cls="mono", anchor="middle"))
    parts.append(txt(1485, 314, "取完 PC = 1", size=17, fill=NAVY, anchor="middle"))
    parts.append(txt(1152, 372, "接着顺序走完 0 → 1 → 2 → 3 → 4", size=19, fill=NAVY, weight="700"))
    parts.append(txt(1152, 410, "到地址 4 又遇到同一条 JMP 0", size=18, fill=NAVY))
    parts.append(panel(1152, 436, 444, 52, fill=GREEN_BG, stroke=GREEN_BORDER, sw=1.6, rx=10))
    parts.append(txt(1374, 469, "只要加数还是 3 和 5，每轮都算出 8",
                     size=18, fill=GREEN, weight="700", anchor="middle"))

    # 下半部：循环条 + 对照卡
    parts.append(panel(54, 534, 1066, 256, fill="#FFFFFF", stroke=LINE_DIV, sw=1.6, rx=18))
    parts.append(txt(80, 572, "循环怎样形成：地址 4 把 PC 反复送回 0", size=21, fill=NAVY, weight="700"))
    cells = [
        ("地址 0", "LOAD A,[20]", False),
        ("地址 1", "LOAD B,[21]", False),
        ("地址 2", "ADD R,A,B", False),
        ("地址 3", "STORE [22],R", False),
        ("地址 4", "JMP 0", True),
    ]
    for i, (addr, asm, hot) in enumerate(cells):
        x = 80 + i * 202
        parts.append(panel(x, 596, 180, 76,
                           fill=ORANGE_BG if hot else BLUE_BG_SOFT,
                           stroke=ORANGE if hot else BLUE_BORDER, sw=1.8 if hot else 1.4, rx=12))
        parts.append(txt(x + 90, 622, addr, size=16, fill=ORANGE_TEXT if hot else MUTED,
                         anchor="middle"))
        parts.append(txt(x + 90, 652, asm, size=16, fill=ORANGE_TEXT if hot else NAVY,
                         weight="700" if hot else "400", cls="mono", anchor="middle"))
    parts.append(wire("M978 672V718H170V672", ORANGE, 2.8, "arrow-orange"))
    parts.append(txt(574, 756, "JMP 0 把 PC 写回 0 → 又从地址 0 开始",
                     size=18, fill=ORANGE_TEXT, weight="700", anchor="middle"))

    parts.append(panel(1146, 534, 472, 256, fill=BLUE_BG_SOFT, stroke=BLUE_BORDER, sw=1.8, rx=16))
    parts.append(txt(1170, 574, "顺序执行 vs 跳转", size=21, fill=BLUE_TEXT, weight="700"))
    parts.append(txt(1170, 616, "顺序：取指时 PC 加 1，", size=18, fill=NAVY))
    parts.append(txt(1170, 648, "下一步自然是相邻格子。", size=18, fill=NAVY))
    parts.append(txt(1170, 692, "跳转：执行时用目标地址", size=18, fill=ORANGE_TEXT, weight="700"))
    parts.append(txt(1170, 724, "覆盖 PC，改变下次取指处。", size=18, fill=ORANGE_TEXT, weight="700"))
    parts.append(txt(1170, 764, "循环 = 反复把 PC 写回开头", size=18, fill=NAVY, weight="700"))

    return finish(parts, "取指让 PC 顺序加 1，执行 JMP 把目标地址写进 PC；下次取指用执行之后留下的 PC，于是程序绕回开头。")


# ---------------------------------------------------------------------------
# 图 3：条件跳转 JZ 5 与零标志 Z
# ---------------------------------------------------------------------------

def build_fig3_conditional_jump() -> str:
    parts = [svg_open(
        "条件跳转：拿零标志 Z 决定要不要改写 PC",
        "地址 2 的 ADD 算完时把 ALU 的零标志 Z 存进触发器，在下次加法前一直保留。把地址 3 换成 JZ 5（0110 00000101）、地址 4 放 JMP 0、地址 5 放 HALT。先用 3+5 走一遍：加法得 8，Z=0；取完 JZ 5 后 PC 加到 4；执行时看到 Z=0 就不改写 PC，PC 保持 4，接着从地址 4 取回 JMP 0。只有 Z=1 时才把低 8 位的 5 写进 PC。",
    )]
    parts.append(header_block(
        "条件跳转：拿零标志 Z 决定要不要改写 PC",
        "ADD 算完时把零标志 Z 存进触发器；JZ 5 执行时检查 Z，只有 Z = 1 才把低 8 位写进 PC。",
    ))

    # 顶部：改后的程序布局
    parts.append(panel(54, 152, 1564, 154, fill="#FFFFFF", stroke=LINE_DIV, sw=1.6, rx=18))
    parts.append(txt(80, 184, "把地址 3 换成 JZ 5、地址 5 放 HALT 的程序", size=20,
                     fill=NAVY, weight="700"))
    cells = [
        ("地址 0", "LOAD A,[20]", "0001 00010100", "plain"),
        ("地址 1", "LOAD B,[21]", "0010 00010101", "plain"),
        ("地址 2", "ADD R,A,B", "0011 00000000", "plain"),
        ("地址 3", "JZ 5", "0110 00000101", "orange"),
        ("地址 4", "JMP 0", "0101 00000000", "blue"),
        ("地址 5", "HALT", "1111 00000000", "green"),
    ]
    styles = {
        "plain": ("#FFFFFF", LINE_DIV, NAVY),
        "orange": (ORANGE_BG, ORANGE, ORANGE_TEXT),
        "blue": (BLUE_BG, BLUE, BLUE_TEXT),
        "green": (GREEN_BG, GREEN_BORDER, GREEN),
    }
    for i, (addr, asm, bits, kind) in enumerate(cells):
        x = 80 + i * 252
        fill, stroke, fg = styles[kind]
        parts.append(panel(x, 198, 232, 90, fill=fill, stroke=stroke,
                           sw=1.8 if kind != "plain" else 1.4, rx=12))
        parts.append(txt(x + 116, 222, addr, size=16,
                         fill=fg if kind != "plain" else MUTED, anchor="middle"))
        parts.append(txt(x + 116, 252, asm, size=18, fill=fg, weight="700",
                         cls="mono", anchor="middle"))
        parts.append(txt(x + 116, 278, bits, size=14, fill=MUTED, cls="mono", anchor="middle"))

    # 中部左：3+5 走一遍
    parts.append(panel(54, 328, 1066, 462, fill="#FFFFFF", stroke=LINE_DIV, sw=1.6, rx=18))
    parts.append(txt(80, 368, "先用原来的 3 + 5 走一遍：Z = 0", size=21, fill=NAVY, weight="700"))

    parts.append(panel(80, 390, 1014, 96, fill=BLUE_BG_SOFT, stroke=BLUE_BORDER, sw=1.6, rx=12))
    parts.append(txt(102, 424, "① 地址 2：ADD R, A, B 算出 8", size=19, fill=NAVY, weight="700"))
    parts.append(txt(102, 460, "同时用触发器把 ALU 的零标志 Z 存下来；下一次加法前一直留着",
                     size=17, fill=NAVY))
    parts.append(pill(820, 410, 250, 56, "Z 触发器 = 0", fill="#FFFFFF", stroke=BLUE,
                      fg=BLUE_TEXT, size=20))

    parts.append(panel(80, 502, 1014, 86, fill="#FFFFFF", stroke=LINE_DIV, sw=1.6, rx=12))
    parts.append(txt(102, 536, "② 地址 3 取指：取回 JZ 5（0110 00000101）", size=19,
                     fill=NAVY, weight="700"))
    parts.append(txt(102, 570, "取指照常把 PC 加 1", size=17, fill=MUTED))
    parts.append(pill(820, 516, 250, 56, "PC = 4", fill=BLUE_BG, stroke=BLUE,
                      fg=BLUE_TEXT, size=24, cls="mono"))

    parts.append(panel(80, 604, 1014, 96, fill=ORANGE_BG, stroke=ORANGE, sw=1.8, rx=12))
    parts.append(txt(102, 638, "③ 执行时检查 Z：Z = 0，条件不成立", size=19,
                     fill=ORANGE_TEXT, weight="700"))
    parts.append(txt(102, 674, "不改写 PC，让取指时留下的顺序地址接着生效", size=17, fill=NAVY))
    parts.append(pill(820, 624, 250, 56, "PC 保持 4", fill="#FFFFFF", stroke=ORANGE,
                      fg=ORANGE_TEXT, size=20))

    parts.append(panel(80, 716, 1014, 52, fill=GREEN_BG_SOFT, stroke=GREEN_BORDER, sw=1.6, rx=10))
    parts.append(txt(102, 749, "接下来从地址 4 取回 JMP 0，又回到开头", size=18,
                     fill=GREEN, weight="700"))

    # 中部右：两张说明卡
    parts.append(info_card(
        1146, 328, 472, 214, "零标志 Z 从哪来",
        ["地址 2 加法算完，除了把和存进 R，",
         "还用一只触发器把当时的 Z 存下来。",
         "和为 0 存 1，和为 8 存 0。"],
        accent=BLUE, fill=BLUE_BG_SOFT, size=18, title_size=21,
    ))
    parts.append(info_card(
        1146, 562, 472, 228, "什么时候改写 PC",
        ["JZ 在执行时才检查 Z：",
         "Z = 1 才把低 8 位的 5 写进 PC，",
         "下次取指到地址 5（HALT）；",
         "Z = 0 则保持顺序地址。"],
        accent=ORANGE, fill=ORANGE_BG, size=18, title_size=21,
    ))

    return finish(parts, "条件跳转在执行时才检查标志：条件不成立，就沿着取指时留下的顺序地址继续；成立才把目标地址写进 PC。")


def main() -> None:
    figures = [
        ("程序计数器PC保存下一次取指的地址.svg", build_fig1_pc_sequential()),
        ("跳转怎样改写下一次取指的地址.svg", build_fig2_jump_pc()),
        ("条件跳转JZ5与零标志Z.svg", build_fig3_conditional_jump()),
    ]
    for name, content in figures:
        path = HERE / name
        path.write_text(content, encoding="utf-8")
        print("SVG:", path)


if __name__ == "__main__":
    main()
