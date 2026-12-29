#!/usr/bin/env python3
"""计算机总线。复用前几章的 SVG 组件与第二章的配色、关键点样式。"""
from __future__ import annotations

import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'chapter28'))
from generate_chapter28_svgs import (
    BLUE, BLUE_BG, BLUE_BORDER, BLUE_DIV, BLUE_TEXT, GREEN, GREEN_BG,
    GREEN_BORDER, MUTED, NAVY, ORANGE, ORANGE_BG, ORANGE_TEXT,
    PURPLE, PURPLE_BG, bit_cell, keypoint_bar, panel, svg_open, txt, wire,
)

PC, TARGET, R, LAMPS = 3, 22, 8, 240
ADD_ADDR = 2
INSTR = f'0100{TARGET:08b}'
DATA = f'{R:012b}'
WHITE = '#FFFFFF'
MARKERS = {BLUE: 'arrow-blue', GREEN: 'arrow-green', ORANGE: 'arrow-orange',
           PURPLE: 'arrow-purple', NAVY: 'arrow-navy'}


def label(x, y, s, size=25, color=NAVY, bold=False, anchor='middle', mono=False):
    return txt(x, y, s, size=size, fill=color, weight='700' if bold else '400',
               cls='mono' if mono else 'cn', anchor=anchor)


def page(title, intro, description):
    return [svg_open(title, description), label(54, 78, title, 54, NAVY, True, 'start'),
            label(54, 131, intro, 28, NAVY, False, 'start')]


def finish(p, summary):
    return ''.join(p) + keypoint_bar(summary) + '</svg>\n'


def arrow(d, color=BLUE):
    return wire(d, color, 2.8, MARKERS[color])


def divide(y):
    return wire(f'M54 {y}H1618', BLUE_BORDER, 1.5, dash='8 8')


def step(y, n, s):
    return (f'  <circle cx="75" cy="{y-10}" r="21" fill="{BLUE}"/>\n'
            + label(75, y-1, str(n), 26, WHITE, True)
            + label(114, y, s, 32, NAVY, True, 'start'))


def icon(kind, x, y):
    # All icons use a local 88 × 88 drawing area.
    if kind == 'cpu':
        drawing = ('<rect x="13" y="13" width="62" height="62" rx="9"/>'
                   '<rect x="24" y="24" width="40" height="40" rx="4" fill="white"/>')
        for u in (25, 38, 50, 63):
            drawing += f'<path d="M{u} 3V13M{u} 75V85M3 {u}H13M75 {u}H85"/>'
    elif kind == 'memory':
        drawing = ('<path d="M3 23H85V34Q78 40 85 46V61H3V46Q10 40 3 34Z" fill="#D7F2E2"/>'
                   '<path d="M7 61V67H37V63H46V67H81V61"/>')
        for u in (14, 37, 60):
            drawing += f'<rect x="{u}" y="31" width="14" height="21" rx="2" fill="white"/>'
    elif kind == 'lamps':
        drawing = '<rect x="2" y="25" width="84" height="38" rx="7"/>'
        for u in (15, 34, 54, 73):
            drawing += f'<circle cx="{u}" cy="44" r="6.3" fill="white"/>'
    elif kind == 'mover':
        drawing = ('<rect x="6" y="14" width="76" height="60" rx="8"/>'
                   '<path d="M19 34H67L57 24M67 34L57 44M69 55H21L31 45M21 55L31 65"/>')
    else:
        raise ValueError(kind)
    return (f'  <g transform="translate({x-44} {y-44})" stroke="{NAVY}" fill="none" '
            f'stroke-width="3" stroke-linecap="round" stroke-linejoin="round">{drawing}</g>\n')


def device(x, cy, w, h, kind, title, *lines):
    stroke, bg, fg = {'cpu': (BLUE_BORDER, BLUE_BG, BLUE_TEXT),
                      'memory': (GREEN_BORDER, GREEN_BG, GREEN),
                      'lamps': (PURPLE, PURPLE_BG, PURPLE),
                      'mover': (BLUE_BORDER, BLUE_BG, BLUE_TEXT)}[kind]
    spacing = 44 if h > 150 else 38
    y = cy - spacing * len(lines) / 2
    return (panel(x, cy-h/2, w, h, fill=bg, stroke=stroke, sw=1.6)
            + icon(kind, x+64, cy)
            + wire(f'M{x+124} {cy-h*.33}v{h*.66}', stroke, 1.3)
            + label(x+146, y+10, title, 30, fg, True, 'start')
            + ''.join(label(x+146, y+spacing*i+9, s, 25, NAVY, False, 'start')
                      for i, s in enumerate(lines, 1)))


def word(cx, y, bits, focus=False):
    assert len(bits) == 12
    out = []
    for i, b in enumerate(bits):
        pos = cx + (i-5.5)*38 + (-8 if i < 4 else 8)
        style = 'orange' if focus and i == 1 else ('plain' if focus or i >= 4 else 'blue-soft')
        out.append(bit_cell(pos, y, b, style, 33, 41, 26, 6))
    return ''.join(out)


def directions():
    p = page('同一条 STORE 指令，哪组线换了方向？',
             '取指时，主存把指令送进 CPU。执行时，CPU 用同一组数据线把 R 里的 8 送回主存。',
             '取指读地址 3，主存送出 0100 00010110。执行写地址 22，CPU 送出 0000 00001000。')
    for i, (addr, bits) in enumerate(((PC, INSTR), (TARGET, DATA))):
        d = i*322
        p.append(step(193+d, i+1, '取指，读出第 3 格的指令' if not i else '执行，把 8 写进第 22 格'))
        cpu = ('PC 给出 3', 'IR 收下指令') if not i else ('IR 低 8 位给出 22', '高 4 位补 0')
        mem = ('第 3 格', '送出指令') if not i else ('第 22 格', '收下 8')
        p.extend([device(54, 337+d, 375, 218, 'cpu', 'CPU', *cpu),
                  device(1243, 337+d, 375, 218, 'memory', '主存', *mem)])
        for y, name, value, color in [(259, '地址总线（8 根）', f'{addr >> 4:04b} {addr & 15:04b}', PURPLE),
                                      (325, '控制总线（2 根）', f'读 = {1-i}　　 写 = {i}', ORANGE)]:
            p.extend([label(478, y+d, name, 25, color, True, 'start'),
                      label(916, y+d, value, 26, NAVY, True, mono=True)
                      + label(1048, y+d, f'（{addr}）', 26, NAVY, True) if color == PURPLE
                      else label(959, y+d, value, 26, NAVY, True),
                      arrow(f'M429 {y+17+d}H1241', color)])
        p.extend([label(478, 398+d, '数据总线（12 根）', 25, BLUE_TEXT, True, 'start'),
                  word(959, 389+d, bits),
                  arrow(f'M1243 {426+d}H431' if not i else f'M429 {426+d}H1241')])
    p.append(divide(468))
    return finish(p, '两拍的地址和读写信号都由 CPU 发出。只有 12 根数据线换了方向，先传指令，再传数据。')


def switch(x, y, closed, left):
    # The hinge is always on the driver's side.
    end = x + (96 if left else -96)
    color = BLUE if closed else MUTED
    path = f'M{x} {y}L{end} {y if closed else y-43}'
    return (wire(path, color, 3.5)
            + ''.join(f'  <circle cx="{u}" cy="{y}" r="6.5" fill="white" stroke="{color}" stroke-width="3"/>\n'
                      for u in (x, end))
            + label((x+end)/2, y+52, '接通' if closed else '断开', 25, color, True))


def turnaround():
    p = page('输出 0 和断开输出有什么区别？',
             '从左往右看第 2 根数据线。CPU 这头始终接着 0，只有开关接通时，这个 0 才会把线拉低。',
             '用开关表示三态缓冲器。主存先送 1，两端短暂断开，随后 CPU 送 0。断开的一端处于高阻态。')
    p.extend([label(54, 202, '取指', 27, BLUE_TEXT, True, 'start'), word(395, 193, INSTR, True),
              label(860, 202, '执行', 27, BLUE_TEXT, True, 'start'), word(1201, 193, DATA, True)])
    for x, s in [(155,'传送阶段'), (440,'CPU 输出端'), (785,'第 2 根数据线'), (1130,'主存输出端'), (1470,'谁收下数据？')]:
        p.append(label(x, 284, s, 28, NAVY, True))
    rows = [('取指', '主存送出 1', '1', 'IR 收下指令'),
            ('换向间隙', '两端都不输出', None, '谁也不收'),
            ('执行', 'CPU 送出 0', None, '第 22 格收下 8')]
    for i, (phase, state, source, result) in enumerate(rows):
        y = 365+i*161
        cpu, mem = i == 2, i == 0
        color = BLUE if i != 1 else MUTED
        p.extend([label(155, y+11, phase, 30, NAVY, True),
                  panel(290,y-31,76,62,fill=BLUE_BG,stroke=BLUE_BORDER,rx=12),
                  label(328,y+11,'0',32,BLUE_TEXT,True,mono=True),
                  wire(f'M366 {y}H432', BLUE, 3),
                  switch(432, y, cpu, True), switch(1138, y, mem, False),
                  label(785,y-21,state,27,color,True), label(1470,y+10,result,26),
                  wire(f'M1145 {y}H1204', GREEN if mem else MUTED, 3),
                  panel(1204,y-31,76,62,fill=GREEN_BG if mem else WHITE,
                        stroke=GREEN_BORDER if mem else BLUE_DIV,rx=12),
                  label(1242,y+11,source or '—',32,GREEN if mem else MUTED,True)])
        p.append(wire(f'M535 {y}H1035', color, 3))
        if i != 1:
            p.append(arrow(f'M755 {y}H815' if cpu else f'M815 {y}H755'))
        if i < 2:
            p.append(divide(y+89))
    p.append(label(54, 782, '图中用开关表示三态缓冲器。“—”表示主存输出开关已断开，开关里面的值不影响数据线。', 23, MUTED, False, 'start'))
    return finish(p, '输出 0 仍在用线。换向时，先让原来的输出端进入高阻态，再接通另一端，中间不用多按一次时钟。')


def gate(x, y):
    # Two input pins at y ± 20, output at x + 90.
    return (f'  <path d="M{x} {y-40}h50a40 40 0 0 1 0 80h-50Z" fill="white" '
            f'stroke="{ORANGE}" stroke-width="2.6"/>\n'
            + label(x+38, y+9, '与', 25, ORANGE_TEXT, True))


def node(x, y, color):
    return f'  <circle cx="{x}" cy="{y}" r="5" fill="{color}"/>\n'


def decode():
    p = page('写同一个 8，谁来收？',
             '写信号分成两路，分别送到两个与门。地址译码器选中了谁，谁的与门才能把写信号送过去。',
             '选中 240 和写信号相与，控制灯的写使能。选中 240 取反后选中主存，分别与写、读信号相与，控制写使能 W 和输出开关。')
    p.extend([label(155, 228, '8 根地址线', 27, PURPLE, True),
              arrow('M55 251H260', PURPLE),
              panel(262,184,272,134,fill=PURPLE_BG,stroke=PURPLE),
              label(398,242,'地址译码器',32,PURPLE,True), label(398,286,'地址是 240 吗？'),
              wire('M534 251H1024', PURPLE,2.8), node(615,251,PURPLE),
              label(843,230,'选中 240',27,PURPLE,True),
              device(1252,271,366,116,'lamps','灯的接口','地址 240'),
              wire('M615 251V461H688',PURPLE,2.8),
              '<path d="M688 422L756 461L688 500Z" stroke="#0B2855" fill="white" stroke-width="2.6"/>\n',
              '<circle cx="764" cy="461" r="8" stroke="#0B2855" fill="white" stroke-width="2.6"/>\n',
              label(724,540,'取反',25,NAVY,True),
              wire('M772 461H918',GREEN,2.8), node(918,461,GREEN),
              label(843,442,'选中主存',25,GREEN,True),
              wire('M918 461V400H1024M918 461V522H1024',GREEN,2.8),
              device(1252,461,366,214,'memory','主存','地址 0 到 239','地址 241 到 255'),
              label(840,335,'写',27,ORANGE_TEXT,True),
              wire('M872 326H966',ORANGE,2.8), node(966,326,ORANGE),
              arrow('M966 326V291H1022',ORANGE), arrow('M966 326V360H1022',ORANGE),
              label(840,571,'读',27,ORANGE_TEXT,True), arrow('M872 562H1022',ORANGE)])
    for cy, out in [(271,'写使能'), (380,'写使能 W'), (542,'输出开关')]:
        p.extend([gate(1024,cy), arrow(f'M1114 {cy}H1250', ORANGE),
                  label(1181, cy-15, out, 23, ORANGE_TEXT, True)])
    p.extend([label(54,410,'把地址拨到 240',28,BLUE_TEXT,True,'start'),
              label(54,456,'写信号为 0，两个写使能都是 0。',25,NAVY,False,'start'),
              label(54,498,'写信号为 1，只有灯的写使能变成 1。',25,NAVY,False,'start'), divide(605)])
    for i, addr in enumerate((TARGET,LAMPS)):
        x = 54+i*800
        lamp = int(addr == LAMPS)
        fg, bg = (PURPLE, PURPLE_BG) if lamp else (GREEN, GREEN_BG)
        p.extend([panel(x,641,764,128,fill=bg,stroke=fg,sw=1.6),
                  label(x+27,691,f'写地址 {addr}',29,fg,True,'start'),
                  label(x+27,738,f'{addr:08b}',26,NAVY,False,'start',True),
                  wire(f'M{x+214} 663V747',fg,1.3),
                  label(x+241,691,f'选中灯 = {lamp}　　 选中主存 = {1-lamp}',25,NAVY,False,'start'),
                  label(x+241,738,'灯的接口收下 8' if lamp else '主存第 22 格收下 8',27,fg,True,'start')])
    return finish(p, '只有地址是 240、写信号也是 1，灯的接口才在上升沿收下数据。这时主存的写使能为 0。')


def arbitration():
    p = page('两个部件都想发地址，谁先用总线？',
             '总线空着，双方同时请求，先让 CPU 取指。执行加法时，CPU 用不着总线，搬运部件就能接着用。',
             f'CPU 先从地址 {ADD_ADDR} 取回加法指令。CPU 执行加法时，搬运部件发出地址 {TARGET} 和写信号。两次都是主存响应。')
    for i in range(2):
        d = 323*i
        p.extend([step(191+d, i+1, 'CPU 取加法指令，搬运部件等着' if not i else 'CPU 做加法，搬运部件写主存'),
                  panel(54,218+d,220,232,stroke=ORANGE,fill=ORANGE_BG),
                  label(164,314+d,'仲裁电路',31,ORANGE_TEXT,True),
                  label(164,362+d,'交给 CPU' if not i else '交给搬运部件',25)])
        for j, (kind, name) in enumerate((('cpu','CPU'),('mover','搬运部件'))):
            y = 271+d+j*126
            granted = i == j
            request = int(j == 1 or i == 0)
            action = (('发地址和读信号', '等待允许'), ('执行加法', '发地址和写信号'))[i][j]
            p.extend([device(491,y,333,106,kind,name,action),
                      arrow(f'M491 {y-13}H276',NAVY),
                      label(382,y-26,f'请求 = {request}',23,NAVY,True),
                      arrow(f'M274 {y+32}H489',ORANGE),
                      label(382,y+21,f'允许 = {int(granted)}',23,ORANGE_TEXT,True)])
        # Only the granted initiator drives the two buses. Control bypasses the decoder.
        y = 271+d+i*126
        addr = TARGET if i else ADD_ADDR
        p.extend([label(891,y-29,f'地址 {addr}',24,PURPLE,True),
                  arrow(f'M824 {y-15}H956',PURPLE),
                  panel(958,y-44,174,58,stroke=PURPLE,fill=PURPLE_BG,rx=14),
                  label(1045,y-6,'地址译码器',25,PURPLE,True),
                  label(1177,y-28,'选中',23,GREEN,True),
                  wire(f'M1132 {y-15}H1222',GREEN,2.8),
                  arrow(f'M824 {y+25}H1220',ORANGE),
                  label(891,y+14,'写 = 1' if i else '读 = 1',24,ORANGE_TEXT,True),
                  gate(1222,y+5), arrow(f'M1312 {y+5}H1350',ORANGE),
                  panel(1352,y-53,266,106,stroke=GREEN_BORDER,fill=GREEN_BG),
                  label(1485,y-9,'主存',30,GREEN,True),
                  label(1485,y+31,f'第 {addr} 格收下数据' if i else f'第 {addr} 格送出指令',25),
                  label(875, (y-117 if i else y+135),
                        '两个加数都在 CPU 里，CPU 可以撤回请求。' if i else
                        '主存把 ADD 指令送给 CPU，CPU 的数据输出开关断开。',25,NAVY,False,'start')])
    p.append(divide(466))
    return finish(p, '仲裁电路决定谁发地址。地址发出后，译码器才知道该选中哪个部件。两次传送都选中了主存。')


def priority(cpu, mover):
    """Combinational inputs to the register, in CPU / mover order."""
    return cpu, (1 - cpu) & mover


def priority_table():
    # D is the candidate pair. The current grants Q also depend on LOAD.
    p = [label(1060, 201, '两根请求线的四种组合', 30, NAVY, True, 'start'),
         panel(1060, 235, 558, 336, stroke=BLUE_DIV, rx=16),
         label(1199, 275, '请求', 28, BLUE_TEXT, True),
         label(1478, 275, '寄存器入口 D', 28, ORANGE_TEXT, True),
         panel(1062, 515, 554, 54, fill=BLUE_BG, stroke='none', rx=13),
         wire('M1339 235V571M1060 292H1618M1060 346H1618', BLUE_DIV, 1.8)]
    xs = (1120, 1259, 1399, 1538)
    for x, name in zip(xs, ('CPU', '搬运部件') * 2):
        p.append(label(x, 329, name, 24, NAVY, True))
    for i in range(4):
        cpu, mover = divmod(i, 2)
        if i:
            p.append(wire(f'M1060 {346+56*i}H1618', BLUE_DIV, 1.3))
        for j, value in enumerate((cpu, mover, *priority(cpu, mover))):
            color = (BLUE_TEXT if j < 2 else ORANGE_TEXT) if i == 3 else NAVY
            p.append(label(xs[j], 384+56*i, str(value), 28, color, i == 3, mono=True))
    return ''.join(p)


def priority_circuit():
    p = page('仲裁电路怎样记住谁在用总线？',
             '高位管 CPU，低位管搬运部件。写使能为 1 时，原时钟的下降沿一到，寄存器就记下入口的两位。',
             'CPU 请求接高位，取反后与搬运部件请求相与，接低位。时钟取反后接寄存器。写使能为 0 时，允许线保持原值。')
    p.extend([label(54, 201, '双方同时请求，第一个下降沿过后谁能发地址？', 30, NAVY, True, 'start'),
              wire('M1024 177V589', BLUE_BORDER, 1.5, dash='8 8'), priority_table()])
    for y, name in ((296, 'CPU 请求'), (478, '搬运部件请求')):
        p.extend([panel(54, y-39, 208, 78, fill=BLUE_BG, stroke=BLUE_BORDER),
                  label(158, y+10, name, 28, BLUE_TEXT, True),
                  label(293, y-14, '1', 27, BLUE_TEXT, True, mono=True)])
    # The NOT gate feeds only the top pin of the AND gate.
    p.extend([arrow('M262 296H664', BLUE), node(329, 296, BLUE),
              wire('M329 296V399H368', BLUE, 2.8),
              f'<path d="M368 361L434 399L368 437Z" stroke="{NAVY}" fill="white" stroke-width="2.6"/>\n',
              f'<circle cx="442" cy="399" r="8" stroke="{NAVY}" fill="white" stroke-width="2.6"/>\n',
              label(402, 351, '非', 26, NAVY, True),
              wire('M450 399H479V438H511', ORANGE, 2.8), label(466, 383, '0', 27, ORANGE_TEXT, True, mono=True),
              wire('M262 478H511', BLUE, 2.8), gate(511, 458),
              arrow('M601 458H664', ORANGE), label(632, 442, '0', 27, ORANGE_TEXT, True, mono=True)])

    # The two output bits control the two initiators, not the memory's data driver.
    p.extend([panel(666, 235, 180, 279, fill=GREEN_BG, stroke=GREEN_BORDER),
              label(756, 367, '2 位寄存器', 29, GREEN, True),
              label(756, 410, '记下 10', 27),
              wire('M705 514L716 498L727 514', NAVY, 2.3),
              label(480,563,'时钟',24,NAVY,True), wire('M523 555H558',NAVY,2.8),
              f'<path d="M558 527L606 555L558 583Z" stroke="{NAVY}" fill="white" stroke-width="2.6"/>\n',
              f'<circle cx="614" cy="555" r="8" stroke="{NAVY}" fill="white" stroke-width="2.6"/>\n',
              arrow('M622 555H716V516',NAVY), label(669,587,'取反',23,NAVY,True),
              arrow('M805 550V516', ORANGE), label(860, 581, '写使能 = 1', 24, ORANGE_TEXT, True)])
    for y, bit, name in ((296, '1', '允许 CPU'), (458, '0', '允许搬运部件')):
        p.extend([label(689, y+9, 'D', 24, GREEN, True), label(822, y+9, 'Q', 24, GREEN, True),
                  arrow(f'M846 {y}H999', ORANGE), label(930, y-17, name, 23, ORANGE_TEXT, True),
                  label(923, y+37, bit, 27, ORANGE_TEXT, True, mono=True)])
    p.append(divide(612))
    grants = (0, 0)
    for i, (title, cpu, mover, load) in enumerate([
            ('CPU 取加法指令', 1, 1, 1),
            ('搬运部件准备数据', 0, 1, 1),
            ('CPU 等搬运部件写完', 1, 1, 0),
            ('CPU 取下一条指令', 1, 0, 1)]):
        x = 54 + i*400
        inputs = priority(cpu, mover)
        if load:
            grants = inputs
        fg, bg = (BLUE_TEXT, BLUE_BG) if load else (GREEN, GREEN_BG)
        p.extend([panel(x, 644, 364, 131, fill=bg, stroke=fg, sw=1.6),
                  label(x+182, 691, title, 28, fg, True),
                  label(x+182, 744, f'入口 {inputs[0]}{inputs[1]}　写使能 {load}　出口 {grants[0]}{grants[1]}', 25)])
        if i < 3:
            p.append(arrow(f'M{x+364} 710h34'))
    return finish(p, '第三个下降沿，CPU 又要取指。写使能为 0，出口保持 01，搬运部件仍能把数写进第 22 格。')


TARGETS = [('取指和执行时的三组总线', directions), ('数据线换向与高阻态', turnaround),
           ('地址译码怎样选中主存或灯', decode), ('总线仲裁与地址译码', arbitration),
           ('仲裁电路怎样决定谁先用总线', priority_circuit)]


def main():
    for name, build in TARGETS:
        (HERE / f'{name}.svg').write_text(build(), encoding='utf-8')


if __name__ == '__main__':
    main()
