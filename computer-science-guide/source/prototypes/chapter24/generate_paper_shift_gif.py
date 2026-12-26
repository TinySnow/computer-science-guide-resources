#!/usr/bin/env python3
"""Generate the "手指不动，把纸往右挪一格" teaching GIF for Chapter 24.

Visual system follows AGENTS.md and the two finalized baseline images:
- overall layout / density / cards: 从需求到计算机构成.png
- bottom keypoint bar (white fill, dashed light-blue border, no circular bulb base):
  冯·诺依曼体系结构信息图.png
"""

from __future__ import annotations

import shutil
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ET
from html import escape
from pathlib import Path

import generate_chapter24_svgs as gen  # shared palette / svg_open / header_block / keypoint_bar

HERE = Path(__file__).resolve().parent
CONTENT = HERE.parents[2] / "content" / "计算机组成原理" / "chapter24"
GIF_NAME = "手指不动把纸往右挪一格.gif"
MASTER_SVG = "手指不动把纸往右挪一格.svg"

NAVY = gen.NAVY
BLUE = gen.BLUE
BLUE_TEXT = gen.BLUE_TEXT
BLUE_BORDER = gen.BLUE_BORDER
BLUE_BG = gen.BLUE_BG
BLUE_BG_SOFT = gen.BLUE_BG_SOFT
LINE_DIV = gen.LINE_DIV
MUTED = gen.MUTED
GREEN = gen.GREEN
GREEN_BORDER = gen.GREEN_BORDER
GREEN_BG = gen.GREEN_BG
GREEN_BG_SOFT = gen.GREEN_BG_SOFT
ORANGE = gen.ORANGE
ORANGE_TEXT = gen.ORANGE_TEXT
ORANGE_BG = gen.ORANGE_BG
ORANGE_BG_DEEP = gen.ORANGE_BG_DEEP
PURPLE = gen.PURPLE
PURPLE_BG = gen.PURPLE_BG

FINGER_X = 720
CELL_W = 104
X_BAI, X_SHI, X_GE, X_OUT = 512, 616, 720, 824


# ---------------------------------------------------------------------------
# Frame model: shift progress 0 → 1 slides the multiplier paper right one cell
# and the multiplicand left one cell, while the finger stays at FINGER_X.
# ---------------------------------------------------------------------------

def frame_specs() -> list[dict]:
    return [
        dict(
            key="init", pill="① 手指指着个位 5", accent=BLUE,
            banner="竖式第一行：3 × 5 = 15，手指此刻点着乘数 25 的个位 5。",
            shift=0.0, active_digit="5", strike=False, weight="down",
            note1="第一行：手指读到 5 → 3 × 5 = 15",
            note2="第二行要用到十位上的 2，它表示两个十（20）。",
            card=[
                "先算第一行",
                "手指点着个位上的 5，",
                "算出 3 × 5 = 15，写进第一行。",
                "接着该轮到十位上的 2 了。",
            ],
            hl_row=1, hold=2,
        ),
        dict(
            key="question", pill="② 要不要挪手指？", accent=ORANGE,
            banner="机器可没有手指能准确挪到「十位」；乘数很大时，更没法挨个位置去找。",
            shift=0.0, active_digit="5", strike=False, weight="down", question=True,
            note1="常规想法：把手指往左挪一格 → 点着 2",
            note2="可是机器怎么知道该挪多远？换个思路：手指不动。",
            card=[
                "换个思路",
                "与其让手指去找每一位，",
                "不如让纸动：手指不动，",
                "把纸往右挪一格。",
            ],
            hl_row=1, hold=1,
        ),
        dict(
            key="slide1", pill="③ 纸往右挪（半格）", accent=BLUE,
            banner="乘数纸条向右滑、被乘数同时向左滑；手指始终钉在原来的读数位。",
            shift=0.34, active_digit=None, strike=False, weight="moving",
            note1="手指不动 · 乘数往右 · 被乘数往左",
            note2="两边同步移动，那个「十」的权重也跟着搬家。",
            card=[
                "两边同时动",
                "乘数右移：25 → 2，5 划掉；",
                "被乘数左移：3 → 30，补 0。",
                "手指始终留在同一个位置。",
            ],
            hl_row=1, hold=1,
        ),
        dict(
            key="slide2", pill="③ 纸往右挪（快到）", accent=BLUE,
            banner="原来指着 5 的地方，马上就要指着 2 了；手指一刻也没动。",
            shift=0.70, active_digit=None, strike=False, weight="moving",
            note1="手指不动 · 乘数往右 · 被乘数往左",
            note2="2 正滑向手指，3 正滑向十位。",
            card=[
                "两边同时动",
                "乘数右移：25 → 2，5 划掉；",
                "被乘数左移：3 → 30，补 0。",
                "手指始终留在同一个位置。",
            ],
            hl_row=1, hold=1,
        ),
        dict(
            key="arrive", pill="④ 2 到手指下，5 划掉", accent=GREEN,
            banner="原来指着 5 的地方现在正好指着 2；用过的 5 划掉，乘数只剩 2。",
            shift=1.0, active_digit="2", strike=True, weight="up",
            note1="乘数 25 → 2（5 划掉）；被乘数 3 → 30（补 0）",
            note2="手指读到的数变了，可「十」的权重并没有丢。",
            card=[
                "权重没有丢",
                "2 从「两个十」变成「两个一」，",
                "那个「十」搬到 3 身上，",
                "于是 3 变成了 30。",
            ],
            hl_row=2, hold=2,
        ),
        dict(
            key="weight", pill="⑤ 那个「十」去哪了？", accent=BLUE,
            banner="乘数右移一格除以 10，被乘数左移一格乘以 10，一除一乘正好抵消。",
            shift=1.0, active_digit="2", strike=True, weight="up",
            note1="3 × 20 = 30 × 2 = 60（第二行结果不变）",
            note2="十的权重从乘数搬到被乘数，效果一样，变通一下嘛。",
            card=[
                "一除一乘，正好抵消",
                "旧写法：3 × 20 = 60；",
                "新写法：30 × 2 = 60。",
                "权重搬家，乘积不变。",
            ],
            hl_row=2, hold=1,
        ),
        dict(
            key="second", pill="⑥ 第二行：30 × 2 = 60", accent=GREEN,
            banner="手指还是那根线，读到 2，拿它去乘移位后的 30，正好算出 60。",
            shift=1.0, active_digit="2", strike=True, weight="up",
            note1="第二行：30 × 2 = 60（照旧算出 60）",
            note2="并不是拿 3 去乘 2，那样就把十位上的「十」弄丢了。",
            card=[
                "和原来的竖式一样",
                "手指只读到 2，",
                "但被乘数已经是 30，",
                "所以第二行仍是 60。",
            ],
            hl_row=2, hold=1,
        ),
        dict(
            key="total", pill="⑦ 两行相加，得 75", accent=GREEN,
            banner="15 + 60 = 75，和把手指挪到十位去算，结果完全一样。",
            shift=1.0, active_digit="2", strike=True, weight="up", show_total=True,
            note1="15 + 60 = 75，即 3 × 25 = 75",
            note2="手指一次也没挪，只挪了纸，两边同步移位就够。",
            card=[
                "挪纸也能算完",
                "第一行 15，第二行 60，",
                "相加得 75。",
                "机器只需要重复「读、移位」。",
            ],
            hl_row=3, hold=1,
        ),
        dict(
            key="circuit", pill="⑧ 换回机器：手指就是 Q₀", accent=BLUE,
            banner="手指焊死在乘数最低位 Q₀ 上；每拍乘数右移，Q₀ 就依次读到每一位。",
            shift=1.0, active_digit="2", strike=True, weight="up", show_total=True,
            note1="手指 = 固定在乘数最低位 Q₀ 的那根线",
            note2="二进制里：乘数右移 ÷2、被乘数左移 ×2，同一根线轮流读各位。",
            card=[
                "这就是电路的做法",
                "不用给每一位都装一根线，",
                "只焊死一根 Q₀ 线，",
                "靠移位把各位轮流送到它面前。",
            ],
            hl_row=3, hold=2,
        ),
    ]


# ---------------------------------------------------------------------------
# Drawing helpers
# ---------------------------------------------------------------------------

def finger_icon() -> str:
    """Deep-navy line-art pointing hand; fixed at the reading x in every frame."""
    return f'''
  <g transform="translate({FINGER_X} 414) scale(0.92)" fill="#FFFFFF" stroke="{NAVY}" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round">
    <path d="M -10 20 V 82 C -10 90 -5 96 0 96 C 5 96 10 90 10 82 V 20"/>
    <path d="M -10 20 C -10 8 -3 2 0 2 C 3 2 10 8 10 20
             C 22 18 32 26 34 38 L 38 60 C 40 72 31 82 18 82 H 10
             M -10 20 C -24 20 -34 28 -34 42 V 58 C -34 70 -25 78 -12 78 H -10"/>
    <path d="M -33 40 H -23 M -33 54 H -23 M -32 66 H -23 M 22 44 H 32" stroke-width="2.0"/>
  </g>
  <path d="M {FINGER_X - 9} 512 L {FINGER_X + 9} 512 L {FINGER_X} 528 Z" fill="{ORANGE}"/>
'''


def side_label(x: float, y: float, text: str, color: str, size: int = 17,
               bold: bool = False, anchor: str = "middle", bg: str = "#FFFFFF") -> str:
    """Small label kept off the fixed dashed guide line, with optional opaque backing."""
    from PIL import ImageFont
    font = ImageFont.truetype(PINGFANG_PATH, size, index=3)
    w = font.getlength(text)
    left = x - w / 2 if anchor == "middle" else (x - w if anchor == "end" else x)
    box = (
        f'<rect x="{left - 5:.1f}" y="{y - size - 2:.1f}" width="{w + 10:.1f}" '
        f'height="{size + 9:.1f}" rx="4" fill="{bg}"/>'
    ) if bg else ""
    return (
        f'  {box}<text x="{x:.1f}" y="{y}" class="cn" fill="{color}" font-size="{size}" '
        f'font-weight="{700 if bold else 400}" text-anchor="{anchor}">{escape(text)}</text>\n'
    )


def digit_tile(cx: float, cy: float, digit: str, style: str, opacity: float = 1.0) -> str:
    x, y = cx - 44, cy - 33
    if style == "mcand":
        fill, stroke, sw, color, weight = "#FFFFFF", BLUE_BORDER, 1.8, BLUE_TEXT, "700"
    elif style == "mcand-new":
        fill, stroke, sw, color, weight = BLUE_BG, BLUE, 2.2, BLUE_TEXT, "700"
    elif style == "mcand-idle":
        fill, stroke, sw, color, weight = "#FFFFFF", BLUE_BORDER, 1.4, NAVY, "700"
    elif style == "active":
        fill, stroke, sw, color, weight = ORANGE_BG_DEEP, ORANGE, 2.8, ORANGE_TEXT, "700"
    elif style == "used":
        fill, stroke, sw, color, weight = "#FFFFFF", LINE_DIV, 1.4, MUTED, "400"
    else:
        fill, stroke, sw, color, weight = "#FFFFFF", ORANGE, 1.6, NAVY, "700"
    out = (
        f'  <g opacity="{opacity:.2f}">'
        f'<rect x="{x:.1f}" y="{y:.1f}" width="88" height="66" rx="12" '
        f'fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'
        f'<text x="{cx:.1f}" y="{cy + 11:.1f}" class="mono" fill="{color}" '
        f'font-size="34" font-weight="{weight}" text-anchor="middle">{digit}</text>'
    )
    if style == "used":
        out += (
            f'<line x1="{x + 10:.1f}" y1="{y + 56:.1f}" x2="{x + 78:.1f}" y2="{y + 10:.1f}" '
            f'stroke="{ORANGE}" stroke-width="3.2" stroke-linecap="round"/>'
        )
    return out + "</g>\n"


def build_frame(s: dict) -> str:
    p = s["shift"]
    is_blue = s["accent"] == BLUE
    is_green = s["accent"] == GREEN
    banner_bg = GREEN_BG_SOFT if is_green else (BLUE_BG_SOFT if is_blue else ORANGE_BG)
    banner_border = GREEN_BORDER if is_green else (BLUE_BORDER if is_blue else ORANGE)

    parts = [gen.svg_open(
        "手指不动，把纸往右挪一格",
        "3×25 竖式的手指不动类比：乘数纸条右移一格（5 划掉、2 来到固定读数位），被乘数同时左移一格（3 变 30），十的权重从乘数搬到被乘数，第二行仍是 30×2=60，合计 75；对应电路中固定在 Q₀ 的读数线。",
    )]
    parts.append(gen.header_block(
        "手指不动，把纸往右挪一格",
        "乘数右移一格、被乘数同时左移一格：那个「十」从乘数搬到被乘数，第二行照样算出 30 × 2 = 60。",
    ))

    # 顶部状态条
    parts.append(f'''
  <rect x="54" y="146" width="1564" height="58" rx="14" fill="{banner_bg}" stroke="{banner_border}" stroke-width="1.8"/>
  <rect x="70" y="158" width="266" height="34" rx="9" fill="{s['accent']}"/>
  <text x="203" y="181" class="cn" fill="#FFFFFF" font-size="19" font-weight="700" text-anchor="middle">{escape(s['pill'])}</text>
  <text x="354" y="182" class="cn navy" font-size="20.5" font-weight="400">{escape(s['banner'])}</text>
''')

    # 左侧主舞台
    parts.append(f'''
  <rect x="54" y="222" width="1040" height="568" rx="20" fill="#FFFFFF" stroke="{LINE_DIV}" stroke-width="1.8"/>
  <text x="84" y="258" class="cn navy" font-size="23" font-weight="700">纸与手指：只挪纸，不挪手指</text>
  <rect x="626" y="234" width="188" height="34" rx="10" fill="{BLUE_BG}" stroke="{BLUE_BORDER}" stroke-width="1.5"/>
  <text x="720" y="257" class="cn" fill="{BLUE_TEXT}" font-size="17" font-weight="700" text-anchor="middle">手指固定读数位</text>
  <!-- 固定读数基线：所有帧 x 坐标完全相同 -->
  <line x1="{FINGER_X}" y1="272" x2="{FINGER_X}" y2="662" stroke="{BLUE_BORDER}" stroke-width="1.8"/>
''')

    # 被乘数纸条（往左挪）
    parts.append(f'''
  <text x="84" y="312" class="cn" fill="{BLUE_TEXT}" font-size="21" font-weight="700">被乘数纸条（往左挪一格）</text>
  <text x="84" y="340" class="cn muted" font-size="17">低位补 0，相当于 ×10</text>
  <text x="{X_BAI}" y="284" class="cn muted" font-size="16" text-anchor="middle">百</text>
  <text x="{X_SHI}" y="284" class="cn muted" font-size="16" text-anchor="middle">十</text>
''')
    parts.append(side_label(X_GE, 284, "个", MUTED, 16, bg="#FFFFFF"))
    parts.append(f'  <rect x="456" y="290" width="412" height="82" rx="14" fill="{BLUE_BG_SOFT}" stroke="{BLUE_BORDER}" stroke-width="1.6"/>\n')
    # 3 从个位 720 滑到十位 616；新补的 0 从右侧移入位 824 滑到个位 720
    c3 = X_GE - p * (X_GE - X_SHI)
    c0 = X_OUT - p * (X_OUT - X_GE)
    parts.append(digit_tile(c3, 331, "3", "mcand"))
    if p > 0.01:
        parts.append(digit_tile(c0, 331, "0", "mcand-new" if p >= 0.95 else "mcand", min(1.0, 0.35 + p)))
    if p < 0.95:
        parts.append(side_label(c3, 400, "3 个一", PURPLE, 17, bold=True, anchor="end"))
    else:
        parts.append(side_label(c3, 400, "3 个十", PURPLE, 17, bold=True))
        parts.append(side_label(FINGER_X + 22, 400, "补 0", MUTED, 16, anchor="start"))

    # 「十」权重的迁移（从乘数的 2 搬到被乘数的 3）
    if s["weight"] == "down":
        parts.append(f'''
  <circle cx="{X_SHI}" cy="494" r="20" fill="{PURPLE_BG}" stroke="{PURPLE}" stroke-width="2"/>
  <text x="{X_SHI}" y="501" class="cn" fill="{PURPLE}" font-size="18" font-weight="700" text-anchor="middle">十</text>
  <text x="340" y="466" class="cn" fill="{PURPLE}" font-size="17" font-weight="700">2 是两个十，权重先留在乘数这边</text>
''')
    else:
        wy = 494 - (0.30 if s["weight"] == "moving" else 1.0) * 42
        parts.append(f'''
  <line x1="{X_SHI}" y1="516" x2="{X_SHI}" y2="422" stroke="{PURPLE}" stroke-width="2.4" marker-end="url(#arrow-purple)"/>
  <circle cx="{X_SHI}" cy="{wy:.1f}" r="20" fill="{PURPLE_BG}" stroke="{PURPLE}" stroke-width="2"/>
  <text x="{X_SHI}" y="{wy + 7:.1f}" class="cn" fill="{PURPLE}" font-size="18" font-weight="700" text-anchor="middle">十</text>
  <text x="304" y="466" class="cn" fill="{PURPLE}" font-size="17" font-weight="700">「十」从乘数搬到被乘数</text>
''')

    # 手指图标（固定 x，永不移动）
    parts.append(finger_icon())
    parts.append(f'  <text x="788" y="468" class="cn" fill="{BLUE_TEXT}" font-size="18" font-weight="700">手指不动</text>\n')
    if s.get("question"):
        parts.append(f'''
  <path d="M 692 452 Q 676 482 644 530" fill="none" stroke="{ORANGE}" stroke-width="2.4" stroke-dasharray="7 5" marker-end="url(#arrow-orange)"/>
  <text x="520" y="436" class="cn" fill="{ORANGE_TEXT}" font-size="19" font-weight="700">往左挪？</text>
''')

    # 乘数纸条（往右挪）
    parts.append(f'''
  <text x="84" y="548" class="cn" fill="{ORANGE_TEXT}" font-size="21" font-weight="700">乘数纸条（往右挪一格）</text>
  <text x="84" y="576" class="cn muted" font-size="17">用过的 5 划掉，只读手指下这一位</text>
  <rect x="560" y="528" width="344" height="92" rx="14" fill="#FFFFFF" stroke="{ORANGE}" stroke-width="2"/>
  <line x1="576" y1="540" x2="888" y2="540" stroke="{ORANGE_BG_DEEP}" stroke-width="3"/>
  <!-- 固定的读数窗口，始终在 x=720 -->
  <rect x="{X_GE - 44}" y="534" width="88" height="80" rx="12" fill="{ORANGE_BG}" stroke="{ORANGE}" stroke-width="2.4"/>
''')
    c2 = X_SHI + p * (X_GE - X_SHI)
    c5 = X_GE + p * (X_OUT - X_GE)
    digit2_style = "active" if s["active_digit"] == "2" else "normal"
    digit5_style = "active" if s["active_digit"] == "5" else ("used" if s["strike"] else "normal")
    parts.append(digit_tile(c2, 574, "2", digit2_style))
    parts.append(digit_tile(c5, 574, "5", digit5_style))
    if p >= 0.95:
        parts.append(side_label(FINGER_X - 22, 648, "2 个一", PURPLE, 17, bold=True, anchor="end"))
        parts.append(side_label(X_OUT, 648, "5 已划掉", ORANGE_TEXT, 16))
    else:
        parts.append(side_label(c2, 648, "2 个十", PURPLE, 17, bold=True))
        parts.append(side_label(c5, 648, "5 个一", ORANGE_TEXT, 16, anchor="end"))

    # 左下方当前步骤结论
    parts.append(f'''
  <rect x="84" y="676" width="980" height="90" rx="14" fill="{BLUE_BG_SOFT}" stroke="{LINE_DIV}" stroke-width="1.4"/>
  <text x="110" y="712" class="cn navy" font-size="22" font-weight="700">{escape(s['note1'])}</text>
  <text x="110" y="746" class="cn navy" font-size="18.5" font-weight="400">{escape(s['note2'])}</text>
''')

    # 右上：这一步在做什么
    parts.append(f'''
  <rect x="1120" y="222" width="498" height="250" rx="18" fill="#FFFFFF" stroke="{LINE_DIV}" stroke-width="1.8"/>
  <text x="1148" y="258" class="cn navy" font-size="22" font-weight="700">这一步在做什么</text>
  <line x1="1148" y1="276" x2="1590" y2="276" stroke="{LINE_DIV}" stroke-width="1.5"/>
''')
    card_colors = [BLUE_TEXT, NAVY, NAVY, NAVY]
    for i, line in enumerate(s["card"]):
        weight = "700" if i == 0 else "400"
        parts.append(
            f'  <text x="1148" y="{316 + i * 38}" class="cn" fill="{card_colors[i]}" '
            f'font-size="{21 if i == 0 else 19}" font-weight="{weight}">{escape(line)}</text>\n'
        )

    # 右下：竖式核对 3 × 25 = 75
    parts.append(f'''
  <rect x="1120" y="492" width="498" height="298" rx="18" fill="#FFFFFF" stroke="{LINE_DIV}" stroke-width="1.8"/>
  <text x="1148" y="528" class="cn navy" font-size="22" font-weight="700">竖式核对：3 × 25 = 75</text>
  <line x1="1148" y1="546" x2="1590" y2="546" stroke="{LINE_DIV}" stroke-width="1.5"/>
''')
    row_hl = s["hl_row"]
    if row_hl == 1:
        parts.append(f'  <rect x="1266" y="650" width="286" height="36" rx="8" fill="{BLUE_BG}" stroke="{BLUE_BORDER}" stroke-width="1.4"/>\n')
    elif row_hl == 2:
        parts.append(f'  <rect x="1266" y="686" width="286" height="36" rx="8" fill="{BLUE_BG}" stroke="{BLUE_BORDER}" stroke-width="1.4"/>\n')
    elif row_hl == 3:
        parts.append(f'  <rect x="1266" y="730" width="286" height="40" rx="8" fill="{GREEN_BG}" stroke="{GREEN_BORDER}" stroke-width="1.6"/>\n')
    total_color = GREEN if row_hl == 3 else NAVY
    parts.append(f'''
  <text x="1336" y="588" class="mono navy" font-size="24" font-weight="700" text-anchor="end">3</text>
  <text x="1336" y="624" class="mono navy" font-size="24" font-weight="700" text-anchor="end">× 25</text>
  <line x1="1278" y1="638" x2="1538" y2="638" stroke="{NAVY}" stroke-width="1.8"/>
  <text x="1336" y="676" class="mono navy" font-size="24" font-weight="700" text-anchor="end">15</text>
  <text x="1384" y="676" class="cn" fill="{BLUE_TEXT}" font-size="17" font-weight="400">← 3 × 5</text>
  <text x="1336" y="712" class="mono navy" font-size="24" font-weight="700" text-anchor="end">+ 60</text>
  <text x="1384" y="712" class="cn" fill="{BLUE_TEXT}" font-size="17" font-weight="400">← 30 × 2</text>
  <line x1="1278" y1="726" x2="1538" y2="726" stroke="{NAVY}" stroke-width="1.8"/>
  <text x="1336" y="764" class="mono" fill="{total_color}" font-size="26" font-weight="700" text-anchor="end">75</text>
  <text x="1384" y="764" class="cn" fill="{total_color}" font-size="17" font-weight="700">← 15 + 60</text>
''')

    # 底部关键点条：严格复刻冯·诺依曼基线
    parts.append(gen.keypoint_bar(
        "手指固定就像只读 Q₀ 那根线；乘数右移、被乘数同时左移，「十」的权重跟着搬家，两行结果不变。"
    ))
    parts.append("</svg>\n")
    return "".join(parts)


# ---------------------------------------------------------------------------
# Layout audit (bounds + text overlap)
# ---------------------------------------------------------------------------

MENLO_PATH = "/System/Library/Fonts/Menlo.ttc"
PINGFANG_PATH = "/System/Library/AssetsV2/com_apple_MobileAsset_Font8/86ba2c91f017a3749571a82f2c6d890ac7ffb2fb.asset/AssetData/PingFang.ttc"
_FONT_CACHE: dict[tuple[str, int], object] = {}


def font_for(is_mono: bool, size: int):
    from PIL import ImageFont
    key = (is_mono, size)
    if key not in _FONT_CACHE:
        _FONT_CACHE[key] = ImageFont.truetype(
            MENLO_PATH if is_mono else PINGFANG_PATH, size, index=0 if is_mono else 3
        )
    return _FONT_CACHE[key]


def audit_svg(svg_text: str, label: str) -> int:
    root = ET.fromstring(svg_text)
    ns = "{http://www.w3.org/2000/svg}"
    warnings: list[str] = []
    boxes: list[tuple[float, float, float, float, str]] = []
    for el in root.iter(f"{ns}text"):
        content = "".join(el.itertext()).strip()
        if not content:
            continue
        x, y = float(el.get("x", "0")), float(el.get("y", "0"))
        size = float(el.get("font-size", "20"))
        cls = el.get("class", "")
        weight = el.get("font-weight", "400")
        bold = weight in ("700", "750")
        anchor = el.get("text-anchor", "start")
        w = font_for("mono" in cls, int(size)).getlength(content)
        if bold and "mono" not in cls:
            w *= 1.06
        tspans = el.findall(f"{ns}tspan")
        if tspans:
            w = 0.0
            for sp in tspans:
                t = "".join(sp.itertext())
                w += font_for("mono" in cls, int(size)).getlength(t)
                w += float(sp.get("dx", "0"))
            anchor = "start"
        if anchor == "middle":
            left, right = x - w / 2, x + w / 2
        elif anchor == "end":
            left, right = x - w, x
        else:
            left, right = x, x + w
        top, bottom = y - 0.80 * size, y + 0.20 * size
        if left < 40 or right > 1632 or top < 12 or bottom > 924:
            warnings.append(f"越出安全区 [{left:.0f},{top:.0f},{right:.0f},{bottom:.0f}]: {content}")
        boxes.append((left, top, right, bottom, content))
    for i in range(len(boxes)):
        l1, t1, r1, b1, s1 = boxes[i]
        for j in range(i + 1, len(boxes)):
            l2, t2, r2, b2, s2 = boxes[j]
            ox, oy = min(r1, r2) - max(l1, l2), min(b1, b2) - max(t1, t2)
            if ox > 3 and oy > 3:
                warnings.append(f"文字重叠 ({ox:.0f}x{oy:.0f}px): [{s1}] <-> [{s2}]")
    for w in warnings:
        print(f"[WARN] ({label}) {w}")
    print(f"Audit {label}: {len(warnings)} warning(s), {len(boxes)} text nodes")
    return len(warnings)


def main() -> int:
    renderer = shutil.which("rsvg-convert")
    encoder = shutil.which("gifski")
    xmllint = shutil.which("xmllint")
    if not (renderer and encoder and xmllint):
        raise SystemExit("缺少 rsvg-convert / gifski / xmllint")

    specs = frame_specs()
    svg_texts = [build_frame(s) for s in specs]
    total_warnings = 0
    for s, txt in zip(specs, svg_texts):
        p = HERE / f"_tmp_{s['key']}.svg"
        p.write_text(txt, encoding="utf-8")
        subprocess.run([xmllint, "--noout", str(p)], check=True)
        total_warnings += audit_svg(txt, s["key"])
        p.unlink()

    (HERE / MASTER_SVG).write_text(svg_texts[4], encoding="utf-8")

    preview_dir = Path("/tmp/ch24_paper_shift_frames")
    if preview_dir.exists():
        shutil.rmtree(preview_dir)
    preview_dir.mkdir(parents=True)

    CONTENT.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="ch24-paper-shift-") as tmp:
        tmp = Path(tmp)
        pngs: list[Path] = []
        for idx, (s, txt) in enumerate(zip(specs, svg_texts)):
            svg_path = tmp / f"frame-{idx:02d}.svg"
            png_path = tmp / f"frame-{idx:02d}.png"
            svg_path.write_text(txt, encoding="utf-8")
            subprocess.run(
                [renderer, "--width", "1672", "--height", "941", "--keep-aspect-ratio",
                 str(svg_path), "--output", str(png_path)],
                check=True,
            )
            for rep in range(s["hold"]):
                pngs.append(png_path)
            shutil.copyfile(png_path, preview_dir / f"{idx:02d}-{s['key']}.png")

        subprocess.run(
            [encoder, "--fps", "1.0", "--quality", "90", "--width", "1672", "--height", "941",
             "--repeat", "0", "--no-sort", "--output", str(CONTENT / GIF_NAME), *map(str, pngs)],
            check=True,
        )
        shutil.copyfile(CONTENT / GIF_NAME, HERE / GIF_NAME)
        print("GIF:", CONTENT / GIF_NAME, "size:", (CONTENT / GIF_NAME).stat().st_size)
    print("Total layout warnings:", total_warnings)
    print("Preview frames:", preview_dir)
    return 0 if total_warnings == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
