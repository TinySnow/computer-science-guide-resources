#!/usr/bin/env python3
"""Generate the SVG prototypes for Chapter 25 (divider / 除法器).

Visual baseline: chapter02/从需求到计算机构成.png (overall aesthetic)
and chapter02/冯·诺依曼体系结构信息图.png (bottom key-point bar).
Bit order convention: high bit on the left, least significant bit on the right.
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
    <marker id="arrow-grey" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6.2" markerHeight="6.2" orient="auto">
      <path d="M0 0L10 5L0 10Z" fill="#B4C6DD"/>
    </marker>
    <marker id="arrow-mid" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6.2" markerHeight="6.2" orient="auto">
      <path d="M0 0L10 5L0 10Z" fill="{BLUE_MID}"/>
    </marker>
    <marker id="arrow-purple" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6.2" markerHeight="6.2" orient="auto">
      <path d="M0 0L10 5L0 10Z" fill="{PURPLE}"/>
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


def sub(n: int) -> str:
    return str(n).translate(str.maketrans("0123456789", "₀₁₂₃₄₅₆₇₈₉"))


def bit_cell(cx: float, cy: float, bit: str | int, style: str = "plain",
             w: float = 50, h: float = 48, size: float = 25) -> str:
    """Draw one aligned bit cell; style in {plain, blue, green, orange, muted}."""
    b = str(bit)
    palette = {
        "plain": ("#FFFFFF", BLUE_BORDER, NAVY, "400", 1.5),
        "blue": (BLUE_BG, BLUE, BLUE_TEXT, "700", 2.0),
        "green": (GREEN_BG, GREEN_BORDER, GREEN, "700", 2.0),
        "orange": (ORANGE_BG, ORANGE, ORANGE_TEXT, "700", 2.2),
        "muted": ("#FFFFFF", LINE_DIV, MUTED, "400", 1.4),
        "purple": (PURPLE_BG, PURPLE, PURPLE, "700", 2.2),
    }
    fill, stroke, fg, weight, sw = palette[style]
    return (
        f'  <rect x="{cx - w / 2:.1f}" y="{cy - h / 2:.1f}" width="{w:.1f}" height="{h:.1f}" '
        f'rx="9" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>\n'
        f'  <text x="{cx:.1f}" y="{cy + size * 0.35:.1f}" class="mono" fill="{fg}" '
        f'font-size="{size}" font-weight="{weight}" text-anchor="middle">{b}</text>\n'
    )


def bits_strip(cx0: float, pitch: float, cy: float, bits: str, style: str = "plain",
               w: float = 50, h: float = 48, size: float = 25, prefix: str = "") -> str:
    out = [prefix]
    for i, ch in enumerate(bits.replace(" ", "")):
        out.append(bit_cell(cx0 + i * pitch, cy, ch, style, w, h, size))
    return "".join(out)


# ---------------------------------------------------------------------------
# 图 1：二进制长除法怎样一位定商
# ---------------------------------------------------------------------------

def build_long_division_svg() -> str:
    parts = [svg_open(
        "二进制长除法怎样一位定商？",
        "用 1101÷0011（13÷3）演示四步二进制长除法：每带下一位拼出 2×余数+该位，够减 3 就商 1 并减去 3，不够就商 0 并保留原数；四步商依次为 0、01、010、0100，最后 3×4+1=13。",
    )]
    parts.append(header_block(
        "二进制长除法怎样一位定商？",
        "从 1101 的最高位起，每带下一位就凑出一个新数：够减除数 3 商 1，不够商 0。",
    ))

    parts.append(f'''
  <rect x="54" y="150" width="1056" height="638" rx="20" fill="#FFFFFF" stroke="{LINE_DIV}" stroke-width="1.8"/>
  <text x="80" y="192" class="cn navy" font-size="25" font-weight="700">竖式：1101 ÷ 0011（13 ÷ 3）</text>
  <text x="80" y="224" class="cn muted" font-size="19">被除数 1101 从最左高位开始读，除数 0011 = 3</text>
  <text x="84" y="268" class="cn navy" font-size="18" font-weight="700">拍</text>
  <text x="150" y="268" class="cn navy" font-size="18" font-weight="700">带下的位</text>
  <text x="420" y="268" class="cn navy" font-size="18" font-weight="700" text-anchor="middle">拼出来的数（高位在左）</text>
  <text x="680" y="268" class="cn navy" font-size="18" font-weight="700" text-anchor="middle">够减 3 吗</text>
  <text x="810" y="268" class="cn navy" font-size="18" font-weight="700" text-anchor="middle">商位</text>
  <text x="966" y="268" class="cn navy" font-size="18" font-weight="700" text-anchor="middle">留下的余数</text>
''')
    cxs = [310, 366, 422, 478, 534]  # 权 16, 8, 4, 2, 1
    for cx, w in zip(cxs, ["16", "8", "4", "2", "1"]):
        parts.append(f'  <text x="{cx}" y="292" class="mono muted" font-size="14" text-anchor="middle">{w}</text>\n')

    rows = [
        ("1", "1", "00001", "不够", "0", "00001", "1"),
        ("2", "1", "00011", "够", "1", "00000", "0"),
        ("3", "0", "00000", "不够", "0", "00000", "0"),
        ("4", "1", "00001", "不够", "0", "00001", "1"),
    ]
    for i, (beat, brought, trial, enough, qbit, rem, dec) in enumerate(rows):
        yc = 334 + i * 76
        parts.append(f'  <text x="96" y="{yc + 7}" class="mono navy" font-size="22" font-weight="700" text-anchor="middle">{beat}</text>\n')
        parts.append(f'  <text x="186" y="{yc + 7}" class="mono" fill="{BLUE_TEXT}" font-size="25" font-weight="700" text-anchor="middle">{brought}</text>\n')
        active = enough == "够"
        tstyle = "blue" if active else "plain"
        parts.append(bits_strip(cxs[0], 56, yc, trial, tstyle, w=48, h=46, size=24))
        pill_bg = GREEN_BG if active else BLUE_BG_SOFT
        pill_stroke = GREEN_BORDER if active else LINE_DIV
        pill_fg = GREEN if active else MUTED
        parts.append(f'''  <rect x="622" y="{yc - 19}" width="116" height="38" rx="10" fill="{pill_bg}" stroke="{pill_stroke}" stroke-width="1.5"/>
  <text x="680" y="{yc + 7}" class="cn" fill="{pill_fg}" font-size="19" font-weight="{700 if active else 400}" text-anchor="middle">{enough}</text>
''')
        parts.append(f'  <text x="810" y="{yc + 8}" class="mono" fill="{GREEN if active else NAVY}" font-size="26" font-weight="{700 if active else 400}" text-anchor="middle">{qbit}</text>\n')
        parts.append(f'  <text x="948" y="{yc + 8}" class="mono navy" font-size="24" font-weight="700" text-anchor="middle">{rem}</text>\n')
        parts.append(f'  <text x="1012" y="{yc + 7}" class="cn muted" font-size="16" text-anchor="middle">= {dec}</text>\n')

    parts.append(f'''
  <line x1="80" y1="620" x2="1084" y2="620" stroke="{LINE_DIV}" stroke-width="1.8"/>
  <text x="80" y="656" class="cn navy" font-size="20" font-weight="700">商逐位积累：</text>
  <text x="252" y="656" class="mono" fill="{BLUE_TEXT}" font-size="23" font-weight="700">0 → 01 → 010 → 0100</text>
  <text x="80" y="700" class="cn navy" font-size="20" font-weight="700">最后的 1 落在权 4 的位置，</text>
  <text x="80" y="734" class="cn" fill="{GREEN}" font-size="23" font-weight="700">所以商 = 0100（4），验算 3 × 4 + 1 = 13</text>
''')

    parts.append(f'''
  <rect x="1134" y="150" width="484" height="186" rx="18" fill="{BLUE_BG_SOFT}" stroke="{BLUE_BORDER}" stroke-width="1.8"/>
  <text x="1158" y="192" class="cn" fill="{BLUE_TEXT}" font-size="23" font-weight="700">“带下一位”到底在算什么？</text>
  <text x="1158" y="232" class="cn navy" font-size="20">把上一步的余数左移一位（乘 2），</text>
  <text x="1158" y="268" class="cn navy" font-size="20">再填入刚带下来的一位：</text>
  <text x="1158" y="306" class="mono" fill="{BLUE_TEXT}" font-size="22" font-weight="700">新数 = 2 × 余数 + 带下的位</text>

  <rect x="1134" y="356" width="484" height="206" rx="18" fill="{ORANGE_BG}" stroke="{ORANGE}" stroke-width="1.8"/>
  <text x="1158" y="398" class="cn" fill="{ORANGE_TEXT}" font-size="23" font-weight="700">为什么最后得到 4，不是 1？</text>
  <text x="1158" y="438" class="cn navy" font-size="20">商从高位往低位一位位写：</text>
  <text x="1158" y="474" class="mono navy" font-size="24" font-weight="700">0   1   0   0</text>
  <text x="1158" y="510" class="cn navy" font-size="20">左边是高位、右边是最低位，</text>
  <text x="1158" y="542" class="cn" fill="{ORANGE_TEXT}" font-size="20" font-weight="700">那个 1 的位权是 4。</text>

  <rect x="1134" y="582" width="484" height="206" rx="18" fill="{GREEN_BG}" stroke="{GREEN_BORDER}" stroke-width="1.8"/>
  <text x="1158" y="624" class="cn" fill="{GREEN}" font-size="23" font-weight="700">一步只定一位商</text>
  <text x="1158" y="664" class="cn navy" font-size="20">够减 3：商写 1，减去 3 作新余数；</text>
  <text x="1158" y="700" class="cn navy" font-size="20">不够减：商写 0，原数留作余数。</text>
  <text x="1158" y="744" class="cn" fill="{GREEN}" font-size="20" font-weight="700">最后余数 1 小于除数 3。</text>
''')

    parts.append(keypoint_bar(
        "从最高位起每带下一位，就凑出「2×余数＋该位」；够减 3 商 1 并减去 3，不够商 0 并保留原数。"
    ))
    parts.append("</svg>\n")
    return "".join(parts)


# ---------------------------------------------------------------------------
# 图 2：为什么借位线就是商位
# ---------------------------------------------------------------------------

def build_carry_is_quotient_svg() -> str:
    parts = [svg_open(
        "为什么借位线就是商位？",
        "先用十进制「垫 10 元买 3 元笔」说明看进位判断够不够减；再换成 5 位二进制：垫 32 减 3 等价加 29（11101，即除数 00011 取反加 1），00001+11101 无进位商 0，00011+11101 有进位商 1。",
    )]
    parts.append(header_block(
        "为什么借位线就是商位？",
        "5 位试减先垫上 32 再减 3，等价于加 29（11101）；最高位有没有进位，恰好给出这一位商。",
    ))

    # 十进制类比条
    parts.append(f'''
  <rect x="54" y="144" width="1564" height="124" rx="18" fill="{BLUE_BG_SOFT}" stroke="{BLUE_BORDER}" stroke-width="1.8"/>
  <text x="80" y="184" class="cn" fill="{BLUE_TEXT}" font-size="22" font-weight="700">先看十进制：要买 3 元的笔，先借 10 元再还 —— 等价于「加 7」</text>
  <rect x="80" y="200" width="420" height="50" rx="11" fill="#FFFFFF" stroke="{LINE_DIV}" stroke-width="1.5"/>
  <text x="290" y="232" class="mono navy" font-size="21" text-anchor="middle">1 + 7 = 8（无进位，不够）</text>
  <rect x="520" y="200" width="420" height="50" rx="11" fill="{GREEN_BG}" stroke="{GREEN_BORDER}" stroke-width="1.5"/>
  <text x="730" y="232" class="mono" fill="{GREEN}" font-size="21" font-weight="700" text-anchor="middle">3 + 7 = 10（有进位，刚好）</text>
  <rect x="960" y="200" width="420" height="50" rx="11" fill="{GREEN_BG}" stroke="{GREEN_BORDER}" stroke-width="1.5"/>
  <text x="1170" y="232" class="mono" fill="{GREEN}" font-size="21" font-weight="700" text-anchor="middle">5 + 7 = 12（还 10 剩 2）</text>
  <text x="1404" y="232" class="cn navy" font-size="19" font-weight="700">看进位，不提前比较！</text>
''')
    parts.append(f'''
  <rect x="54" y="284" width="1564" height="52" rx="13" fill="{ORANGE_BG}" stroke="{ORANGE}" stroke-width="1.5"/>
  <text x="80" y="317" class="cn navy" font-size="20">换回 5 位二进制：垫 32 再减 3 ＝ 加 29 ＝ <tspan class="mono" fill="{ORANGE_TEXT}" font-size="22" font-weight="700">11101</tspan>；除数 <tspan class="mono navy" font-size="22" font-weight="700">00011</tspan> 取反得 <tspan class="mono navy" font-size="22" font-weight="700">11100</tspan>，加 1 正好是 <tspan class="mono" fill="{ORANGE_TEXT}" font-size="22" font-weight="700">11101</tspan></text>
''')

    panels = [
        (54, "不够减：1 − 3", "C = 0", "00001", "11110", "0",
         "商填 0，保留试减前的 00001（1）", BLUE_BG_SOFT, BLUE_BORDER, BLUE_TEXT, BLUE, BLUE_BG),
        (862, "够减：3 − 3", "C = 1", "00011", "00000", "1",
         "商填 1，收下减法器的差 00000（0）", GREEN_BG_SOFT, GREEN_BORDER, GREEN, GREEN, GREEN_BG),
    ]
    for x0, title, ctag, trial, diff, carry, note, bg, border, tc, accent, callout in panels:
        parts.append(f'''
  <rect x="{x0}" y="352" width="756" height="436" rx="20" fill="#FFFFFF" stroke="{LINE_DIV}" stroke-width="1.8"/>
  <text x="{x0 + 26}" y="392" class="cn" fill="{tc}" font-size="23" font-weight="700">{title}</text>
  <text x="{x0 + 730}" y="392" class="mono" fill="{accent}" font-size="21" font-weight="700" text-anchor="end">{ctag}</text>
  <text x="{x0 + 26}" y="458" class="cn navy" font-size="19">试减数</text>
  <text x="{x0 + 26}" y="532" class="cn" fill="{ORANGE_TEXT}" font-size="19" font-weight="700">加 11101</text>
  <text x="{x0 + 26}" y="630" class="cn navy" font-size="19">5 位和</text>
''')
        cxs = [x0 + 250 + i * 76 for i in range(5)]  # 权 16,8,4,2,1
        for cx, w in zip(cxs, ["16", "8", "4", "2", "1"]):
            parts.append(f'  <text x="{cx}" y="420" class="mono muted" font-size="14" text-anchor="middle">{w}</text>\n')
        parts.append(bits_strip(cxs[0], 76, 458, trial, "blue" if carry == "1" else "plain", w=58, h=48, size=26))
        parts.append(f'  <text x="{x0 + 200}" y="539" class="mono" fill="{ORANGE_TEXT}" font-size="27" font-weight="700">+</text>\n')
        parts.append(bits_strip(cxs[0], 76, 532, "11101", "orange", w=58, h=48, size=26))
        parts.append(f'  <line x1="{x0 + 150}" y1="574" x2="{x0 + 716}" y2="574" stroke="{NAVY}" stroke-width="2.2"/>\n')
        # 进位 C 在最高位左侧
        ccx = x0 + 158
        parts.append(f'  <text x="{ccx}" y="600" class="cn" fill="{accent}" font-size="15" font-weight="700" text-anchor="middle">进位 C</text>\n')
        parts.append(bit_cell(ccx, 630, carry, "orange" if carry == "1" else "plain", w=52, h=48, size=26))
        parts.append(bits_strip(cxs[0], 76, 630, diff, "plain", w=58, h=48, size=26))
        parts.append(f'''
  <rect x="{x0 + 26}" y="684" width="704" height="78" rx="14" fill="{callout}" stroke="{border}" stroke-width="1.8"/>
  <text x="{x0 + 50}" y="718" class="cn" fill="{tc}" font-size="20" font-weight="700">进位线 C = {carry} → {'够减' if carry == '1' else '不够减'}</text>
  <text x="{x0 + 50}" y="748" class="cn navy" font-size="19">{note}</text>
''')

    parts.append(keypoint_bar(
        "减法器的最高进位 C 就是这一位商：C=1 够减、商写 1 并收下差；C=0 不够减、商写 0 并保留试减前的数。"
    ))
    parts.append("</svg>\n")
    return "".join(parts)


# ---------------------------------------------------------------------------
# 图 3：试减失败，余数怎么办（MUX 与进位一选两用）
# ---------------------------------------------------------------------------

def build_mux_remainder_svg() -> str:
    parts = [svg_open(
        "试减失败余数怎么留？",
        "多路选择器由减法器进位 C 控制：0 号口接试减前的 5 位数，1 号口接减法器的差。第一拍 C=0 选 00001 留下余数 1；第二拍余数低 4 位带下 1 成 00011，C=1 选差 00000。",
    )]
    parts.append(header_block(
        "试减失败，余数怎么办？",
        "把减法器的入口分一路到选择器 0 号口、差接到 1 号口，用同一根进位线 C 来选择。",
    ))

    parts.append(f'''
  <!-- 左侧大主图区：展开竖式 + 标准梯形 MUX，三条线按端口顺序排布，零交叉 -->
  <rect x="54" y="150" width="1156" height="638" rx="20" fill="#FFFFFF" stroke="{LINE_DIV}" stroke-width="1.8"/>
  <text x="80" y="184" class="cn" fill="{BLUE_TEXT}" font-size="21" font-weight="700">展开的 5 位试减与标准 2 选 1 选择器</text>
  <text x="80" y="212" class="cn muted" font-size="16">蓝＝试减前的数 T，橙＝差（5 位），紫＝进位 C（选择信号），绿＝写回余数</text>

  <!-- 上排左：5 位试减完全展开成竖式，不用黑盒 -->
  <rect x="86" y="232" width="594" height="180" rx="16" fill="{ORANGE_BG}" stroke="{ORANGE}" stroke-width="2.2"/>
  <text x="106" y="260" class="cn" fill="{ORANGE_TEXT}" font-size="19" font-weight="700">5 位试减展开：加 11101（32 − 3）</text>
''')
    vcxs = [140, 200, 260, 320, 380, 440]  # 32(进位), 16, 8, 4, 2, 1
    for cx, w in zip(vcxs, ["32", "16", "8", "4", "2", "1"]):
        parts.append(f'  <text x="{cx}" y="280" class="mono muted" font-size="12" text-anchor="middle">{w}</text>\n')
    parts.append(f'  <text x="106" y="314" class="mono navy" font-size="17" font-weight="700">T</text>\n')
    parts.append(bits_strip(200, 60, 306, "00001", "blue", w=48, h=32, size=20))
    parts.append(f'  <text x="106" y="352" class="mono" fill="{ORANGE_TEXT}" font-size="20" font-weight="700">+</text>\n')
    parts.append(bits_strip(200, 60, 344, "11101", "orange", w=48, h=32, size=20))
    parts.append(f'  <line x1="168" y1="366" x2="470" y2="366" stroke="{NAVY}" stroke-width="2"/>\n')
    parts.append(f'  <text x="106" y="396" class="mono navy" font-size="17" font-weight="700">=</text>\n')
    parts.append(bit_cell(140, 390, "0", "purple", w=48, h=34, size=20))
    parts.append(bits_strip(200, 60, 390, "11110", "plain", w=48, h=34, size=20))
    parts.append(f'''
  <text x="500" y="306" class="cn" fill="{PURPLE}" font-size="17" font-weight="700">最高位移出 = 进位 C</text>
  <text x="500" y="336" class="cn muted" font-size="16">0 不够减，1 够减</text>
  <text x="500" y="382" class="cn" fill="{ORANGE_TEXT}" font-size="17" font-weight="700">低 5 位 = 差</text>

  <!-- 上排右：试减数 T 的 5 个比特；送入左侧竖式，并旁路到 MUX 0 口 -->
  <rect x="720" y="232" width="460" height="180" rx="16" fill="{BLUE_BG}" stroke="{BLUE}" stroke-width="2.2"/>
  <text x="950" y="268" class="cn" fill="{BLUE_TEXT}" font-size="21" font-weight="700" text-anchor="middle">试减数 T（5 位）</text>
  <text x="950" y="296" class="cn muted" font-size="16" text-anchor="middle">上一步余数带下一位</text>
''')
    for cx, w in zip([830, 885, 940, 995, 1050], ["16", "8", "4", "2", "1"]):
        parts.append(f'  <text x="{cx}" y="314" class="mono muted" font-size="12" text-anchor="middle">{w}</text>\n')
    parts.append(bits_strip(830, 55, 338, "00001", "blue", w=46, h=40, size=21))
    parts.append(f'  <text x="950" y="390" class="cn navy" font-size="17" text-anchor="middle">第 1 拍：00001（1）</text>\n')
    parts.append(f'  <path d="M716 306H686" fill="none" stroke="{BLUE}" stroke-width="3" stroke-linecap="round" marker-end="url(#arrow-blue)"/>\n')

    # 三条独立信号：源头顺序（差 S 在左、T 在右、C 最左）匹配 MUX 端口 0/1/S，全图零交叉
    parts.append(f'''
  <circle cx="950" cy="412" r="4.5" fill="{BLUE}"/>
  <path d="M950 412V440H500V495H540" fill="none" stroke="{BLUE}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" marker-end="url(#arrow-blue)"/>
  <text x="720" y="432" class="cn" fill="{BLUE_TEXT}" font-size="17" font-weight="700" text-anchor="middle">试减前的数 T</text>

  <circle cx="300" cy="412" r="4.5" fill="{ORANGE}"/>
  <path d="M300 412V575H540" fill="none" stroke="{ORANGE}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" marker-end="url(#arrow-orange)"/>
  <text x="420" y="565" class="cn" fill="{ORANGE_TEXT}" font-size="17" font-weight="700" text-anchor="middle">差（5 位）</text>

  <path d="M140 407V650H650V599" fill="none" stroke="{PURPLE}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" marker-end="url(#arrow-purple)"/>
  <text x="400" y="642" class="cn" fill="{PURPLE}" font-size="17" font-weight="700" text-anchor="middle">进位 C（1 位）</text>

  <!-- 标准 2:1 MUX：与第 9 章一致，左竖边 0/1 两口，下斜边 S，右窄边 Y -->
  <path d="M540 460L760 490V580L540 610Z" fill="#FFFFFF" stroke="{NAVY}" stroke-width="2.6" stroke-linejoin="round"/>
  <circle cx="540" cy="495" r="5" fill="{BLUE}"/>
  <circle cx="540" cy="575" r="5" fill="{ORANGE}"/>
  <circle cx="650" cy="595" r="5" fill="{PURPLE}"/>
  <circle cx="760" cy="535" r="5" fill="{GREEN}"/>
  <text x="650" y="529" class="mono navy" font-size="21" font-weight="700" text-anchor="middle">2:1</text>
  <text x="650" y="555" class="mono navy" font-size="20" font-weight="700" text-anchor="middle">MUX</text>
  <text x="564" y="497" class="mono" fill="{BLUE_TEXT}" font-size="18" font-weight="700">0</text>
  <text x="564" y="577" class="mono" fill="{ORANGE_TEXT}" font-size="18" font-weight="700">1</text>
  <text x="674" y="616" class="cn" fill="{PURPLE}" font-size="17" font-weight="700">选择端</text>

  <path d="M765 535H874" fill="none" stroke="{GREEN}" stroke-width="3" stroke-linecap="round" marker-end="url(#arrow-green)"/>
  <text x="820" y="523" class="mono" fill="{GREEN}" font-size="17" font-weight="700" text-anchor="middle">Y</text>

  <rect x="880" y="460" width="300" height="150" rx="16" fill="{GREEN_BG}" stroke="{GREEN_BORDER}" stroke-width="2.2"/>
  <text x="1030" y="510" class="cn" fill="{GREEN}" font-size="21" font-weight="700" text-anchor="middle">余数寄存器 R（5 位）</text>
  <text x="1030" y="550" class="cn navy" font-size="18" text-anchor="middle">收下选择器送出的 5 位</text>
  <text x="1030" y="586" class="cn muted" font-size="16" text-anchor="middle">由此成为下一拍的余数</text>

  <!-- 底部两拍实例 -->
  <rect x="86" y="672" width="536" height="98" rx="14" fill="{BLUE_BG_SOFT}" stroke="{BLUE_BORDER}" stroke-width="1.8"/>
  <text x="108" y="702" class="cn" fill="{BLUE_TEXT}" font-size="19" font-weight="700">第 1 拍 · C = 0（不够减）</text>
  <text x="108" y="732" class="mono navy" font-size="20" font-weight="700">00001 + 11101 = 0 11110</text>
  <text x="108" y="758" class="cn navy" font-size="17">选 0 号口 → R = 00001（1），商 0</text>

  <rect x="644" y="672" width="536" height="98" rx="14" fill="{GREEN_BG}" stroke="{GREEN_BORDER}" stroke-width="1.8"/>
  <text x="666" y="702" class="cn" fill="{GREEN}" font-size="19" font-weight="700">第 2 拍 · C = 1（够减）</text>
  <text x="666" y="732" class="mono navy" font-size="20" font-weight="700">00011 + 11101 = 1 00000</text>
  <text x="666" y="758" class="cn navy" font-size="17">选 1 号口 → R = 00000（0），商 1</text>
''')

    parts.append(f'''
  <!-- 右侧窄栏：说明文字 -->
  <rect x="1234" y="150" width="384" height="210" rx="18" fill="{PURPLE_BG}" stroke="{PURPLE}" stroke-width="1.8"/>
  <text x="1258" y="192" class="cn" fill="{PURPLE}" font-size="21" font-weight="700">一根进位线，两处用途</text>
  <text x="1258" y="232" class="cn navy" font-size="18">C 同时接到商寄存器最低位，</text>
  <text x="1258" y="266" class="cn navy" font-size="18">又接到选择器选择端。</text>
  <text x="1258" y="308" class="cn" fill="{PURPLE}" font-size="18" font-weight="700">C = 0 → 商 0，余数留原数</text>
  <text x="1258" y="340" class="cn" fill="{PURPLE}" font-size="18" font-weight="700">C = 1 → 商 1，余数收下差</text>

  <rect x="1234" y="380" width="384" height="190" rx="18" fill="{ORANGE_BG}" stroke="{ORANGE}" stroke-width="1.8"/>
  <text x="1258" y="422" class="cn" fill="{ORANGE_TEXT}" font-size="20" font-weight="700">11110 为何不能当余数？</text>
  <text x="1258" y="462" class="cn navy" font-size="18">它是 30，比除数 3 大得多，</text>
  <text x="1258" y="498" class="cn navy" font-size="18">只是「垫 32 还没还」的中间和。</text>
  <text x="1258" y="540" class="cn" fill="{ORANGE_TEXT}" font-size="18" font-weight="700">纸上留下的 1，就在 T 里。</text>

  <rect x="1234" y="590" width="384" height="198" rx="18" fill="{GREEN_BG}" stroke="{GREEN_BORDER}" stroke-width="1.8"/>
  <text x="1258" y="632" class="cn" fill="{GREEN}" font-size="20" font-weight="700">余数寄存器为何留 5 位？</text>
  <text x="1258" y="672" class="cn navy" font-size="18">为了直接收下 5 位输出；</text>
  <text x="1258" y="708" class="cn navy" font-size="18">每次存下的数小于除数 3，</text>
  <text x="1258" y="752" class="cn" fill="{GREEN}" font-size="18" font-weight="700">所以最高位总是 0。</text>
''')

    parts.append(keypoint_bar(
        "进位 C 同时决定商位和余数的来源：C=0 商 0、选择器放行试减前的数；C=1 商 1、放行减后的差。"
    ))
    parts.append("</svg>\n")
    return "".join(parts)


# ---------------------------------------------------------------------------
# 图 4：除法器的完整接线
# ---------------------------------------------------------------------------

def build_divider_wiring_svg() -> str:
    parts = [svg_open(
        "除法器的完整接线",
        "13÷3 除法器数据通路：除数 D=0011 取反加 1 得 11101；余数 R 的低 4 位与被除数寄存器最高位 A₃ 拼成 5 位试减数 T；5 位试减输出差与进位 C，C 同时补进商寄存器 Q 的最低位与多路选择器选择端；选择器输出写回余数寄存器 R；A、R、Q 共用时钟 CLK，状态机数满四拍。",
    )]
    parts.append(header_block(
        "除法器的完整接线",
        "余数低 4 位与被除数最高位拼成 5 位试减数；进位 C 一选两用，四只寄存器在同一上升沿同步更新。",
    ))

    parts.append(f'''
  <!-- 左侧整块给数据通路：倒置 MUX 输出朝下，说明在竖式左侧，进位就近进 S 端，零交叉 -->
  <rect x="54" y="150" width="1206" height="638" rx="20" fill="#FFFFFF" stroke="{LINE_DIV}" stroke-width="1.8"/>

  <!-- 绿色短反馈环：MUX 输出从左侧直接写回 R，不绕右边 -->
  <path d="M234 746V780H78V254H100" fill="none" stroke="{GREEN}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" marker-end="url(#arrow-green)"/>
  <text x="140" y="770" class="cn" fill="{GREEN}" font-size="17" font-weight="700" text-anchor="middle">新余数写回 R</text>

  <!-- 顶层：余数 R 在左（接绿色写回）、被除数 A 在中、除数 D 在右 -->
  <rect x="104" y="192" width="360" height="130" rx="16" fill="{GREEN_BG}" stroke="{GREEN_BORDER}" stroke-width="2.2"/>
  <path d="M128 192H144L136 206Z" fill="#FFFFFF" stroke="{ORANGE}" stroke-width="1.8" stroke-linejoin="round"/>
  <text x="136" y="187" class="mono" fill="{ORANGE_TEXT}" font-size="12" font-weight="700" text-anchor="middle">CLK</text>
  <text x="274" y="222" class="cn" fill="{GREEN}" font-size="20" font-weight="700" text-anchor="middle">余数 R（5 位）</text>
  <text x="274" y="308" class="cn muted" font-size="16" text-anchor="middle">低 4 位进 5 位数，最高位恒 0</text>
''')
    for cx, bit, name in zip([154, 224, 294, 364, 434], "00001", ["r₄", "r₃", "r₂", "r₁", "r₀"]):
        parts.append(f'  <text x="{cx}" y="244" class="mono muted" font-size="13" text-anchor="middle">{name}</text>\n')
        parts.append(bit_cell(cx, 268, bit, "plain", w=44, h=38, size=21))

    parts.append(f'''
  <rect x="484" y="192" width="350" height="130" rx="16" fill="{GREEN_BG}" stroke="{GREEN_BORDER}" stroke-width="2.2"/>
  <path d="M508 192H524L516 206Z" fill="#FFFFFF" stroke="{ORANGE}" stroke-width="1.8" stroke-linejoin="round"/>
  <text x="516" y="187" class="mono" fill="{ORANGE_TEXT}" font-size="12" font-weight="700" text-anchor="middle">CLK</text>
  <text x="659" y="222" class="cn" fill="{GREEN}" font-size="20" font-weight="700" text-anchor="middle">被除数 A（4 位左移）</text>
  <text x="659" y="308" class="cn" fill="{ORANGE_TEXT}" font-size="17" font-weight="700" text-anchor="middle">最左格 A₃ = 1（带下来的位）</text>
''')
    for i, (cx, bit, name) in enumerate(zip([534, 604, 674, 744], "1101", ["b₃", "b₂", "b₁", "b₀"])):
        parts.append(f'  <text x="{cx}" y="244" class="mono muted" font-size="13" text-anchor="middle">{name}</text>\n')
        parts.append(bit_cell(cx, 268, bit, "orange" if i == 0 else "plain", w=48, h=38, size=21))

    parts.append(f'''
  <rect x="874" y="192" width="356" height="130" rx="16" fill="{BLUE_BG_SOFT}" stroke="{BLUE_BORDER}" stroke-width="2.2"/>
  <text x="1052" y="222" class="cn" fill="{BLUE_TEXT}" font-size="20" font-weight="700" text-anchor="middle">除数 D（4 位）</text>
  <text x="1052" y="308" class="cn muted" font-size="16" text-anchor="middle">0011 → 取反加 1 得 11101</text>
''')
    for cx, bit, name in zip([924, 994, 1064, 1134], "0011", ["d₃", "d₂", "d₁", "d₀"]):
        parts.append(f'  <text x="{cx}" y="244" class="mono muted" font-size="13" text-anchor="middle">{name}</text>\n')
        parts.append(bit_cell(cx, 268, bit, "plain", w=46, h=38, size=21))

    # 走线层：三条线分层折入竖式，互不交叉
    parts.append(f'''
  <circle cx="294" cy="322" r="4.5" fill="{BLUE}"/>
  <path d="M294 322V380H564V414" fill="none" stroke="{BLUE}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" marker-end="url(#arrow-blue)"/>
  <text x="316" y="352" class="cn" fill="{BLUE_TEXT}" font-size="18" font-weight="700">余数低 4 位</text>

  <circle cx="534" cy="322" r="4.5" fill="{ORANGE}"/>
  <path d="M534 322V362H744V414" fill="none" stroke="{ORANGE}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" marker-end="url(#arrow-orange)"/>
  <text x="558" y="352" class="cn" fill="{ORANGE_TEXT}" font-size="18" font-weight="700">带下来的位 A₃</text>

  <circle cx="1052" cy="322" r="4.5" fill="{BLUE}"/>
  <path d="M1052 322V414" fill="none" stroke="{BLUE}" stroke-width="3" stroke-linecap="round" marker-end="url(#arrow-blue)"/>
  <text x="1074" y="368" class="cn" fill="{BLUE_TEXT}" font-size="17" font-weight="700">加 11101</text>

  <!-- 展开的 5 位试减：左为进位/差说明，右为竖式，进位格紧邻 MUX 的 S 端 -->
  <rect x="104" y="410" width="736" height="190" rx="16" fill="{ORANGE_BG}" stroke="{ORANGE}" stroke-width="2.2"/>
  <text x="404" y="440" class="cn" fill="{ORANGE_TEXT}" font-size="19" font-weight="700">把 5 位数 T 减去 3：加上 11101</text>
  <line x1="384" y1="434" x2="384" y2="576" stroke="{ORANGE}" stroke-width="1.6" stroke-dasharray="6 6"/>
  <text x="124" y="462" class="cn" fill="{BLUE_TEXT}" font-size="17" font-weight="700">T = 余数低 4 位 + A₃</text>
  <text x="124" y="496" class="cn" fill="{PURPLE}" font-size="17" font-weight="700">最左进位 = 进位 C</text>
  <text x="124" y="528" class="cn navy" font-size="16">是商位，也选新余数</text>
  <text x="124" y="560" class="cn" fill="{ORANGE_TEXT}" font-size="17" font-weight="700">低 5 位 = 差</text>
  <text x="174" y="592" class="cn" fill="{BLUE_TEXT}" font-size="16" font-weight="700" text-anchor="middle">T</text>
  <text x="284" y="592" class="cn" fill="{ORANGE_TEXT}" font-size="16" font-weight="700" text-anchor="middle">差</text>
''')
    scxs = [504, 564, 624, 684, 744]
    for cx, w in zip(scxs, ["16", "8", "4", "2", "1"]):
        parts.append(f'  <text x="{cx}" y="462" class="mono muted" font-size="12" text-anchor="middle">{w}</text>\n')
    parts.append(f'  <text x="404" y="491" class="mono navy" font-size="17" font-weight="700">T</text>\n')
    for i, cx in enumerate(scxs):
        parts.append(bit_cell(cx, 486, "00011"[i], "orange" if i == 4 else "blue", w=46, h=34, size=20))
    parts.append(f'  <text x="404" y="535" class="mono" fill="{ORANGE_TEXT}" font-size="20" font-weight="700">+</text>\n')
    parts.append(bits_strip(504, 60, 530, "11101", "orange", w=46, h=34, size=20))
    parts.append(f'  <line x1="470" y1="552" x2="776" y2="552" stroke="{NAVY}" stroke-width="2"/>\n')
    parts.append(f'  <text x="404" y="581" class="mono navy" font-size="17" font-weight="700">=</text>\n')
    parts.append(bit_cell(444, 576, "1", "purple", w=44, h=34, size=20))
    parts.append(bits_strip(504, 60, 576, "00000", "plain", w=46, h=34, size=20))
    parts.append(f'''
  <!-- 右边：除数取反加 1 的展开，不用黑盒 -->
  <rect x="874" y="410" width="356" height="190" rx="16" fill="{BLUE_BG_SOFT}" stroke="{BLUE_BORDER}" stroke-width="2.2"/>
  <text x="894" y="440" class="cn" fill="{BLUE_TEXT}" font-size="19" font-weight="700">除数怎样变成 11101</text>
  <text x="894" y="482" class="mono navy" font-size="18">0011 → 取反 1100</text>
  <text x="894" y="520" class="mono" fill="{BLUE_TEXT}" font-size="18" font-weight="700">再加 1 → 11101</text>
  <text x="894" y="562" class="cn muted" font-size="16">5 位加法凑满 32 就进位，</text>
  <text x="894" y="588" class="cn muted" font-size="16">这个进位就是「够减」。</text>
  <path d="M870 530H844" fill="none" stroke="{ORANGE}" stroke-width="3" stroke-linecap="round" marker-end="url(#arrow-orange)"/>

  <!-- 倒置标准 MUX 缩小放在进位左边：0/1 两口朝上，Y 朝下，S 在右斜边就近接进位 -->
  <path d="M174 600V650" fill="none" stroke="{BLUE}" stroke-width="3" stroke-linecap="round" marker-end="url(#arrow-blue)"/>
  <path d="M284 600V650" fill="none" stroke="{ORANGE}" stroke-width="3" stroke-linecap="round" marker-end="url(#arrow-orange)"/>

  <path d="M124 646H344L294 746H174Z" fill="#FFFFFF" stroke="{NAVY}" stroke-width="2.6" stroke-linejoin="round"/>
  <circle cx="174" cy="646" r="5" fill="{BLUE}"/>
  <circle cx="284" cy="646" r="5" fill="{ORANGE}"/>
  <circle cx="319" cy="696" r="5" fill="{PURPLE}"/>
  <circle cx="234" cy="746" r="5" fill="{GREEN}"/>
  <text x="234" y="690" class="mono navy" font-size="19" font-weight="700" text-anchor="middle">2:1</text>
  <text x="234" y="714" class="mono navy" font-size="18" font-weight="700" text-anchor="middle">MUX</text>
  <text x="150" y="670" class="mono" fill="{BLUE_TEXT}" font-size="17" font-weight="700">0</text>
  <text x="262" y="670" class="mono" fill="{ORANGE_TEXT}" font-size="17" font-weight="700">1</text>
  <text x="340" y="716" class="cn" fill="{PURPLE}" font-size="16" font-weight="700">选择</text>
  <text x="208" y="770" class="mono" fill="{GREEN}" font-size="17" font-weight="700" text-anchor="middle">Y</text>

  <!-- 紫色进位 C 从竖式最左格向下、向左进 S 端，不穿 MUX；再分一路补进商 Q 最低位 -->
  <path d="M444 593V696H323" fill="none" stroke="{PURPLE}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" marker-end="url(#arrow-purple)"/>
  <circle cx="444" cy="696" r="4.5" fill="{PURPLE}"/>
  <path d="M444 696V768H1154V733" fill="none" stroke="{PURPLE}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" marker-end="url(#arrow-purple)"/>
  <text x="912" y="760" class="cn" fill="{PURPLE}" font-size="17" font-weight="700" text-anchor="middle">进位 C → 商最低位</text>

  <!-- 商寄存器 Q -->
  <rect x="804" y="620" width="426" height="120" rx="16" fill="{GREEN_BG}" stroke="{GREEN_BORDER}" stroke-width="2.2"/>
  <path d="M828 620H844L836 634Z" fill="#FFFFFF" stroke="{ORANGE}" stroke-width="1.8" stroke-linejoin="round"/>
  <text x="836" y="615" class="mono" fill="{ORANGE_TEXT}" font-size="12" font-weight="700" text-anchor="middle">CLK</text>
  <text x="1017" y="650" class="cn" fill="{GREEN}" font-size="19" font-weight="700" text-anchor="middle">商 Q（4 位左移）</text>
  <text x="1017" y="676" class="cn muted" font-size="16" text-anchor="middle">每拍左移，最低位补进位 C</text>
''')
    for i, (cx, bit, name) in enumerate(zip([944, 1014, 1084, 1154], "0000", ["q₃", "q₂", "q₁", "q₀"])):
        parts.append(f'  <text x="{cx}" y="696" class="mono muted" font-size="13" text-anchor="middle">{name}</text>\n')
        parts.append(bit_cell(cx, 720, bit, "purple" if i == 3 else "plain", w=46, h=34, size=21))

    parts.append(f'''
  <!-- 右侧窄栏： clocks / 拍内动作 / 接线要点 -->
  <rect x="1284" y="150" width="334" height="235" rx="18" fill="{BLUE_BG_SOFT}" stroke="{BLUE_BORDER}" stroke-width="1.8"/>
  <text x="1308" y="192" class="cn" fill="{BLUE_TEXT}" font-size="20" font-weight="700">同一上升沿，三处一起动</text>
  <text x="1308" y="234" class="cn navy" font-size="17">① A 左移，右边补 0</text>
  <text x="1308" y="272" class="cn navy" font-size="17">② Q 左移，最低位补 C</text>
  <text x="1308" y="310" class="cn navy" font-size="17">③ R 收下选择器输出</text>
  <text x="1308" y="354" class="cn" fill="{BLUE_TEXT}" font-size="17" font-weight="700">状态机数满 4 拍后停机</text>

  <rect x="1284" y="405" width="334" height="190" rx="18" fill="{ORANGE_BG}" stroke="{ORANGE}" stroke-width="1.8"/>
  <text x="1308" y="447" class="cn" fill="{ORANGE_TEXT}" font-size="20" font-weight="700">带下一位怎样接线？</text>
  <text x="1308" y="487" class="cn navy" font-size="17">R 低 4 位接 T 高 4 位，</text>
  <text x="1308" y="523" class="cn navy" font-size="17">A₃ 接 T 最低位。</text>
  <text x="1308" y="564" class="mono" fill="{ORANGE_TEXT}" font-size="18" font-weight="700">0001 与 1 → 00011（3）</text>

  <rect x="1284" y="615" width="334" height="173" rx="18" fill="{GREEN_BG}" stroke="{GREEN_BORDER}" stroke-width="1.8"/>
  <text x="1308" y="657" class="cn" fill="{GREEN}" font-size="20" font-weight="700">余数寄存器留 5 位</text>
  <text x="1308" y="697" class="cn navy" font-size="17">直接收下 5 位选择器输出；</text>
  <text x="1308" y="733" class="cn navy" font-size="17">实际余数小于除数，最高位恒 0。</text>
  <text x="1308" y="769" class="cn" fill="{GREEN}" font-size="16" font-weight="700">A₃ 在左移前先被取走。</text>
''')

    parts.append(keypoint_bar(
        "R[3:0] 与 A₃ 拼成 5 位试减数；进位 C 既补进商 Q 最低位、又选余数来源，四只寄存器同步更新。"
    ))
    parts.append("</svg>\n")
    return "".join(parts)


# ---------------------------------------------------------------------------
# 图 5：除法器四拍试减（GIF 母版，元素带 id 供逐帧更新）
# ---------------------------------------------------------------------------

def build_divider_gif_svg() -> str:
    parts = [svg_open(
        "除法器四拍试减",
        "13÷3 的四拍除法过程：被除数 A 每拍左移补 0，其余数 R 的低 4 位与 A₃ 拼成 5 位试减数 T；T 加 11101 得到 5 位差与进位 C，C=0 选 0 号口 T 作新余数、C=1 选 1 号口差作新余数，同时 C 补进商 Q 最低位；三只寄存器在同一上升沿同步更新，四拍后 Q=0100（4）、R=00001（1）。",
    )]
    parts.append(header_block(
        "除法器怎样四拍算出 13 ÷ 3？",
        "每拍先用 5 位试减定出一位商，再由同一个上升沿同步更新商、余数和被除数寄存器。",
    ))

    parts.append(f'''
  <rect id="banner-bg" x="54" y="142" width="1564" height="56" rx="14" fill="{BLUE_BG_SOFT}" stroke="{BLUE_BORDER}" stroke-width="1.6"/>
  <rect id="banner-pill-bg" x="72" y="154" width="266" height="32" rx="9" fill="{BLUE}"/>
  <text id="banner-pill" x="205" y="177" class="cn" fill="#FFFFFF" font-size="22" font-weight="700" text-anchor="middle">装入完成 · 准备第 1 拍</text>
  <text id="banner-text" x="360" y="179" class="cn navy" font-size="25">已装入 A = 1101、D = 0011，R 与 Q 清 0；接下来进入四拍试减</text>

  <!-- 左侧整块给接线与数据通路 -->
  <rect x="54" y="216" width="1186" height="572" rx="20" fill="#FFFFFF" stroke="{LINE_DIV}" stroke-width="1.8"/>
  <text x="80" y="240" class="cn" fill="{BLUE_MID}" font-size="21" font-weight="700">数据通路实况（蓝＝数据，紫＝进位/选择，橙＝时钟与带下位）</text>
  <text id="fsm-state-tag" x="1214" y="240" class="cn" fill="{PURPLE}" font-size="20" font-weight="700" text-anchor="end">状态机：准备第 1 拍</text>
''')

    # 上排：A 与 R 铺满宽度，字号放大、包围框收紧
    parts.append(f'''
  <rect id="a-box" x="76" y="262" width="350" height="124" rx="16" fill="{GREEN_BG}" stroke="{GREEN_BORDER}" stroke-width="2.2"/>
  <path d="M100 262H116L108 276Z" fill="#FFFFFF" stroke="{ORANGE}" stroke-width="1.8" stroke-linejoin="round"/>
  <text x="108" y="257" class="mono" fill="{ORANGE_TEXT}" font-size="13" font-weight="700" text-anchor="middle">CLK</text>
  <text x="251" y="292" class="cn" fill="{GREEN}" font-size="22" font-weight="700" text-anchor="middle">被除数 A（4 位左移）</text>
  <text x="251" y="314" class="cn muted" font-size="17" text-anchor="middle">A₃ 带下，右边补 0</text>
''')
    a_cxs = [126, 206, 286, 366]
    for idx, cx in enumerate(a_cxs):
        pos = 3 - idx
        parts.append(f'  <text x="{cx}" y="330" class="mono muted" font-size="15" text-anchor="middle">b{sub(pos)}</text>\n')
        parts.append(f'  <rect id="a-bg-{idx}" x="{cx - 27}" y="336" width="54" height="40" rx="9" fill="#FFFFFF" stroke="{ORANGE if idx == 0 else GREEN_BORDER}" stroke-width="{2.4 if idx == 0 else 1.5}"/>\n')
        parts.append(f'  <text id="a-txt-{idx}" x="{cx}" y="366" class="mono" fill="{ORANGE_TEXT if idx == 0 else NAVY}" font-size="26" font-weight="{700 if idx == 0 else 400}" text-anchor="middle">1</text>\n')

    parts.append(f'''
  <rect id="r-box" x="476" y="262" width="740" height="124" rx="16" fill="{GREEN_BG}" stroke="{GREEN_BORDER}" stroke-width="2.2"/>
  <text x="846" y="292" class="cn" fill="{GREEN}" font-size="22" font-weight="700" text-anchor="middle">余数 R（5 位）</text>
  <text x="846" y="314" class="cn muted" font-size="17" text-anchor="middle">低 4 位与 A₃ 拼成试减数 T</text>
''')
    r_cxs = [540, 610, 680, 750, 820]
    for idx, cx in enumerate(r_cxs):
        pos = 4 - idx
        parts.append(f'  <text x="{cx}" y="330" class="mono muted" font-size="15" text-anchor="middle">r{sub(pos)}</text>\n')
        parts.append(f'  <rect id="r-bg-{idx}" x="{cx - 26}" y="336" width="52" height="40" rx="9" fill="#FFFFFF" stroke="{GREEN_BORDER}" stroke-width="1.5"/>\n')
        parts.append(f'  <text id="r-txt-{idx}" x="{cx}" y="366" class="mono" fill="{NAVY}" font-size="26" text-anchor="middle">0</text>\n')
    parts.append(f'  <text x="1050" y="344" class="cn muted" font-size="17" text-anchor="middle">最高位 r₄ 恒为 0</text>\n')
    parts.append(f'  <text x="1050" y="372" class="cn" fill="{GREEN}" font-size="17" font-weight="700" text-anchor="middle">收下写回的 5 位</text>\n')

    # Q 寄存器（4 位）
    parts.append(f'''
  <rect id="q-box" x="816" y="660" width="400" height="114" rx="16" fill="{GREEN_BG}" stroke="{GREEN_BORDER}" stroke-width="2.2"/>
  <path d="M840 660H856L848 674Z" fill="#FFFFFF" stroke="{ORANGE}" stroke-width="1.8" stroke-linejoin="round"/>
  <text x="848" y="655" class="mono" fill="{ORANGE_TEXT}" font-size="13" font-weight="700" text-anchor="middle">CLK</text>
  <text x="1016" y="690" class="cn" fill="{GREEN}" font-size="22" font-weight="700" text-anchor="middle">商 Q（4 位左移补 C）</text>
  <text x="1016" y="712" class="cn muted" font-size="17" text-anchor="middle">每拍往右填一位进位</text>
''')
    q_cxs = [890, 980, 1070, 1160]
    for idx, cx in enumerate(q_cxs):
        pos = 3 - idx
        parts.append(f'  <text x="{cx}" y="726" class="mono muted" font-size="15" text-anchor="middle">q{sub(pos)}</text>\n')
        parts.append(f'  <rect id="q-bg-{idx}" x="{cx - 28}" y="730" width="56" height="38" rx="9" fill="#FFFFFF" stroke="{PURPLE if idx == 3 else GREEN_BORDER}" stroke-width="{2.4 if idx == 3 else 1.5}"/>\n')
        parts.append(f'  <text id="q-txt-{idx}" x="{cx}" y="759" class="mono" fill="{NAVY}" font-size="26" text-anchor="middle">0</text>\n')

    # 走线层：分层拉开，给 A₃（带下）标签留足上下间距
    parts.append(f'''
  <circle cx="126" cy="386" r="4.5" fill="{ORANGE}"/>
  <path d="M126 386V484" fill="none" stroke="{ORANGE}" stroke-width="3" stroke-linecap="round" marker-end="url(#arrow-orange)"/>
  <text x="178" y="416" class="cn" fill="{ORANGE_TEXT}" font-size="17" font-weight="700" text-anchor="middle">A₃（带下）</text>

  <circle cx="610" cy="386" r="4.5" fill="{BLUE}"/>
  <path d="M610 386V462H300V484" fill="none" stroke="{BLUE}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" marker-end="url(#arrow-blue)"/>
  <text x="485" y="448" class="cn" fill="{BLUE_TEXT}" font-size="17" font-weight="700" text-anchor="middle">余数低 4 位</text>

  <path d="M1026 480V430H1160V382" fill="none" stroke="{GREEN}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" marker-end="url(#arrow-green)"/>
  <text x="1092" y="422" class="cn" fill="{GREEN}" font-size="17" font-weight="700" text-anchor="middle">新余数写回 R</text>
''')

    # 中排：T 框收窄去掉右侧空白，宽度让给进位卡与选择器卡
    parts.append(f'''
  <rect x="76" y="480" width="280" height="110" rx="16" fill="{BLUE_BG_SOFT}" stroke="{BLUE_BORDER}" stroke-width="2"/>
  <text x="100" y="512" class="cn" fill="{BLUE_TEXT}" font-size="21" font-weight="700">拼出的 5 位数 T</text>
  <text id="trial-val" x="100" y="552" class="mono navy" font-size="36" font-weight="700">00001</text>
  <text x="100" y="580" class="cn" fill="{ORANGE_TEXT}" font-size="19" font-weight="700">T + 11101（试减 3）</text>

  <path d="M360 536H392" fill="none" stroke="{BLUE}" stroke-width="3" stroke-linecap="round" marker-end="url(#arrow-blue)"/>
  <text x="376" y="524" class="mono" fill="{BLUE_TEXT}" font-size="18" font-weight="700" text-anchor="middle">T</text>

  <rect id="carry-box" x="396" y="480" width="320" height="110" rx="16" fill="{ORANGE_BG}" stroke="{ORANGE}" stroke-width="2"/>
  <text x="556" y="512" class="cn" fill="{ORANGE_TEXT}" font-size="21" font-weight="700" text-anchor="middle">进位 C 与 5 位差</text>
  <text id="sum-val" x="556" y="552" class="mono navy" font-size="32" font-weight="700" text-anchor="middle">0 11110</text>
  <text id="carry-tag" x="556" y="580" class="cn" fill="{ORANGE_TEXT}" font-size="19" font-weight="700" text-anchor="middle">C = 0（不够减）</text>

  <path d="M720 536H752" fill="none" stroke="{PURPLE}" stroke-width="3" stroke-linecap="round" marker-end="url(#arrow-purple)"/>
  <circle cx="736" cy="536" r="4.5" fill="{PURPLE}"/>
  <text x="736" y="524" class="mono" fill="{PURPLE}" font-size="18" font-weight="700" text-anchor="middle">C</text>

  <rect id="mux-box" x="756" y="480" width="460" height="110" rx="16" fill="{PURPLE_BG}" stroke="{PURPLE}" stroke-width="2"/>
  <text x="986" y="512" class="cn" fill="{PURPLE}" font-size="21" font-weight="700" text-anchor="middle">2 选 1：C=0 选 T，C=1 选差</text>
  <text id="mux-val" x="986" y="552" class="mono navy" font-size="32" font-weight="700" text-anchor="middle">R ← 00001</text>
  <text id="mux-note" x="986" y="580" class="cn navy" font-size="19" text-anchor="middle">C=0 → 0 号口 T（保住余数）</text>

  <!-- 从进位紫色箭头分叉，沿腾出的宽通道补进商 Q 的 q₀ 列 -->
  <path d="M736 536V620H1160V664" fill="none" stroke="{PURPLE}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" marker-end="url(#arrow-purple)"/>
  <text x="980" y="612" class="cn" fill="{PURPLE}" font-size="17" font-weight="700" text-anchor="middle">进位 C → 商最低位</text>

  <!-- 底部交接逻辑卡：收紧空白，与 Q 并排 -->
  <rect x="76" y="660" width="712" height="114" rx="16" fill="{BLUE_BG_SOFT}" stroke="{LINE_DIV}" stroke-width="1.6"/>
  <text x="100" y="692" class="cn" fill="{BLUE_TEXT}" font-size="21" font-weight="700">这一拍的交接逻辑</text>
  <text id="logic-formula" x="100" y="728" class="mono navy" font-size="28" font-weight="700">T = 00001，T + 11101 = 0 11110</text>
  <text id="logic-note1" x="100" y="758" class="cn navy" font-size="20">C = 0：商填 0、余数选 00001，上升沿同步更新 A、R、Q</text>
''')

    # 右侧四拍表
    parts.append(f'''
  <text x="1264" y="246" class="cn navy" font-size="21" font-weight="700">四拍试减表（13 ÷ 3）</text>
  <rect x="1264" y="266" width="354" height="292" rx="16" fill="#FFFFFF" stroke="{LINE_DIV}" stroke-width="1.6"/>
''')
    headers = [(1304, "拍·带下", 19), (1380, "试减 T", 19), (1448, "C", 19), (1512, "商 Q", 19), (1578, "余数", 19)]
    for cx, h, size in headers:
        parts.append(f'  <text x="{cx}" y="300" class="cn navy" font-size="{size}" font-weight="700" text-anchor="middle">{h}</text>\n')
    parts.append(f'  <line x1="1274" y1="314" x2="1608" y2="314" stroke="{LINE_DIV}" stroke-width="1.5"/>\n')
    rows = [
        ("1·1", "00001", "0", "0000", "00001"),
        ("2·1", "00011", "1", "0001", "00000"),
        ("3·0", "00000", "0", "0010", "00000"),
        ("4·1", "00001", "0", "0100", "00001"),
    ]
    for i, vals in enumerate(rows):
        y0 = 326 + i * 55
        parts.append(f'  <rect id="row-bg-{i}" x="1272" y="{y0}" width="340" height="44" rx="10" fill="#FFFFFF"/>\n')
        for j, (cx, v) in enumerate(zip([1304, 1380, 1448, 1512, 1578], vals)):
            cls = "cn" if j == 0 else "mono"
            color = GREEN if (j == 2 and v == "1") else NAVY
            if j == 2 and v == "0":
                color = ORANGE_TEXT
            parts.append(f'  <text x="{cx}" y="{y0 + 30}" class="{cls}" fill="{color}" font-size="20" font-weight="{700 if j in (0, 2, 3) else 400}" text-anchor="middle">{v}</text>\n')

    parts.append(f'''
  <rect x="1264" y="578" width="354" height="84" rx="14" fill="{BLUE_BG_SOFT}" stroke="{BLUE_DIV}" stroke-width="1.6"/>
  <rect id="phase-box-0" x="1274" y="592" width="166" height="56" rx="11" fill="{BLUE_BG}" stroke="{BLUE}" stroke-width="2.4"/>
  <text id="phase-txt-0" x="1357" y="628" class="cn navy" font-size="19" font-weight="700" text-anchor="middle">① 边沿前·试减</text>
  <rect id="phase-box-1" x="1448" y="592" width="166" height="56" rx="11" fill="#FFFFFF" stroke="{LINE_DIV}" stroke-width="1.6"/>
  <text id="phase-txt-1" x="1531" y="628" class="cn navy" font-size="19" font-weight="700" text-anchor="middle">② 上升沿·更新</text>

  <rect x="1264" y="682" width="354" height="84" rx="14" fill="#FFFFFF" stroke="{BLUE_DIV}" stroke-width="1.6"/>
  <text id="bottom-note-1" x="1284" y="716" class="cn navy" font-size="19" font-weight="700">除数 D = 0011（3），加 11101</text>
  <text id="bottom-note-2" x="1284" y="748" class="cn muted" font-size="19">验算：被除数 = 除数 × 商 + 余数</text>
''')

    parts.append(keypoint_bar(
        "每拍用 R[3:0] 与 A₃ 试减 3：进位 C 定商位并选余数，同一上升沿同步更新 A、R、Q；四拍得商 0100、余数 1。"
    ))
    parts.append("</svg>\n")
    return "".join(parts)


# ---------------------------------------------------------------------------
# 图 6：除以 0 会怎样
# ---------------------------------------------------------------------------

def build_divide_by_zero_svg() -> str:
    parts = [svg_open(
        "除以 0 会怎样？",
        "除数为 0000 时，5 位试减相当于 T 加 32，进位 C 恒为 1，四拍后商 Q=1111、余数 R=01101（13），但余数不可能小于 0；因此装入时检测除数为全 0，亮出错灯并跳过计算。",
    )]
    parts.append(header_block(
        "除以 0 会怎样？",
        "固定四拍的电路照样会停下，但商填满四个 1、余数又不可能小于 0，只能在装入时认出无效除数。",
    ))

    parts.append(f'''
  <rect x="54" y="150" width="986" height="638" rx="20" fill="#FFFFFF" stroke="{LINE_DIV}" stroke-width="1.8"/>
  <text x="80" y="190" class="cn" fill="{ORANGE_TEXT}" font-size="22" font-weight="700">假设装入 D = 0000（除数为 0）</text>
  <rect x="80" y="208" width="934" height="56" rx="12" fill="{ORANGE_BG}" stroke="{ORANGE}" stroke-width="1.5"/>
  <text x="102" y="242" class="cn navy" font-size="19">取反 <tspan class="mono navy" font-size="20" font-weight="700">11111</tspan>，再加进位 1 ＝ 垫 <tspan class="mono" fill="{ORANGE_TEXT}" font-size="20" font-weight="700">32</tspan>：进位 C 恒为 <tspan class="mono" fill="{ORANGE_TEXT}" font-size="20" font-weight="700">1</tspan>，低 5 位仍是 T</text>

  <text x="100" y="302" class="cn navy" font-size="18" font-weight="700">拍</text>
  <text x="190" y="302" class="cn navy" font-size="18" font-weight="700">带下 A₃</text>
  <text x="330" y="302" class="cn navy" font-size="18" font-weight="700" text-anchor="middle">试减数 T</text>
  <text x="480" y="302" class="cn navy" font-size="18" font-weight="700" text-anchor="middle">进位 C</text>
  <text x="630" y="302" class="cn navy" font-size="18" font-weight="700" text-anchor="middle">商 Q</text>
  <text x="830" y="302" class="cn navy" font-size="18" font-weight="700" text-anchor="middle">新余数 R</text>
  <line x1="80" y1="316" x2="1014" y2="316" stroke="{LINE_DIV}" stroke-width="1.5"/>
''')
    zrows = [
        ("1", "1", "00001", "1", "0001", "00001"),
        ("2", "1", "00011", "1", "0011", "00011"),
        ("3", "0", "00110", "1", "0111", "00110"),
        ("4", "1", "01101", "1", "1111", "01101"),
    ]
    for i, vals in enumerate(zrows):
        y0 = 330 + i * 66
        bgc = ORANGE_BG if i == 3 else (BLUE_BG_SOFT if i % 2 == 0 else "#FFFFFF")
        parts.append(f'  <rect x="80" y="{y0}" width="934" height="56" rx="10" fill="{bgc}"/>\n')
        for j, (cx, v) in enumerate(zip([112, 190, 330, 480, 630, 830], vals)):
            cls = "cn" if j == 0 else "mono"
            color = ORANGE_TEXT if (j == 3 or (i == 3 and j == 4)) else NAVY
            parts.append(f'  <text x="{cx}" y="{y0 + 36}" class="{cls}" fill="{color}" font-size="21" font-weight="{700 if j in (0, 3, 4) else 400}" text-anchor="middle">{v}</text>\n')

    parts.append(f'''
  <line x1="80" y1="604" x2="1014" y2="604" stroke="{LINE_DIV}" stroke-width="1.8"/>
  <text x="80" y="644" class="cn navy" font-size="20" font-weight="700">四拍走完：Q = <tspan class="mono" fill="{ORANGE_TEXT}" font-size="22" font-weight="700">1111</tspan>（15），R = <tspan class="mono navy" font-size="22" font-weight="700">01101</tspan>（13）</text>
  <text x="80" y="684" class="cn" fill="{ORANGE_TEXT}" font-size="20" font-weight="700">每拍都「不借位」，商凑成四个 1；</text>
  <text x="80" y="722" class="cn navy" font-size="20">可余数必须小于除数，哪里找得到一个小于 0 的非负余数？</text>
  <text x="80" y="758" class="cn muted" font-size="18">15 × 0 + 13 = 13 虽成立，商却不唯一；坏掉的是「余数 &lt; 除数」。</text>
''')

    parts.append(f'''
  <rect x="1064" y="150" width="554" height="204" rx="18" fill="{ORANGE_BG}" stroke="{ORANGE}" stroke-width="1.8"/>
  <text x="1088" y="192" class="cn" fill="{ORANGE_TEXT}" font-size="22" font-weight="700">固定轮数 ≠ 结果有效</text>
  <text x="1088" y="232" class="cn navy" font-size="19">状态机数满四拍就会停下，</text>
  <text x="1088" y="268" class="cn navy" font-size="19">电路并没有「卡住」，</text>
  <text x="1088" y="308" class="cn" fill="{ORANGE_TEXT}" font-size="19" font-weight="700">但算出来的数是无效的。</text>

  <rect x="1064" y="374" width="554" height="214" rx="18" fill="{BLUE_BG_SOFT}" stroke="{BLUE_BORDER}" stroke-width="1.8"/>
  <text x="1088" y="416" class="cn" fill="{BLUE_TEXT}" font-size="22" font-weight="700">装入时先检查除数</text>
  <text x="1088" y="456" class="cn navy" font-size="19">检查 4 位除数是否全为 0：</text>
  <rect x="1088" y="478" width="220" height="48" rx="11" fill="#FFFFFF" stroke="{BLUE}" stroke-width="1.8"/>
  <text x="1198" y="509" class="mono navy" font-size="22" font-weight="700" text-anchor="middle">D = 0000 ?</text>
  <path d="M1308 502H1354" fill="none" stroke="{ORANGE}" stroke-width="2.6" stroke-linecap="round" marker-end="url(#arrow-orange)"/>
  <rect x="1360" y="466" width="232" height="72" rx="12" fill="{ORANGE_BG_DEEP}" stroke="{ORANGE}" stroke-width="2"/>
  <text x="1476" y="497" class="cn" fill="{ORANGE_TEXT}" font-size="19" font-weight="700" text-anchor="middle">亮起出错灯</text>
  <text x="1476" y="524" class="cn navy" font-size="17" text-anchor="middle">跳过四拍计算</text>

  <rect x="1064" y="608" width="554" height="180" rx="18" fill="{GREEN_BG}" stroke="{GREEN_BORDER}" stroke-width="1.8"/>
  <text x="1088" y="650" class="cn" fill="{GREEN}" font-size="22" font-weight="700">除法器做完了，然后呢？</text>
  <text x="1088" y="690" class="cn navy" font-size="19">商和余数各占一只寄存器，</text>
  <text x="1088" y="726" class="cn navy" font-size="19">要留下全班每人一道题的结果，</text>
  <text x="1088" y="762" class="cn" fill="{GREEN}" font-size="19" font-weight="700">就得给它们找个能记事的地方。</text>
''')

    parts.append(keypoint_bar(
        "除数为 0 时四拍照样走完、商填满四个 1，却不存在小于 0 的非负余数；装入时检测全 0 并亮出错灯、跳过计算。"
    ))
    parts.append("</svg>\n")
    return "".join(parts)


def main() -> None:
    outputs = {
        "二进制长除法怎样一位定商.svg": build_long_division_svg(),
        "为什么借位线就是商位.svg": build_carry_is_quotient_svg(),
        "试减失败余数怎么留.svg": build_mux_remainder_svg(),
        "除法器的完整接线.svg": build_divider_wiring_svg(),
        "除法器四拍试减.svg": build_divider_gif_svg(),
        "除以0会怎样.svg": build_divide_by_zero_svg(),
    }
    for name, text in outputs.items():
        (HERE / name).write_text(text, encoding="utf-8")
    print("SVG prototypes written to", HERE)


if __name__ == "__main__":
    main()
