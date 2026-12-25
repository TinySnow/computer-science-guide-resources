#!/usr/bin/env python3
"""Generate the SVG prototypes for Chapter 23 (state machine / 状态机)."""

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
    <marker id="arrow-blue" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6.8" markerHeight="6.8" orient="auto">
      <path d="M0 0L10 5L0 10Z" fill="{BLUE}"/>
    </marker>
    <marker id="arrow-orange" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6.8" markerHeight="6.8" orient="auto">
      <path d="M0 0L10 5L0 10Z" fill="{ORANGE}"/>
    </marker>
    <marker id="arrow-green" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6.8" markerHeight="6.8" orient="auto">
      <path d="M0 0L10 5L0 10Z" fill="{GREEN}"/>
    </marker>
    <marker id="arrow-navy" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto">
      <path d="M0 0L10 5L0 10Z" fill="{NAVY}"/>
    </marker>
    <marker id="arrow-mid" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto">
      <path d="M0 0L10 5L0 10Z" fill="{BLUE_MID}"/>
    </marker>
    <marker id="arrow-grey" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6.8" markerHeight="6.8" orient="auto">
      <path d="M0 0L10 5L0 10Z" fill="#B4C6DD"/>
    </marker>
  </defs>
  <rect width="1672" height="941" fill="{BG}"/>
'''


def header_block(title: str, subtitle: str) -> str:
    return (
        f'  <text x="54" y="74" class="cn navy" font-size="52" font-weight="750">{escape(title)}</text>\n'
        f'  <text x="54" y="122" class="cn navy" font-size="25" font-weight="400">{escape(subtitle)}</text>\n'
    )


def keypoint_bar(body: str) -> str:
    # 复刻“冯·诺依曼体系结构信息图”底部提示框：白底、浅蓝虚线、无底座灯泡线稿、细竖分隔线
    return f'''
  <!-- 底部关键点提示框 -->
  <rect x="48" y="812" width="1576" height="98" rx="16" fill="#FFFFFF" stroke="{BLUE_BORDER}" stroke-width="2" stroke-dasharray="10 8"/>
  <g transform="translate(80 831) scale(0.82)" fill="none" stroke="{BLUE}" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round">
    <path d="M28 6C13 6 4 16 4 28C4 37 10 43 16 49C19 52 20 56 20 59H36C36 56 37 52 40 49C46 43 52 37 52 28C52 16 43 6 28 6Z" fill="#FFFFFF"/>
    <path d="M20 64H36M22 70H34M25 76H31"/>
    <path d="M22 46V33L28 39L34 33V46"/>
    <path d="M28 -3V-11M4 5L-2 -1M52 5L58 -1M-2 28H-11M58 28H67"/>
  </g>
  <line x1="162" y1="830" x2="162" y2="892" stroke="{BLUE_BORDER}" stroke-width="1.8"/>
  <text id="keypoint-text" x="192" y="872" class="cn" font-size="25"><tspan fill="{BLUE}" font-weight="700">关键点：</tspan><tspan dx="10" fill="{NAVY}" font-weight="400">{escape(body)}</tspan></text>
'''


def formula_d0(x_center: float, y: float, font_size: int = 30) -> str:
    # String without combining char so Menlo character cells stay exact:
    # "D₀ = Q₀ + Q₁" -> 12 chars, Q to be barred is index 5
    s = "D₀ = Q₀ + Q₁"
    char_w = 0.6 * font_size
    start_x = x_center - (len(s) * char_w) / 2
    qx = start_x + 5 * char_w
    yl = y - 0.80 * font_size
    return (
        f'  <text x="{x_center:.1f}" y="{y}" class="mono navy" font-size="{font_size}" font-weight="700" text-anchor="middle">{escape(s)}</text>\n'
        f'  <line x1="{qx - 0.5:.1f}" y1="{yl:.1f}" x2="{qx + char_w + 0.5:.1f}" y2="{yl:.1f}" stroke="{NAVY}" stroke-width="2.2" stroke-linecap="round"/>\n'
    )


# Standard logic gate symbols (navy outline, pale fill, rounded joins)
def or_gate(cx: float, cy: float, fill_color: str = "#FFFFFF") -> str:
    return (
        f'  <path d="M{cx - 32} {cy - 38}Q{cx - 10} {cy - 38} {cx + 34} {cy}Q{cx - 10} {cy + 38} {cx - 32} {cy + 38}Q{cx - 18} {cy} {cx - 32} {cy - 38}Z" '
        f'fill="{fill_color}" stroke="{NAVY}" stroke-width="2.5" stroke-linejoin="round"/>\n'
    )


def not_gate(cx: float, cy: float, fill_color: str = "#FFFFFF") -> str:
    # input pin at cx-24, output bubble right edge at cx+23
    return (
        f'  <path d="M{cx - 20} {cy - 17}L{cx + 12} {cy}L{cx - 20} {cy + 17}Z" fill="{fill_color}" stroke="{NAVY}" stroke-width="2.5" stroke-linejoin="round"/>\n'
        f'  <circle cx="{cx + 17}" cy="{cy}" r="4.8" fill="#FFFFFF" stroke="{NAVY}" stroke-width="2.4"/>\n'
    )


def nand_gate(cx: float, cy: float, fill_color: str = "#FFFFFF") -> str:
    # AND body: flat left x=cx-34, top/bottom to cx-4, radius 36 arc; output bubble center cx+37
    return (
        f'  <path d="M{cx - 34} {cy - 36}H{cx - 4}A36 36 0 0 1 {cx - 4} {cy + 36}H{cx - 34}Z" fill="{fill_color}" stroke="{NAVY}" stroke-width="2.5" stroke-linejoin="round"/>\n'
        f'  <circle cx="{cx + 37}" cy="{cy}" r="5" fill="#FFFFFF" stroke="{NAVY}" stroke-width="2.4"/>\n'
    )


# ---------------------------------------------------------------------------
# 图 1：状态寄存器接管选择线（静态 PNG）
# ---------------------------------------------------------------------------

def build_structure_svg() -> str:
    parts = [svg_open(
        "状态寄存器：替手记住拨到哪一步",
        "两只触发器组成状态寄存器，输出的两位当前状态直接接多路选择器的选择线；下一状态逻辑根据当前状态算出下一拍编号并每拍写回，LOAD 控制累加器写使能。",
    )]
    parts.append(header_block(
        "状态寄存器：替手记住拨到哪一步",
        "两只触发器存下两位步骤编号，直接接多路选择器的选择线——编号走到哪，加数就换到哪。",
    ))

    # 图例放在左上空闲处，避开顶部反馈回路与右栏标题
    parts.append(f'''  <line x1="54" y1="164" x2="86" y2="164" stroke="{BLUE}" stroke-width="3" stroke-linecap="round"/>
  <text x="94" y="170" class="cn muted" font-size="18">数据与编号</text>
  <line x1="206" y1="164" x2="238" y2="164" stroke="{ORANGE}" stroke-width="3" stroke-linecap="round"/>
  <text x="246" y="170" class="cn muted" font-size="18">时钟与开关</text>
''')

    # 状态寄存器（左上，绿色存储）
    parts.append(f'''
  <rect x="240" y="214" width="270" height="124" rx="18" fill="{GREEN_BG}" stroke="{GREEN_BORDER}" stroke-width="2.2"/>
  <text x="375" y="248" class="cn" fill="{GREEN}" font-size="24" font-weight="700" text-anchor="middle">状态寄存器</text>
  <rect x="262" y="264" width="108" height="54" rx="10" fill="#FFFFFF" stroke="{GREEN_BORDER}" stroke-width="1.6"/>
  <rect x="380" y="264" width="108" height="54" rx="10" fill="#FFFFFF" stroke="{GREEN_BORDER}" stroke-width="1.6"/>
  <text x="316" y="300" class="mono navy" font-size="26" font-weight="700" text-anchor="middle">Q₁</text>
  <text x="434" y="300" class="mono navy" font-size="26" font-weight="700" text-anchor="middle">Q₀</text>
''')

    # CLK 进入状态寄存器左侧
    parts.append(f'''
  <path d="M176 262H234" fill="none" stroke="{ORANGE}" stroke-width="2.6" stroke-linecap="round" marker-end="url(#arrow-orange)"/>
  <text x="150" y="269" class="mono" fill="{ORANGE_TEXT}" font-size="20" font-weight="700" text-anchor="middle">CLK</text>
''')

    # 选择线：Q1 Q0 直下接 MUX 选择端
    parts.append(f'''
  <path d="M316 338V374" fill="none" stroke="{BLUE}" stroke-width="3" stroke-linecap="round" marker-end="url(#arrow-blue)"/>
  <path d="M434 338V374" fill="none" stroke="{BLUE}" stroke-width="3" stroke-linecap="round" marker-end="url(#arrow-blue)"/>
  <text x="454" y="364" class="cn" fill="{BLUE_TEXT}" font-size="19" font-weight="700">选择线</text>
''')

    # MUX（蓝色）
    parts.append(f'''
  <rect x="236" y="380" width="276" height="258" rx="20" fill="{BLUE_BG_SOFT}" stroke="{BLUE}" stroke-width="2.2"/>
  <text x="374" y="416" class="cn" fill="{BLUE_TEXT}" font-size="24" font-weight="700" text-anchor="middle">多路选择器</text>
''')
    chip_ys = [456, 502, 548, 594]
    chip_vals = ["2", "3", "4", "随便"]
    codes = ["00", "01", "10", "11"]
    for idx, (cy, val, code) in enumerate(zip(chip_ys, chip_vals, codes)):
        border = BLUE_BORDER if idx < 3 else BLUE_DIV
        parts.append(f'''  <rect x="62" y="{cy - 20}" width="120" height="40" rx="10" fill="#FFFFFF" stroke="{border}" stroke-width="1.8"/>
  <text x="122" y="{cy + 8}" class="{'mono navy' if idx < 3 else 'cn muted'}" font-size="{24 if idx < 3 else 19}" font-weight="{'700' if idx < 3 else '400'}" text-anchor="middle">{val}</text>
  <path d="M186 {cy}H230" fill="none" stroke="{BLUE if idx < 3 else BLUE_MID}" stroke-width="{'2.8' if idx < 3 else '2.2'}" stroke-linecap="round" {'marker-end="url(#arrow-blue)"' if idx < 3 else 'stroke-dasharray="5 5"'}/>
  <text x="256" y="{cy + 6}" class="mono muted" font-size="16" text-anchor="middle">{code}</text>
''')
    parts.append(f'  <text x="384" y="540" class="cn muted" font-size="19" text-anchor="middle">4 选 1</text>\n')

    # 下一状态逻辑（组合逻辑框，顶部反馈回路）
    parts.append(f'''
  <rect x="596" y="216" width="250" height="100" rx="16" fill="{PURPLE_BG}" stroke="{PURPLE}" stroke-width="2"/>
  <text x="721" y="256" class="cn" fill="{PURPLE}" font-size="23" font-weight="700" text-anchor="middle">下一状态逻辑</text>
  <text x="721" y="290" class="cn muted" font-size="18" text-anchor="middle">组合逻辑：算出 D₁、D₀</text>

  <!-- Q1Q0 送往下一状态逻辑 -->
  <path d="M510 266H590" fill="none" stroke="{BLUE}" stroke-width="2.8" stroke-linecap="round" marker-end="url(#arrow-blue)"/>
  <text x="550" y="252" class="mono" fill="{BLUE_TEXT}" font-size="18" font-weight="700" text-anchor="middle">Q₁Q₀</text>

  <!-- 下一状态 D1D0 每拍写回状态寄存器 -->
  <path d="M640 216V192H375V208" fill="none" stroke="{BLUE}" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round" marker-end="url(#arrow-blue)"/>
  <rect x="387.5" y="175" width="240" height="34" rx="8" fill="#FFFFFF"/>
  <text x="507.5" y="198" class="cn" fill="{BLUE_TEXT}" font-size="18" font-weight="700" text-anchor="middle">下一状态 D₁D₀（每拍写入）</text>

  <!-- LOAD 送往累加器写使能 -->
  <path d="M800 316V365H840" fill="none" stroke="{ORANGE}" stroke-width="2.8" stroke-linecap="round" marker-end="url(#arrow-orange)"/>
''')

    # ALU（橙色）
    parts.append(f'''
  <rect x="586" y="416" width="166" height="168" rx="18" fill="{ORANGE_BG}" stroke="{ORANGE}" stroke-width="2.2"/>
  <text x="669" y="458" class="mono navy" font-size="28" font-weight="750" text-anchor="middle">ALU</text>
  <rect x="606" y="476" width="126" height="44" rx="10" fill="#FFFFFF" stroke="{ORANGE_BRIGHT}" stroke-width="1.5"/>
  <text x="669" y="506" class="mono navy" font-size="22" font-weight="700" text-anchor="middle">A + B</text>
  <text x="669" y="558" class="cn" fill="{ORANGE_TEXT}" font-size="18" text-anchor="middle">组合逻辑</text>

  <!-- MUX -> ALU B 端 -->
  <path d="M512 500H580" fill="none" stroke="{BLUE}" stroke-width="3" stroke-linecap="round" marker-end="url(#arrow-blue)"/>
  <text x="546" y="486" class="mono" fill="{BLUE_TEXT}" font-size="18" font-weight="700" text-anchor="middle">B</text>

  <!-- ALU -> 累加器 -->
  <path d="M752 500H818" fill="none" stroke="{BLUE}" stroke-width="3" stroke-linecap="round" marker-end="url(#arrow-blue)"/>
  <text x="785" y="486" class="cn" fill="{BLUE_TEXT}" font-size="18" font-weight="700" text-anchor="middle">新和</text>
''')

    # 累加器（绿色）
    parts.append(f'''
  <rect x="824" y="416" width="222" height="168" rx="18" fill="{GREEN_BG}" stroke="{GREEN_BORDER}" stroke-width="2.4"/>
  <text x="935" y="456" class="cn" fill="{GREEN}" font-size="25" font-weight="700" text-anchor="middle">累加器</text>
  <rect x="846" y="472" width="178" height="46" rx="10" fill="#FFFFFF" stroke="{GREEN_BORDER}" stroke-width="1.5"/>
  <text x="935" y="503" class="cn navy" font-size="22" font-weight="700" text-anchor="middle">存当前总和</text>
  <text x="935" y="560" class="cn muted" font-size="18" text-anchor="middle">共用时钟，边沿更新</text>

  <!-- LOAD 与 CLK 从上方进入累加器 -->
  <rect x="846" y="348" width="104" height="34" rx="9" fill="{ORANGE_BG_DEEP}" stroke="{ORANGE}" stroke-width="1.8"/>
  <text x="898" y="372" class="mono" fill="{ORANGE_TEXT}" font-size="19" font-weight="700" text-anchor="middle">LOAD</text>
  <path d="M898 382V410" fill="none" stroke="{ORANGE}" stroke-width="2.8" stroke-linecap="round" marker-end="url(#arrow-orange)"/>

  <rect x="966" y="348" width="76" height="34" rx="9" fill="{ORANGE_BG_DEEP}" stroke="{ORANGE}" stroke-width="1.8"/>
  <text x="1004" y="372" class="mono" fill="{ORANGE_TEXT}" font-size="19" font-weight="700" text-anchor="middle">CLK</text>
  <path d="M1004 382V410" fill="none" stroke="{ORANGE}" stroke-width="2.8" stroke-linecap="round" marker-end="url(#arrow-orange)"/>

  <!-- 累加器 Q 反馈回 ALU A 端 -->
  <path d="M935 584V672H640V590" fill="none" stroke="{BLUE}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" marker-end="url(#arrow-blue)"/>
  <rect x="706" y="651" width="172" height="42" rx="10" fill="#FFFFFF" stroke="{BLUE_DIV}" stroke-width="1.4"/>
  <text x="792" y="679" class="cn navy" font-size="18" font-weight="700" text-anchor="middle">当前总和送回 A</text>
  <text x="954" y="612" class="mono" fill="{BLUE_TEXT}" font-size="18" font-weight="700">Q</text>

  <!-- 左下角一句状态编号说明 -->
  <rect x="54" y="718" width="992" height="68" rx="14" fill="{BLUE_BG_SOFT}" stroke="{LINE_DIV}" stroke-width="1.5"/>
  <text x="550" y="760" class="cn navy" font-size="21" text-anchor="middle">状态寄存器里的编号叫“当前状态”：00、01、10 在算，11 是终点保持。</text>
''')

    # 右栏分隔虚线
    parts.append(f'  <line x1="1076" y1="162" x2="1076" y2="786" stroke="{LINE_DIV}" stroke-width="1.8" stroke-dasharray="6 8"/>\n')

    # 右栏：四拍状态表
    parts.append(f'  <text x="1092" y="178" class="cn navy" font-size="24" font-weight="700">把四拍动作列成一张表</text>\n')
    parts.append(f'''
  <rect x="1092" y="200" width="526" height="326" rx="18" fill="#FFFFFF" stroke="{LINE_DIV}" stroke-width="1.8"/>
''')
    headers = [
        (1156, "当前状态"),
        (1252, "选到的数"),
        (1348, "写使能"),
        (1454, "下一状态"),
        (1564, "拍后的和"),
    ]
    for cx, h in headers:
        parts.append(f'  <text x="{cx}" y="244" class="cn navy" font-size="19" font-weight="700" text-anchor="middle">{h}</text>\n')
    parts.append(f'  <line x1="1108" y1="260" x2="1602" y2="260" stroke="{LINE_DIV}" stroke-width="1.6"/>\n')

    rows = [
        ("00", "2", "1", "01", "2"),
        ("01", "3", "1", "10", "5"),
        ("10", "4", "1", "11", "9"),
        ("11", "随便", "0", "11", "9"),
    ]
    for i, (cur, sel, load, nxt, s) in enumerate(rows):
        y0 = 272 + i * 62
        fill = ORANGE_BG if i == 3 else (BLUE_BG_SOFT if i % 2 == 1 else "#FFFFFF")
        parts.append(f'  <rect x="1104" y="{y0}" width="502" height="54" rx="12" fill="{fill}"/>\n')
        cy = y0 + 36
        parts.append(f'  <text x="1156" y="{cy}" class="mono navy" font-size="24" font-weight="700" text-anchor="middle">{cur}</text>\n')
        if sel == "随便":
            parts.append(f'  <text x="1252" y="{cy}" class="cn muted" font-size="20" text-anchor="middle">随便</text>\n')
        else:
            parts.append(f'  <text x="1252" y="{cy}" class="mono navy" font-size="24" font-weight="700" text-anchor="middle">{sel}</text>\n')
        load_color = GREEN if load == "1" else ORANGE
        parts.append(f'  <text x="1348" y="{cy}" class="mono" fill="{load_color}" font-size="25" font-weight="750" text-anchor="middle">{load}</text>\n')
        parts.append(f'  <text x="1454" y="{cy}" class="mono navy" font-size="24" font-weight="700" text-anchor="middle">{nxt}</text>\n')
        sum_color = ORANGE_TEXT if i == 3 else GREEN
        parts.append(f'  <text x="1564" y="{cy}" class="mono" fill="{sum_color}" font-size="25" font-weight="750" text-anchor="middle">{s}</text>\n')

    parts.append(f'''
  <rect x="1092" y="546" width="526" height="118" rx="16" fill="{BLUE_BG}" stroke="{BLUE_BORDER}" stroke-width="1.6"/>
  <text x="1116" y="584" class="cn" fill="{BLUE_TEXT}" font-size="21" font-weight="700">为什么换掉加数也不用改控制？</text>
  <text x="1116" y="618" class="cn navy" font-size="20">左侧只认编号 00 → 01 → 10 → 11；</text>
  <text x="1116" y="648" class="cn navy" font-size="20">最后一列的“和”随加数变，编号照走。</text>

  <rect x="1092" y="682" width="526" height="104" rx="16" fill="#FFFFFF" stroke="{BLUE_DIV}" stroke-width="1.8"/>
  <text x="1116" y="722" class="cn navy" font-size="21" font-weight="700">停在 11 后：时钟照走，累加器停写</text>
  <text x="1116" y="758" class="cn muted" font-size="20">编号在 11 原地保持，不再往下一轮跑。</text>
''')

    parts.append(keypoint_bar(
        "状态编号记“走到哪一步”，累加器记“算出了多少”；换加数只改最后一列的和，控制电路不必动。"
    ))
    parts.append("</svg>\n")
    return "".join(parts)


# ---------------------------------------------------------------------------
# 图 2：真值表推出控制电路（静态 PNG）
# ---------------------------------------------------------------------------

def build_truth_to_gates_svg() -> str:
    parts = [svg_open(
        "谁来拨这两根线：真值表推出门电路",
        "把状态表只看当前状态 Q₁Q₀、下一状态 D₁D₀ 与写使能 LOAD 就是一张真值表：D₁ = Q₁ + Q₀ 用或门，D₀ = Q̅₀ + Q₁ 用非门和或门，LOAD = NOT(Q₁Q₀) 用与非门。",
    )]
    parts.append(header_block(
        "谁来拨这两根线：真值表推出门电路",
        "把状态表只看“编号怎么变”和“开关怎么控”，它就是一张真值表——每一列都能写成门电路。",
    ))

    # 自检：公式与状态转移完全吻合正文
    for q1, q0 in [(0, 0), (0, 1), (1, 0), (1, 1)]:
        d1 = int(bool(q1 or q0))
        d0 = int(bool((1 - q0) or q1))
        load = int(not (q1 and q0))
        assert (d1, d0, load) == {
            (0, 0): (0, 1, 1),
            (0, 1): (1, 0, 1),
            (1, 0): (1, 1, 1),
            (1, 1): (1, 1, 0),
        }[(q1, q0)]

    # 左栏：精简真值表
    parts.append(f'''
  <rect x="54" y="160" width="500" height="440" rx="20" fill="#FFFFFF" stroke="{LINE_DIV}" stroke-width="1.8"/>
  <text x="80" y="202" class="cn navy" font-size="24" font-weight="700">只看控制，不看“和”</text>
  <text x="146" y="244" class="cn muted" font-size="19" font-weight="700" text-anchor="middle">当前状态</text>
  <text x="322" y="244" class="cn" fill="{BLUE_TEXT}" font-size="19" font-weight="700" text-anchor="middle">下一状态</text>
  <text x="472" y="244" class="cn" fill="{ORANGE_TEXT}" font-size="19" font-weight="700" text-anchor="middle">写使能</text>

  <text x="120" y="280" class="mono navy" font-size="22" font-weight="700" text-anchor="middle">Q₁</text>
  <text x="172" y="280" class="mono navy" font-size="22" font-weight="700" text-anchor="middle">Q₀</text>
  <text x="296" y="280" class="mono" fill="{BLUE_TEXT}" font-size="22" font-weight="700" text-anchor="middle">D₁</text>
  <text x="348" y="280" class="mono" fill="{BLUE_TEXT}" font-size="22" font-weight="700" text-anchor="middle">D₀</text>
  <text x="472" y="280" class="mono" fill="{ORANGE_TEXT}" font-size="21" font-weight="700" text-anchor="middle">LOAD</text>

  <line x1="214" y1="226" x2="214" y2="546" stroke="{LINE_DIV}" stroke-width="1.5"/>
  <line x1="412" y1="226" x2="412" y2="546" stroke="{LINE_DIV}" stroke-width="1.5"/>
  <line x1="76" y1="296" x2="532" y2="296" stroke="{LINE_DIV}" stroke-width="1.6"/>
''')
    truth_rows = [
        ("0", "0", "0", "1", "1"),
        ("0", "1", "1", "0", "1"),
        ("1", "0", "1", "1", "1"),
        ("1", "1", "1", "1", "0"),
    ]
    for i, vals in enumerate(truth_rows):
        y0 = 306 + i * 58
        cy = y0 + 34
        if i == 3:
            parts.append(f'  <rect x="76" y="{y0}" width="456" height="52" rx="10" fill="{ORANGE_BG}"/>\n')
        for j, (vx, val) in enumerate(zip([120, 172, 296, 348, 472], vals)):
            color = NAVY if j < 2 else (BLUE_TEXT if j < 4 else ORANGE_TEXT)
            is_zero_highlight = (j == 2 and val == "0") or (j == 3 and val == "0") or (j == 4 and val == "0")
            if is_zero_highlight:
                parts.append(f'  <rect x="{vx - 17}" y="{cy - 24}" width="34" height="34" rx="8" fill="{ORANGE_BG_DEEP if j == 4 else BLUE_BG}" stroke="{ORANGE if j == 4 else BLUE}" stroke-width="1.6"/>\n')
            parts.append(f'  <text x="{vx}" y="{cy}" class="mono" fill="{color}" font-size="25" font-weight="700" text-anchor="middle">{val}</text>\n')

    parts.append(f'''
  <text x="80" y="574" class="cn muted" font-size="19">“+” 表示逻辑或；方框标出各列唯一的 0</text>

  <rect x="54" y="622" width="500" height="164" rx="16" fill="{BLUE_BG}" stroke="{BLUE_BORDER}" stroke-width="1.8"/>
  <text x="80" y="664" class="cn" fill="{BLUE_TEXT}" font-size="23" font-weight="700">接回闭环，机器自己往前走</text>
  <text x="80" y="704" class="cn navy" font-size="20">D₁、D₀ 接回状态寄存器，每拍都写入；</text>
  <text x="80" y="740" class="cn navy" font-size="20">LOAD 接累加器写使能，共用时钟。</text>
''')

    # 右栏：三条推导卡
    cards = [
        dict(
            y=160, border=BLUE, bg=BLUE_BG, pill_bg=BLUE_BG_SOFT, title_color=BLUE_TEXT,
            rule="高位 D₁：仅状态 00 输出 0", note="其余三个状态输出都是 1，一个或门就够",
            out="D₁", dest1="接状态寄存器 D₁", dest2="下一拍编号的高位", dest3="每拍上升沿写入",
        ),
        dict(
            y=376, border=PURPLE, bg=PURPLE_BG, pill_bg="#FFFFFF", title_color=PURPLE,
            rule="低位 D₀：仅状态 01 输出 0", note="高位为 1 或低位为 0 时，输出都是 1",
            out="D₀", dest1="接状态寄存器 D₀", dest2="下一拍编号的低位", dest3="每拍上升沿写入",
        ),
        dict(
            y=592, border=ORANGE, bg=ORANGE_BG, pill_bg="#FFFFFF", title_color=ORANGE_TEXT,
            rule="写使能 LOAD：仅状态 11 为 0", note="Q₁ 与 Q₀ 同时为 1 才输出 0（与非）",
            out="LOAD", dest1="接累加器写使能", dest2="状态走到 11 立刻变 0", dest3="算完后自动关开关",
        ),
    ]
    for idx, c in enumerate(cards):
        y = c["y"]
        parts.append(f'  <rect x="588" y="{y}" width="1030" height="194" rx="18" fill="#FFFFFF" stroke="{c["border"]}" stroke-width="2"/>\n')
        parts.append(f'  <text x="612" y="{y + 38}" class="cn" fill="{c["title_color"]}" font-size="22" font-weight="700">{escape(c["rule"])}</text>\n')
        parts.append(f'  <rect x="612" y="{y + 56}" width="312" height="64" rx="12" fill="{c["pill_bg"]}" stroke="{c["border"]}" stroke-width="1.4" opacity="0.95"/>\n')
        fcx = 612 + 156
        fy = y + 99
        if idx == 0:
            parts.append(f'  <text x="{fcx}" y="{fy}" class="mono navy" font-size="29" font-weight="700" text-anchor="middle">D₁ = Q₁ + Q₀</text>\n')
        elif idx == 1:
            parts.append(formula_d0(fcx, fy, 29))
        else:
            parts.append(f'  <text x="{fcx}" y="{fy}" class="mono navy" font-size="25" font-weight="700" text-anchor="middle">LOAD = NOT(Q₁Q₀)</text>\n')
        parts.append(f'  <text x="612" y="{y + 162}" class="cn muted" font-size="19">{escape(c["note"])}</text>\n')

        # 分隔竖线（Zone B 与 Zone C 之间）
        parts.append(f'  <line x1="{588 + 724}" y1="{y + 28}" x2="{588 + 724}" y2="{y + 166}" stroke="{LINE_DIV}" stroke-width="1.5"/>\n')

        # Zone C 去向小卡
        parts.append(f'''  <rect x="{588 + 740}" y="{y + 36}" width="264" height="122" rx="12" fill="{c["bg"]}"/>
  <text x="{588 + 758}" y="{y + 74}" class="cn" fill="{c["title_color"]}" font-size="21" font-weight="700">{escape(c["dest1"])}</text>
  <text x="{588 + 758}" y="{y + 110}" class="cn navy" font-size="19">{escape(c["dest2"])}</text>
  <text x="{588 + 758}" y="{y + 138}" class="cn muted" font-size="18">{escape(c["dest3"])}</text>
''')

        # Zone B 门电路符号
        ox = 588  # card origin x
        if idx == 0:
            cx, cy = ox + 520, y + 96
            parts.append(or_gate(cx, cy, c["bg"]))
            parts.append(f'  <path d="M{ox + 432} {cy - 14}H{cx - 27}" fill="none" stroke="{NAVY}" stroke-width="2.4"/>\n')
            parts.append(f'  <path d="M{ox + 432} {cy + 14}H{cx - 27}" fill="none" stroke="{NAVY}" stroke-width="2.4"/>\n')
            parts.append(f'  <text x="{ox + 410}" y="{cy - 8}" class="mono navy" font-size="20" font-weight="700" text-anchor="middle">Q₁</text>\n')
            parts.append(f'  <text x="{ox + 410}" y="{cy + 22}" class="mono navy" font-size="20" font-weight="700" text-anchor="middle">Q₀</text>\n')
            parts.append(f'  <path d="M{cx + 34} {cy}H{ox + 614}" fill="none" stroke="{BLUE}" stroke-width="2.8" stroke-linecap="round" marker-end="url(#arrow-blue)"/>\n')
            parts.append(f'  <text x="{ox + 632}" y="{cy + 7}" class="mono" fill="{BLUE_TEXT}" font-size="23" font-weight="700">D₁</text>\n')
            parts.append(f'  <text x="{cx}" y="{y + 164}" class="cn muted" font-size="18" text-anchor="middle">或门（OR）</text>\n')
        elif idx == 1:
            cx, cy = ox + 560, y + 100
            nx, ncy = ox + 470, y + 86
            parts.append(or_gate(cx, cy, c["bg"]))
            parts.append(not_gate(nx, ncy, "#FFFFFF"))
            # Q0 支路：Q₀ -> 非门 -> Q̅₀ -> 或门上入口
            parts.append(f'  <path d="M{ox + 422} {ncy}H{nx - 20}" fill="none" stroke="{NAVY}" stroke-width="2.4"/>\n')
            parts.append(f'  <path d="M{nx + 22} {ncy}H{cx - 27}" fill="none" stroke="{NAVY}" stroke-width="2.4"/>\n')
            # Q1 支路：直连或门下入口
            yb = cy + 14
            parts.append(f'  <path d="M{ox + 422} {yb}H{cx - 27}" fill="none" stroke="{NAVY}" stroke-width="2.4"/>\n')
            parts.append(f'  <text x="{ox + 400}" y="{ncy + 7}" class="mono navy" font-size="20" font-weight="700" text-anchor="middle">Q₀</text>\n')
            parts.append(f'  <text x="{ox + 400}" y="{yb + 7}" class="mono navy" font-size="20" font-weight="700" text-anchor="middle">Q₁</text>\n')
            # 线上 Q̅₀ 标注
            lbl_x = (nx + 22 + cx - 27) / 2
            parts.append(f'  <text x="{lbl_x:.1f}" y="{ncy - 12}" class="mono navy" font-size="17" font-weight="700" text-anchor="middle">Q₀</text>\n')
            parts.append(f'  <line x1="{lbl_x - 10.7:.1f}" y1="{ncy - 26:.1f}" x2="{lbl_x + 0.5:.1f}" y2="{ncy - 26:.1f}" stroke="{NAVY}" stroke-width="1.8"/>\n')
            parts.append(f'  <path d="M{cx + 34} {cy}H{ox + 648}" fill="none" stroke="{BLUE}" stroke-width="2.8" stroke-linecap="round" marker-end="url(#arrow-blue)"/>\n')
            parts.append(f'  <text x="{ox + 662}" y="{cy + 7}" class="mono" fill="{BLUE_TEXT}" font-size="23" font-weight="700">D₀</text>\n')
            parts.append(f'  <text x="{cx - 14}" y="{y + 164}" class="cn muted" font-size="18" text-anchor="middle">非门 + 或门</text>\n')
        else:
            cx, cy = ox + 520, y + 96
            parts.append(nand_gate(cx, cy, c["bg"]))
            parts.append(f'  <path d="M{ox + 432} {cy - 15}H{cx - 34}" fill="none" stroke="{NAVY}" stroke-width="2.4"/>\n')
            parts.append(f'  <path d="M{ox + 432} {cy + 15}H{cx - 34}" fill="none" stroke="{NAVY}" stroke-width="2.4"/>\n')
            parts.append(f'  <text x="{ox + 410}" y="{cy - 9}" class="mono navy" font-size="20" font-weight="700" text-anchor="middle">Q₁</text>\n')
            parts.append(f'  <text x="{ox + 410}" y="{cy + 21}" class="mono navy" font-size="20" font-weight="700" text-anchor="middle">Q₀</text>\n')
            parts.append(f'  <path d="M{cx + 42} {cy}H{ox + 614}" fill="none" stroke="{ORANGE}" stroke-width="2.8" stroke-linecap="round" marker-end="url(#arrow-orange)"/>\n')
            parts.append(f'  <text x="{ox + 632}" y="{cy + 7}" class="mono" fill="{ORANGE_TEXT}" font-size="22" font-weight="700">LOAD</text>\n')
            parts.append(f'  <text x="{cx}" y="{y + 164}" class="cn muted" font-size="18" text-anchor="middle">与非门（NAND）</text>\n')

    parts.append(keypoint_bar(
        "D₁、D₀ 接回寄存器，LOAD 接累加器：第三拍先写入 9，新编号 11 随后关掉开关，最后的 4 一点没少加。"
    ))
    parts.append("</svg>\n")
    return "".join(parts)


# ---------------------------------------------------------------------------
# 图 3：有限状态机的循环与重启（GIF 母版 SVG，元素带 id 供逐帧更新）
# ---------------------------------------------------------------------------

NODE_XS = [80, 324, 568, 812]
NODE_Y = 340
NODE_W = 194
NODE_H = 196
NODE_INFOS = [
    ("00", "选中加数 2", "LOAD = 1"),
    ("01", "选中加数 3", "LOAD = 1"),
    ("10", "选中加数 4", "LOAD = 1"),
    ("11", "加数随便", "LOAD = 0"),
]


def build_fsm_gif_svg() -> str:
    parts = [svg_open(
        "有限状态机的循环与重启",
        "有限状态机包含四个状态 00、01、10、11：前三个状态每拍自动前进并累加 2、3、4，到达 11 后写使能关闭；没按开始按钮时原地等待，按下开始按钮后在下一个上升沿同步清零，状态回 00、累加器回 0。",
    )]
    parts.append(header_block(
        "有限状态机：走完一轮，等信号再重来",
        "状态只有有限的四种编号；在 11 时机器自己看开始按钮：没按就继续等，按了就在上升沿同步清零。",
    ))

    # 顶部动态说明条
    parts.append(f'''
  <rect id="banner-bg" x="54" y="142" width="1564" height="56" rx="14" fill="{BLUE_BG_SOFT}" stroke="{BLUE_BORDER}" stroke-width="1.6"/>
  <rect id="banner-pill-bg" x="72" y="154" width="252" height="32" rx="9" fill="{BLUE}"/>
  <text id="banner-pill" x="198" y="177" class="cn" fill="#FFFFFF" font-size="20" font-weight="700" text-anchor="middle">准备出发</text>
  <text id="banner-text" x="348" y="179" class="cn navy" font-size="23">状态 00 选中加数 2，LOAD = 1：ALU 已算好 0 + 2 = 2，等上升沿写入</text>
''')

    # 左侧：状态转移图面板
    parts.append(f'''
  <rect x="54" y="218" width="984" height="570" rx="20" fill="#FFFFFF" stroke="{LINE_DIV}" stroke-width="1.8"/>
  <text x="82" y="256" class="cn" fill="{BLUE_MID}" font-size="20" font-weight="700">状态转移图（有限状态机 FSM）</text>
  <text x="82" y="288" class="cn muted" font-size="18">状态之间的箭头表示“在下一上升沿转到哪个状态”</text>
''')

    # 自动前进箭头（3 个）
    for i in range(3):
        x1 = NODE_XS[i] + NODE_W + 6
        x2 = NODE_XS[i + 1] - 8
        parts.append(f'  <path id="auto-arrow-{i}" d="M{x1} 438H{x2}" fill="none" stroke="{BLUE_MID}" stroke-width="3" stroke-linecap="round" marker-end="url(#arrow-blue)"/>\n')

    # 11 自循环箭头（上方）
    parts.append(f'  <path id="self-loop" d="M858 336V308H962V334" fill="none" stroke="{BLUE_MID}" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round" marker-end="url(#arrow-blue)"/>\n')
    parts.append(f'  <rect id="self-pill-bg" x="822" y="270" width="176" height="32" rx="9" fill="#FFFFFF"/>\n')
    parts.append(f'  <text id="self-label" x="910" y="293" class="cn muted" font-size="18" font-weight="700" text-anchor="middle">START=0：继续等</text>\n')

    # 重启清零弧线（下方，从 11 回 00）
    parts.append(f'  <path id="reset-arc" d="M909 540V640H177V544" fill="none" stroke="{BLUE_DIV}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" marker-end="url(#arrow-orange)"/>\n')
    parts.append(f'  <rect id="reset-pill-bg" x="266" y="618" width="556" height="44" rx="12" fill="#FFFFFF" stroke="{BLUE_DIV}" stroke-width="1.6"/>\n')
    parts.append(f'  <text id="reset-label" x="544" y="647" class="cn muted" font-size="20" font-weight="700" text-anchor="middle">START = 1：上升沿同步清零（状态回 00，和回 0）</text>\n')

    # 四个状态节点
    for i, (code, sel_txt, load_txt) in enumerate(NODE_INFOS):
        x, y = NODE_XS[i], NODE_Y
        load_color = GREEN if i < 3 else ORANGE_TEXT
        parts.append(f'''  <rect id="node-bg-{i}" x="{x}" y="{y}" width="{NODE_W}" height="{NODE_H}" rx="20" fill="{BLUE_BG_SOFT}" stroke="{BLUE_BORDER}" stroke-width="2"/>
  <text x="{x + 97}" y="{y + 32}" class="mono muted" font-size="17" font-weight="700" text-anchor="middle">Q₁Q₀</text>
  <text id="node-code-{i}" x="{x + 97}" y="{y + 88}" class="mono navy" font-size="46" font-weight="750" text-anchor="middle">{code}</text>
  <text x="{x + 97}" y="{y + 130}" class="cn navy" font-size="21" text-anchor="middle">{sel_txt}</text>
  <text x="{x + 97}" y="{y + 164}" class="mono" fill="{load_color}" font-size="19" font-weight="700" text-anchor="middle">{load_txt}</text>
''')

    # 左下角 FSM 定义条
    parts.append(f'''
  <rect x="80" y="690" width="926" height="76" rx="12" fill="{BLUE_BG_SOFT}"/>
  <text x="104" y="722" class="cn navy" font-size="20" font-weight="700">有限状态机（FSM）：状态个数有限，按约定条件在状态之间转移</text>
  <text x="104" y="750" class="cn muted" font-size="18">输入就是开始按钮 START；先假定按钮已处理好，按一次只送来一拍的 1。</text>
''')

    # 右侧面板：两个寄存器与按钮实况
    parts.append(f'''
  <rect x="1062" y="218" width="556" height="570" rx="20" fill="#FFFFFF" stroke="{LINE_DIV}" stroke-width="1.8"/>
  <text x="1340" y="258" class="cn navy" font-size="24" font-weight="700" text-anchor="middle">两个寄存器里的数（实况）</text>

  <!-- 状态寄存器 -->
  <rect id="reg1-box" x="1088" y="280" width="504" height="142" rx="16" fill="{GREEN_BG}" stroke="{GREEN_BORDER}" stroke-width="2.2"/>
  <text x="1114" y="318" class="cn" fill="{GREEN}" font-size="22" font-weight="700">状态寄存器</text>
  <text id="reg1-q" x="1340" y="370" class="mono navy" font-size="38" font-weight="750" text-anchor="middle">Q₁Q₀ = 00</text>
  <text x="1340" y="402" class="cn muted" font-size="18" text-anchor="middle">存的是步骤编号（当前状态）</text>

  <!-- 累加器 -->
  <rect id="reg2-box" x="1088" y="438" width="504" height="142" rx="16" fill="{BLUE_BG_SOFT}" stroke="{BLUE_BORDER}" stroke-width="2.2"/>
  <text x="1114" y="476" class="cn" fill="{BLUE_TEXT}" font-size="22" font-weight="700">累加器</text>
  <text id="reg2-q" x="1340" y="528" class="mono navy" font-size="38" font-weight="750" text-anchor="middle">总和 = 0</text>
  <text id="reg2-load" x="1340" y="560" class="cn" fill="{GREEN}" font-size="19" font-weight="700" text-anchor="middle">LOAD = 1（允许写入）</text>

  <!-- 开始按钮 START -->
  <rect id="start-box" x="1088" y="596" width="504" height="170" rx="16" fill="{ORANGE_BG}" stroke="{ORANGE}" stroke-width="1.8"/>
  <text x="1114" y="634" class="cn" fill="{ORANGE_TEXT}" font-size="22" font-weight="700">开始按钮 START</text>
  <rect id="start-pill-bg" x="1304" y="610" width="268" height="36" rx="10" fill="#FFFFFF" stroke="{ORANGE}" stroke-width="1.6"/>
  <text id="start-pill" x="1438" y="636" class="cn" fill="{ORANGE_TEXT}" font-size="19" font-weight="700" text-anchor="middle">未按下（START = 0）</text>
  <text x="1114" y="682" class="cn navy" font-size="20">按一次只送来一拍高电平（1）</text>
  <text x="1114" y="720" class="cn navy" font-size="20">在 11 按下：下一上升沿同步清零</text>
  <text id="clr-note" x="1114" y="750" class="cn muted" font-size="18">两个寄存器清零优先于保持，一起回零</text>
''')

    parts.append(keypoint_bar(
        "状态机把“等哪一步、何时停、怎样重来”写成状态与转移规则；同步清零让重启干净利落，不带着旧和重算。"
    ))
    parts.append("</svg>\n")
    return "".join(parts)


def main() -> None:
    (HERE / "状态寄存器记住步骤编号.svg").write_text(build_structure_svg(), encoding="utf-8")
    (HERE / "从真值表推出控制电路.svg").write_text(build_truth_to_gates_svg(), encoding="utf-8")
    (HERE / "有限状态机的循环与重启.svg").write_text(build_fsm_gif_svg(), encoding="utf-8")
    print("SVG prototypes written to", HERE)


if __name__ == "__main__":
    main()
