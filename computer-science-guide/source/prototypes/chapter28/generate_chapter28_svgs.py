#!/usr/bin/env python3
"""Generate the SVG prototypes for Chapter 28 (指令系统基础).

Visual baseline: chapter02/从需求到计算机构成.png (overall aesthetic)
and chapter02/冯·诺依曼体系结构信息图.png (bottom key-point bar).
Shared palette, markers and helpers come from chapter26/generate_chapter26_svgs.py.

Chapter-wide semantic colours:
  blue   : opcode / action selection / decode path
  green  : storage, low 8 bits, address / operand value
  orange : attention (does not fit, implicit operand, unused low bits)
  purple : third interpretation (character encoding)
  navy   : neutral structure and text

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
from generate_chapter26_svgs import (  # noqa: E402
    BG, BLUE, BLUE_BG, BLUE_BG_SOFT, BLUE_BORDER, BLUE_DIV, BLUE_MID,
    BLUE_TEXT, GREEN, GREEN_BG, GREEN_BG_SOFT, GREEN_BORDER, LINE_DIV,
    MUTED, NAVY, ORANGE, ORANGE_BG, ORANGE_BG_DEEP, ORANGE_TEXT,
    PURPLE, PURPLE_BG, bit_cell, header_block, keypoint_bar, pill, svg_open,
)


# ---------------------------------------------------------------------------
# Shared drawing helpers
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


def panel(x: float, y: float, w: float, h: float, *, fill: str = "#FFFFFF",
          stroke: str = LINE_DIV, sw: float = 1.8, rx: float = 18,
          dash: str = "") -> str:
    ds = f' stroke-dasharray="{dash}"' if dash else ""
    return (
        f'  <rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" '
        f'rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{ds}/>\n'
    )


def info_card(x: float, y: float, w: float, h: float, title: str, lines: list[str],
              *, accent: str = BLUE, fill: str = BLUE_BG_SOFT,
              size: float = 18, title_size: float = 20,
              line_fills: list[str] | None = None) -> str:
    """Right-column explanatory card with title and short wrapped lines."""
    out = [
        panel(x, y, w, h, fill=fill, stroke=accent, sw=1.8, rx=16),
        txt(x + 22, y + 38, title, size=title_size, fill=accent, weight="700"),
    ]
    for i, line in enumerate(lines):
        col = line_fills[i] if line_fills and i < len(line_fills) else NAVY
        bold = "700" if (line_fills and i < len(line_fills) and col != NAVY) else "400"
        out.append(txt(x + 22, y + 76 + i * 30, line, size=size, fill=col, weight=bold))
    return "".join(out)


def bit_row(x: float, cy: float, s: str, *, w: float = 44, h: float = 44,
            pitch: float = 50, gap: float = 14, styles: list[str] | None = None,
            size: float | None = None) -> str:
    """12-bit strip (high 4 | low 8), high bit on the left."""
    raw = s.replace(" ", "")
    assert len(raw) == 12, raw
    st = styles or (["blue"] * 4 + ["green"] * 8)
    sz = size if size is not None else max(15, round(w * 0.46))
    out: list[str] = []
    for i, ch in enumerate(raw):
        cx = x + w / 2 + i * pitch + (gap if i >= 4 else 0)
        out.append(bit_cell(cx, cy, ch, st[i], w=w, h=h, size=sz, rx=7))
    return "".join(out)


def bit_row_span(*, w: float = 44, pitch: float = 50, gap: float = 14) -> float:
    return 11 * pitch + gap + w


def finish(parts: list[str], body: str) -> str:
    parts.append(keypoint_bar(body))
    parts.append("</svg>\n")
    return "".join(parts)


# ---------------------------------------------------------------------------
# 图 1：每格扩到 12 位
# ---------------------------------------------------------------------------

def build_fig1_twelve_bits() -> str:
    parts = [svg_open(
        "每格 12 位：高 4 位选动作，低 8 位写地址",
        "4 个动作至少要 2 位，地址 0~255 要 8 位，合计 10 位装不进原来的 8 位一格；给每格添 4 位后，高 4 位是操作码，低 8 位先写地址。示例 0001 00010100 表示读到 A、地址 20；存普通数 5 时高 4 位补 0，取数只拿低 8 位。",
    )]
    parts.append(header_block(
        "每格 12 位：高 4 位选动作，低 8 位写地址",
        "4 个动作至少要 2 位、8 位地址要 8 位，原来每格 8 位装不下；给每格添 4 位，一次就能取全一条指令。",
    ))

    # 上带：算一算位数
    parts.append(panel(54, 152, 1564, 168, fill="#FFFFFF", stroke=LINE_DIV, sw=1.6, rx=18))
    parts.append(txt(80, 190, "先算一算需要多少位", size=22, fill=NAVY, weight="700"))
    parts.append(panel(80, 210, 310, 90, fill=BLUE_BG_SOFT, stroke=BLUE_BORDER, rx=12))
    parts.append(txt(100, 244, "4 个动作 → 至少 2 位", size=19, fill=BLUE_TEXT, weight="700"))
    parts.append(txt(100, 278, "00、01、10、11 刚好编号", size=18, fill=NAVY))
    parts.append(txt(410, 268, "+", size=34, fill=BLUE, weight="700", cls="mono", anchor="middle"))
    parts.append(panel(440, 210, 310, 90, fill=GREEN_BG_SOFT, stroke=GREEN_BORDER, rx=12))
    parts.append(txt(460, 244, "地址 0~255 → 8 位", size=19, fill=GREEN, weight="700"))
    parts.append(txt(460, 278, "8 位能表示 256 个位置", size=18, fill=NAVY))
    parts.append(txt(770, 268, "=", size=34, fill=BLUE, weight="700", cls="mono", anchor="middle"))
    parts.append(panel(800, 210, 270, 90, fill=ORANGE_BG, stroke=ORANGE, rx=12))
    parts.append(txt(820, 244, "合计 10 位", size=20, fill=ORANGE_TEXT, weight="700"))
    parts.append(txt(820, 278, "原来一格只有 8 位", size=18, fill=NAVY))
    parts.append(wire("M1080 255H1140", BLUE, 2.8, "arrow-blue"))
    parts.append(txt(1160, 190, "10 位放不进 8 位一格", size=20, fill=ORANGE_TEXT, weight="700"))
    # 8 位格 + 溢出的 2 位
    cells_x = 1184
    pitch, cw = 34, 30
    parts.append(panel(cells_x - 10, 218, 8 * pitch + 14, 60,
                       fill="#FFFFFF", stroke=BLUE_BORDER, sw=1.8, rx=10, dash="6 5"))
    for i in range(10):
        cx = cells_x + cw / 2 + i * pitch
        st = "blue-soft" if i < 8 else "orange"
        parts.append(bit_cell(cx, 248, "1", st, w=cw, h=40, size=17, rx=6))
    parts.append(txt(1300, 302, "原来的 8 位一格", size=18, fill=BLUE_TEXT, anchor="middle"))
    parts.append(txt(cells_x + cw / 2 + 8 * pitch, 302, "+ 多出 2 位",
                     size=18, fill=ORANGE_TEXT, weight="700"))

    # 主区左侧：12 位格式与例子
    parts.append(panel(54, 342, 1100, 448, fill="#FFFFFF", stroke=LINE_DIV, sw=1.6, rx=18))
    parts.append(txt(80, 382, "给每格再添 4 位：8 位地址 + 4 位操作码 = 12 位",
                     size=22, fill=NAVY, weight="700"))
    # 位域标签与括号
    parts.append(txt(214, 424, "高 4 位：操作码（opcode）", size=19,
                     fill=BLUE_TEXT, weight="700", anchor="middle"))
    parts.append(txt(616, 424, "低 8 位：地址 / 按动作解释", size=19,
                     fill=GREEN, weight="700", anchor="middle"))
    parts.append(wire("M90 434H338", BLUE, 1.8))
    parts.append(wire("M364 434H868", GREEN_BORDER, 1.8))
    parts.append(bit_row(90, 480, "0000 00000000", w=56, h=54, pitch=64, gap=18,
                         styles=["blue"] * 4 + ["green"] * 8, size=24))
    parts.append(txt(214, 536, "选动作，还留空位给以后", size=18,
                     fill=MUTED, anchor="middle"))
    parts.append(txt(616, 536, "0~255 的地址，或由动作另行解释", size=18,
                     fill=MUTED, anchor="middle"))

    # 指令例子
    parts.append(panel(80, 560, 1048, 118, fill=BLUE_BG_SOFT, stroke=BLUE_BORDER, rx=14))
    parts.append(txt(102, 594, "例：写进一格的一条指令  0001 00010100",
                     size=20, fill=NAVY, weight="700"))
    parts.append(bit_row(102, 634, "0001 00010100", w=32, h=34, pitch=36, gap=12,
                         styles=["blue"] * 4 + ["green"] * 8, size=16))
    parts.append(wire("M560 634H660", BLUE, 2.6, "arrow-blue"))
    parts.append(panel(670, 578, 436, 40, fill=BLUE_BG, stroke=BLUE, sw=1.6, rx=10))
    parts.append(txt(688, 605, "高 4 位 0001 → 选动作：把数读到 A",
                     size=18, fill=BLUE_TEXT, weight="700"))
    parts.append(panel(670, 626, 436, 40, fill=GREEN_BG, stroke=GREEN_BORDER, sw=1.6, rx=10))
    parts.append(txt(688, 653, "低 8 位 00010100 = 20 → 去地址 20",
                     size=18, fill=GREEN, weight="700"))

    # 普通数例子
    parts.append(panel(80, 692, 1048, 78, fill=GREEN_BG_SOFT, stroke=GREEN_BORDER, rx=14))
    parts.append(txt(102, 724, "存普通数 5：运算仍用 8 位，高 4 位补 0，取数只拿低 8 位",
                     size=19, fill=NAVY, weight="700"))
    parts.append(bit_row(102, 750, "0000 00000101", w=24, h=28, pitch=27, gap=10,
                         styles=["muted"] * 4 + ["green"] * 8, size=14))
    parts.append(txt(560, 756, "低 8 位 00000101 = 5", size=18, fill=GREEN, weight="700"))

    # 主区右侧：三张说明卡
    parts.append(info_card(
        1178, 342, 440, 138, "为什么添 4 位，不添 2 位",
        ["4 个动作 2 位就够，多留的空位", "可以给以后要加的新动作编号。"],
        accent=BLUE, fill=BLUE_BG_SOFT,
    ))
    parts.append(info_card(
        1178, 498, 440, 138, "一条指令占一格",
        ["取一次就能拿全 12 位，", "不必把一条指令拆成两格。"],
        accent=GREEN, fill=GREEN_BG_SOFT,
    ))
    parts.append(info_card(
        1178, 654, 440, 136, "普通数也放得下",
        ["高 4 位补 0，低 8 位放 8 位数；", "取数时只读低 8 位。"],
        accent=ORANGE, fill=ORANGE_BG,
    ))

    return finish(parts, "每格扩到 12 位：高 4 位操作码选动作，低 8 位按动作解释；存普通数时高 4 位补 0，取数只拿低 8 位。")


# ---------------------------------------------------------------------------
# 图 2：四条指令的编码与操作数来源
# ---------------------------------------------------------------------------

def build_fig2_four_instructions() -> str:
    parts = [svg_open(
        "四条指令的 12 位编码：操作数从哪来",
        "把四条指令写成 12 位：0001 00010100 为 LOAD A,[20]，0010 00010101 为 LOAD B,[21]，0011 00000000 为 ADD R,A,B，0100 00010110 为 STORE [22],R。前两条与第四条把地址写在低 8 位；第三条的操作数由 0011 事先约定，低 8 位空着填 0，这叫隐含操作数。四条指令与编码规则合称指令集。",
    )]
    parts.append(header_block(
        "四条指令的 12 位编码：操作数从哪来",
        "高 4 位的操作码选定动作后，低 8 位由这个动作解释：有的写地址，有的空着不用。",
    ))

    # 表头
    parts.append(panel(54, 152, 1564, 52, fill=BLUE_BG_SOFT, stroke=BLUE_BORDER, rx=12))
    parts.append(txt(80, 186, "想做的事 / 简记", size=19, fill=BLUE_TEXT, weight="700"))
    parts.append(txt(420, 186, "12 位编码（高 4 位操作码 + 低 8 位）",
                     size=19, fill=BLUE_TEXT, weight="700"))
    parts.append(txt(1040, 186, "操作数从哪来", size=19, fill=BLUE_TEXT, weight="700"))

    rows = [
        ("把 [20] 读到 A", "LOAD A, [20]", "0001 00010100",
         ["低 8 位 = 地址 20，", "去 [20] 取数送进 A"], "green"),
        ("把 [21] 读到 B", "LOAD B, [21]", "0010 00010101",
         ["低 8 位 = 地址 21，", "去 [21] 取数送进 B"], "green"),
        ("把两数的和存到 R", "ADD R, A, B", "0011 00000000",
         ["低 8 位空着，统一填 0；", "A、B、R 由 0011 事先约定"], "orange"),
        ("把 R 写到地址 22", "STORE [22], R", "0100 00010110",
         ["低 8 位 = 地址 22，", "R 已由 0100 约定"], "green"),
    ]
    y0, rh = 216, 106
    for r, (desc, abbr, bits, notes, kind) in enumerate(rows):
        y = y0 + r * rh
        bg = "#FFFFFF" if r % 2 == 0 else "#FCFDFF"
        parts.append(panel(54, y, 1564, rh - 10, fill=bg, stroke=LINE_DIV, sw=1.5, rx=12))
        parts.append(txt(80, y + 42, desc, size=20, fill=NAVY, weight="700"))
        parts.append(txt(80, y + 76, abbr, size=18, fill=BLUE_TEXT, cls="mono"))
        low_style = "orange-soft" if kind == "orange" else "green"
        parts.append(bit_row(420, y + 48, bits, w=40, h=42, pitch=44, gap=14,
                             styles=["blue"] * 4 + [low_style] * 8, size=18))
        parts.append(txt(1040, y + 40, notes[0], size=18,
                         fill=ORANGE_TEXT if kind == "orange" else NAVY,
                         weight="700" if kind == "orange" else "400"))
        parts.append(txt(1040, y + 72, notes[1], size=18,
                         fill=ORANGE_TEXT if kind == "orange" else NAVY,
                         weight="700" if kind == "orange" else "400"))

    # 底部概念卡
    parts.append(info_card(
        54, 662, 760, 128, "隐含操作数",
        ["0011 已经定死用 A 和 B 相加、写到 R；三个寄存器",
         "都不必写进指令，低 8 位空着统一填 0。"],
        accent=ORANGE, fill=ORANGE_BG, size=18, title_size=20,
    ))
    parts.append(info_card(
        834, 662, 784, 128, "指令集（instruction set）",
        ["一台机器能执行的全部指令和相应规则。这里只有 4 条，",
         "操作码还留着空位给以后扩展。"],
        accent=BLUE, fill=BLUE_BG_SOFT, size=18, title_size=20,
    ))

    return finish(parts, "高 4 位的操作码既选动作，也能把操作数事先约定好；低 8 位按这个动作解释，可以写地址，也可以空着填 0。")


# ---------------------------------------------------------------------------
# 图 3：三种寻址方式
# ---------------------------------------------------------------------------

def build_fig3_addressing() -> str:
    parts = [svg_open(
        "同样写着 20，三种寻址方式拿到什么",
        "假设 [20]=3、[3]=9。指令里同样写着 20：立即寻址直接拿 20 得 20；直接寻址把 20 当地址读 [20] 得 3；间接寻址再把 3 当地址读 [3] 得 9。此外还可直接指定寄存器，或用寄存器里的起始地址加偏移量（20 加偏移 1 读 21）。换约定需电路认识新编码。",
    )]
    parts.append(header_block(
        "同样写着 20，三种寻址方式拿到什么",
        "假设 [20] = 3、[3] = 9；指令里给出的都是 20，约定不同，找到的操作数就不同。",
    ))

    # 顶部存储器已知条件
    parts.append(panel(54, 152, 1564, 88, fill=GREEN_BG_SOFT, stroke=GREEN_BORDER, rx=16))
    parts.append(txt(80, 204, "存储器里已经放好：", size=20, fill=GREEN, weight="700"))
    parts.append(panel(330, 172, 300, 48, fill="#FFFFFF", stroke=GREEN_BORDER, sw=1.6, rx=10))
    parts.append(txt(480, 203, "[20] = 3（0000 0011）", size=19, fill=NAVY, anchor="middle"))
    parts.append(panel(660, 172, 300, 48, fill="#FFFFFF", stroke=GREEN_BORDER, sw=1.6, rx=10))
    parts.append(txt(810, 203, "[3] = 9（0000 1001）", size=19, fill=NAVY, anchor="middle"))
    parts.append(txt(1000, 204, "下面三条路径都从指令里的 20 出发", size=18, fill=MUTED))

    lanes = [
        ("立即寻址", "操作数就在指令里", BLUE, BLUE_BG, "arrow-blue",
         "直接把 20 当作操作数，不再读存储器", "", "操作数 = 20", GREEN_BG, GREEN_BORDER),
        ("直接寻址", "读一次存储器", BLUE, BLUE_BG, "arrow-blue",
         "把 20 当地址，读 [20]", "读出 [20] = 3", "操作数 = 3", GREEN_BG, GREEN_BORDER),
        ("间接寻址", "读两次存储器", BLUE, BLUE_BG, "arrow-blue",
         "把 20 当地址，读 [20]", "3 再当地址，读 [3] = 9", "操作数 = 9", GREEN_BG, GREEN_BORDER),
    ]
    ly0, lh = 260, 136
    for i, (name, sub, accent, nfill, arrow, step1, step2, res, rfill, rstroke) in enumerate(lanes):
        y = ly0 + i * lh
        parts.append(panel(54, y, 1564, 122, fill="#FFFFFF", stroke=LINE_DIV, sw=1.6, rx=16))
        parts.append(panel(80, y + 30, 190, 60, fill=nfill, stroke=accent, sw=1.8, rx=12))
        parts.append(txt(175, y + 71, name, size=21, fill=accent, weight="700", anchor="middle"))
        parts.append(txt(80, y + 112, sub, size=18, fill=MUTED))
        # 指令里给出的 20
        parts.append(pill(306, y + 36, 146, 50, "20", fill=BLUE_BG, stroke=BLUE,
                          fg=BLUE_TEXT, size=26, rx=12, cls="mono"))
        parts.append(txt(379, y + 106, "指令里给出的数", size=18, fill=MUTED, anchor="middle"))
        parts.append(wire(f"M452 {y + 61}H500", BLUE, 2.8, arrow))
        if i == 0:
            parts.append(panel(508, y + 34, 664, 54, fill="#FFFFFF",
                               stroke=BLUE_BORDER, sw=1.6, rx=12))
            parts.append(txt(840, y + 68, step1, size=19, fill=NAVY,
                             weight="700", anchor="middle"))
            parts.append(wire(f"M1172 {y + 61}H1220", GREEN, 2.8, "arrow-green"))
        else:
            parts.append(panel(508, y + 34, 270, 54, fill="#FFFFFF",
                               stroke=BLUE_BORDER, sw=1.6, rx=12))
            parts.append(txt(643, y + 68, step1, size=18, fill=NAVY,
                             weight="700", anchor="middle"))
            parts.append(wire(f"M778 {y + 61}H830", BLUE, 2.8, arrow))
            parts.append(panel(838, y + 34, 334, 54, fill=GREEN_BG_SOFT,
                               stroke=GREEN_BORDER, sw=1.6, rx=12))
            parts.append(txt(1005, y + 68, step2, size=18, fill=NAVY,
                             weight="700", anchor="middle"))
            parts.append(wire(f"M1172 {y + 61}H1220", GREEN, 2.8, "arrow-green"))
        parts.append(pill(1228, y + 34, 340, 54, res, fill=rfill, stroke=rstroke,
                          fg=GREEN, size=22, rx=12))

    # 其他寻址方式
    parts.append(panel(54, 698, 1564, 92, fill=BLUE_BG_SOFT, stroke=BLUE_BORDER, rx=16))
    parts.append(txt(80, 730, "还可以直接指定寄存器（寄存器寻址），或用寄存器里的起始地址加偏移量：从 20 开始偏移 1 就读 21。",
                     size=18, fill=NAVY))
    parts.append(txt(80, 766, "上表两条取数指令都只支持直接寻址，想换约定还得让电路认得新编码。",
                     size=18, fill=ORANGE_TEXT, weight="700"))

    return finish(parts, "寻址方式决定怎样从指令给出的信息找到操作数；同样写着 20，立即、直接、间接分别得到 20、3、9。")


# ---------------------------------------------------------------------------
# 图 4：同一串比特，送去不同的地方
# ---------------------------------------------------------------------------

def build_fig4_interpretations() -> str:
    parts = [svg_open(
        "同一串比特，送去不同的地方就读成不同的东西",
        "0001 00010100 只是 12 个 0 和 1。把高 4 位交给识别操作码的电路，它就是指令 LOAD A,[20]，会去地址 20 取数；只把低 8 位送到 B 时，它只是普通数 20，不会顺便去地址 20 取 3。类比字符编码：0100 0001 当数是 65，当字符是 A。把四条指令依次放进地址 0、1、2、3 后，下一条要由程序计数器指出。",
    )]
    parts.append(header_block(
        "同一串比特，送去不同的地方就读成不同的东西",
        "0001 00010100 本身只是 12 个 0 和 1；谁来解释它，决定它是命令还是数。",
    ))

    # 左侧：同一串 12 位
    parts.append(panel(54, 154, 610, 540, fill="#FFFFFF", stroke=LINE_DIV, sw=1.6, rx=18))
    parts.append(txt(80, 194, "同一串 12 位比特", size=22, fill=NAVY, weight="700"))
    parts.append(bit_row(86, 266, "0001 00010100", w=38, h=46, pitch=42, gap=14,
                         styles=["blue"] * 4 + ["green"] * 8, size=19))
    parts.append(txt(86, 318, "高 4 位 0001", size=18, fill=BLUE_TEXT, weight="700"))
    parts.append(txt(600, 318, "低 8 位 00010100 = 20", size=18, fill=GREEN,
                     weight="700", anchor="end"))
    parts.append(panel(80, 352, 558, 128, fill=BLUE_BG_SOFT, stroke=BLUE_BORDER, rx=14))
    parts.append(txt(102, 388, "解释方式由去向决定", size=20, fill=BLUE_TEXT, weight="700"))
    parts.append(txt(102, 422, "指令和数据在存储器里都是比特，", size=18, fill=NAVY))
    parts.append(txt(102, 454, "外观没有任何区别。", size=18, fill=NAVY))
    parts.append(panel(80, 504, 558, 160, fill=GREEN_BG_SOFT, stroke=GREEN_BORDER, rx=14))
    parts.append(txt(102, 540, "把四行依次放进地址 0、1、2、3", size=20, fill=GREEN, weight="700"))
    parts.append(txt(102, 576, "地址 0：0001 00010100；地址 1：0010 00010101", size=17, fill=NAVY))
    parts.append(txt(102, 606, "地址 2：0011 00000000；地址 3：0100 00010110", size=17, fill=NAVY))
    parts.append(txt(102, 640, "读完第 0 格，谁去拨第 1 格？", size=19, fill=ORANGE_TEXT, weight="700"))

    # 右上路径 1：当指令
    parts.append(panel(700, 154, 918, 182, fill=BLUE_BG_SOFT, stroke=BLUE, sw=1.8, rx=16))
    parts.append(wire("M664 245H700", BLUE, 2.8, "arrow-blue"))
    parts.append(txt(728, 190, "路径一：当指令执行", size=21, fill=BLUE_TEXT, weight="700"))
    parts.append(txt(728, 222, "高 4 位 0001 送进识别操作码的电路", size=18, fill=NAVY))
    parts.append(pill(728, 246, 110, 50, "0001", fill=BLUE_BG, stroke=BLUE,
                      fg=BLUE_TEXT, size=20, rx=10, cls="mono"))
    parts.append(wire("M838 271H880", BLUE, 2.6, "arrow-blue"))
    parts.append(panel(888, 246, 232, 50, fill="#FFFFFF", stroke=BLUE, sw=1.6, rx=10))
    parts.append(txt(1004, 278, "操作码识别电路", size=18, fill=BLUE_TEXT,
                     weight="700", anchor="middle"))
    parts.append(wire("M1120 271H1160", BLUE, 2.6, "arrow-blue"))
    parts.append(panel(1168, 246, 426, 50, fill="#FFFFFF", stroke=BLUE_BORDER, sw=1.6, rx=10))
    parts.append(txt(1381, 278, "LOAD A, [20]：去 [20] 取数送 A", size=18,
                     fill=NAVY, weight="700", anchor="middle"))
    parts.append(txt(728, 320, "低 8 位 20 被当作地址，才会去读存储器。", size=18, fill=MUTED))

    # 右中路径 2：当数据
    parts.append(panel(700, 352, 918, 182, fill=GREEN_BG_SOFT, stroke=GREEN_BORDER, sw=1.8, rx=16))
    parts.append(wire("M664 443H700", GREEN, 2.8, "arrow-green"))
    parts.append(txt(728, 388, "路径二：当普通数据读到 B", size=21, fill=GREEN, weight="700"))
    parts.append(txt(728, 420, "只把低 8 位 00010100 送到 B，高 4 位不送译码", size=18, fill=NAVY))
    parts.append(pill(728, 444, 170, 50, "00010100", fill=GREEN_BG, stroke=GREEN_BORDER,
                      fg=GREEN, size=19, rx=10, cls="mono"))
    parts.append(wire("M898 469H940", GREEN, 2.6, "arrow-green"))
    parts.append(pill(948, 444, 190, 50, "B = 20", fill="#FFFFFF", stroke=GREEN_BORDER,
                      fg=GREEN, size=20, rx=10, cls="mono"))
    parts.append(wire("M1138 469H1180", GREEN, 2.6, "arrow-green"))
    parts.append(panel(1188, 444, 406, 50, fill="#FFFFFF", stroke=GREEN_BORDER, sw=1.6, rx=10))
    parts.append(txt(1391, 476, "不会顺便去地址 20 取回 3", size=18,
                     fill=NAVY, weight="700", anchor="middle"))
    parts.append(txt(728, 518, "没有高 4 位交给识别操作码的电路，就不会触发取数动作。", size=18, fill=MUTED))

    # 右下路径 3：字符编码类比
    parts.append(panel(700, 550, 918, 144, fill=PURPLE_BG, stroke=PURPLE, sw=1.8, rx=16))
    parts.append(txt(728, 588, "回想字符编码：0100 0001 也是一串比特", size=21, fill=PURPLE, weight="700"))
    parts.append(panel(728, 610, 310, 56, fill="#FFFFFF", stroke=BLUE_BORDER, sw=1.6, rx=10))
    parts.append(txt(883, 646, "当数读 → 65", size=19, fill=BLUE_TEXT, weight="700", anchor="middle"))
    parts.append(panel(1078, 610, 310, 56, fill="#FFFFFF", stroke=PURPLE, sw=1.6, rx=10))
    parts.append(txt(1233, 646, "当字符读 → A", size=19, fill=PURPLE, weight="700", anchor="middle"))
    parts.append(txt(1410, 646, "多一种读法", size=18, fill=MUTED))

    # 底部：下一章引子
    parts.append(panel(54, 716, 1564, 74, fill=ORANGE_BG, stroke=ORANGE, sw=1.6, rx=14))
    parts.append(txt(80, 762, "四行指令排进地址 0~3 之后，机器得有人指出“下一条在哪”——下一章给这台机器装一根手指。",
                     size=19, fill=ORANGE_TEXT, weight="700"))

    return finish(parts, "高 4 位送进操作码识别电路就当指令执行；只拿低 8 位就当普通数 20，不会顺便读 [20]。")


def main() -> None:
    figures = [
        ("每格12位高4位操作码低8位地址.svg", build_fig1_twelve_bits()),
        ("四条指令的编码与操作数来源.svg", build_fig2_four_instructions()),
        ("同样写着20的三种寻址方式.svg", build_fig3_addressing()),
        ("同一串比特的两种读法.svg", build_fig4_interpretations()),
    ]
    for name, content in figures:
        path = HERE / name
        path.write_text(content, encoding="utf-8")
        print("SVG:", path)


if __name__ == "__main__":
    main()
