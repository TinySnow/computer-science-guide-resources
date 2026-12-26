#!/usr/bin/env python3
"""Generate the four SVG prototypes for Chapter 24 (multiplier / 乘法器)."""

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


def fmt8(v: int) -> str:
    return f"{(v >> 4) & 0xF:04b} {v & 0xF:04b}"


def bit_cells(bits: str, cxs: list[float], yc: float, mode: str) -> str:
    clean = bits.replace(" ", "")
    assert len(clean) == 8
    out: list[str] = []
    for cx, ch in zip(cxs, clean):
        x = cx - 30
        y = yc - 27
        if mode == "active":
            if ch == "1":
                out.append(f'  <rect x="{x:.0f}" y="{y:.0f}" width="60" height="54" rx="10" fill="{BLUE_BG}" stroke="{BLUE}" stroke-width="1.9"/>\n')
                out.append(f'  <text x="{cx:.0f}" y="{yc + 9:.0f}" class="mono" fill="{BLUE_TEXT}" font-size="28" font-weight="700" text-anchor="middle">1</text>\n')
            else:
                out.append(f'  <rect x="{x:.0f}" y="{y:.0f}" width="60" height="54" rx="10" fill="#FFFFFF" stroke="{BLUE_BORDER}" stroke-width="1.5"/>\n')
                out.append(f'  <text x="{cx:.0f}" y="{yc + 9:.0f}" class="mono navy" font-size="26" font-weight="400" text-anchor="middle">0</text>\n')
        elif mode == "skip":
            out.append(f'  <rect x="{x:.0f}" y="{y:.0f}" width="60" height="54" rx="10" fill="#FFFFFF" stroke="{LINE_DIV}" stroke-width="1.4"/>\n')
            w = "700" if ch == "1" else "400"
            out.append(f'  <text x="{cx:.0f}" y="{yc + 9:.0f}" class="mono muted" font-size="26" font-weight="{w}" text-anchor="middle">{ch}</text>\n')
        else:  # sum
            out.append(f'  <rect x="{x:.0f}" y="{y:.0f}" width="60" height="54" rx="10" fill="{GREEN_BG}" stroke="{GREEN_BORDER}" stroke-width="{1.9 if ch == "1" else 1.4}"/>\n')
            color = GREEN if ch == "1" else NAVY
            out.append(f'  <text x="{cx:.0f}" y="{yc + 9:.0f}" class="mono" fill="{color}" font-size="{28 if ch == "1" else 26}" font-weight="{700 if ch == "1" else 400}" text-anchor="middle">{ch}</text>\n')
    return "".join(out)


# ---------------------------------------------------------------------------
# 图 1：二进制竖式为什么要错开一位（静态 PNG）
# ---------------------------------------------------------------------------

def build_long_multiplication_svg() -> str:
    parts = [svg_open(
        "二进制竖式为什么要错开一位？",
        "用 3×5（0011×0101）展示四行左移候选：乘数位为 1 的权 1 行（0000 0011）和权 4 行（0000 1100）被选中相加得 0000 1111=15，为 0 的行跳过；15×15=225=1110 0001 说明需要 8 位装积。",
    )]
    parts.append(header_block(
        "二进制竖式为什么要错开一位？",
        "乘数的每一位只问“这一份要不要”：是 1 就加左移后的被乘数，是 0 就跳过。",
    ))

    # 左侧主竖式面板
    parts.append(f'''
  <rect x="54" y="150" width="1056" height="638" rx="20" fill="#FFFFFF" stroke="{LINE_DIV}" stroke-width="1.8"/>
  <text x="80" y="192" class="cn navy" font-size="25" font-weight="700">竖式：3 × 5 = 15</text>
  <text x="80" y="226" class="cn muted" font-size="20">乘数 5 = 0101，从右往左四位依次值 1、2、4、8</text>
  <text x="80" y="266" class="cn navy" font-size="18" font-weight="700">乘数位与来源</text>
  <text x="349" y="266" class="cn navy" font-size="18" font-weight="700" text-anchor="middle">操作</text>
''')
    cxs = [462, 540, 618, 696, 774, 852, 930, 1008]
    weights = ["128", "64", "32", "16", "8", "4", "2", "1"]
    for cx, w in zip(cxs, weights):
        parts.append(f'  <text x="{cx}" y="266" class="mono muted" font-size="17" text-anchor="middle">{w}</text>\n')

    rows = [
        ("b₀（权 1）= 1", "左移 0 位", "加这一行", True, "00000011"),
        ("b₁（权 2）= 0", "左移 1 位", "跳过（+0）", False, "00000110"),
        ("b₂（权 4）= 1", "左移 2 位", "加这一行", True, "00001100"),
        ("b₃（权 8）= 0", "左移 3 位", "跳过（+0）", False, "00011000"),
    ]
    for i, (label, sub, tag, active, bits) in enumerate(rows):
        yc = 330 + i * 74
        parts.append(f'  <text x="80" y="{yc - 3}" class="cn navy" font-size="20" font-weight="700">{escape(label)}</text>\n')
        parts.append(f'  <text x="80" y="{yc + 23}" class="cn muted" font-size="16">{escape(sub)}</text>\n')
        pill_bg = BLUE_BG if active else BLUE_BG_SOFT
        pill_stroke = BLUE if active else LINE_DIV
        tag_color = BLUE_TEXT if active else MUTED
        parts.append(f'  <rect x="290" y="{yc - 19}" width="118" height="38" rx="10" fill="{pill_bg}" stroke="{pill_stroke}" stroke-width="1.5"/>\n')
        parts.append(f'  <text x="349" y="{yc + 6}" class="cn" fill="{tag_color}" font-size="{18 if active else 17}" font-weight="{700 if active else 400}" text-anchor="middle">{tag}</text>\n')
        parts.append(bit_cells(bits, cxs, yc, "active" if active else "skip"))

    # 求和线与结果行
    parts.append(f'''  <line x1="80" y1="592" x2="1038" y2="592" stroke="{NAVY}" stroke-width="2"/>
  <text x="80" y="635" class="cn" fill="{GREEN}" font-size="22" font-weight="700">积 P = 15</text>
  <text x="80" y="661" class="cn muted" font-size="16">只加选中两行</text>
  <rect x="290" y="619" width="118" height="38" rx="10" fill="{GREEN_BG}" stroke="{GREEN_BORDER}" stroke-width="1.6"/>
  <text x="349" y="645" class="cn" fill="{GREEN}" font-size="18" font-weight="700" text-anchor="middle">选中行相加</text>
''')
    parts.append(bit_cells("00001111", cxs, 638, "sum"))
    parts.append(f'''  <text x="80" y="744" class="cn navy" font-size="21" font-weight="700">相加核对：</text>
  <text x="204" y="744" class="mono navy" font-size="23" font-weight="700">0000 0011 + 0000 1100 = 0000 1111</text>
  <text x="708" y="744" class="cn" fill="{BLUE_TEXT}" font-size="21" font-weight="700">（即 3 + 12 = 15）</text>
''')

    # 右侧三张说明卡
    parts.append(f'''
  <rect x="1134" y="150" width="484" height="196" rx="18" fill="{BLUE_BG_SOFT}" stroke="{BLUE_BORDER}" stroke-width="1.8"/>
  <text x="1158" y="192" class="cn" fill="{BLUE_TEXT}" font-size="23" font-weight="700">为什么往左错一位？</text>
  <text x="1158" y="232" class="cn navy" font-size="20">十进制里 25 的十位 2 算出 6，</text>
  <text x="1158" y="268" class="cn navy" font-size="20">写在十位就代表 60；</text>
  <text x="1158" y="304" class="cn navy" font-size="20">二进制里每左移一位，位权乘 2。</text>

  <rect x="1134" y="366" width="484" height="212" rx="18" fill="{ORANGE_BG}" stroke="{ORANGE}" stroke-width="1.8"/>
  <text x="1158" y="408" class="cn" fill="{ORANGE_TEXT}" font-size="23" font-weight="700">为什么要用 8 位来装？</text>
  <text x="1158" y="448" class="cn navy" font-size="20">两个 4 位无符号数最大都是 15：</text>
  <text x="1158" y="486" class="cn navy" font-size="23" font-weight="700">15 × 15 = 225</text>
  <text x="1158" y="526" class="mono" fill="{ORANGE_TEXT}" font-size="28" font-weight="700">1110 0001</text>
  <text x="1336" y="524" class="cn navy" font-size="20">刚好占满 8 位</text>
  <text x="1158" y="558" class="cn muted" font-size="18">所以表里把每一行候选都写成 8 位</text>

  <rect x="1134" y="598" width="484" height="190" rx="18" fill="{GREEN_BG}" stroke="{GREEN_BORDER}" stroke-width="1.8"/>
  <text x="1158" y="640" class="cn" fill="{GREEN}" font-size="23" font-weight="700">二进制乘法省掉口诀表</text>
  <text x="1158" y="680" class="cn navy" font-size="20">乘数每位不是 0 就是 1：</text>
  <text x="1158" y="716" class="cn navy" font-size="20">是 0 这一行就不写进来，</text>
  <text x="1158" y="752" class="cn navy" font-size="20">是 1 就把当前这一份加进来。</text>
''')

    parts.append(keypoint_bar(
        "乘数的每一位就是一个开关：1 把左移后的被乘数加进来、0 跳过；两个 4 位无符号数相乘要留足 8 位。"
    ))
    parts.append("</svg>\n")
    return "".join(parts)


# ---------------------------------------------------------------------------
# 图 2：固定导线怎样让数往左移（静态 PNG）
# ---------------------------------------------------------------------------

def sub(n: int) -> str:
    return str(n).translate(str.maketrans("0123456789", "₀₁₂₃₄₅₆₇₈₉"))


def build_left_shift_wiring_svg() -> str:
    parts = [svg_open(
        "固定导线怎样让数往左移？",
        "二进制左移一位：最高位 b₇ 在最左、最低位 b₀ 在最右。上半部分用 0000 0011（3）左移成 0000 0110（6）展示每个比特被左边一格抄走、最右边由常数 0 补入；下半部分按同样位序展示标准二选一选择器（右侧 0、1 两个数据入口，左侧输出，底部 S 选择端接紫色 SEL 线）与触发器（外部装入进 0 号口，右边邻格 Q 进 1 号口，第 0 位的 1 号口接常数 0；触发器内标橙色 CLK 时钟端）。",
    )]
    parts.append(header_block(
        "固定导线怎样让数往左移？",
        "二进制写法左边是高位、右边是最低位：每个比特在上升沿被左边一格抄走，最右边补进一个 0。",
    ))

    # ------------------------------------------------------------------
    # 上半部分：先看现象（大数字框 + 从底边连到顶边的平行斜箭头）
    # ------------------------------------------------------------------
    parts.append(f'''
  <rect x="54" y="146" width="1564" height="300" rx="20" fill="#FFFFFF" stroke="{LINE_DIV}" stroke-width="1.8"/>
  <text x="80" y="184" class="cn" fill="{BLUE_TEXT}" font-size="23" font-weight="700">① 先看现象：两个 1 各往左挪一格，最右边补 0</text>
  <text x="1588" y="184" class="cn muted" font-size="17" text-anchor="end">越往左位权越大（左边最高位，右边最低位）</text>
  <text x="84" y="216" class="cn muted" font-size="17" font-weight="700">位权</text>
''')
    cxs = [360, 500, 640, 780, 920, 1060, 1200, 1340]
    weights = [128, 64, 32, 16, 8, 4, 2, 1]
    before_bits = [0, 0, 0, 0, 0, 0, 1, 1]  # 0000 0011 = 3
    after_bits = [0, 0, 0, 0, 0, 1, 1, 0]   # 0000 0110 = 6
    assert sum(b << (7 - idx) for idx, b in enumerate(before_bits)) == 3
    assert sum(b << (7 - idx) for idx, b in enumerate(after_bits)) == 6
    assert all(after_bits[j] == before_bits[j + 1] for j in range(7)) and after_bits[7] == 0

    for cx, pos, w in zip(cxs, range(7, -1, -1), weights):
        parts.append(f'  <text x="{cx}" y="216" class="mono muted" font-size="17" text-anchor="middle">b{sub(pos)} = {w}</text>\n')

    # 7 条平行斜箭头：起点紧贴源格底边（带实心节点圆点），箭头落进左边一格顶边
    for j in range(1, 8):
        sx, dx = cxs[j], cxs[j - 1]
        bit = before_bits[j]
        color = BLUE if bit == 1 else BLUE_MID
        marker = "arrow-blue" if bit == 1 else "arrow-mid"
        sw = 3.2 if bit == 1 else 2.4
        parts.append(f'  <circle cx="{sx}" cy="296" r="4" fill="{color}"/>\n')
        parts.append(f'  <path d="M{sx} 296L{dx} 348" fill="none" stroke="{color}" stroke-width="{sw}" stroke-linecap="round" marker-end="url(#{marker})"/>\n')

    # 最左 b₇ 水平向左移出（干净直线箭头）
    parts.append(f'  <path d="M310 262H262" fill="none" stroke="{BLUE_MID}" stroke-width="2.4" stroke-linecap="round" marker-end="url(#arrow-mid)"/>\n')
    parts.append(f'  <circle cx="310" cy="262" r="3.5" fill="{BLUE_MID}"/>\n')
    parts.append(f'  <text x="286" y="288" class="cn muted" font-size="14" text-anchor="middle">移出</text>\n')

    # 最右常数 0：与上排格子等高对齐，用直角折线补进最低位，不跨任何斜线
    parts.append(f'''  <rect x="1410" y="228" width="128" height="68" rx="14" fill="{ORANGE_BG}" stroke="{ORANGE}" stroke-width="2"/>
  <text x="1474" y="271" class="cn" fill="{ORANGE_TEXT}" font-size="22" font-weight="700" text-anchor="middle">常数 0</text>
  <path d="M1474 296V322H1340V348" fill="none" stroke="{BLUE}" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round" marker-end="url(#arrow-blue)"/>
  <text x="1407" y="315" class="cn" fill="{BLUE_TEXT}" font-size="15" font-weight="700" text-anchor="middle">补 0</text>
''')

    for cx, bit in zip(cxs, before_bits):
        fill_c = BLUE_BG if bit == 1 else "#FFFFFF"
        stroke_c = BLUE if bit == 1 else BLUE_BORDER
        txt_c = BLUE_TEXT if bit == 1 else NAVY
        parts.append(f'  <rect x="{cx - 50}" y="228" width="100" height="68" rx="14" fill="{fill_c}" stroke="{stroke_c}" stroke-width="{2.2 if bit == 1 else 1.6}"/>\n')
        parts.append(f'  <text x="{cx}" y="273" class="mono" fill="{txt_c}" font-size="34" font-weight="{700 if bit == 1 else 400}" text-anchor="middle">{bit}</text>\n')

    for cx, bit in zip(cxs, after_bits):
        fill_c = BLUE_BG if bit == 1 else GREEN_BG
        stroke_c = BLUE if bit == 1 else GREEN_BORDER
        txt_c = BLUE_TEXT if bit == 1 else GREEN
        parts.append(f'  <rect x="{cx - 50}" y="352" width="100" height="68" rx="14" fill="{fill_c}" stroke="{stroke_c}" stroke-width="{2.2 if bit == 1 else 1.6}"/>\n')
        parts.append(f'  <text x="{cx}" y="397" class="mono" fill="{txt_c}" font-size="34" font-weight="{700 if bit == 1 else 400}" text-anchor="middle">{bit}</text>\n')

    parts.append(f'''  <text x="84" y="258" class="cn navy" font-size="20" font-weight="700">边沿前（现在）</text>
  <text x="84" y="286" class="cn" fill="{BLUE_TEXT}" font-size="19" font-weight="700">当前值 = 3</text>
  <text x="84" y="382" class="cn navy" font-size="20" font-weight="700">上升沿后（下一拍）</text>
  <text x="84" y="410" class="cn" fill="{GREEN}" font-size="19" font-weight="700">新值 = 6（乘 2）</text>
''')

    # ------------------------------------------------------------------
    # 下半部分：再看电路（标准 2 选 1 MUX：右 2 数据口、左输出、底 S 选择端）
    # ------------------------------------------------------------------
    parts.append(f'''
  <rect x="54" y="462" width="1564" height="330" rx="20" fill="#FFFFFF" stroke="{LINE_DIV}" stroke-width="1.8"/>
  <text x="80" y="496" class="cn" fill="{BLUE_TEXT}" font-size="23" font-weight="700">② 再看接法：蓝色数据只从 0、1 两个口进选择器，紫色选择信号单独走底部 S 端</text>
  <text x="80" y="524" class="cn muted" font-size="17">外部装入从上方进 0 号口；右边邻格的 Q 向左进 1 号口（第 0 位的 1 号口接常数 0）；左边出口进本格 D。</text>

  <!-- 外部装入数据总线（y=546 水平线，各分支向下进入对应选择器的 0 号口） -->
''')
    pitch = 178
    x_start = 96
    stage_pos = [7, 6, 5, 4, 3, 2, 1, 0]  # 从左到右：高位到最低位
    fxs = [x_start + k * pitch for k in range(8)]
    # FF 宽 72 [fx, fx+72]；MUX 梯形左窄边 mL=fx+96、右宽平边 mR=fx+144
    mLs = [fx + 96 for fx in fxs]
    mRs = [fx + 144 for fx in fxs]
    ext_drops = [mr + 25 for mr in mRs]  # 外部装入竖线 x（右移数据线 riser 在 mR+11，互不交叉）

    parts.append(f'  <path d="M{ext_drops[0]} 546H{ext_drops[-1]}" fill="none" stroke="{BLUE}" stroke-width="2.8" stroke-linecap="round"/>\n')

    for k, i in enumerate(stage_pos):
        fx, mL, mR, dx_ext = fxs[k], mLs[k], mRs[k], ext_drops[k]
        weight = weights[7 - i]
        bit_val = before_bits[7 - i]

        # 外部装入 -> 0 号数据口（右上 y=620）
        parts.append(f'  <circle cx="{dx_ext}" cy="546" r="4" fill="{BLUE}"/>\n')
        parts.append(f'  <path d="M{dx_ext} 546V620H{mR + 3}" fill="none" stroke="{BLUE}" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" marker-end="url(#arrow-blue)"/>\n')

        # 位号与位权标签（在触发器正上方，远离右侧外部竖线）
        parts.append(f'  <text x="{fx + 36}" y="574" class="mono navy" font-size="16" font-weight="700" text-anchor="middle">b{sub(i)}={weight}</text>\n')

        # 标准 2 选 1 MUX 梯形：右平边为数据输入 0/1，左窄边中点输出，底部 S 端接选择信号
        parts.append(f'''  <path d="M{mL} 612L{mR} 598L{mR} 678L{mL} 664Z" fill="#FFFFFF" stroke="{NAVY}" stroke-width="2.2" stroke-linejoin="round"/>
  <text x="{mR - 13}" y="625" class="mono navy" font-size="13" font-weight="700" text-anchor="middle">0</text>
  <text x="{mR - 13}" y="663" class="mono navy" font-size="13" font-weight="700" text-anchor="middle">1</text>
  <text x="{mL + 11}" y="659" class="mono" fill="{PURPLE}" font-size="11" font-weight="700" text-anchor="middle">S</text>
''')

        # 选择器出口（左）-> 本格触发器 D（右）
        parts.append(f'  <path d="M{mL} 638H{fx + 76}" fill="none" stroke="{BLUE}" stroke-width="2.6" stroke-linecap="round" marker-end="url(#arrow-blue)"/>\n')

        # 触发器（内嵌比特值、加粗 Q/D 端口、底部内置橙色时钟三角 + 橙色粗体 CLK）
        parts.append(f'''  <rect x="{fx}" y="584" width="72" height="112" rx="14" fill="{GREEN_BG}" stroke="{GREEN_BORDER}" stroke-width="2.2"/>
  <text x="{fx + 36}" y="607" class="mono navy" font-size="14" font-weight="700" text-anchor="middle">Q{sub(i)}</text>
  <text x="{fx + 10}" y="645" class="mono" fill="{BLUE_TEXT}" font-size="14" font-weight="700" text-anchor="middle">Q</text>
  <text x="{fx + 62}" y="645" class="mono" fill="{BLUE_TEXT}" font-size="14" font-weight="700" text-anchor="middle">D</text>
  <text x="{fx + 36}" y="650" class="mono" fill="{BLUE_TEXT if bit_val == 1 else NAVY}" font-size="32" font-weight="{700 if bit_val == 1 else 400}" text-anchor="middle">{bit_val}</text>
  <path d="M{fx + 11} 676L{fx + 11} 688L{fx + 21} 682Z" fill="{ORANGE}"/>
  <text x="{fx + 25}" y="687" class="mono" fill="{ORANGE_TEXT}" font-size="13" font-weight="700">CLK</text>
''')

        # 数据输入 1（右下 y=658）：由右侧相邻低一位的 Q（y=638）左移下来接入
        if k < 7:
            q_src_x = fxs[k + 1]  # 右邻格触发器左侧 Q 端口
            parts.append(f'  <path d="M{q_src_x} 638H{mR + 11}V658H{mR + 3}" fill="none" stroke="{BLUE}" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" marker-end="url(#arrow-blue)"/>\n')
            parts.append(f'  <circle cx="{q_src_x}" cy="638" r="3.5" fill="{BLUE}"/>\n')

    # 最左端 Q₇ 移出箭头
    parts.append(f'''  <path d="M{x_start} 638H62" fill="none" stroke="{BLUE_MID}" stroke-width="2.4" stroke-linecap="round" marker-end="url(#arrow-mid)"/>
  <circle cx="{x_start}" cy="638" r="3.5" fill="{BLUE_MID}"/>
  <text x="79" y="626" class="mono muted" font-size="14" text-anchor="middle">Q₇</text>
  <text x="79" y="663" class="cn muted" font-size="14" text-anchor="middle">移出</text>
''')

    # 最右端 MUX0 的 1 号口接常数 0（走法与其他格完全一致：从右侧源端口水平向左再折入 1 号口）
    mR0 = mRs[-1]
    const_left_x = mR0 + 36  # 对应普通级里 Q 源端口相对 mR 的距离
    parts.append(f'''  <rect x="{const_left_x}" y="612" width="86" height="52" rx="12" fill="{ORANGE_BG}" stroke="{ORANGE}" stroke-width="2"/>
  <text x="{const_left_x + 43}" y="645" class="cn" fill="{ORANGE_TEXT}" font-size="18" font-weight="700" text-anchor="middle">常数 0</text>
  <path d="M{const_left_x} 638H{mR0 + 11}V658H{mR0 + 3}" fill="none" stroke="{BLUE}" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" marker-end="url(#arrow-blue)"/>
  <circle cx="{const_left_x}" cy="638" r="3.5" fill="{BLUE}"/>
  <text x="{const_left_x + 43}" y="692" class="cn" fill="{BLUE_TEXT}" font-size="15" font-weight="700" text-anchor="middle">左移补 0</text>
''')

    # 紫色 SEL 选择总线（从各选择器底部 S 端向下汇入 y=734 总线，与数据口完全分开）
    sel_xs = mLs  # 底部左顶点 x（避开右侧 Q/数据走线）
    parts.append(f'  <path d="M{sel_xs[0]} 734H{sel_xs[-1]}" fill="none" stroke="{PURPLE}" stroke-width="2.8" stroke-linecap="round"/>\n')
    for sx in sel_xs:
        parts.append(f'  <path d="M{sx} 734V668" fill="none" stroke="{PURPLE}" stroke-width="2.4" stroke-linecap="round" marker-end="url(#arrow-purple)"/>\n')
        parts.append(f'  <circle cx="{sx}" cy="734" r="3.8" fill="{PURPLE}"/>\n')

    # 底部图例行：SEL 用紫色粗体配紫色线样，CLK 用橙色粗体配橙色三角，绝不混色或灰小字
    parts.append(f'''  <text x="{sel_xs[0] - 14}" y="740" class="mono" fill="{PURPLE}" font-size="18" font-weight="700" text-anchor="end">SEL</text>
  <path d="M80 768H112" fill="none" stroke="{PURPLE}" stroke-width="2.8" stroke-linecap="round"/>
  <text x="122" y="774" class="cn" fill="{PURPLE}" font-size="17" font-weight="700">SEL 选择线：接 S 端（0 = 选 0 号口装入，1 = 选 1 号口左移）</text>
  <path d="M688 760L688 772L700 766Z" fill="{ORANGE}"/>
  <text x="708" y="774" class="cn" fill="{ORANGE_TEXT}" font-size="17" font-weight="700">CLK 时钟：各触发器内置橙色 CLK 共用时钟，同一上升沿一起更新</text>
''')

    parts.append(keypoint_bar(
        "左高右低：Q₀→D₁…Q₆→D₇ 让每格抄入右边邻格的 Q，D₀ 补 0；SEL 接 S 端决定装入或左移。"
    ))
    parts.append("</svg>\n")
    return "".join(parts)


# ---------------------------------------------------------------------------
# 图 3：乘法器四拍边移边加（GIF 母版 SVG，元素带 id 供逐帧更新）
# ---------------------------------------------------------------------------

def build_multiplier_gif_svg() -> str:
    parts = [svg_open(
        "乘法器四拍边移边加",
        "3×5 的四拍乘法过程：被乘数每拍左移、乘数每拍右移补 0，乘数最低位 M₀ 接累加器的写使能 WE（Write Enable，只在四个计算状态开放写入）。每一拍先展示边沿前加法器用当前值算稳，再展示上升沿后三只共用时钟的寄存器各自更新。",
    )]
    parts.append(header_block(
        "乘法器怎样四拍算出 3 × 5？",
        "被乘数每拍左移、乘数每拍右移补 0；乘数最低位决定这一拍要不要写入累加器（仅计算窗口内）。",
    ))

    # 顶部动态说明条
    parts.append(f'''
  <rect id="banner-bg" x="54" y="142" width="1564" height="56" rx="14" fill="{BLUE_BG_SOFT}" stroke="{BLUE_BORDER}" stroke-width="1.6"/>
  <rect id="banner-pill-bg" x="72" y="154" width="248" height="32" rx="9" fill="{BLUE}"/>
  <text id="banner-pill" x="196" y="177" class="cn" fill="#FFFFFF" font-size="20" font-weight="700" text-anchor="middle">装入完成 · 准备第 1 拍</text>
  <text id="banner-text" x="342" y="179" class="cn navy" font-size="23">已装入 3 和 0101，累加器清 0；接下来进入四个计算状态</text>
''')

    # 左侧数据通路面板（统一坐标：上排框 y=306..478，反馈水平线 y=548，乘数框 y=626..768）
    parts.append(f'''
  <rect x="54" y="216" width="1010" height="572" rx="20" fill="#FFFFFF" stroke="{LINE_DIV}" stroke-width="1.8"/>
  <text x="80" y="254" class="cn" fill="{BLUE_MID}" font-size="19" font-weight="700">数据通路实况（蓝＝数据，橙＝控制/时钟）</text>
  <text id="fsm-state-tag" x="1038" y="254" class="cn" fill="{PURPLE}" font-size="18" font-weight="700" text-anchor="end">状态机：计算状态 1</text>

  <!-- 反馈回路：累加器底部 Q（x=862）向下到 y=548，左折到 x=436，向上再向右水平进加法器左下输入 y=442 -->
  <path id="fb-wire" d="M862 478V548H436V442H490" fill="none" stroke="{BLUE}" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round" marker-end="url(#arrow-blue)"/>
  <rect x="464" y="529" width="256" height="38" rx="10" fill="#FFFFFF" stroke="{BLUE_DIV}" stroke-width="1.5"/>
  <text x="592" y="554" class="cn" fill="{BLUE_TEXT}" font-size="17" font-weight="700" text-anchor="middle">累加器当前值 Q 送回</text>

  <!-- 被乘数左移寄存器（8 位） -->
  <rect id="mcand-box" x="76" y="306" width="270" height="172" rx="18" fill="{GREEN_BG}" stroke="{GREEN_BORDER}" stroke-width="2.2"/>
  <path d="M102 306H118L110 320Z" fill="#FFFFFF" stroke="{ORANGE}" stroke-width="1.8" stroke-linejoin="round"/>
  <text x="110" y="282" class="mono" fill="{ORANGE_TEXT}" font-size="13" font-weight="700" text-anchor="middle">CLK</text>
  <path d="M110 288V300" fill="none" stroke="{ORANGE}" stroke-width="2.4" stroke-linecap="round" marker-end="url(#arrow-orange)"/>
  <text x="211" y="338" class="cn" fill="{GREEN}" font-size="22" font-weight="700" text-anchor="middle">被乘数寄存器</text>
  <text x="211" y="362" class="cn muted" font-size="16" text-anchor="middle">8 位左移 · 低位补 0</text>
  <rect id="mcand-val-bg" x="94" y="372" width="234" height="50" rx="10" fill="#FFFFFF" stroke="{GREEN_BORDER}" stroke-width="1.5"/>
  <text id="mcand-val" x="211" y="407" class="mono navy" font-size="26" font-weight="700" text-anchor="middle">0000 0011</text>
  <text id="mcand-dec" x="211" y="456" class="cn navy" font-size="19" text-anchor="middle">当前值 = 3</text>

  <!-- 被乘数 -> 加法器左输入（y=392 水平直通） -->
  <path id="mcand-wire" d="M346 392H490" fill="none" stroke="{BLUE}" stroke-width="3" stroke-linecap="round" marker-end="url(#arrow-blue)"/>
  <text x="418" y="376" class="cn" fill="{BLUE_TEXT}" font-size="17" font-weight="700" text-anchor="middle">被乘数</text>

  <!-- 8 位加法器（组合逻辑，无 CLK） -->
  <rect x="496" y="306" width="180" height="172" rx="18" fill="{ORANGE_BG}" stroke="{ORANGE}" stroke-width="2.2"/>
  <text x="586" y="338" class="cn" fill="{ORANGE_TEXT}" font-size="22" font-weight="700" text-anchor="middle">8 位加法器</text>
  <text x="586" y="362" class="cn muted" font-size="15" text-anchor="middle">组合逻辑 · 求和</text>
  <text x="512" y="398" class="mono" fill="{BLUE_TEXT}" font-size="14" font-weight="700" text-anchor="middle">B</text>
  <text x="512" y="448" class="mono" fill="{BLUE_TEXT}" font-size="14" font-weight="700" text-anchor="middle">A</text>
  <rect id="adder-out-bg" x="530" y="372" width="128" height="50" rx="10" fill="#FFFFFF" stroke="{ORANGE_BRIGHT}" stroke-width="1.5"/>
  <text id="adder-out" x="594" y="407" class="mono navy" font-size="26" font-weight="700" text-anchor="middle">= 3</text>
  <text id="adder-note" x="594" y="464" class="cn muted" font-size="15" text-anchor="middle">组合逻辑</text>

  <!-- 加法器输出 -> 累加器 D -->
  <path id="sum-wire" d="M676 392H828" fill="none" stroke="{BLUE}" stroke-width="3" stroke-linecap="round" marker-end="url(#arrow-blue)"/>
  <text id="d-wire-label" x="752" y="374" class="mono" fill="{BLUE_TEXT}" font-size="18" font-weight="700" text-anchor="middle">D = 3</text>

  <!-- 累加器（8 位） -->
  <rect id="acc-box" x="834" y="306" width="200" height="172" rx="18" fill="{GREEN_BG}" stroke="{GREEN_BORDER}" stroke-width="2.4"/>
  <path d="M860 306H876L868 320Z" fill="#FFFFFF" stroke="{ORANGE}" stroke-width="1.8" stroke-linejoin="round"/>
  <text x="868" y="282" class="mono" fill="{ORANGE_TEXT}" font-size="13" font-weight="700" text-anchor="middle">CLK</text>
  <path d="M868 288V300" fill="none" stroke="{ORANGE}" stroke-width="2.4" stroke-linecap="round" marker-end="url(#arrow-orange)"/>
  <text x="934" y="338" class="cn" fill="{GREEN}" font-size="22" font-weight="700" text-anchor="middle">累加器</text>
  <text x="934" y="362" class="cn muted" font-size="15" text-anchor="middle">8 位 · 保存部分积</text>
  <rect id="acc-val-bg" x="852" y="372" width="168" height="50" rx="10" fill="#FFFFFF" stroke="{GREEN_BORDER}" stroke-width="1.5"/>
  <text id="acc-val" x="936" y="408" class="mono navy" font-size="28" font-weight="700" text-anchor="middle">Q = 0</text>
  <text id="acc-we-text" x="918" y="450" class="cn" fill="{BLUE_TEXT}" font-size="16" font-weight="700" text-anchor="middle">写使能 0</text>
  <circle cx="862" cy="478" r="4" fill="{BLUE}"/>

  <!-- 乘数右移寄存器（4 位） -->
  <rect id="mult-box" x="726" y="626" width="308" height="142" rx="18" fill="{GREEN_BG}" stroke="{GREEN_BORDER}" stroke-width="2.2"/>
  <path d="M752 626H768L760 640Z" fill="#FFFFFF" stroke="{ORANGE}" stroke-width="1.8" stroke-linejoin="round"/>
  <text x="760" y="576" class="mono" fill="{ORANGE_TEXT}" font-size="13" font-weight="700" text-anchor="middle">CLK</text>
  <path d="M760 583V620" fill="none" stroke="{ORANGE}" stroke-width="2.4" stroke-linecap="round" marker-end="url(#arrow-orange)"/>
  <text x="880" y="653" class="cn" fill="{GREEN}" font-size="20" font-weight="700" text-anchor="middle">乘数寄存器（右移）</text>
''')
    m_centers = [788, 848, 908, 968]
    init_b = [0, 1, 0, 1]  # 0101（左 b3、右 b0）
    for idx, (cx, bit) in enumerate(zip(m_centers, init_b)):
        pos = 3 - idx
        is_lsb = idx == 3
        lbl_color = ORANGE_TEXT if is_lsb else MUTED
        parts.append(f'  <text x="{cx}" y="686" class="mono" fill="{lbl_color}" font-size="{14 if is_lsb else 13}" font-weight="{700 if is_lsb else 400}" text-anchor="middle">b{sub(pos)}</text>\n')
        parts.append(f'  <rect id="mcell-bg-{idx}" x="{cx - 23}" y="694" width="46" height="40" rx="9" fill="#FFFFFF" stroke="{ORANGE if is_lsb else GREEN_BORDER}" stroke-width="{2.6 if is_lsb else 1.5}"/>\n')
        parts.append(f'  <text id="mcell-txt-{idx}" x="{cx}" y="721" class="mono" fill="{ORANGE_TEXT if is_lsb else NAVY}" font-size="23" font-weight="{700 if is_lsb else 400}" text-anchor="middle">{bit}</text>\n')

    # 高位补 0 小箭头（进入 b₃）与最低位 M₀ 标签
    parts.append(f'''  <path d="M738 714H759" fill="none" stroke="{BLUE_MID}" stroke-width="2.2" stroke-linecap="round" marker-end="url(#arrow-mid)"/>
  <text x="748" y="704" class="mono muted" font-size="12" text-anchor="middle">0</text>
  <text x="964" y="757" class="cn" fill="{ORANGE_TEXT}" font-size="13" font-weight="700" text-anchor="middle">最低位 M₀</text>

  <!-- 一根完整连续的 M₀ 写使能线：从 b₀ 右口出发，穿过乘数框顶边直达累加器底部 WE 端口牌（无断缝） -->
  <path id="we-wire" d="M991 714H1004V498" fill="none" stroke="{ORANGE}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" marker-end="url(#arrow-orange)"/>
  <circle id="we-tap-dot" cx="991" cy="714" r="3.5" fill="{ORANGE}"/>
  <text id="we-wire-label" x="992" y="592" class="mono" fill="{GREEN}" font-size="18" font-weight="700" text-anchor="end">WE = 1</text>
  <rect x="958" y="462" width="92" height="32" rx="9" fill="#FFFFFF" stroke="{ORANGE}" stroke-width="2"/>
  <text x="1004" y="484" class="cn" fill="{ORANGE_TEXT}" font-size="14" font-weight="700" text-anchor="middle">WE 写使能</text>

  <!-- 左下角当前拍交接逻辑卡 -->
  <rect x="76" y="592" width="624" height="176" rx="16" fill="{BLUE_BG_SOFT}" stroke="{LINE_DIV}" stroke-width="1.6"/>
  <text x="98" y="626" class="cn" fill="{BLUE_TEXT}" font-size="20" font-weight="700">这一拍的交接逻辑</text>
  <text id="logic-formula" x="98" y="666" class="mono navy" font-size="27" font-weight="700">0 + 3 = 3</text>
  <text id="logic-note1" x="98" y="706" class="cn navy" font-size="19">最低位是 1：累加器允许写入候选和 3</text>
  <text id="logic-note2" x="98" y="740" class="cn muted" font-size="18">同一上升沿，被乘数与乘数寄存器也会移位</text>
''')

    # 右侧表格（中文“写使能”表头）+ WE 定义说明 + 单步亮起的阶段卡
    parts.append(f'''
  <text x="1112" y="254" class="cn navy" font-size="23" font-weight="700">四拍交接表（3 × 5）</text>
  <rect x="1088" y="272" width="530" height="280" rx="16" fill="#FFFFFF" stroke="{LINE_DIV}" stroke-width="1.6"/>
''')
    headers = [(1124, "拍", 18), (1214, "拍初乘数", 18), (1322, "被乘数", 18), (1412, "写使能", 17), (1534, "拍后 Q", 18)]
    for cx, h, size in headers:
        parts.append(f'  <text x="{cx}" y="310" class="cn navy" font-size="{size}" font-weight="700" text-anchor="middle">{h}</text>\n')
    parts.append(f'  <line x1="1104" y1="324" x2="1602" y2="324" stroke="{LINE_DIV}" stroke-width="1.5"/>\n')
    table_rows = [
        ("1", "0101", "3", "1", "3"),
        ("2", "0010", "6", "0", "3"),
        ("3", "0001", "12", "1", "15"),
        ("4", "0000", "24", "0", "15"),
    ]
    for i, vals in enumerate(table_rows):
        y0 = 334 + i * 54
        parts.append(f'  <rect id="row-bg-{i}" x="1100" y="{y0}" width="506" height="44" rx="10" fill="#FFFFFF"/>\n')
        xs = [1124, 1214, 1322, 1412, 1534]
        for j, (cx, v) in enumerate(zip(xs, vals)):
            if j == 3:
                color, cls, size, weight = (GREEN if v == "1" else ORANGE_TEXT), "mono", 22, "700"
            elif j == 4:
                color, cls, size, weight = GREEN, "mono", 22, "700"
            else:
                color, cls, size, weight = NAVY, ("cn" if j == 0 else "mono"), (20 if j == 0 else 21), "700"
            parts.append(f'  <text x="{cx}" y="{y0 + 29}" class="{cls}" fill="{color}" font-size="{size}" font-weight="{weight}" text-anchor="middle">{v}</text>\n')
    parts.append(f'''
  <text x="1112" y="576" class="cn" fill="{ORANGE_TEXT}" font-size="17" font-weight="700">写使能 WE（Write Enable）</text>
  <text x="1352" y="576" class="cn navy" font-size="17">1 = 允许写入，0 = 保持</text>
  <text x="1112" y="602" class="cn muted" font-size="15">“被乘数”列是送入加法器的数；“拍后 Q”列是边沿后的累加器</text>

  <rect id="phase-box-0" x="1088" y="616" width="166" height="84" rx="14" fill="{BLUE_BG}" stroke="{BLUE}" stroke-width="2.6"/>
  <text id="phase-txt-0" x="1171" y="650" class="cn navy" font-size="19" font-weight="700" text-anchor="middle">① 边沿前</text>
  <text x="1171" y="682" class="cn muted" font-size="16" text-anchor="middle">加法器先算稳</text>

  <rect id="phase-box-1" x="1270" y="616" width="166" height="84" rx="14" fill="{BLUE_BG_SOFT}" stroke="{LINE_DIV}" stroke-width="1.6"/>
  <text id="phase-txt-1" x="1353" y="650" class="cn navy" font-size="19" font-weight="700" text-anchor="middle">② 上升沿到</text>
  <text x="1353" y="682" class="cn muted" font-size="16" text-anchor="middle">三只同时采样</text>

  <rect id="phase-box-2" x="1452" y="616" width="166" height="84" rx="14" fill="{BLUE_BG_SOFT}" stroke="{LINE_DIV}" stroke-width="1.6"/>
  <text id="phase-txt-2" x="1535" y="650" class="cn navy" font-size="19" font-weight="700" text-anchor="middle">③ 边沿过后</text>
  <text x="1535" y="682" class="cn muted" font-size="16" text-anchor="middle">新值各就各位</text>

  <rect x="1088" y="714" width="530" height="74" rx="14" fill="#FFFFFF" stroke="{BLUE_DIV}" stroke-width="1.6"/>
  <text id="bottom-note-1" x="1110" y="744" class="cn navy" font-size="18" font-weight="700">装入初值、清空累加器后才进入计算</text>
  <text id="bottom-note-2" x="1110" y="772" class="cn muted" font-size="16">四拍里只有第 1、3 拍真正写入累加器</text>
''')

    parts.append(keypoint_bar(
        "乘数最低位 M₀ 就是累加器的写使能开关：M₀=1 写入加法结果、为 0 保持；同一上升沿里左右移位照常进行。"
    ))
    parts.append("</svg>\n")
    return "".join(parts)


# ---------------------------------------------------------------------------
# 图 4：状态机怎样指挥一次乘法（静态 PNG）
# ---------------------------------------------------------------------------

def build_multiplier_fsm_svg() -> str:
    parts = [svg_open(
        "状态机怎样指挥一次乘法？",
        "乘法器状态机流程：状态 000 装入两个数并清空累加器，001、010、011、100 四个计算状态依次执行四拍，101 进入完成状态并保持；三位状态编号可区分八种状态，比两位多一只触发器。写使能窗口只在四个计算状态开放。",
    )]
    parts.append(header_block(
        "状态机怎样指挥一次乘法？",
        "先装入两个数并清空累加器，再依次走过四个计算状态，最后停在完成状态；三位编号刚好够用。",
    ))

    # 左栏：状态转移链
    parts.append(f'''
  <rect x="54" y="150" width="626" height="638" rx="20" fill="#FFFFFF" stroke="{LINE_DIV}" stroke-width="1.8"/>
  <text x="80" y="190" class="cn" fill="{BLUE_MID}" font-size="22" font-weight="700">状态转移顺序（每个上升沿前进一步）</text>
''')
    state_cards = [
        ("000", "装入并清零", "装入两个初值 · 累加器清 0", BLUE_TEXT, BLUE, BLUE_BG_SOFT),
        ("001", "计算状态 1", "移位开 · 写入窗口看 M₀", ORANGE_TEXT, ORANGE, ORANGE_BG),
        ("010", "计算状态 2", "移位开 · 写入窗口看 M₀", ORANGE_TEXT, ORANGE, ORANGE_BG),
        ("011", "计算状态 3", "移位开 · 写入窗口看 M₀", ORANGE_TEXT, ORANGE, ORANGE_BG),
        ("100", "计算状态 4", "移位开 · 写入窗口看 M₀", ORANGE_TEXT, ORANGE, ORANGE_BG),
        ("101", "完成状态", "停止移位 · 积保持不变", GREEN, GREEN_BORDER, GREEN_BG),
    ]
    y_tops = [204 + i * 94 for i in range(6)]
    for i, ((code, title, note, tc, bc, bg), y0) in enumerate(zip(state_cards, y_tops)):
        if i < 5:
            parts.append(f'  <path d="M316 {y0 + 76}V{y0 + 90}" fill="none" stroke="{BLUE}" stroke-width="2.6" stroke-linecap="round" marker-end="url(#arrow-blue)"/>\n')
        parts.append(f'''  <rect x="92" y="{y0}" width="448" height="74" rx="16" fill="{bg}" stroke="{bc}" stroke-width="2"/>
  <rect x="106" y="{y0 + 15}" width="84" height="44" rx="10" fill="#FFFFFF" stroke="{bc}" stroke-width="1.5"/>
  <text x="148" y="{y0 + 46}" class="mono" fill="{tc}" font-size="25" font-weight="700" text-anchor="middle">{code}</text>
  <text x="208" y="{y0 + 31}" class="cn" fill="{tc}" font-size="22" font-weight="700">{title}</text>
  <text x="208" y="{y0 + 59}" class="cn navy" font-size="17">{note}</text>
''')

    # 完成状态自循环（右側 x=540 -> 622）
    parts.append(f'''  <path d="M540 690H622V726H546" fill="none" stroke="{GREEN}" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round" marker-end="url(#arrow-green)"/>
  <text x="630" y="712" class="cn" fill="{GREEN}" font-size="16" font-weight="700">保持</text>
  <text x="80" y="780" class="cn muted" font-size="17">未用到的编码：110、111（三位可分 8 种状态，本流程用 6 个）</text>
''')

    # 右上左卡：三位状态寄存器与下一状态逻辑
    parts.append(f'''
  <rect x="706" y="150" width="472" height="326" rx="20" fill="#FFFFFF" stroke="{LINE_DIV}" stroke-width="1.8"/>
  <text x="728" y="190" class="cn" fill="{BLUE_TEXT}" font-size="23" font-weight="700">状态寄存器：添一只触发器</text>
  <rect x="728" y="206" width="428" height="40" rx="10" fill="{ORANGE_BG}" stroke="{ORANGE}" stroke-width="1.4"/>
  <text x="942" y="233" class="cn" fill="{ORANGE_TEXT}" font-size="19" font-weight="700" text-anchor="middle">两位只有 4 种编号，不够排下流程</text>
  <rect x="728" y="254" width="428" height="42" rx="10" fill="{GREEN_BG}" stroke="{GREEN_BORDER}" stroke-width="1.5"/>
  <text x="942" y="282" class="cn" fill="{GREEN}" font-size="20" font-weight="700" text-anchor="middle">三位可区分 2³ = 8 种状态</text>

  <rect x="728" y="316" width="190" height="110" rx="14" fill="{GREEN_BG}" stroke="{GREEN_BORDER}" stroke-width="2.2"/>
  <text x="823" y="342" class="cn" fill="{GREEN}" font-size="18" font-weight="700" text-anchor="middle">状态寄存器</text>
''')
    for j, cx in enumerate([764, 823, 882]):
        parts.append(f'  <rect x="{cx - 25}" y="354" width="50" height="42" rx="8" fill="#FFFFFF" stroke="{GREEN_BORDER}" stroke-width="1.4"/>\n')
        parts.append(f'  <text x="{cx}" y="382" class="mono navy" font-size="21" font-weight="700" text-anchor="middle">Q{sub(2 - j)}</text>\n')
    parts.append(f'''  <text x="823" y="416" class="cn muted" font-size="15" text-anchor="middle">3 位输出</text>

  <rect x="992" y="316" width="164" height="110" rx="14" fill="{BLUE_BG_SOFT}" stroke="{BLUE}" stroke-width="2"/>
  <text x="1074" y="354" class="cn" fill="{BLUE_TEXT}" font-size="19" font-weight="700" text-anchor="middle">下一状态</text>
  <text x="1074" y="382" class="cn" fill="{BLUE_TEXT}" font-size="19" font-weight="700" text-anchor="middle">逻辑电路</text>
  <text x="1074" y="410" class="cn muted" font-size="15" text-anchor="middle">组合逻辑</text>

  <path d="M918 371H986" fill="none" stroke="{BLUE}" stroke-width="2.8" stroke-linecap="round" marker-end="url(#arrow-blue)"/>
  <text x="952" y="359" class="mono" fill="{BLUE_TEXT}" font-size="14" font-weight="700" text-anchor="middle">Q₂Q₁Q₀</text>
  <path d="M1074 426V458H823V430" fill="none" stroke="{BLUE}" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round" marker-end="url(#arrow-blue)"/>
  <text x="948" y="449" class="mono" fill="{BLUE_TEXT}" font-size="16" font-weight="700" text-anchor="middle">D₂D₁D₀</text>
''')

    # 右上右卡：各状态下的控制信号
    parts.append(f'''
  <rect x="1200" y="150" width="418" height="326" rx="20" fill="#FFFFFF" stroke="{LINE_DIV}" stroke-width="1.8"/>
  <text x="1224" y="190" class="cn navy" font-size="23" font-weight="700">各状态下的控制信号</text>
  <text x="1276" y="226" class="cn muted" font-size="17" font-weight="700" text-anchor="middle">状态码</text>
  <text x="1382" y="226" class="cn muted" font-size="16" font-weight="700" text-anchor="middle">装入/清0</text>
  <text x="1472" y="226" class="cn muted" font-size="17" font-weight="700" text-anchor="middle">移位</text>
  <text x="1560" y="226" class="cn muted" font-size="17" font-weight="700" text-anchor="middle">写窗口</text>
  <line x1="1222" y1="240" x2="1596" y2="240" stroke="{LINE_DIV}" stroke-width="1.5"/>
''')
    ctrl_rows = [
        ("000", "有效", "关", "关"),
        ("001-100", "关", "开", "按 M₀"),
        ("101", "关", "关", "关"),
    ]
    for i, row in enumerate(ctrl_rows):
        y0 = 252 + i * 62
        bgc = BLUE_BG_SOFT if i == 0 else (ORANGE_BG if i == 1 else GREEN_BG)
        parts.append(f'  <rect x="1220" y="{y0}" width="378" height="50" rx="10" fill="{bgc}"/>\n')
        vals = list(row)
        cxs_r = [1276, 1382, 1472, 1560]
        for j, (cx, val) in enumerate(zip(cxs_r, vals)):
            cls = "mono" if j == 0 else "cn"
            size = 19 if j != 3 or i != 1 else 17
            color = NAVY
            weight = "700" if (j == 0 or val in ("有效", "开", "按 M₀")) else "400"
            if j == 0:
                color = BLUE_TEXT if i == 0 else (ORANGE_TEXT if i == 1 else GREEN)
            elif j == 1 and val == "有效":
                color = BLUE_TEXT
            elif j == 2 and val == "开":
                color = ORANGE_TEXT
            elif j == 3 and val == "按 M₀":
                color = ORANGE_TEXT
            else:
                color = MUTED if val == "关" else NAVY
            parts.append(f'  <text x="{cx}" y="{y0 + 33}" class="{cls}" fill="{color}" font-size="{size}" font-weight="{weight}" text-anchor="middle">{val}</text>\n')
    parts.append(f'''
  <text x="1409" y="460" class="cn muted" font-size="16" text-anchor="middle">001-100 是四个计算状态；写窗口开时看 M₀</text>

  <!-- 右下宽卡：为什么省掉判断用的门 -->
  <rect x="706" y="498" width="912" height="290" rx="20" fill="#FFFFFF" stroke="{LINE_DIV}" stroke-width="1.8"/>
  <text x="730" y="540" class="cn" fill="{BLUE_TEXT}" font-size="23" font-weight="700">为什么“按 M₀ 写”还能省掉判断用的门？</text>

  <rect x="730" y="562" width="424" height="200" rx="14" fill="{BLUE_BG_SOFT}" stroke="{BLUE_BORDER}" stroke-width="1.5"/>
  <text x="752" y="602" class="cn" fill="{BLUE_TEXT}" font-size="20" font-weight="700">数据路上不用加“选不选”的开关</text>
  <text x="752" y="640" class="cn navy" font-size="19">乘数某位是 1，M₀ 就是 1，</text>
  <text x="752" y="674" class="cn navy" font-size="19">累加器在边沿收下加法结果；</text>
  <text x="752" y="708" class="cn navy" font-size="19">乘数位是 0，M₀ 为 0，</text>
  <text x="752" y="740" class="cn navy" font-size="19">寄存器自然保持旧值。</text>

  <rect x="1178" y="562" width="424" height="200" rx="14" fill="{ORANGE_BG}" stroke="{ORANGE}" stroke-width="1.5"/>
  <text x="1200" y="602" class="cn" fill="{ORANGE_TEXT}" font-size="20" font-weight="700">只在计算期间放开写入窗口</text>
  <text x="1200" y="640" class="cn navy" font-size="19">装入清零与完成状态关闭写入；</text>
  <text x="1200" y="674" class="cn navy" font-size="19">只有四个计算状态（001～100）</text>
  <text x="1200" y="708" class="cn navy" font-size="19">让写使能直接反映当前 M₀；</text>
  <text x="1200" y="740" class="cn navy" font-size="19">到了完成状态，积稳稳保持。</text>
''')

    parts.append(keypoint_bar(
        "状态机把装入清零、四拍计算与完成保持串成一条链；乘数最低位 M₀ 只在计算窗口里决定累加器写不写。"
    ))
    parts.append("</svg>\n")
    return "".join(parts)


def main() -> None:
    outputs = {
        "二进制竖式为什么要错开一位.svg": build_long_multiplication_svg(),
        "固定导线怎样让数左移.svg": build_left_shift_wiring_svg(),
        "乘法器四拍边移边加.svg": build_multiplier_gif_svg(),
        "状态机怎样指挥乘法.svg": build_multiplier_fsm_svg(),
    }
    for name, text in outputs.items():
        (HERE / name).write_text(text, encoding="utf-8")
    print("SVG prototypes written to", HERE)


if __name__ == "__main__":
    main()
