#!/usr/bin/env python3
"""Generate the SVG prototypes for Chapter 26 (from registers to memory / 从寄存器到存储器).

Visual baseline: chapter02/从需求到计算机构成.png (overall aesthetic)
and chapter02/冯·诺依曼体系结构信息图.png (bottom key-point bar).
Bit order convention: high bit on the left, least significant bit on the right.

Semantic colours used throughout this chapter:
  blue   : address / decoder / select lines
  orange : write enable W, LOAD, write action, highlighted (selected) cell
  green  : storage (registers / memory cells)
  purple : data path (data input D, read output Q, read MUXes)
  navy   : clock CLK and neutral structure lines
"""

from __future__ import annotations

from html import escape
from pathlib import Path

HERE = Path(__file__).resolve().parent

NAVY = "#0B2855"
BLUE = "#1568E0"
BLUE_TEXT = "#155ECF"
BLUE_MID = "#5295DF"
BLUE_BORDER = "#6C9FE8"
BLUE_BG = "#EFF7FE"
BLUE_BG_SOFT = "#F5F8FE"
BLUE_DIV = "#C4D4E9"
LINE_DIV = "#D9E2F0"
MUTED = "#65748D"
GREEN = "#087F3F"
GREEN_BORDER = "#259A5E"
GREEN_BG = "#F0FAF3"
GREEN_BG_SOFT = "#EDF9F1"
ORANGE = "#E46420"
ORANGE_BRIGHT = "#F85C0C"
ORANGE_TEXT = "#C84500"
ORANGE_BG = "#FEF7F0"
ORANGE_BG_DEEP = "#FEF2E5"
PURPLE = "#744AD2"
PURPLE_BG = "#F7F3FE"
BG = "#FFFEFF"

SUB_MAP = str.maketrans("0123456789", "₀₁₂₃₄₅₆₇₈₉")
SUP_MAP = str.maketrans("0123456789", "⁰¹²³⁴⁵⁶⁷⁸⁹")


def sub(n: int | str) -> str:
    return str(n).translate(SUB_MAP)


def sup(n: int | str) -> str:
    return str(n).translate(SUP_MAP)


def svg_open(title: str, desc: str) -> str:
    return f'''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" width="1672" height="941" viewBox="0 0 1672 941" role="img" aria-labelledby="title desc">
  <title id="title">{escape(title)}</title>
  <desc id="desc">{escape(desc)}</desc>
  <defs>
    <style>
      .cn{{font-family:"PingFang SC","Microsoft YaHei","Noto Sans CJK SC",sans-serif}}
      .mono{{font-family:"SFMono-Regular",Menlo,Consolas,monospace}}
      .navy{{fill:{NAVY}}}
      .muted{{fill:{MUTED}}}
    </style>
    <marker id="arrow-blue" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6.4" markerHeight="6.4" orient="auto">
      <path d="M0 0L10 5L0 10Z" fill="{BLUE}"/>
    </marker>
    <marker id="arrow-orange" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6.2" markerHeight="6.2" orient="auto">
      <path d="M0 0L10 5L0 10Z" fill="{ORANGE}"/>
    </marker>
    <marker id="arrow-green" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6.4" markerHeight="6.4" orient="auto">
      <path d="M0 0L10 5L0 10Z" fill="{GREEN}"/>
    </marker>
    <marker id="arrow-navy" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6.2" markerHeight="6.2" orient="auto">
      <path d="M0 0L10 5L0 10Z" fill="{NAVY}"/>
    </marker>
    <marker id="arrow-mid" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6.2" markerHeight="6.2" orient="auto">
      <path d="M0 0L10 5L0 10Z" fill="{BLUE_MID}"/>
    </marker>
    <marker id="arrow-purple" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6.2" markerHeight="6.2" orient="auto">
      <path d="M0 0L10 5L0 10Z" fill="{PURPLE}"/>
    </marker>
    <marker id="arrow-grey" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6.2" markerHeight="6.2" orient="auto">
      <path d="M0 0L10 5L0 10Z" fill="#B4C6DD"/>
    </marker>
    <marker id="arrow-purple-s" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5.0" markerHeight="5.0" orient="auto">
      <path d="M0 0L10 5L0 10Z" fill="{PURPLE}"/>
    </marker>
    <marker id="arrow-orange-s" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5.0" markerHeight="5.0" orient="auto">
      <path d="M0 0L10 5L0 10Z" fill="{ORANGE}"/>
    </marker>
  </defs>
  <rect width="1672" height="941" fill="{BG}"/>
'''


def header_block(title: str, subtitle: str) -> str:
    return (
        f'  <text x="54" y="74" class="cn navy" font-size="52" font-weight="700">{escape(title)}</text>\n'
        f'  <text x="54" y="122" class="cn navy" font-size="25" font-weight="400">{escape(subtitle)}</text>\n'
    )


def keypoint_bar(body: str) -> str:
    # 严格复刻“冯·诺依曼体系结构信息图”底部关键点条：
    # 白底、浅蓝虚线圆角框、无圆形底座的主蓝线稿灯泡（含灯丝与三条底座线）、细竖分隔线
    return f'''
  <!-- 底部关键点提示框 -->
  <rect x="48" y="812" width="1576" height="98" rx="16" fill="#FFFFFF" stroke="{BLUE_BORDER}" stroke-width="2" stroke-dasharray="10 8"/>
  <g transform="translate(0 5)" fill="none" stroke="{BLUE}" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round">
    <path d="M108 835C95 835 87 843 87 854C87 861 92 866 96 870C98 872 99 875 99 877H117C117 875 118 872 120 870C124 866 129 861 129 854C129 843 121 835 108 835Z" fill="#FFFFFF"/>
    <path d="M101 870V859L108 865L115 859V870"/>
    <path d="M100 881H116M101 885H115M104 889H112"/>
    <path d="M108 825V819M90 833L84 827M126 833L132 827M81 854H74M135 854H142"/>
  </g>
  <line x1="164" y1="832" x2="164" y2="890" stroke="{BLUE_BORDER}" stroke-width="1.8"/>
  <text id="keypoint-text" x="192" y="872" class="cn" font-size="25"><tspan fill="{BLUE}" font-weight="700">关键点：</tspan><tspan dx="10" fill="{NAVY}" font-weight="400">{escape(body)}</tspan></text>
'''


# ---------------------------------------------------------------------------
# Shared drawing helpers
# ---------------------------------------------------------------------------

BIT_PALETTE = {
    "plain": ("#FFFFFF", BLUE_BORDER, NAVY, "400", 1.5),
    "plain-green": ("#FFFFFF", GREEN_BORDER, NAVY, "400", 1.5),
    "blue": (BLUE_BG, BLUE, BLUE_TEXT, "700", 2.0),
    "blue-soft": (BLUE_BG_SOFT, BLUE_BORDER, NAVY, "400", 1.5),
    "green": (GREEN_BG, GREEN_BORDER, GREEN, "700", 2.0),
    "green-cell": ("#FFFFFF", GREEN_BORDER, NAVY, "400", 1.6),
    "orange": (ORANGE_BG, ORANGE, ORANGE_TEXT, "700", 2.2),
    "orange-soft": ("#FFFFFF", ORANGE, ORANGE_TEXT, "700", 2.0),
    "muted": ("#FFFFFF", LINE_DIV, MUTED, "400", 1.4),
    "purple": (PURPLE_BG, PURPLE, PURPLE, "700", 2.2),
    "purple-cell": ("#FFFFFF", PURPLE, PURPLE, "700", 2.0),
}


def bit_cell(cx: float, cy: float, bit: str | int, style: str = "plain",
             w: float = 44, h: float = 40, size: float = 21, rx: float = 9) -> str:
    """Draw one aligned bit cell; style key in BIT_PALETTE."""
    b = str(bit)
    fill, stroke, fg, weight, sw = BIT_PALETTE[style]
    return (
        f'  <rect x="{cx - w / 2:.1f}" y="{cy - h / 2:.1f}" width="{w:.1f}" height="{h:.1f}" '
        f'rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>\n'
        f'  <text x="{cx:.1f}" y="{cy + size * 0.35:.1f}" class="mono" fill="{fg}" '
        f'font-size="{size}" font-weight="{weight}" text-anchor="middle">{b}</text>\n'
    )


def bits_strip(cx0: float, pitch: float, cy: float, bits: str, style: str = "plain",
               w: float = 44, h: float = 40, size: float = 21, prefix: str = "") -> str:
    out = [prefix]
    for i, ch in enumerate(bits.replace(" ", "")):
        out.append(bit_cell(cx0 + i * pitch, cy, ch, style, w, h, size))
    return "".join(out)


def ovl(text: str) -> str:
    """Inline overline markup for <text>: a letter followed by '~' gets a real overline.

    Uses <tspan text-decoration="overline"> instead of combining marks (U+0305),
    which Pango/Menlo misplaces or drops at small sizes.
    """
    out: list[str] = []
    i = 0
    while i < len(text):
        ch = text[i]
        if ch == "~":
            i += 1
            continue
        neg = i + 1 < len(text) and text[i + 1] == "~"
        if neg:
            out.append(f'<tspan text-decoration="overline">{escape(ch)}</tspan>')
            i += 2
        else:
            out.append(escape(ch))
            i += 1
    return "".join(out)


MENLO_ADV = 0.602  # Menlo advance width in em


def logic_mono(x: float, y: float, expr: str, *, size: float = 21, fill: str = NAVY,
               weight: str = "700", anchor: str = "start", sw: float | None = None) -> str:
    """Standalone monospace logic expression with explicit overline lines.

    'A~B~' -> both A and B overlined (two separate bars with a small gap).
    The text itself is plain letters; each negated letter gets its own <line>.
    """
    chars: list[tuple[str, bool]] = []
    i = 0
    while i < len(expr):
        ch = expr[i]
        neg = i + 1 < len(expr) and expr[i + 1] == "~"
        chars.append((ch, neg))
        i += 2 if neg else 1
    adv = size * MENLO_ADV
    total = adv * len(chars)
    start = x - total / 2 if anchor == "middle" else (x - total if anchor == "end" else x)
    plain = "".join(c for c, _ in chars)
    out = [
        f'  <text x="{x:.1f}" y="{y:.1f}" class="mono" fill="{fill}" font-size="{size}" '
        f'font-weight="{weight}" text-anchor="{anchor}">{escape(plain)}</text>\n'
    ]
    lw = sw if sw is not None else max(1.8, size * 0.085)
    for idx, (_c, neg) in enumerate(chars):
        if not neg:
            continue
        x1 = start + idx * adv + size * 0.07
        x2 = start + (idx + 1) * adv - size * 0.07
        yy = y - size * 0.80
        out.append(
            f'  <line x1="{x1:.1f}" y1="{yy:.1f}" x2="{x2:.1f}" y2="{yy:.1f}" stroke="{fill}" '
            f'stroke-width="{lw:.1f}" stroke-linecap="round"/>\n'
        )
    return "".join(out)


def hline_hops(x1: float, x2: float, y: float, rails: list[tuple[float, float, float]], *,
                stroke: str, sw: float, r: float = 8.0, marker: str = "") -> str:
    """Horizontal wire from x1 to x2 with a small bridge (hop) over every vertical rail it crosses.

    Chapter-wide crossing convention (统一风格): horizontal wires stay continuous and jump
    over vertical rails with an r-px semicircular bridge; vertical rails stay continuous.
    rails = [(x, y_top, y_bottom), ...]; a rail is hopped only when it lies strictly inside
    (x1, x2) and the crossing y lies strictly inside (y_top, y_bottom), so wires that start
    or end on a rail are never hopped.
    """
    lo, hi = min(x1, x2), max(x1, x2)
    hops = sorted(
        rx for rx, ry1, ry2 in rails
        if lo + 6 < rx < hi - 6 and min(ry1, ry2) + 6 < y < max(ry1, ry2) - 6
    )
    d: list[str] = [f"M{x1:.1f} {y:.1f}"]
    cur = x1
    for rx in hops:
        d.append(f"H{rx - r:.1f}")
        d.append(f"A{r:.0f} {r:.0f} 0 0 1 {rx + r:.1f} {y:.1f}")
        cur = rx + r
    d.append(f"H{x2:.1f}")
    marker_attr = f' marker-end="url(#{marker})"' if marker else ""
    return (
        f'  <path d="{"".join(d)}" fill="none" stroke="{stroke}" stroke-width="{sw}" '
        f'stroke-linecap="round" stroke-linejoin="round"{marker_attr}/>\n'
    )


def pill(x: float, y: float, w: float, h: float, text: str, *, fill: str, stroke: str,
         fg: str, size: float = 18, weight: str = "700", rx: float = 12, sw: float = 1.8,
         cls: str = "cn", anchor: str = "middle") -> str:
    """Rounded pill with one centered line of text."""
    if anchor == "middle":
        tx = x + w / 2
    else:
        tx = x + 14
    ty = y + h / 2 + size * 0.35
    return (
        f'  <rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx}" '
        f'fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>\n'
        f'  <text x="{tx:.1f}" y="{ty:.1f}" class="{cls}" fill="{fg}" font-size="{size}" '
        f'font-weight="{weight}" text-anchor="{anchor}">{escape(text)}</text>\n'
    )


def not_gate(x: float, y: float, stroke: str = BLUE, fill: str = "#FFFFFF",
             size: float = 26, r: float = 6.5) -> str:
    """NOT gate pointing right; input at (x, y); returns triangle + bubble; output tip at x+size+2r."""
    return (
        f'  <path d="M{x:.1f} {y - 13:.1f}L{x + size:.1f} {y:.1f}L{x:.1f} {y + 13:.1f}Z" '
        f'fill="{fill}" stroke="{stroke}" stroke-width="2.2" stroke-linejoin="round"/>\n'
        f'  <circle cx="{x + size + r:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="#FFFFFF" '
        f'stroke="{stroke}" stroke-width="2.2"/>\n'
    )


def and_gate(x: float, y: float, *, w: float = 68, h: float = 56, fill: str = "#FFFFFF",
             stroke: str = BLUE_MID, fg: str = BLUE_TEXT, sw: float = 2.2,
             label: str = "与", label_size: float = 19) -> str:
    """AND gate: flat input edge at x, tip at x+w, centre line y. Inputs at (x, y±h/4)."""
    r = h / 2
    arc_start = x + w - r
    body = (
        f'  <path d="M{x:.1f} {y - r:.1f}H{arc_start:.1f}A{r:.1f} {r:.1f} 0 0 1 {arc_start:.1f} {y + r:.1f}'
        f'H{x:.1f}Z" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round"/>\n'
    )
    if label:
        body += (
            f'  <text x="{arc_start - 4:.1f}" y="{y + label_size * 0.35:.1f}" class="cn" fill="{fg}" '
            f'font-size="{label_size}" font-weight="700" text-anchor="middle">{label}</text>\n'
        )
    return body


def card(x: float, y: float, w: float, h: float, *, fill: str = "#FFFFFF", stroke: str = LINE_DIV,
         rx: float = 18, sw: float = 1.8, dash: str = "") -> str:
    dash_attr = f' stroke-dasharray="{dash}"' if dash else ""
    return (
        f'  <rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx}" '
        f'fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{dash_attr}/>\n'
    )


# ---------------------------------------------------------------------------
# 图 1：给四十格编号
# ---------------------------------------------------------------------------

def build_fig1_numbering() -> str:
    parts = [svg_open(
        "给四十格编号",
        "全班 40 个寄存器按学号 1~40 排成 8 列 5 行，第 17 格用橙色高亮；按数字键 1、再按 7 就能直接定位第 17 格，不必在 40 个开关里挨个找。右侧把规模缩小到 4 个 8 位寄存器，编号 00、01、10、11；要写的数同时送到四个寄存器的入口，这个编号就叫地址（address）。",
    )]
    parts.append(header_block(
        "给四十格编号",
        "40 个寄存器按学号排好：想找第 17 个，按 1、再按 7 就行——编号就是地址（address）。",
    ))

    # ---------------- 左侧：40 格 ----------------
    parts.append(f'''
  <rect x="54" y="150" width="784" height="640" rx="20" fill="#FFFFFF" stroke="{LINE_DIV}" stroke-width="1.8"/>
  <text x="80" y="188" class="cn navy" font-size="22" font-weight="700">40 个寄存器按学号 1~40 排好</text>
  <text x="80" y="216" class="cn muted" font-size="17">每个同学一个 8 位寄存器；要写谁，先得找到他</text>
''')
    x0, y0, cw, ch, gx, gy = 150, 238, 70, 46, 12, 12
    for n in range(1, 41):
        r, c = divmod(n - 1, 8)
        x = x0 + c * (cw + gx)
        y = y0 + r * (ch + gy)
        hot = n == 17
        fill = ORANGE_BG_DEEP if hot else GREEN_BG
        stroke = ORANGE if hot else GREEN_BORDER
        sw = 2.8 if hot else 1.6
        fg = ORANGE_TEXT if hot else NAVY
        parts.append(
            f'  <rect x="{x}" y="{y}" width="{cw}" height="{ch}" rx="10" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>\n'
            f'  <text x="{x + cw / 2:.0f}" y="{y + 29:.0f}" class="mono" fill="{fg}" font-size="{22 if hot else 20}" '
            f'font-weight="{700 if hot else 400}" text-anchor="middle">{n}</text>\n'
        )

    # 数字键：按 1、再按 7
    parts.append(f'''
  <text x="150" y="590" class="cn" fill="{BLUE_TEXT}" font-size="18" font-weight="700">数字键：先按 1，再按 7</text>
''')
    kx0, ky0, kw, kh, kg = 150, 602, 46, 42, 10
    for i, d in enumerate("123456789"):
        r, c = divmod(i, 3)
        x = kx0 + c * (kw + kg)
        y = ky0 + r * (kh + kg)
        hot = d in ("1", "7")
        fill = ORANGE_BG_DEEP if hot else BLUE_BG_SOFT
        stroke = ORANGE if hot else LINE_DIV
        fg = ORANGE_TEXT if hot else NAVY
        parts.append(
            f'  <rect x="{x}" y="{y}" width="{kw}" height="{kh}" rx="10" fill="{fill}" stroke="{stroke}" stroke-width="{2.2 if hot else 1.5}"/>\n'
            f'  <text x="{x + kw / 2:.0f}" y="{y + 28:.0f}" class="mono" fill="{fg}" font-size="21" '
            f'font-weight="{700 if hot else 400}" text-anchor="middle">{d}</text>\n'
        )
    # ①② 角标
    for d, badge in (("1", "1"), ("7", "2")):
        idx = "123456789".index(d)
        r, c = divmod(idx, 3)
        bx = kx0 + c * (kw + kg) + kw - 6
        by = ky0 + r * (kh + kg) + 6
        parts.append(
            f'  <circle cx="{bx}" cy="{by}" r="10" fill="{ORANGE}"/>\n'
            f'  <text x="{bx}" y="{by + 4.5}" class="mono" fill="#FFFFFF" font-size="13" font-weight="700" text-anchor="middle">{badge}</text>\n'
        )

    # 从数字键指向第 17 格的橙色折线（沿左侧留白上行，不穿过格子）
    parts.append(f'''
  <path d="M150 733H112V377H146" fill="none" stroke="{ORANGE}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" marker-end="url(#arrow-orange)"/>
  <circle cx="150" cy="733" r="4.5" fill="{ORANGE}"/>
  <text x="344" y="646" class="cn navy" font-size="21" font-weight="700">不必在 40 个开关里挨个数</text>
  <text x="344" y="684" class="cn navy" font-size="19">按 1 → 按 7，得到编号 <tspan class="mono" font-weight="700">17</tspan></text>
  <text x="344" y="724" class="cn" fill="{ORANGE_TEXT}" font-size="20" font-weight="700">编号 17 直接指向第 17 格（橙框）</text>
  <text x="344" y="762" class="cn muted" font-size="17">编号就是地址：告诉电路该找哪一格</text>
''')

    # ---------------- 右侧：4 个 8 位寄存器 ----------------
    parts.append(f'''
  <rect x="862" y="150" width="756" height="640" rx="20" fill="#FFFFFF" stroke="{LINE_DIV}" stroke-width="1.8"/>
  <text x="888" y="188" class="cn navy" font-size="22" font-weight="700">先把规模缩小到 4 格：编号 00、01、10、11</text>
  <text x="888" y="216" class="cn muted" font-size="17">要写的数同时送到四个寄存器的入口；这个编号就叫地址（address）</text>
''')
    # 数据源 D
    parts.append(pill(876, 244, 180, 52, "要写的数 D（8 位）", fill=PURPLE_BG, stroke=PURPLE,
                      fg=PURPLE, size=17, rx=14, sw=1.8))
    bus_x = 966
    rows_y = [264, 388, 512, 636]
    card_h = 106
    parts.append(
        f'  <path d="M{bus_x} 296V{rows_y[-1] + card_h / 2:.0f}" fill="none" stroke="{PURPLE}" stroke-width="3" stroke-linecap="round"/>\n'
    )
    for i, (addr, cy) in enumerate(zip(["00", "01", "10", "11"], [y + card_h / 2 for y in rows_y])):
        parts.append(
            f'  <rect x="1064" y="{rows_y[i]}" width="532" height="{card_h}" rx="16" fill="{GREEN_BG_SOFT}" stroke="{GREEN_BORDER}" stroke-width="1.8"/>\n'
            f'  <rect x="1080" y="{cy - 27:.0f}" width="70" height="54" rx="12" fill="{BLUE_BG}" stroke="{BLUE}" stroke-width="2"/>\n'
            f'  <text x="1115" y="{cy + 9:.0f}" class="mono" fill="{BLUE_TEXT}" font-size="25" font-weight="700" text-anchor="middle">{addr}</text>\n'
        )
        # 8 bit cells
        for k in range(8):
            parts.append(bit_cell(1182 + 52 * k, cy, "0", "green-cell", w=44, h=42, size=22))
        # D tap
        parts.append(
            f'  <path d="M{bus_x} {cy:.0f}H1058" fill="none" stroke="{PURPLE}" stroke-width="3" stroke-linecap="round" marker-end="url(#arrow-purple)"/>\n'
        )
        if i < 3:
            parts.append(f'  <circle cx="{bus_x}" cy="{cy:.0f}" r="5" fill="{PURPLE}"/>\n')
    parts.append(f'''
  <text x="876" y="750" class="cn muted" font-size="15">同一组 8 位，四格都看得到</text>
  <text x="1064" y="770" class="cn" fill="{BLUE_TEXT}" font-size="17" font-weight="700">编号 00、01、10、11 就是这四格的地址</text>
''')

    parts.append(keypoint_bar(
        "给每一格一个编号，要写哪一格就报编号；编号就是地址——电路按地址直接选中格子，不必挨个去数开关。"
    ))
    parts.append("</svg>\n")
    return "".join(parts)


# ---------------------------------------------------------------------------
# 图 2：两位地址怎样选中一格
# ---------------------------------------------------------------------------

def build_fig2_decoder() -> str:
    parts = [svg_open(
        "两位地址怎样选中一格？",
        "地址译码器：高位 A、低位 B 各自经非门得到 A̅、B̅，四根竖线 A、A̅、B、B̅ 两两进四只与门，输出 A̅B̅、A̅B、AB̅、AB 四根选中线。输入 10 时 A=1、B=0，只有 AB̅=1，恰好选中第 10 格；换成 01 时则只有 A̅B=1。",
    )]
    parts.append(header_block(
        "两位地址怎样选中一格？",
        "两位编号拆成高位 A、低位 B：各自取反，再两两相与——四根选中线里恰好一根为 1。",
    ))

    # 主面板
    parts.append(f'''
  <rect x="54" y="150" width="1076" height="640" rx="20" fill="#FFFFFF" stroke="{LINE_DIV}" stroke-width="1.8"/>
  <text x="80" y="188" class="cn navy" font-size="22" font-weight="700">地址译码器（address decoder）：2 位输入 → 4 根选中线</text>
  <text x="80" y="216" class="cn muted" font-size="16">{ovl("竖线是四根信号线 A、A~、B、B~；每只与门各取一根 A 线和一根 B 线，两两相与")}</text>
''')

    # 输入：A（高位）在上，B（低位）在下，均从左上方进入
    parts.append(f'''
  <rect x="84" y="264" width="150" height="44" rx="12" fill="{BLUE_BG}" stroke="{BLUE}" stroke-width="2"/>
  <text x="159" y="292" class="cn" fill="{BLUE_TEXT}" font-size="19" font-weight="700" text-anchor="middle">高位 A = 1</text>
  <rect x="84" y="324" width="150" height="44" rx="12" fill="{BLUE_BG}" stroke="{BLUE}" stroke-width="2"/>
  <text x="159" y="352" class="cn" fill="{BLUE_TEXT}" font-size="19" font-weight="700" text-anchor="middle">低位 B = 0</text>
''')

    xa, xna, xb, xnb = 270, 430, 600, 760
    y_a, y_b = 286, 346
    gate_x, gate_w, gate_h = 840, 68, 56
    ycs = [420, 496, 572, 648]

    # 竖线：A、Ā 由 A 行产生；B、B̄ 由 B 行产生。
    # 交叉约定：竖线连续；横线跨过竖线时画 8px 跨线桥（hline_hops 自动找出所有交叉）。
    rails = [(xa, y_a, 634), (xna, y_a, 482), (xb, y_b, 662), (xnb, y_b, 586)]
    parts.append(f'''
  <!-- A 行：A 进入，非门得到 Ā -->
  <path d="M234 {y_a}H{xa}" fill="none" stroke="{BLUE}" stroke-width="2.8" stroke-linecap="round"/>
  <path d="M{xa} {y_a}V634" fill="none" stroke="{BLUE}" stroke-width="2.8" stroke-linecap="round"/>
  <circle cx="{xa}" cy="{y_a}" r="5" fill="{BLUE}"/>
  <path d="M{xa} {y_a}H300" fill="none" stroke="{BLUE}" stroke-width="2.8" stroke-linecap="round"/>
''')
    parts.append(not_gate(300, y_a, stroke=BLUE))
    parts.append(f'''
  <path d="M339 {y_a}H{xna}" fill="none" stroke="{BLUE}" stroke-width="2.8" stroke-linecap="round"/>
  <path d="M{xna} {y_a}V482" fill="none" stroke="{BLUE}" stroke-width="2.8" stroke-linecap="round"/>
  <text x="320" y="{y_a + 32}" class="cn" fill="{BLUE_TEXT}" font-size="14" text-anchor="middle">非门</text>
''')
    # B 行：B 输入线跨过 A、Ā 两根竖线（自动加跨线桥）
    parts.append(hline_hops(234, xb, y_b, rails, stroke=BLUE, sw=2.8))
    parts.append(f'''
  <path d="M{xb} {y_b}V662" fill="none" stroke="{BLUE}" stroke-width="2.8" stroke-linecap="round"/>
  <circle cx="{xb}" cy="{y_b}" r="5" fill="{BLUE}"/>
  <path d="M{xb} {y_b}H630" fill="none" stroke="{BLUE}" stroke-width="2.8" stroke-linecap="round"/>
''')
    parts.append(not_gate(630, y_b, stroke=BLUE))
    parts.append(f'''
  <path d="M669 {y_b}H{xnb}" fill="none" stroke="{BLUE}" stroke-width="2.8" stroke-linecap="round"/>
  <path d="M{xnb} {y_b}V586" fill="none" stroke="{BLUE}" stroke-width="2.8" stroke-linecap="round"/>
  <text x="650" y="{y_b + 32}" class="cn" fill="{BLUE_TEXT}" font-size="14" text-anchor="middle">非门</text>
''')

    # 竖线名称（大号字母 + 显式上划线）与取值小徽标
    parts.append(logic_mono(xa, 260, "A", size=32, fill=NAVY, weight="700", anchor="middle", sw=2.8))
    parts.append(logic_mono(xna, 260, "A~", size=32, fill=NAVY, weight="700", anchor="middle", sw=2.8))
    parts.append(logic_mono(xb, 320, "B", size=32, fill=NAVY, weight="700", anchor="middle", sw=2.8))
    parts.append(logic_mono(xnb, 320, "B~", size=32, fill=NAVY, weight="700", anchor="middle", sw=2.8))
    for rx, ry, val in [(xa, 312, "1"), (xna, 312, "0"), (xb, 372, "0"), (xnb, 372, "1")]:
        parts.append(
            f'  <rect x="{rx - 19}" y="{ry - 13}" width="38" height="26" rx="8" fill="{BLUE_BG}" stroke="{BLUE}" stroke-width="1.6"/>\n'
            f'  <text x="{rx}" y="{ry + 5.5}" class="mono" fill="{BLUE_TEXT}" font-size="16" font-weight="700" text-anchor="middle">{val}</text>\n'
        )

    # 四只与门：每只取一根 A 线（上输入）+ 一根 B 线（下输入）
    gates = [
        (ycs[0], xna, xnb, "00"),
        (ycs[1], xna, xb, "01"),
        (ycs[2], xa, xnb, "10"),
        (ycs[3], xa, xb, "11"),
    ]
    for idx, (yc, ax, bx, addr) in enumerate(gates):
        hot = addr == "10"
        y_hi, y_lo = yc - 14, yc + 14

        # 上输入：A 系竖线 → 与门（跨过 B、B̄ 竖线处自动加跨线桥）
        # 竖线在此处是 T 形分支才画结点：A 线在门 10 处、Ā 线在门 00 处；其余是竖线末端拐弯
        if idx in (0, 2):
            parts.append(f'  <circle cx="{ax}" cy="{y_hi}" r="5" fill="{BLUE}"/>\n')
        parts.append(hline_hops(ax, gate_x, y_hi, rails, stroke=BLUE, sw=2.8))
        # 下输入：B 系竖线 → 与门（门 01 的横线跨过 B̄ 竖线，自动加跨线桥）；B 线在门 01 处是 T 形分支
        if idx in (0, 1):
            parts.append(f'  <circle cx="{bx}" cy="{y_lo}" r="5" fill="{BLUE}"/>\n')
        parts.append(hline_hops(bx, gate_x, y_lo, rails, stroke=BLUE, sw=2.8))

        # 与门
        if hot:
            parts.append(and_gate(gate_x, yc, w=gate_w, h=gate_h, fill=ORANGE_BG_DEEP, stroke=ORANGE, fg=ORANGE_TEXT, sw=3.0))
        else:
            parts.append(and_gate(gate_x, yc, w=gate_w, h=gate_h, fill=BLUE_BG_SOFT, stroke=BLUE_MID, fg=BLUE_TEXT, sw=2.2))

        # 输出线与值
        tip = gate_x + gate_w
        if hot:
            parts.append(f'  <path d="M{tip} {yc}H972" fill="none" stroke="{ORANGE}" stroke-width="3" stroke-linecap="round" marker-end="url(#arrow-orange)"/>\n')
            parts.append(f'  <rect x="978" y="{yc - 18}" width="40" height="36" rx="9" fill="{ORANGE_BG_DEEP}" stroke="{ORANGE}" stroke-width="2.2"/>\n')
            parts.append(f'  <text x="998" y="{yc + 7}" class="mono" fill="{ORANGE_TEXT}" font-size="20" font-weight="700" text-anchor="middle">1</text>\n')
            parts.append(f'  <text x="1030" y="{yc + 7}" class="cn" fill="{ORANGE_TEXT}" font-size="20" font-weight="700">选中 {addr}</text>\n')
        else:
            parts.append(f'  <path d="M{tip} {yc}H972" fill="none" stroke="{BLUE_MID}" stroke-width="2.4" stroke-linecap="round" marker-end="url(#arrow-mid)"/>\n')
            parts.append(f'  <rect x="978" y="{yc - 18}" width="40" height="36" rx="9" fill="#FFFFFF" stroke="{LINE_DIV}" stroke-width="1.5"/>\n')
            parts.append(f'  <text x="998" y="{yc + 7}" class="mono" fill="{MUTED}" font-size="20" text-anchor="middle">0</text>\n')
            parts.append(f'  <text x="1030" y="{yc + 7}" class="cn navy" font-size="19">选中 {addr}</text>\n')

    # 面板底部提示
    parts.append(f'''
  <line x1="80" y1="742" x2="1104" y2="742" stroke="{LINE_DIV}" stroke-width="1.6"/>
  <text x="80" y="772" class="cn navy" font-size="18">四只与门从上到下依次对应地址 <tspan class="mono" font-weight="700">00、01、10、11</tspan>；每只各取一根 A 线和一根 B 线，当前只有第 3 只（地址 10）输出 1。</text>
''')

    # ---------------- 右侧栏 ----------------
    parts.append(f'''
  <rect x="1150" y="150" width="468" height="290" rx="18" fill="{BLUE_BG_SOFT}" stroke="{BLUE_BORDER}" stroke-width="1.8"/>
  <text x="1174" y="190" class="cn" fill="{BLUE_TEXT}" font-size="21" font-weight="700">输入 10 时，四根线的值</text>
  <text x="1186" y="232" class="cn navy" font-size="17" font-weight="700">地址</text>
  <text x="1274" y="232" class="cn navy" font-size="17" font-weight="700">选中这一格的条件</text>
  <text x="1500" y="232" class="cn navy" font-size="17" font-weight="700">此时的值</text>
  <line x1="1174" y1="244" x2="1594" y2="244" stroke="{BLUE_DIV}" stroke-width="1.6"/>
''')
    rows = [("00", "A~B~", "0", 272), ("01", "A~B", "0", 314), ("10", "AB~", "1", 356), ("11", "AB", "0", 398)]
    for addr, cond, val, yy in rows:
        hot = addr == "10"
        if hot:
            parts.append(f'  <rect x="1166" y="{yy - 24}" width="436" height="40" rx="10" fill="{ORANGE_BG_DEEP}" stroke="{ORANGE}" stroke-width="1.8"/>\n')
        parts.append(f'  <text x="1196" y="{yy}" class="mono" fill="{ORANGE_TEXT if hot else NAVY}" font-size="21" font-weight="{700 if hot else 400}">{addr}</text>\n')
        parts.append(logic_mono(1274, yy, cond, size=21, fill=ORANGE_TEXT if hot else NAVY, weight="700" if hot else "400", sw=2.0))
        parts.append(f'  <text x="1512" y="{yy}" class="mono" fill="{ORANGE_TEXT if hot else MUTED}" font-size="21" font-weight="{700 if hot else 400}">{val}</text>\n')
        if not hot and addr != "11":
            parts.append(f'  <line x1="1174" y1="{yy + 14}" x2="1594" y2="{yy + 14}" stroke="{LINE_DIV}" stroke-width="1.2"/>\n')
    parts.append(f'''
  <text x="1174" y="426" class="cn" fill="{ORANGE_TEXT}" font-size="17" font-weight="700">四根线里恰好一根为 1：选中 10</text>

  <rect x="1150" y="456" width="468" height="150" rx="18" fill="{GREEN_BG}" stroke="{GREEN_BORDER}" stroke-width="1.8"/>
  <text x="1174" y="494" class="cn" fill="{GREEN}" font-size="20" font-weight="700">为什么恰好一根为 1？</text>
  <text x="1174" y="530" class="cn navy" font-size="18">{ovl("A 与 A~ 总有一个是 1，B 与 B~ 也总有一个是 1；")}</text>
  <text x="1174" y="562" class="cn navy" font-size="18">只有对应的那一只与门，能同时凑齐两个 1。</text>
  <text x="1174" y="592" class="cn" fill="{GREEN}" font-size="17" font-weight="700">地址一变，为 1 的那根线就跟着换。</text>

  <rect x="1150" y="622" width="468" height="168" rx="18" fill="{ORANGE_BG}" stroke="{ORANGE}" stroke-width="1.8"/>
  <text x="1174" y="660" class="cn" fill="{ORANGE_TEXT}" font-size="20" font-weight="700">换成地址 01 会怎样？</text>
  <text x="1174" y="696" class="cn navy" font-size="18">{ovl("A = 0、B = 1：A~ 变成 1、B~ 变成 0，")}</text>
  <text x="1174" y="728" class="cn navy" font-size="18">为 1 的选中线换成第 01 格。</text>
  <text x="1174" y="766" class="cn" fill="{ORANGE_TEXT}" font-size="17" font-weight="700">2 位 → 4 根；n 位 → 2ⁿ 根选中线</text>
''')

    parts.append(keypoint_bar(
        "两位地址各自取反再两两相与：不管输入什么，四根选中线里恰好一根为 1，它指向的那一格就是被选中的格子。"
    ))
    parts.append("</svg>\n")
    return "".join(parts)


# ---------------------------------------------------------------------------
# 图 3：总写使能 W 与 LOAD
# ---------------------------------------------------------------------------

def _mem_row(x: int, yc: int, addr: str, load: int, value: str, *,
             selected: bool, hot_load: bool, note: str = "", w: int = 664) -> str:
    """Compact register row: [第 xx 格] [LOAD badge] [8 bit cells] [note]."""
    out: list[str] = []
    if selected:
        fill, stroke, sw = ORANGE_BG, ORANGE, 2.4
    else:
        fill, stroke, sw = GREEN_BG_SOFT, GREEN_BORDER, 1.4
    out.append(f'  <rect x="{x}" y="{yc - 20}" width="{w}" height="40" rx="10" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>\n')
    out.append(f'  <text x="{x + 16}" y="{yc + 6}" class="cn" fill="{ORANGE_TEXT if selected else GREEN}" font-size="17" font-weight="700">第 {addr} 格</text>\n')
    out.append(f'  <text x="{x + 104}" y="{yc + 5}" class="mono" fill="{MUTED}" font-size="13" font-weight="700">LOAD</text>\n')
    if hot_load:
        out.append(f'  <rect x="{x + 150}" y="{yc - 15}" width="52" height="30" rx="8" fill="{ORANGE_BG_DEEP}" stroke="{ORANGE}" stroke-width="2.2"/>\n')
        out.append(f'  <text x="{x + 176}" y="{yc + 7}" class="mono" fill="{ORANGE_TEXT}" font-size="20" font-weight="700" text-anchor="middle">1</text>\n')
    else:
        out.append(f'  <rect x="{x + 150}" y="{yc - 15}" width="52" height="30" rx="8" fill="#FFFFFF" stroke="{LINE_DIV}" stroke-width="1.5"/>\n')
        out.append(f'  <text x="{x + 176}" y="{yc + 7}" class="mono" fill="{MUTED}" font-size="20" text-anchor="middle">0</text>\n')
    for k, ch in enumerate(value.replace(" ", "")):
        style = "orange-soft" if (selected and hot_load) else ("green-cell" if selected else "muted")
        out.append(bit_cell(x + 256 + 34 * k, yc, ch, style, w=30, h=30, size=17, rx=7))
    if note:
        weight = "700" if selected else "400"
        out.append(f'  <text x="{x + 532}" y="{yc + 6}" class="cn" fill="{ORANGE_TEXT if selected else MUTED}" font-size="15" font-weight="{weight}">{note}</text>\n')
    return "".join(out)


def build_fig3_write_enable() -> str:
    parts = [svg_open(
        "总写使能 W 与 LOAD",
        "思考题 1 的情形：四根选中线直接接四个寄存器的 LOAD 端，地址 10 让选中线 AB̅ = 1，下一个上升沿第 10 格就把入口的 0000 1101 收了进去，只想读也会误写。加上总写使能 W 后，每根选中线先和 W 各进一只与门：W = 0 时四格 LOAD 全为 0，换什么地址、入口放什么数都不写；W = 1 且地址 10 时只有 LOAD₁₀ = 1，上升沿才写入。",
    )]
    parts.append(header_block(
        "总写使能 W 与 LOAD：怎样管住「写」？",
        "选中线只管「选哪一格」；再加一个总开关 W 和每根选中线相与，才决定「写不写」。",
    ))

    # ================= 卡片 A：没有总开关 =================
    parts.append(card(54, 150, 1066, 306, fill="#FFFFFF", stroke=LINE_DIV, rx=20))
    parts.append(f'''
  <text x="80" y="190" class="cn" fill="{ORANGE_TEXT}" font-size="22" font-weight="700">① 没有总开关：选中线直接接 LOAD</text>
  <text x="1094" y="190" class="cn" fill="{ORANGE}" font-size="17" font-weight="700" text-anchor="end">思考题 1 的情形</text>
  <text x="80" y="220" class="cn navy" font-size="17">地址拨到 10：选中线 <tspan class="mono" font-weight="700">{ovl("AB~")}</tspan> = 1 直接送进第 10 格的 LOAD —— 可我们只想读</text>
''')
    rows_a = [
        ("00", 0, "0000 0000", False, ""),
        ("01", 0, "0000 0000", False, ""),
        ("10", 1, "0000 1101", True, "← 上升沿后被改写"),
        ("11", 0, "0000 0000", False, ""),
    ]
    ycs_a = [262, 308, 354, 400]
    parts.append(f'''
  <rect x="76" y="320" width="104" height="42" rx="12" fill="{BLUE_BG}" stroke="{BLUE}" stroke-width="2"/>
  <text x="128" y="348" class="cn" fill="{BLUE_TEXT}" font-size="19" font-weight="700" text-anchor="middle">地址 10</text>
  <path d="M180 341H194" fill="none" stroke="{BLUE}" stroke-width="2.6" stroke-linecap="round" marker-end="url(#arrow-blue)"/>
  <rect x="198" y="244" width="100" height="176" rx="14" fill="{BLUE_BG_SOFT}" stroke="{BLUE_BORDER}" stroke-width="1.8"/>
  <text x="248" y="322" class="cn" fill="{BLUE_TEXT}" font-size="17" font-weight="700" text-anchor="middle">地址</text>
  <text x="248" y="348" class="cn" fill="{BLUE_TEXT}" font-size="17" font-weight="700" text-anchor="middle">译码器</text>
  <text x="248" y="376" class="mono" fill="{MUTED}" font-size="13" text-anchor="middle">2 → 4</text>
''')
    for (addr, load, val, selected, note), yc in zip(rows_a, ycs_a):
        hot = load == 1
        if hot:
            parts.append(f'  <path d="M298 {yc}H424" fill="none" stroke="{ORANGE}" stroke-width="3" stroke-linecap="round" marker-end="url(#arrow-orange)"/>\n')
            parts.append(f'  <text x="306" y="{yc - 8}" class="cn" fill="{ORANGE_TEXT}" font-size="15" font-weight="700">选中 {addr}</text>\n')
        else:
            parts.append(f'  <path d="M298 {yc}H424" fill="none" stroke="{BLUE_MID}" stroke-width="2.4" stroke-linecap="round" marker-end="url(#arrow-mid)"/>\n')
            parts.append(f'  <text x="306" y="{yc - 8}" class="cn" fill="{BLUE_TEXT}" font-size="15">选中 {addr}</text>\n')
        parts.append(_mem_row(430, yc, addr, load, val, selected=selected, hot_load=hot, note=note))
    parts.append(f'''
  <text x="80" y="442" class="cn navy" font-size="17">结果：只想读，第 10 格却收到 <tspan class="mono" fill="{ORANGE_TEXT}" font-weight="700">LOAD = 1</tspan>，下一个上升沿把入口的 <tspan class="mono" font-weight="700">0000 1101</tspan> 收了进去。</text>
''')

    # ================= 卡片 B：加上总写使能 W =================
    parts.append(card(54, 472, 1066, 320, fill="#FFFFFF", stroke=LINE_DIV, rx=20))
    parts.append(f'''
  <text x="80" y="512" class="cn navy" font-size="22" font-weight="700">② 每根选中线先和总写使能 <tspan fill="{ORANGE_TEXT}">W</tspan> 相与，再进 LOAD</text>
  <text x="80" y="540" class="cn navy" font-size="17">W = 0（关）：地址照样选中第 10 格，但四只与门全被 W 关住，四格 LOAD 都是 0 —— 只想读就不会误写</text>
''')
    ycs_b = [586, 632, 678, 724]
    parts.append(f'''
  <rect x="76" y="634" width="104" height="42" rx="12" fill="{BLUE_BG}" stroke="{BLUE}" stroke-width="2"/>
  <text x="128" y="662" class="cn" fill="{BLUE_TEXT}" font-size="19" font-weight="700" text-anchor="middle">地址 10</text>
  <path d="M180 655H194" fill="none" stroke="{BLUE}" stroke-width="2.6" stroke-linecap="round" marker-end="url(#arrow-blue)"/>
  <rect x="198" y="556" width="100" height="192" rx="14" fill="{BLUE_BG_SOFT}" stroke="{BLUE_BORDER}" stroke-width="1.8"/>
  <text x="248" y="640" class="cn" fill="{BLUE_TEXT}" font-size="17" font-weight="700" text-anchor="middle">地址</text>
  <text x="248" y="666" class="cn" fill="{BLUE_TEXT}" font-size="17" font-weight="700" text-anchor="middle">译码器</text>
  <text x="248" y="694" class="mono" fill="{MUTED}" font-size="13" text-anchor="middle">2 → 4</text>

  <rect x="74" y="752" width="170" height="34" rx="10" fill="{ORANGE_BG}" stroke="{ORANGE}" stroke-width="1.8"/>
  <text x="159" y="774" class="cn" fill="{ORANGE_TEXT}" font-size="17" font-weight="700" text-anchor="middle">总写使能 W = 0</text>
  <path d="M244 769H322V594" fill="none" stroke="{ORANGE}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>
''')
    for i, ((addr, _l, _v, _s, _n), yc) in enumerate(zip(rows_a, ycs_b)):
        hot_sel = addr == "10"
        col = ORANGE if hot_sel else BLUE_MID
        sw = 3 if hot_sel else 2.4
        # 选中线（蓝/橙）跨过 W 总线时自动加跨线桥（第 1 行在总线顶端之上，无交叉）
        parts.append(hline_hops(298, 344, yc - 8, [(322, 594, 769)], stroke=col, sw=sw))
        if i > 0:
            parts.append(f'  <circle cx="322" cy="{yc + 8}" r="4.5" fill="{ORANGE}"/>\n')
        parts.append(f'  <path d="M322 {yc + 8}H344" fill="none" stroke="{ORANGE}" stroke-width="2.8" stroke-linecap="round"/>\n')
        parts.append(and_gate(344, yc, w=48, h=36, fill=ORANGE_BG, stroke=ORANGE, fg=ORANGE_TEXT, sw=2.2, label="与", label_size=16))
        parts.append(f'  <path d="M392 {yc}H424" fill="none" stroke="{ORANGE}" stroke-width="2.6" stroke-linecap="round" marker-end="url(#arrow-orange)"/>\n')
        parts.append(_mem_row(430, yc, addr, 0, "0000 0000", selected=hot_sel, hot_load=False,
                              note="选中了，但写不进" if hot_sel else ""))
    parts.append(f'''
  <text x="520" y="776" class="cn navy" font-size="17">若 <tspan class="mono" fill="{ORANGE_TEXT}" font-weight="700">W = 1</tspan> 且地址 10：只有 <tspan class="mono" fill="{ORANGE_TEXT}" font-weight="700">LOAD₁₀ = 1</tspan>，上升沿才写入第 10 格。</text>
''')

    # ================= 右侧栏 =================
    parts.append(f'''
  <rect x="1144" y="150" width="474" height="186" rx="18" fill="{ORANGE_BG}" stroke="{ORANGE}" stroke-width="1.8"/>
  <text x="1168" y="190" class="cn" fill="{ORANGE_TEXT}" font-size="20" font-weight="700">思考题 1：只想读，却写进去了</text>
  <text x="1168" y="228" class="cn navy" font-size="18">地址 10 一给，选中线 <tspan class="mono" font-weight="700">{ovl("AB~")}</tspan> 就变成 1；</text>
  <text x="1168" y="260" class="cn navy" font-size="18">它直接接 LOAD，第 10 格的 LOAD 就成了 1；</text>
  <text x="1168" y="292" class="cn navy" font-size="18">下一个上升沿，入口的数被收了进去。</text>
  <text x="1168" y="322" class="cn" fill="{ORANGE_TEXT}" font-size="17" font-weight="700">读之前，得先管住「写」。</text>

  <rect x="1144" y="352" width="474" height="196" rx="18" fill="{BLUE_BG_SOFT}" stroke="{BLUE_BORDER}" stroke-width="1.8"/>
  <text x="1168" y="392" class="cn" fill="{BLUE_TEXT}" font-size="20" font-weight="700">总写使能 W（Write Enable）</text>
  <text x="1168" y="428" class="cn navy" font-size="18">每根选中线再进一只与门，</text>
  <text x="1168" y="460" class="cn navy" font-size="18">另一头都接总开关 W：</text>
  <rect x="1168" y="476" width="424" height="50" rx="12" fill="#FFFFFF" stroke="{BLUE_BORDER}" stroke-width="1.6"/>
  <text x="1380" y="509" class="mono" fill="{BLUE_TEXT}" font-size="22" font-weight="700" text-anchor="middle">LOAD₁₀ = W · A · {ovl("B~")}</text>

  <rect x="1144" y="564" width="474" height="228" rx="18" fill="{GREEN_BG}" stroke="{GREEN_BORDER}" stroke-width="1.8"/>
  <text x="1168" y="604" class="cn" fill="{GREEN}" font-size="20" font-weight="700">W 的两种状态</text>
  <rect x="1168" y="620" width="426" height="66" rx="12" fill="#FFFFFF" stroke="{LINE_DIV}" stroke-width="1.5"/>
  <text x="1184" y="648" class="cn" fill="{ORANGE_TEXT}" font-size="18" font-weight="700">W = 0（关）</text>
  <text x="1184" y="674" class="cn navy" font-size="17">换什么地址、入口放什么数，LOAD 全为 0</text>
  <rect x="1168" y="700" width="426" height="72" rx="12" fill="{ORANGE_BG}" stroke="{ORANGE}" stroke-width="1.6"/>
  <text x="1184" y="728" class="cn" fill="{ORANGE_TEXT}" font-size="18" font-weight="700">W = 1（开）且地址 10</text>
  <text x="1184" y="756" class="cn navy" font-size="17">只有 LOAD₁₀ = 1，上升沿写入第 10 格</text>
''')

    parts.append(keypoint_bar(
        "W 是写入的总闸：W = 0 时四格 LOAD 全为 0，只读不会误写；W = 1 时只有被地址选中的那一格 LOAD = 1。"
    ))
    parts.append("</svg>\n")
    return "".join(parts)


# ---------------------------------------------------------------------------
# 图 4：八个四选一怎样读出 8 位
# ---------------------------------------------------------------------------

def build_fig4_read_mux() -> str:
    parts = [svg_open(
        "八个四选一怎样读出 8 位？",
        "四格寄存器的同一位进同一个 4 选 1：8 列共 8 个选择器，全部共用地址 A、B。地址 10 时，每个选择器都选 10 号口，把第 10 格的 0000 1101 原样送到出口 Q（13）。右侧放大 b₃ 这一位：四个输入 0、0、1、0，只有第 10 格是 1，所以 b₃ = 1。",
    )]
    parts.append(header_block(
        "八个四选一怎样读出 8 位？",
        "四格寄存器的同一位进同一个 4 选 1；8 个选择器共用地址 A、B，选出的 8 位就是读出的字节。",
    ))

    # ---------------- 主面板 ----------------
    parts.append(f'''
  <rect x="54" y="150" width="1096" height="640" rx="20" fill="#FFFFFF" stroke="{LINE_DIV}" stroke-width="1.8"/>
  <text x="80" y="188" class="cn navy" font-size="22" font-weight="700">四格各 8 位，每一位配一个 4 选 1</text>
  <text x="1126" y="188" class="cn muted" font-size="15" text-anchor="end">蓝＝共用地址 A、B　绿＝寄存器输出　橙＝被选中的一路　紫＝读出的位</text>
  <text x="80" y="214" class="cn muted" font-size="16">同一位的 4 个比特进同一个选择器；8 个选择器共用同一组地址 A、B</text>
''')
    cxs = [292 + 96 * k for k in range(8)]
    regs = [
        ("00", "0000 0000", False),
        ("01", "0000 0000", False),
        ("10", "0000 1101", True),
        ("11", "0000 0000", False),
    ]
    ycs = [246, 308, 370, 432]
    lane_off = [-68, -56, -44, -32]

    # 寄存器行
    for r, ((addr, val, hot), yc) in enumerate(zip(regs, ycs)):
        band_fill = ORANGE_BG if hot else "#FFFFFF"
        band_stroke = ORANGE if hot else GREEN_BORDER
        parts.append(
            f'  <rect x="96" y="{yc - 24}" width="900" height="48" rx="12" fill="{band_fill}" '
            f'stroke="{band_stroke}" stroke-width="{2.4 if hot else 1.6}"/>\n'
            f'  <text x="112" y="{yc + 6}" class="cn" fill="{ORANGE_TEXT if hot else GREEN}" font-size="18" '
            f'font-weight="700">第 {addr} 格</text>\n'
        )
        for k, (cx, ch) in enumerate(zip(cxs, val.replace(" ", ""))):
            parts.append(bit_cell(cx, yc, ch, "orange-soft" if hot else "green-cell", w=44, h=38, size=21))

    # 四选一：8 个，与位列对齐；每列 4 条竖线（lane）从四行同一位引下
    for k, cx in enumerate(cxs):
        for r in range(4):
            hot = regs[r][2]
            col = ORANGE if hot else GREEN_BORDER
            sw = 2.8 if hot else 2.2
            lx = cx + lane_off[r]
            yc = ycs[r]
            # 从比特格左边缘水平到竖线，再竖直下到选择器顶边
            parts.append(
                f'  <path d="M{cx - 22} {yc}H{lx}V516" fill="none" stroke="{col}" stroke-width="{sw}" '
                f'stroke-linecap="round" stroke-linejoin="round"/>\n'
            )
        # 选择器本体
        bx0, bw, by0, bh = cx - 86, 72, 516, 98
        parts.append(
            f'  <rect x="{bx0}" y="{by0}" width="{bw}" height="{bh}" rx="12" fill="#FFFFFF" stroke="{NAVY}" stroke-width="2.2"/>\n'
            f'  <text x="{cx - 50}" y="545" class="mono" fill="{NAVY}" font-size="18" font-weight="700" text-anchor="middle">4:1</text>\n'
            f'  <text x="{cx - 50}" y="563" class="mono" fill="{MUTED}" font-size="13" text-anchor="middle">MUX</text>\n'
            f'  <text x="{cx - 70}" y="604" class="mono" fill="{BLUE_TEXT}" font-size="12" font-weight="700" text-anchor="middle">S</text>\n'
        )

    # 共用地址总线：置于选择器下方，不横穿选择器本体；
    # 每个选择器由一根短线从总线底层接入 S 选择端（蓝点＝真连接），
    # 总线跨过 8 根紫色输出线时用统一的 8px 跨线桥（hline_hops）。
    q_bits = "00001101"
    out_rails = [(cx - 50, 614, 664) for cx in cxs]
    parts.append(hline_hops(174, 930, 644, out_rails, stroke=BLUE, sw=2.8))
    for cx in cxs:
        parts.append(f'  <circle cx="{cx - 70}" cy="644" r="4.5" fill="{BLUE}"/>\n')
        parts.append(
            f'  <path d="M{cx - 70} 644V614" fill="none" stroke="{BLUE}" stroke-width="2.4" '
            f'stroke-linecap="round" marker-end="url(#arrow-blue)"/>\n'
        )
    parts.append(f'''
  <rect x="66" y="606" width="108" height="56" rx="11" fill="{BLUE_BG}" stroke="{BLUE}" stroke-width="1.8"/>
  <text x="120" y="628" class="cn" fill="{BLUE_TEXT}" font-size="16" font-weight="700" text-anchor="middle">地址 10</text>
  <text x="120" y="650" class="mono" fill="{BLUE_TEXT}" font-size="13" text-anchor="middle">A=1  B=0</text>
''')

    # 选择器输出 → 出口 Q（先向下跨过地址总线，再折到对应比特格）
    for k, (cx, ch) in enumerate(zip(cxs, q_bits)):
        parts.append(
            f'  <path d="M{cx - 50} 614V664H{cx}V682" fill="none" stroke="{PURPLE}" stroke-width="2.8" '
            f'stroke-linecap="round" stroke-linejoin="round" marker-end="url(#arrow-purple)"/>\n'
        )
    parts.append(
        f'  <rect x="96" y="676" width="900" height="52" rx="12" fill="{PURPLE_BG}" stroke="{PURPLE}" stroke-width="1.8"/>\n'
        f'  <text x="112" y="700" class="cn" fill="{PURPLE}" font-size="19" font-weight="700">出口 Q</text>\n'
        f'  <text x="112" y="720" class="cn muted" font-size="14">读出的 8 位</text>\n'
    )
    for cx, ch in zip(cxs, q_bits):
        parts.append(bit_cell(cx, 702, ch, "purple-cell", w=44, h=38, size=21))
    parts.append(f'''
  <text x="80" y="762" class="cn navy" font-size="18">地址 <tspan class="mono" font-weight="700">10</tspan>（= 2）让 8 个选择器都选 10 号口：第 10 格的 <tspan class="mono" font-weight="700">0000 1101</tspan> 原样送到出口 Q，也就是地址 2 里放着 <tspan class="mono" fill="{PURPLE}" font-weight="700">13</tspan>。</text>
''')

    # ---------------- 右侧放大栏 ----------------
    parts.append(f'''
  <rect x="1170" y="150" width="448" height="640" rx="20" fill="#FFFFFF" stroke="{LINE_DIV}" stroke-width="1.8"/>
  <text x="1194" y="188" class="cn navy" font-size="21" font-weight="700">放大看 b₃ 这一位</text>
  <text x="1194" y="214" class="cn muted" font-size="16">四个输入是四格寄存器的第 3 位</text>
''')
    # 4:1 MUX 标准梯形：左竖边 300~560 收 4 个输入，右竖边 370~490 出 1 个输出，
    # 底斜边收 A、B 两根选择线（所有连线端点都落在梯形边上，不悬空）
    tx0, tx1 = 1340, 1500
    parts.append(
        f'  <path d="M{tx0} 300L{tx1} 370V490L{tx0} 560Z" fill="{PURPLE_BG}" stroke="{NAVY}" stroke-width="2.6" stroke-linejoin="round"/>\n'
        f'  <text x="1418" y="422" class="cn navy" font-size="21" font-weight="700" text-anchor="middle">4 选 1</text>\n'
        f'  <text x="1418" y="446" class="mono navy" font-size="15" text-anchor="middle">MUX</text>\n'
    )
    in_ys = [337, 399, 461, 523]
    in_vals = [("00", "0", False), ("01", "0", False), ("10", "1", True), ("11", "0", False)]
    for (addr, bit, hot), iy in zip(in_vals, in_ys):
        col = ORANGE if hot else GREEN_BORDER
        parts.append(
            f'  <text x="1194" y="{iy + 5}" class="cn" fill="{ORANGE_TEXT if hot else NAVY}" font-size="15" '
            f'font-weight="{700 if hot else 400}">第 {addr} 格</text>\n'
        )
        if hot:
            parts.append(
                f'  <rect x="1272" y="{iy - 18}" width="38" height="36" rx="9" fill="{ORANGE_BG_DEEP}" stroke="{ORANGE}" stroke-width="2.2"/>\n'
                f'  <text x="1291" y="{iy + 7}" class="mono" fill="{ORANGE_TEXT}" font-size="20" font-weight="700" text-anchor="middle">1</text>\n'
            )
            parts.append(f'  <path d="M1310 {iy}H{tx0}" fill="none" stroke="{ORANGE}" stroke-width="3" stroke-linecap="round" marker-end="url(#arrow-orange)"/>\n')
        else:
            parts.append(
                f'  <rect x="1272" y="{iy - 18}" width="38" height="36" rx="9" fill="#FFFFFF" stroke="{LINE_DIV}" stroke-width="1.5"/>\n'
                f'  <text x="1291" y="{iy + 7}" class="mono" fill="{MUTED}" font-size="20" text-anchor="middle">0</text>\n'
            )
            parts.append(f'  <path d="M1310 {iy}H{tx0}" fill="none" stroke="{GREEN_BORDER}" stroke-width="2.2" stroke-linecap="round" marker-end="url(#arrow-green)"/>\n')
    # 输出
    parts.append(f'''
  <path d="M{tx1} 430H1546" fill="none" stroke="{PURPLE}" stroke-width="3" stroke-linecap="round" marker-end="url(#arrow-purple)"/>
  <rect x="1554" y="410" width="42" height="40" rx="9" fill="{PURPLE_BG}" stroke="{PURPLE}" stroke-width="2.2"/>
  <text x="1575" y="438" class="mono" fill="{PURPLE}" font-size="21" font-weight="700" text-anchor="middle">1</text>
  <text x="1575" y="400" class="cn" fill="{PURPLE}" font-size="16" font-weight="700" text-anchor="middle">b₃ = 1</text>

  <!-- 选择端：地址 10 进梯形底斜边 -->
  <path d="M1380 600V541" fill="none" stroke="{BLUE}" stroke-width="2.8" stroke-linecap="round"/>
  <path d="M1470 600V502" fill="none" stroke="{BLUE}" stroke-width="2.8" stroke-linecap="round"/>
  <text x="1370" y="570" class="mono" fill="{BLUE_TEXT}" font-size="15" font-weight="700" text-anchor="end">A</text>
  <text x="1480" y="546" class="mono" fill="{BLUE_TEXT}" font-size="15" font-weight="700">B</text>
  <rect x="1320" y="600" width="280" height="86" rx="14" fill="{BLUE_BG_SOFT}" stroke="{BLUE_BORDER}" stroke-width="1.8"/>
  <text x="1460" y="630" class="cn" fill="{BLUE_TEXT}" font-size="18" font-weight="700" text-anchor="middle">选择端：地址 10</text>
  <text x="1344" y="662" class="mono" fill="{NAVY}" font-size="16">A = 1（高位）</text>
  <text x="1470" y="662" class="mono" fill="{NAVY}" font-size="16">B = 0（低位）</text>
  <text x="1194" y="724" class="cn navy" font-size="17">地址 10 选中 10 号口（第 3 个输入）：</text>
  <text x="1194" y="754" class="cn" fill="{PURPLE}" font-size="17" font-weight="700">b₃ = 1 送到出口；其余 7 位各有各的选择器。</text>
''')

    parts.append(keypoint_bar(
        "读的时候，每位配一个 4 选 1，8 个选择器共用同一组地址；地址 10 就把第 10 格的 8 位原样送到出口 Q。"
    ))
    parts.append("</svg>\n")
    return "".join(parts)


# ---------------------------------------------------------------------------
# 图 6：存储器的完整接线
# ---------------------------------------------------------------------------

FIG6_ROW_YCS = [296, 368, 440, 512]
FIG6_W_BUS, FIG6_CLK_BUS, FIG6_D_BUS = 224, 322, 352
FIG6_ROW_X = 400
FIG6_CELL_X0 = 616


def _fig6_row(addr: str, val: str, hot: bool, load: int, yc: int, *, row_x: int = 400,
              cell_x0: float = 616, row_w: float = 560) -> str:
    row_fill = ORANGE_BG if hot else GREEN_BG_SOFT
    row_stroke = ORANGE if hot else GREEN_BORDER
    out = (
        f'  <rect x="{row_x}" y="{yc - 28}" width="{row_w}" height="56" rx="12" fill="{row_fill}" stroke="{row_stroke}" '
        f'stroke-width="{2.4 if hot else 1.8}"/>\n'
        f'  <path d="M{row_x} {yc + 10}L{row_x + 10} {yc + 16}L{row_x} {yc + 22}Z" fill="#FFFFFF" stroke="{NAVY}" stroke-width="1.6" stroke-linejoin="round"/>\n'
        f'  <rect x="{row_x + 14}" y="{yc - 14}" width="76" height="28" rx="8" fill="#FFFFFF" stroke="{LINE_DIV if not load else ORANGE}" stroke-width="{1.4 if not load else 2.0}"/>\n'
        f'  <text x="{row_x + 52}" y="{yc + 5}" class="mono" fill="{ORANGE_TEXT if load else MUTED}" font-size="14" font-weight="700" text-anchor="middle">LOAD {load}</text>\n'
        f'  <text x="{row_x + 104}" y="{yc + 6}" class="cn" fill="{ORANGE_TEXT if hot else GREEN}" font-size="17" font-weight="700">第 {addr} 格</text>\n'
    )
    for k, ch in enumerate(val.replace(" ", "")):
        style = "orange-soft" if hot else "green-cell"
        out += bit_cell(cell_x0 + 42 * k, yc, ch, style, w=36, h=32, size=18, rx=8)
    return out


def build_fig6_full_wiring() -> str:
    parts = [svg_open(
        "存储器的完整接线",
        "一块 4×8 位的小存储器：地址 A、B 经地址译码器得到四根选中线，每根选中线先与总写使能 W 相与，再送进对应一格的 LOAD；公共 8 位数据入口 D 和时钟 CLK 同时送到四格；四格的 8 位输出经 8 个共用地址 A、B 的四选一汇到数据出口 Q。图中是读出状态：地址 10、W = 0，四格 LOAD 全为 0，第 10 格存着 0000 1101，出口 Q 读到 0000 1101（13）。",
    )]
    parts.append(header_block(
        "存储器的完整接线：把写和读装进同一块电路",
        "对外只需地址、数据、写使能和时钟四组信号；地址给稳就能读，写入要等上升沿。",
    ))

    parts.append(f'''
  <rect x="54" y="150" width="1190" height="640" rx="20" fill="#FFFFFF" stroke="{LINE_DIV}" stroke-width="1.8"/>
  <rect x="68" y="166" width="128" height="80" rx="14" fill="{BLUE_BG_SOFT}" stroke="{BLUE}" stroke-width="1.8"/>
  <text x="82" y="199" class="cn" fill="{BLUE_TEXT}" font-size="20" font-weight="700">地址 10</text>
  <text x="82" y="230" class="mono navy" font-size="14">A=1  B=0</text>
  <path d="M132 246V258" fill="none" stroke="{BLUE}" stroke-width="2.6" stroke-linecap="round" marker-end="url(#arrow-blue)"/>

  <path d="M196 184H1160V260" fill="none" stroke="{BLUE}" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round" marker-end="url(#arrow-blue)"/>
  <circle cx="196" cy="184" r="4.5" fill="{BLUE}"/>
  <text x="640" y="176" class="cn" fill="{BLUE_TEXT}" font-size="16" font-weight="700" text-anchor="middle">同一组地址 A、B 也送给读出的 8 个四选一</text>

  <rect x="72" y="262" width="132" height="290" rx="16" fill="{BLUE_BG_SOFT}" stroke="{BLUE_BORDER}" stroke-width="1.8"/>
  <text x="138" y="388" class="cn" fill="{BLUE_TEXT}" font-size="21" font-weight="700" text-anchor="middle">地址</text>
  <text x="138" y="416" class="cn" fill="{BLUE_TEXT}" font-size="21" font-weight="700" text-anchor="middle">译码器</text>
  <text x="138" y="450" class="cn muted" font-size="14" text-anchor="middle">2 位 → 4 根</text>
  <text x="138" y="474" class="cn muted" font-size="14" text-anchor="middle">选中线</text>

  <rect x="204" y="204" width="112" height="38" rx="11" fill="{ORANGE_BG}" stroke="{ORANGE}" stroke-width="1.8"/>
  <text x="260" y="229" class="cn" fill="{ORANGE_TEXT}" font-size="17" font-weight="700" text-anchor="middle">写使能 W</text>
  <rect x="322" y="204" width="204" height="38" rx="11" fill="{PURPLE_BG}" stroke="{PURPLE}" stroke-width="1.8"/>
  <text x="424" y="229" class="cn" fill="{PURPLE}" font-size="17" font-weight="700" text-anchor="middle">数据入口 D（8 位）</text>
''')

    regs = [
        ("00", "0000 0000", False, 0),
        ("01", "0000 0000", False, 0),
        ("10", "0000 1101", True, 0),
        ("11", "0000 0000", False, 0),
    ]
    ycs = FIG6_ROW_YCS
    w_bus, clk_bus, d_bus, row_x = FIG6_W_BUS, FIG6_CLK_BUS, FIG6_D_BUS, FIG6_ROW_X

    # 总线：竖线保持连续；横线跨过总线时画跨线桥（风格全章统一）
    bus_rails = [(w_bus, 242, ycs[3] + 8), (clk_bus, ycs[0] + 16, 619), (d_bus, 242, ycs[3] - 16)]
    parts.append(f'  <path d="M{w_bus} 242V{ycs[3] + 8}" fill="none" stroke="{ORANGE}" stroke-width="3" stroke-linecap="round"/>\n')
    parts.append(f'  <path d="M{d_bus} 242V{ycs[3] - 16}" fill="none" stroke="{PURPLE}" stroke-width="3" stroke-linecap="round"/>\n')
    parts.append(f'''
  <rect x="72" y="600" width="128" height="38" rx="11" fill="#FFFFFF" stroke="{NAVY}" stroke-width="1.8"/>
  <text x="136" y="625" class="cn navy" font-size="17" font-weight="700" text-anchor="middle">时钟 CLK</text>
  <path d="M200 619H{clk_bus}V{ycs[0] + 16}" fill="none" stroke="{NAVY}" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round"/>
''')

    for i, ((addr, val, hot, load), yc) in enumerate(zip(regs, ycs)):
        # 选中线：译码器 → 与门上输入（跨过 W 总线处自动加跨线桥）
        sel_col = ORANGE if hot else BLUE_MID
        sel_sw = 2.8 if hot else 2.4
        parts.append(hline_hops(204, 252, yc - 8, bus_rails, stroke=sel_col, sw=sel_sw))
        # W 抽头
        if i < 3:
            parts.append(f'  <circle cx="{w_bus}" cy="{yc + 8}" r="4.5" fill="{ORANGE}"/>\n')
        parts.append(f'  <path d="M{w_bus} {yc + 8}H252" fill="none" stroke="{ORANGE}" stroke-width="2.6" stroke-linecap="round"/>\n')
        parts.append(and_gate(252, yc, w=48, h=36, fill=ORANGE_BG, stroke=ORANGE, fg=ORANGE_TEXT, sw=2.2, label="与", label_size=16))
        # LOAD → 寄存器行（跨过 CLK、D 总线处自动加跨线桥）
        parts.append(hline_hops(300, row_x - 6, yc, bus_rails, stroke=ORANGE, sw=2.8, marker="arrow-orange-s"))
        # D 抽头（不跨任何总线）
        if i < 3:
            parts.append(f'  <circle cx="{d_bus}" cy="{yc - 16}" r="4.5" fill="{PURPLE}"/>\n')
        parts.append(hline_hops(d_bus, row_x - 6, yc - 16, bus_rails, stroke=PURPLE, sw=2.8, marker="arrow-purple-s"))
        # CLK 抽头（跨过 D 总线处自动加跨线桥）
        if i > 0:
            parts.append(f'  <circle cx="{clk_bus}" cy="{yc + 16}" r="4.5" fill="{NAVY}"/>\n')
        parts.append(hline_hops(clk_bus, row_x, yc + 16, bus_rails, stroke=NAVY, sw=2.6))
        parts.append(_fig6_row(addr, val, hot, load, yc, row_x=row_x, cell_x0=FIG6_CELL_X0))

    # 读输出 → 选择器块
    for (addr, val, hot, load), yc in zip(regs, ycs):
        parts.append(f'  <path d="M960 {yc}H1004" fill="none" stroke="{PURPLE}" stroke-width="2.8" stroke-linecap="round" marker-end="url(#arrow-purple)"/>\n')
        parts.append(f'  <text x="982" y="{yc - 7}" class="mono" fill="{PURPLE}" font-size="14" font-weight="700" text-anchor="middle">8</text>\n')

    # 读选择器块
    parts.append(f'''
  <rect x="1010" y="266" width="210" height="292" rx="16" fill="{PURPLE_BG}" stroke="{PURPLE}" stroke-width="2"/>
  <text x="1115" y="310" class="cn" fill="{PURPLE}" font-size="21" font-weight="700" text-anchor="middle">8 个四选一</text>
  <text x="1115" y="338" class="cn navy" font-size="16" text-anchor="middle">每个选择器管一位</text>
  <text x="1115" y="364" class="cn muted" font-size="15" text-anchor="middle">b₇ … b₀ 各配一个</text>
  <line x1="1032" y1="386" x2="1198" y2="386" stroke="{PURPLE}" stroke-width="1.4" stroke-dasharray="6 6"/>
  <text x="1115" y="420" class="cn" fill="{BLUE_TEXT}" font-size="16" font-weight="700" text-anchor="middle">共用地址 A、B</text>
  <text x="1115" y="446" class="cn navy" font-size="15" text-anchor="middle">地址 10 → 都选 10 号口</text>
  <text x="1115" y="524" class="cn" fill="{PURPLE}" font-size="15" font-weight="700" text-anchor="middle">8 位 → 出口 Q</text>
  <path d="M1115 558V590" fill="none" stroke="{PURPLE}" stroke-width="3" stroke-linecap="round" marker-end="url(#arrow-purple)"/>
  <text x="1130" y="580" class="mono" fill="{PURPLE}" font-size="14" font-weight="700">8 位</text>

  <rect x="1010" y="596" width="210" height="104" rx="14" fill="{PURPLE_BG}" stroke="{PURPLE}" stroke-width="1.8"/>
  <text x="1115" y="630" class="cn" fill="{PURPLE}" font-size="19" font-weight="700" text-anchor="middle">数据出口 Q</text>
  <text x="1115" y="656" class="cn navy" font-size="15" text-anchor="middle">读出的 8 位</text>
  <text x="1115" y="682" class="mono" fill="{PURPLE}" font-size="16" font-weight="700" text-anchor="middle">0000 1101 = 13</text>

  <rect x="72" y="652" width="446" height="134" rx="16" fill="{BLUE_BG_SOFT}" stroke="{BLUE_BORDER}" stroke-width="1.8"/>
  <text x="96" y="686" class="cn" fill="{BLUE_TEXT}" font-size="19" font-weight="700">读：地址给稳，出口就有效</text>
  <text x="96" y="716" class="cn navy" font-size="17">地址 10 → 8 个四选一都选 10 号口</text>
  <text x="96" y="744" class="cn navy" font-size="17">Q 立刻变成 0000 1101，不用等时钟</text>
  <text x="96" y="772" class="cn" fill="{BLUE_TEXT}" font-size="16" font-weight="700">读走组合逻辑，不会改动任何一格</text>

  <rect x="538" y="652" width="450" height="134" rx="16" fill="{ORANGE_BG}" stroke="{ORANGE}" stroke-width="1.8"/>
  <text x="562" y="686" class="cn" fill="{ORANGE_TEXT}" font-size="19" font-weight="700">写：W = 1 且等到上升沿</text>
  <text x="562" y="716" class="cn navy" font-size="17">W = 1 且地址 10 → 只有 LOAD₁₀ = 1</text>
  <text x="562" y="744" class="cn navy" font-size="17">上升沿一到，只有那格收下 D</text>
  <text x="562" y="772" class="cn" fill="{ORANGE_TEXT}" font-size="16" font-weight="700">W = 0 时四格 LOAD 全为 0，写不进去</text>
''')

    # ---------------- 右侧栏 ----------------
    parts.append(f'''
  <rect x="1264" y="150" width="354" height="226" rx="18" fill="{BLUE_BG_SOFT}" stroke="{BLUE_BORDER}" stroke-width="1.8"/>
  <text x="1288" y="190" class="cn" fill="{BLUE_TEXT}" font-size="20" font-weight="700">对外只露出 5 组引脚</text>
  <text x="1288" y="226" class="cn navy" font-size="16"><tspan font-weight="700">地址 A、B</tspan>（2 位）→ 选哪一格</text>
  <text x="1288" y="258" class="cn navy" font-size="16"><tspan font-weight="700">数据入口 D</tspan>（8 位）→ 要写的数</text>
  <text x="1288" y="290" class="cn navy" font-size="16"><tspan font-weight="700">写使能 W</tspan>（1 位）→ 写不写</text>
  <text x="1288" y="322" class="cn navy" font-size="16"><tspan font-weight="700">时钟 CLK</tspan> → 上升沿才写</text>
  <text x="1288" y="354" class="cn navy" font-size="16"><tspan font-weight="700">数据出口 Q</tspan>（8 位）→ 读出的数</text>

  <rect x="1264" y="392" width="354" height="176" rx="18" fill="{GREEN_BG}" stroke="{GREEN_BORDER}" stroke-width="1.8"/>
  <text x="1288" y="432" class="cn" fill="{GREEN}" font-size="20" font-weight="700">一格 8 位 = 1 个字节</text>
  <text x="1288" y="468" class="cn navy" font-size="17">这块小存储器 4 格，共 4 字节。</text>
  <text x="1288" y="500" class="cn navy" font-size="17">真实的大容量内存会用更</text>
  <text x="1288" y="532" class="cn navy" font-size="17">省地方的存储单元，但对外</text>
  <text x="1288" y="558" class="cn" fill="{GREEN}" font-size="16" font-weight="700">仍是这几组信号。</text>

  <rect x="1264" y="584" width="354" height="206" rx="18" fill="{PURPLE_BG}" stroke="{PURPLE}" stroke-width="1.8"/>
  <text x="1288" y="624" class="cn" fill="{PURPLE}" font-size="19" font-weight="700">为什么读不用等时钟？</text>
  <text x="1288" y="660" class="cn navy" font-size="17">读出走的是组合逻辑：地址一变，</text>
  <text x="1288" y="690" class="cn navy" font-size="17">选择器立刻跟着换。</text>
  <text x="1288" y="724" class="cn navy" font-size="17">写入要等上升沿：边沿到了，</text>
  <text x="1288" y="754" class="cn navy" font-size="17">寄存器才收下 D。</text>
''')

    parts.append(keypoint_bar(
        "地址译码选格、W 决定写不写、D 同时送到四格；读出走 8 个四选一，地址给稳即可读，写入等上升沿。"
    ))
    parts.append("</svg>\n")
    return "".join(parts)


# ---------------------------------------------------------------------------
# 图 7：地址线越多，能找到的格子越多
# ---------------------------------------------------------------------------

def build_fig7_address_lines() -> str:
    parts = [svg_open(
        "地址线越多，能找到的格子越多",
        "n 根地址线能区分 2ⁿ 个位置，编号从 0 起、最大 2ⁿ − 1。40 个位置从 0 编到 39：5 根只有 32 格（0~31），第 32~39 格够不着；6 根有 64 格（0~63），全部装得下还空 24 格；8 根有 256 格，每格放 1 字节就是 256 字节。",
    )]
    parts.append(header_block(
        "地址线越多，能找到的格子越多",
        "n 根地址线能区分 2ⁿ 个位置，编号从 0 开始，最大是 2ⁿ − 1。",
    ))

    # ---------------- 左侧：40 个位置 ----------------
    parts.append(f'''
  <rect x="54" y="150" width="976" height="640" rx="20" fill="#FFFFFF" stroke="{LINE_DIV}" stroke-width="1.8"/>
  <text x="80" y="188" class="cn navy" font-size="22" font-weight="700">40 个位置，从 0 编到 39：要几根地址线？</text>
  <text x="80" y="214" class="cn muted" font-size="16">编号 0~39 排成 8 列 5 行；5 根只编到 31，6 根能编到 63。</text>
''')
    # 公式小条
    chips = [
        ("2 根 → 4 格", BLUE_BG_SOFT, BLUE_BORDER, NAVY, 1.5),
        ("3 根 → 8 格", BLUE_BG_SOFT, BLUE_BORDER, NAVY, 1.5),
        ("4 根 → 16 格", BLUE_BG_SOFT, BLUE_BORDER, NAVY, 1.5),
        ("5 根 → 32 格", ORANGE_BG, ORANGE, ORANGE_TEXT, 2.0),
        ("6 根 → 64 格", GREEN_BG, GREEN_BORDER, GREEN, 2.0),
        ("8 根 → 256 格", PURPLE_BG, PURPLE, PURPLE, 2.0),
    ]
    for i, (txt, fill, stroke, fg, sw) in enumerate(chips):
        x = 80 + i * 150
        parts.append(pill(x, 232, 142, 38, txt, fill=fill, stroke=stroke, fg=fg, size=16, rx=10, sw=sw))

    # 40 格：8 列 × 5 行，编号 0..39
    x0, y0, cw, ch, gx, gy = 100, 294, 92, 54, 12, 12
    for n in range(40):
        r, c = divmod(n, 8)
        x = x0 + c * (cw + gx)
        y = y0 + r * (ch + gy)
        if n <= 31:
            fill, stroke, fg, sw, weight = GREEN_BG, GREEN_BORDER, NAVY, 1.6, "400"
        else:
            fill, stroke, fg, sw, weight = ORANGE_BG, ORANGE, ORANGE_TEXT, 2.2, "700"
        parts.append(
            f'  <rect x="{x}" y="{y}" width="{cw}" height="{ch}" rx="10" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>\n'
            f'  <text x="{x + cw / 2:.0f}" y="{y + 35:.0f}" class="mono" fill="{fg}" font-size="21" font-weight="{weight}" text-anchor="middle">{n}</text>\n'
        )
    parts.append(f'''
  <text x="932" y="566" class="cn" fill="{ORANGE_TEXT}" font-size="15" font-weight="700">5 根时</text>
  <text x="932" y="588" class="cn" fill="{ORANGE_TEXT}" font-size="15" font-weight="700">选不到</text>

  <rect x="80" y="638" width="926" height="54" rx="12" fill="{ORANGE_BG}" stroke="{ORANGE}" stroke-width="1.6"/>
  <text x="100" y="672" class="cn navy" font-size="17"><tspan fill="{ORANGE_TEXT}" font-weight="700">5 根：</tspan>2⁵ = 32 格（编号 0~31）→ 第 32~39 格够不着，不够用</text>
  <rect x="80" y="702" width="926" height="54" rx="12" fill="{GREEN_BG}" stroke="{GREEN_BORDER}" stroke-width="1.6"/>
  <text x="100" y="736" class="cn navy" font-size="17"><tspan fill="{GREEN}" font-weight="700">6 根：</tspan>2⁶ = 64 格（编号 0~63）→ 0~39 全部装得下，还空 24 格</text>
  <text x="80" y="778" class="cn muted" font-size="16">编号从 0 开始，所以 n 根地址线能编出的最大编号是 2ⁿ − 1。</text>
''')

    # ---------------- 右侧：8 根 → 256 格 ----------------
    parts.append(f'''
  <rect x="1050" y="150" width="568" height="640" rx="20" fill="#FFFFFF" stroke="{LINE_DIV}" stroke-width="1.8"/>
  <text x="1076" y="188" class="cn navy" font-size="22" font-weight="700">8 根地址线：256 格，每格 1 字节</text>
  <text x="1076" y="214" class="cn muted" font-size="16">8 根能编出 2⁸ = 256 个地址（0~255），排成 16 × 16</text>
''')
    gx0, gy0, cell, gap = 1092, 262, 20, 3
    for r in range(16):
        for c in range(16):
            n = r * 16 + c
            x = gx0 + c * (cell + gap)
            y = gy0 + r * (cell + gap)
            if n == 0:
                fill, stroke, sw = BLUE_BG, BLUE, 1.8
            elif n == 255:
                fill, stroke, sw = ORANGE_BG, ORANGE, 2.0
            else:
                fill, stroke, sw = BLUE_BG_SOFT, "#C9D9EC", 1.0
            parts.append(f'  <rect x="{x}" y="{y}" width="{cell}" height="{cell}" rx="3" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>\n')
    grid_right = gx0 + 16 * (cell + gap) - gap
    parts.append(f'''
  <text x="{grid_right + 14}" y="277" class="cn" fill="{BLUE_TEXT}" font-size="15" font-weight="700">← 地址 0</text>
  <text x="{grid_right + 14}" y="622" class="cn" fill="{ORANGE_TEXT}" font-size="15" font-weight="700">← 地址 255</text>
  <text x="1092" y="662" class="cn navy" font-size="18" font-weight="700">16 × 16 = 256 格，每格放 1 个字节</text>
  <rect x="1092" y="680" width="484" height="50" rx="12" fill="{PURPLE_BG}" stroke="{PURPLE}" stroke-width="1.6"/>
  <text x="1334" y="712" class="cn" fill="{PURPLE}" font-size="21" font-weight="700" text-anchor="middle">256 格 × 1 字节 = 256 字节</text>
  <text x="1092" y="764" class="cn muted" font-size="16">所以 8 根地址线能直接找到 256 个字节里的任意一个。</text>
''')

    parts.append(keypoint_bar(
        "n 根地址线能区分 2ⁿ 个位置：5 根只够 32 格，6 根 64 格，8 根 256 格；每格放 1 字节，就是 256 字节。"
    ))
    parts.append("</svg>\n")
    return "".join(parts)


# ---------------------------------------------------------------------------
# 图 8：随机存取与断电以后
# ---------------------------------------------------------------------------

def build_fig8_random_access() -> str:
    parts = [svg_open(
        "随机存取，以及断电以后",
        "按地址可以直接从第 3 格跳到第 37 格，不必经过中间的格子，这叫随机存取（Random Access）。平时说的内存条是随机存取存储器（RAM，Random Access Memory），断电后通常丢失内容；开机最先执行的命令放在断电仍能保存的只读存储器（ROM，Read-Only Memory）或闪存里。下一章前，先把 3 存到 256 格存储器的地址 20、5 存到地址 21。",
    )]
    parts.append(header_block(
        "随机存取，以及断电以后",
        "按地址能一步跳到任意一格；断电后 RAM 通常丢失内容，开机最先执行的命令放在 ROM 或闪存里。",
    ))

    # ---------------- 左侧：随机存取 ----------------
    parts.append(f'''
  <rect x="54" y="150" width="976" height="640" rx="20" fill="#FFFFFF" stroke="{LINE_DIV}" stroke-width="1.8"/>
  <text x="80" y="188" class="cn navy" font-size="22" font-weight="700">随机存取：按地址一步跳到任意一格</text>
  <text x="80" y="214" class="cn muted" font-size="16">学号从 3 换到 37，不用把中间的同学挨个叫一遍。</text>
''')
    x0, y0, cw, ch, gx, gy = 100, 246, 90, 46, 10, 10
    for n in range(40):
        r, c = divmod(n, 8)
        x = x0 + c * (cw + gx)
        y = y0 + r * (ch + gy)
        if n == 3:
            fill, stroke, fg, sw, weight = BLUE_BG, BLUE, BLUE_TEXT, 2.8, "700"
        elif n == 37:
            fill, stroke, fg, sw, weight = ORANGE_BG, ORANGE, ORANGE_TEXT, 2.8, "700"
        else:
            fill, stroke, fg, sw, weight = "#FFFFFF", LINE_DIV, MUTED, 1.4, "400"
        parts.append(
            f'  <rect x="{x}" y="{y}" width="{cw}" height="{ch}" rx="10" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>\n'
            f'  <text x="{x + cw / 2:.0f}" y="{y + 30:.0f}" class="mono" fill="{fg}" font-size="20" font-weight="{weight}" text-anchor="middle">{n}</text>\n'
        )
    # 一步直达的橙色折线：沿左侧与下方留白走，不穿过任何格子
    parts.append(f'''
  <path d="M445 246V230H82V560H645V522" fill="none" stroke="{ORANGE}" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round" marker-end="url(#arrow-orange)"/>
  <circle cx="445" cy="246" r="5" fill="{ORANGE}"/>
  <text x="360" y="550" class="cn" fill="{ORANGE_TEXT}" font-size="17" font-weight="700" text-anchor="middle">从 3 出发，按地址 37：一步直达，中间 33 格看都不用看</text>
  <text x="658" y="542" class="cn" fill="{ORANGE_TEXT}" font-size="15" font-weight="700">跳到 37</text>

  <rect x="80" y="592" width="926" height="54" rx="12" fill="#FFFFFF" stroke="{LINE_DIV}" stroke-width="1.6" stroke-dasharray="7 6"/>
  <text x="100" y="626" class="cn muted" font-size="17"><tspan font-weight="700">挨个叫（不用这样）：</tspan>3 → 4 → 5 → … → 37，要叫 34 次</text>
  <rect x="80" y="658" width="926" height="54" rx="12" fill="{BLUE_BG_SOFT}" stroke="{BLUE_BORDER}" stroke-width="1.8"/>
  <text x="100" y="692" class="cn navy" font-size="18"><tspan fill="{BLUE_TEXT}" font-weight="700">随机存取：</tspan>3 → 37，按地址直接找到，一步到位</text>
  <text x="80" y="750" class="cn navy" font-size="18">这种直接按地址访问任意位置的方式，叫<tspan fill="{BLUE_TEXT}" font-weight="700">随机存取</tspan>（Random Access）。</text>
  <text x="80" y="780" class="cn muted" font-size="15">3 和 37 之间隔了多少格，都不影响这一次访问。</text>
''')

    # ---------------- 右侧：断电以后 ----------------
    parts.append(f'''
  <rect x="1050" y="150" width="568" height="180" rx="18" fill="{BLUE_BG_SOFT}" stroke="{BLUE_BORDER}" stroke-width="1.8"/>
  <text x="1074" y="190" class="cn" fill="{BLUE_TEXT}" font-size="20" font-weight="700">RAM：随机存取存储器</text>
  <text x="1074" y="224" class="cn navy" font-size="17">Random Access Memory，平时说的内存条就是它。</text>
  <text x="1074" y="256" class="cn navy" font-size="17">按地址直接找到任意一格，不用从头挨个找。</text>
  <text x="1074" y="296" class="cn" fill="{ORANGE_TEXT}" font-size="17" font-weight="700">断电以后，里面存的内容通常会丢失。</text>

  <rect x="1050" y="346" width="568" height="164" rx="18" fill="{GREEN_BG}" stroke="{GREEN_BORDER}" stroke-width="1.8"/>
  <text x="1074" y="386" class="cn" fill="{GREEN}" font-size="20" font-weight="700">ROM 与闪存：断电也记得</text>
  <text x="1074" y="420" class="cn navy" font-size="17">只读存储器（ROM，Read-Only Memory）或闪存里，</text>
  <text x="1074" y="450" class="cn navy" font-size="17">预先放着开机最先执行的几条命令。</text>
  <text x="1074" y="484" class="cn" fill="{GREEN}" font-size="17" font-weight="700">断电以后内容仍在，开机就能读出来执行。</text>

  <rect x="1050" y="526" width="568" height="264" rx="18" fill="{PURPLE_BG}" stroke="{PURPLE}" stroke-width="1.8"/>
  <text x="1074" y="562" class="cn" fill="{PURPLE}" font-size="19" font-weight="700">下一章前：先往 256 格里存两个数</text>
''')
    # 迷你 16×16 网格
    mgx, mgy, mcell, mgap = 1074, 580, 10, 2
    for r in range(16):
        for c in range(16):
            n = r * 16 + c
            x = mgx + c * (mcell + mgap)
            y = mgy + r * (mcell + mgap)
            if n in (20, 21):
                fill, stroke, sw = ORANGE_BG_DEEP, ORANGE, 1.6
            else:
                fill, stroke, sw = BLUE_BG_SOFT, "#D5E2F2", 0.7
            parts.append(f'  <rect x="{x}" y="{y}" width="{mcell}" height="{mcell}" rx="2" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>\n')
    parts.append(f'''
  <text x="1290" y="612" class="cn navy" font-size="16"><tspan fill="{ORANGE_TEXT}" font-weight="700">地址 20</tspan> ← 3（0000 0011）</text>
  <text x="1290" y="646" class="cn navy" font-size="16"><tspan fill="{ORANGE_TEXT}" font-weight="700">地址 21</tspan> ← 5（0000 0101）</text>
  <text x="1290" y="684" class="cn navy" font-size="16">下一章：直接到这里取 3 和 5，</text>
  <text x="1290" y="712" class="cn navy" font-size="16">让它们做一次加法。</text>
  <text x="1290" y="752" class="cn muted" font-size="14">左边 16 × 16 的橙框两格就是 20、21。</text>
''')

    parts.append(keypoint_bar(
        "随机存取是按地址直接跳到任意一格；RAM 断电会丢内容，开机命令放在断电仍保存的 ROM 或闪存里。"
    ))
    parts.append("</svg>\n")
    return "".join(parts)


# ---------------------------------------------------------------------------
# 图 5：存储器一次写与一次读（GIF 母版：每一帧都由状态重新生成）
# ---------------------------------------------------------------------------

GIF_STEPS = [
    "准备写入：地址 10，W = 1",
    "上升沿到：写入第 10 格",
    "关掉 W：四格 LOAD 全 0",
    "换入口数据：写不进",
    "地址拨到 01：读第 01 格",
    "拨回 10：读到 0000 1101",
]


def build_gif_frames() -> list[dict]:
    frames: list[dict] = []

    def add(step: int, pill: str, banner: str, addr: str, w: int, d: str,
            regs: list[str], lines: list[tuple[str, str, bool]]) -> None:
        idx = int(addr, 2)
        assert regs[idx] is not None
        frames.append(dict(
            step=step, pill=pill, banner=banner, addr=addr, a=addr[0], b=addr[1],
            w=w, d=d, regs=list(regs), q=regs[idx], lines=lines,
            load=[1 if (w and i == idx) else 0 for i in range(4)],
            accent=ORANGE if step <= 3 else PURPLE,
        ))

    z = "0000 0000"
    v13 = "0000 1101"
    add(0, "① 准备写入 · 上升沿前",
        "地址拨到 10，入口 D = 0000 1101，W = 1：只有第 10 格 LOAD = 1，等上升沿。",
        "10", 1, v13, [z, z, z, z], [
            ('地址 10 让选中线 <tspan class="mono" font-weight="700">' + ovl("AB~") + '</tspan> = 1；W = 1 放行，四格 LOAD = 0 0 1 0', NAVY, False),
            ("只有第 10 格准备收数，其余三格 LOAD = 0，纹丝不动", NAVY, False),
            ("此刻还没来上升沿，四格内容都还是 0000 0000", ORANGE_TEXT, True),
        ])
    add(1, "② 上升沿到 · 写入第 10 格",
        "上升沿一到，第 10 格收下 0000 1101；其余三格 LOAD = 0，保持 0000 0000。",
        "10", 1, v13, [z, z, v13, z], [
            ("四格共用同一个时钟：上升沿一到，只有 LOAD = 1 的第 10 格收下 D", NAVY, False),
            ("第 10 格变成 0000 1101，其余三格 LOAD = 0，保持 0000 0000", NAVY, False),
            ("出口 Q 也跟着读到 0000 1101（13）", PURPLE, True),
        ])
    add(2, "③ 关掉 W · 只读不写",
        "W = 0：四格 LOAD 全为 0 —— 只想读，就不会误写。",
        "10", 0, v13, [z, z, v13, z], [
            ("W = 0：四只与门全被关住，不管地址指向哪格，LOAD 全是 0", NAVY, False),
            ("地址还指着第 10 格，但第 10 格已经不会被写入", NAVY, False),
            ("接下来只想读：先关 W，再随便拨地址、换数据", ORANGE_TEXT, True),
        ])
    add(3, "④ 换入口数据 · 写不进",
        "入口换成 1010 1010：W = 0 挡住写入，第 10 格仍是 0000 1101。",
        "10", 0, "1010 1010", [z, z, v13, z], [
            ("入口 D 换成 1010 1010：W = 0 挡住，四格 LOAD 仍是 0", NAVY, False),
            ("就算来了上升沿，寄存器也不收数", NAVY, False),
            ("第 10 格仍是 0000 1101 —— 只读没有改写它", ORANGE_TEXT, True),
        ])
    add(4, "⑤ 地址拨到 01 · 读第 01 格",
        "地址拨到 01：选中线换到第 01 格，LOAD 仍全为 0；出口读到 0000 0000。",
        "01", 0, "1010 1010", [z, z, v13, z], [
            ("地址换成 01：选中线换到第 01 格，8 个四选一同时改选 01 号口", NAVY, False),
            ("第 01 格还空着，出口 Q 读到 0000 0000", NAVY, False),
            ("拨地址只是换读哪一格，不会改动任何内容", PURPLE, True),
        ])
    add(5, "⑥ 拨回 10 · 读到 0000 1101",
        "地址拨回 10：出口稳定读出 0000 1101（13），只读没有改写任何一格。",
        "10", 0, "1010 1010", [z, z, v13, z], [
            ("地址拨回 10：出口 Q 稳定读出 0000 1101（13）", NAVY, False),
            ("拨走又拨回，第 10 格的内容一点没变", NAVY, False),
            ("一次写 + 一次读：写要等上升沿，读给稳地址就行", PURPLE, True),
        ])
    return frames


def _pill_width(text: str, size: float = 16) -> float:
    return sum(size if ord(ch) > 127 else size * 0.62 for ch in text) + 30


def build_gif_svg(state: dict) -> str:
    addr, w, d, regs = state["addr"], state["w"], state["d"], state["regs"]
    load, q = state["load"], state["q"]
    accent = state["accent"]
    banner_fill = ORANGE_BG if accent == ORANGE else PURPLE_BG
    banner_stroke = ORANGE if accent == ORANGE else PURPLE
    parts = [svg_open(
        "存储器一次写与一次读",
        f"{state['pill']}。{state['banner']}",
    )]
    parts.append(header_block(
        "存储器怎样写入一次、再读出一次？",
        "地址 10、入口 0000 1101、W = 1：等一个上升沿写进去；再关掉 W，把地址拨走又拨回。",
    ))

    # 顶部状态条
    pw = _pill_width(state["pill"])
    parts.append(f'''
  <rect x="54" y="144" width="1564" height="42" rx="12" fill="{banner_fill}" stroke="{banner_stroke}" stroke-width="1.8"/>
  <rect x="68" y="150" width="{pw:.0f}" height="30" rx="8" fill="{accent}"/>
  <text x="{68 + pw / 2:.0f}" y="171" class="cn" fill="#FFFFFF" font-size="16" font-weight="700" text-anchor="middle">{escape(state["pill"])}</text>
  <text x="{68 + pw + 16:.0f}" y="172" class="cn navy" font-size="18">{escape(state["banner"])}</text>
''')

    # 主面板
    parts.append(f'''
  <rect x="54" y="198" width="1150" height="594" rx="20" fill="#FFFFFF" stroke="{LINE_DIV}" stroke-width="1.8"/>
  <rect x="68" y="208" width="128" height="76" rx="14" fill="{BLUE_BG_SOFT}" stroke="{BLUE}" stroke-width="1.8"/>
  <text x="82" y="240" class="cn" fill="{BLUE_TEXT}" font-size="19" font-weight="700">地址 {addr}</text>
  <text x="82" y="268" class="mono navy" font-size="14">A={state["a"]}  B={state["b"]}</text>
  <path d="M132 284V292" fill="none" stroke="{BLUE}" stroke-width="2.6" stroke-linecap="round" marker-end="url(#arrow-blue)"/>

  <rect x="72" y="298" width="132" height="268" rx="16" fill="{BLUE_BG_SOFT}" stroke="{BLUE_BORDER}" stroke-width="1.8"/>
  <text x="138" y="420" class="cn" fill="{BLUE_TEXT}" font-size="20" font-weight="700" text-anchor="middle">地址</text>
  <text x="138" y="448" class="cn" fill="{BLUE_TEXT}" font-size="20" font-weight="700" text-anchor="middle">译码器</text>
  <text x="138" y="480" class="cn muted" font-size="13" text-anchor="middle">2 位 → 4 根</text>
  <text x="138" y="502" class="cn muted" font-size="13" text-anchor="middle">选中线</text>

  <rect x="204" y="214" width="128" height="36" rx="11" fill="{ORANGE_BG if w else '#FFFFFF'}" stroke="{ORANGE if w else LINE_DIV}" stroke-width="{1.8 if w else 1.5}"/>
  <text x="268" y="238" class="cn" fill="{ORANGE_TEXT if w else MUTED}" font-size="17" font-weight="700" text-anchor="middle">写使能 W = {w}</text>
  <rect x="344" y="214" width="232" height="36" rx="11" fill="{PURPLE_BG}" stroke="{PURPLE}" stroke-width="1.8"/>
  <text x="460" y="238" class="cn" fill="{PURPLE}" font-size="16" font-weight="700" text-anchor="middle">数据入口 D：{d}</text>

  <rect x="72" y="578" width="128" height="34" rx="10" fill="#FFFFFF" stroke="{NAVY}" stroke-width="1.8"/>
  <text x="136" y="601" class="cn navy" font-size="16" font-weight="700" text-anchor="middle">时钟 CLK</text>
''')

    ycs = [330, 398, 466, 534]
    w_bus, clk_bus, d_bus = 224, 322, 352
    row_x = 400
    gif_rails = [(w_bus, 250, ycs[3] + 8), (clk_bus, ycs[0] + 16, 595), (d_bus, 250, ycs[3] - 16)]
    parts.append(f'  <path d="M{w_bus} 250V{ycs[3] + 8}" fill="none" stroke="{ORANGE}" stroke-width="3" stroke-linecap="round"/>\n')
    parts.append(f'  <path d="M{d_bus} 250V{ycs[3] - 16}" fill="none" stroke="{PURPLE}" stroke-width="3" stroke-linecap="round"/>\n')
    parts.append(f'  <path d="M200 595H{clk_bus}V{ycs[0] + 16}" fill="none" stroke="{NAVY}" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round"/>\n')

    addrs = ["00", "01", "10", "11"]
    sel_idx = int(addr, 2)
    sel_col = ORANGE if w else PURPLE
    for i, yc in enumerate(ycs):
        hot = i == sel_idx
        sel_line_col = ORANGE if (hot and w) else (PURPLE if (hot and not w) else BLUE_MID)
        parts.append(hline_hops(204, 252, yc - 8, gif_rails, stroke=sel_line_col, sw=2.8 if hot else 2.4))
        if i < 3:
            parts.append(f'  <circle cx="{w_bus}" cy="{yc + 8}" r="4.5" fill="{ORANGE}"/>\n')
        parts.append(f'  <path d="M{w_bus} {yc + 8}H252" fill="none" stroke="{ORANGE}" stroke-width="2.6" stroke-linecap="round"/>\n')
        parts.append(and_gate(252, yc, w=48, h=36, fill=ORANGE_BG, stroke=ORANGE, fg=ORANGE_TEXT, sw=2.2, label="与", label_size=16))
        parts.append(hline_hops(300, row_x - 6, yc, gif_rails, stroke=ORANGE, sw=2.8, marker="arrow-orange-s"))
        if i < 3:
            parts.append(f'  <circle cx="{d_bus}" cy="{yc - 16}" r="4.5" fill="{PURPLE}"/>\n')
        parts.append(hline_hops(d_bus, row_x - 6, yc - 16, gif_rails, stroke=PURPLE, sw=2.8, marker="arrow-purple-s"))
        if i > 0:
            parts.append(f'  <circle cx="{clk_bus}" cy="{yc + 16}" r="4.5" fill="{NAVY}"/>\n')
        parts.append(hline_hops(clk_bus, row_x, yc + 16, gif_rails, stroke=NAVY, sw=2.6))

        # 行本体
        row_fill = ORANGE_BG if (hot and w) else (PURPLE_BG if (hot and not w) else GREEN_BG_SOFT)
        row_stroke = sel_col if hot else GREEN_BORDER
        parts.append(
            f'  <rect x="{row_x}" y="{yc - 28}" width="500" height="56" rx="12" fill="{row_fill}" stroke="{row_stroke}" '
            f'stroke-width="{2.6 if hot else 1.6}"/>\n'
            f'  <path d="M{row_x} {yc + 10}L{row_x + 10} {yc + 16}L{row_x} {yc + 22}Z" fill="#FFFFFF" stroke="{NAVY}" stroke-width="1.6" stroke-linejoin="round"/>\n'
        )
        lv = load[i]
        parts.append(
            f'  <rect x="{row_x + 14}" y="{yc - 14}" width="76" height="28" rx="8" fill="{"#FEF2E5" if lv else "#FFFFFF"}" '
            f'stroke="{ORANGE if lv else LINE_DIV}" stroke-width="{2.2 if lv else 1.4}"/>\n'
            f'  <text x="{row_x + 52}" y="{yc + 5}" class="mono" fill="{ORANGE_TEXT if lv else MUTED}" font-size="14" font-weight="700" text-anchor="middle">LOAD {lv}</text>\n'
            f'  <text x="{row_x + 104}" y="{yc + 6}" class="cn" fill="{sel_col if hot else GREEN}" font-size="17" font-weight="700">第 {addrs[i]} 格</text>\n'
        )
        for k, ch in enumerate(regs[i].replace(" ", "")):
            style = "orange-soft" if (hot and w) else ("purple-cell" if hot else "green-cell")
            parts.append(bit_cell(604 + 38 * k, yc, ch, style, w=32, h=32, size=17, rx=8))
        # 读出短接线
        parts.append(f'  <path d="M900 {yc}H932" fill="none" stroke="{PURPLE}" stroke-width="2.8" stroke-linecap="round" marker-end="url(#arrow-purple)"/>\n')
        parts.append(f'  <text x="916" y="{yc - 7}" class="mono" fill="{PURPLE}" font-size="13" font-weight="700" text-anchor="middle">8</text>\n')

    # 读选择器块
    parts.append(f'''
  <rect x="944" y="302" width="180" height="260" rx="16" fill="{PURPLE_BG}" stroke="{PURPLE}" stroke-width="2"/>
  <text x="1034" y="340" class="cn" fill="{PURPLE}" font-size="19" font-weight="700" text-anchor="middle">8 个四选一</text>
  <text x="1034" y="366" class="cn navy" font-size="14" text-anchor="middle">每位配一个</text>
  <line x1="964" y1="384" x2="1104" y2="384" stroke="{PURPLE}" stroke-width="1.4" stroke-dasharray="6 6"/>
  <text x="1034" y="414" class="cn" fill="{BLUE_TEXT}" font-size="15" font-weight="700" text-anchor="middle">共用地址 A、B</text>
  <text x="1034" y="440" class="cn navy" font-size="15" text-anchor="middle">现在选 {addr} 号口</text>
  <text x="1034" y="506" class="cn muted" font-size="14" text-anchor="middle">读出的 8 位</text>
  <path d="M1034 562V592" fill="none" stroke="{PURPLE}" stroke-width="3" stroke-linecap="round" marker-end="url(#arrow-purple)"/>
  <text x="1048" y="584" class="mono" fill="{PURPLE}" font-size="13" font-weight="700">8 位</text>

  <rect x="944" y="598" width="180" height="140" rx="14" fill="{PURPLE_BG}" stroke="{PURPLE}" stroke-width="1.8"/>
  <text x="1034" y="630" class="cn" fill="{PURPLE}" font-size="18" font-weight="700" text-anchor="middle">数据出口 Q</text>
  <text x="1034" y="654" class="cn navy" font-size="14" text-anchor="middle">读出的 8 位</text>
  <text x="1034" y="690" class="mono" fill="{PURPLE}" font-size="21" font-weight="700" text-anchor="middle">{q}</text>
  <text x="1034" y="718" class="cn" fill="{PURPLE}" font-size="15" font-weight="700" text-anchor="middle">= {int(q.replace(" ", ""), 2)}</text>
''')

    # 左下“这一帧的看点”卡
    title_col = accent
    parts.append(f'''
  <rect x="72" y="620" width="848" height="152" rx="16" fill="#FFFFFF" stroke="{LINE_DIV}" stroke-width="1.8"/>
  <text x="96" y="654" class="cn" fill="{title_col}" font-size="18" font-weight="700">这一帧的看点</text>
''')
    ly = [688, 718, 750]
    for (txt, col, bold), yy in zip(state["lines"], ly):
        parts.append(
            f'  <text x="96" y="{yy}" class="cn" fill="{col}" font-size="17" font-weight="{700 if bold else 400}">{txt}</text>\n'
        )

    # 右侧栏：步骤 + 约定 + 说明
    parts.append(f'''
  <rect x="1224" y="198" width="394" height="286" rx="18" fill="{BLUE_BG_SOFT}" stroke="{BLUE_BORDER}" stroke-width="1.8"/>
  <text x="1248" y="236" class="cn navy" font-size="19" font-weight="700">六步走完一次写和一次读</text>
''')
    for i, label in enumerate(GIF_STEPS):
        yy = 280 + i * 36
        active = i == state["step"]
        if active:
            parts.append(f'  <rect x="1240" y="{yy - 24}" width="362" height="32" rx="9" fill="{banner_fill}" stroke="{banner_stroke}" stroke-width="1.4"/>\n')
            parts.append(f'  <circle cx="1258" cy="{yy - 8}" r="11" fill="{accent}"/>\n')
            parts.append(f'  <text x="1258" y="{yy - 3}" class="mono" fill="#FFFFFF" font-size="14" font-weight="700" text-anchor="middle">{i + 1}</text>\n')
            parts.append(f'  <text x="1280" y="{yy - 2}" class="cn" fill="{accent if accent == PURPLE else ORANGE_TEXT}" font-size="15" font-weight="700">{label}</text>\n')
        else:
            parts.append(f'  <circle cx="1258" cy="{yy - 8}" r="11" fill="#FFFFFF" stroke="{BLUE_DIV}" stroke-width="1.5"/>\n')
            parts.append(f'  <text x="1258" y="{yy - 3}" class="mono" fill="{MUTED}" font-size="14" text-anchor="middle">{i + 1}</text>\n')
            parts.append(f'  <text x="1280" y="{yy - 2}" class="cn navy" font-size="15">{label}</text>\n')

    parts.append(f'''
  <rect x="1224" y="500" width="394" height="156" rx="18" fill="{GREEN_BG}" stroke="{GREEN_BORDER}" stroke-width="1.8"/>
  <text x="1248" y="536" class="cn" fill="{GREEN}" font-size="18" font-weight="700">两条约定，两种框色</text>
  <text x="1248" y="566" class="cn navy" font-size="16">读：地址给稳，Q 就有效</text>
  <text x="1248" y="592" class="cn navy" font-size="16">写：W = 1 且等到上升沿</text>
  <text x="1248" y="620" class="cn" fill="{ORANGE_TEXT}" font-size="15" font-weight="700">橙框＝写使能开着，正指着要写的格</text>
  <text x="1248" y="644" class="cn" fill="{PURPLE}" font-size="15" font-weight="700">紫框＝写使能关着，正指着要读的格</text>

  <rect x="1224" y="672" width="394" height="120" rx="18" fill="{ORANGE_BG}" stroke="{ORANGE}" stroke-width="1.8"/>
  <text x="1248" y="706" class="cn" fill="{ORANGE_TEXT}" font-size="18" font-weight="700">为什么换数据也写不进？</text>
  <text x="1248" y="734" class="cn navy" font-size="15">W = 0 把四只与门全关住，LOAD 全 0；</text>
  <text x="1248" y="760" class="cn navy" font-size="15">上升沿来了，寄存器也不收数。</text>
''')

    parts.append(keypoint_bar(
        "写要等上升沿：W = 1 且只有被选中的一格 LOAD = 1；读只要地址给稳，8 个四选一立刻把那一格送到 Q。"
    ))
    parts.append("</svg>\n")
    return "".join(parts)


FIGURES = {
    "给四十格编号.svg": build_fig1_numbering,
    "两位地址怎样选中一格.svg": build_fig2_decoder,
    "总写使能W与LOAD.svg": build_fig3_write_enable,
    "八个四选一怎样读出8位.svg": build_fig4_read_mux,
    "存储器的完整接线.svg": build_fig6_full_wiring,
    "地址线越多能找到的格子越多.svg": build_fig7_address_lines,
    "随机存取与断电以后.svg": build_fig8_random_access,
}


def main() -> None:
    for name, builder in FIGURES.items():
        (HERE / name).write_text(builder(), encoding="utf-8")
        print("SVG:", HERE / name)


if __name__ == "__main__":
    main()
