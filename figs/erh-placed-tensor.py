"""erh-placed-tensor.svg — 把指标放在平面上，就成了信息

断言：
  1. 左：若 w 与 z 两个和项共处一点，列标签就是数对 (w,z)，它已经唯一决定 y = w+z。
     于是"把 y 再复制一份到新位置"只是一次局部线性映射，几何值一点不涨。
  2. 右：若 w 与 z 分处两点，一个映射只管行、一个只管列，谁也无法同时动两个和项。
     这时 y = w+z 在原张量的任何一点都读不出来，把它复制到新点就真的要付代价。
  3. 代价的大小由几何决定：把标签从点集 S 复制到 S∪T，增量不超过
     (W(S∪T) − W(S))·log d，其中 W 是凸包半周长。这就是"重数"的来源。
数据性质：矩阵内容精确（0/1 支撑如实画出）；代价只给公式，不给数值。
"""
import numpy as np
import matplotlib
matplotlib.rcParams['svg.fonttype'] = 'path'
matplotlib.rcParams['axes.unicode_minus'] = False
import matplotlib.pyplot as plt
from matplotlib.font_manager import FontProperties
from matplotlib.patches import Rectangle, FancyArrowPatch

FP = FontProperties(fname='/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc')
BLUE = '#2f6db5'
ORANGE = '#e08a1e'
GREEN = '#3a9e6e'
RED = '#c8423b'
INK = '#33363b'
OUT = '/home/camus/work/quill/source/images/erh/erh-placed-tensor.svg'

CW, CH = 0.60, 0.50
MARK = {(0, 0), (1, 1)}          # 非零元：w1z1 与 w2z2


def table(ax, x0, y0, nrows, ncols, cells, row_lab, col_lab, color):
    for j in range(ncols):
        for i in range(nrows):
            on = (i, j) in cells
            ax.add_patch(Rectangle((x0 + j * CW, y0 - (i + 1) * CH), CW, CH,
                                   facecolor=(color if on else 'white'),
                                   alpha=(0.28 if on else 1.0),
                                   edgecolor='#c3c8cf', lw=0.9, zorder=2))
            ax.text(x0 + j * CW + CW / 2, y0 - (i + 1) * CH + CH / 2,
                    '1' if on else '0', ha='center', va='center',
                    fontsize=9.4, zorder=3,
                    color=(color if on else '#bcc1c8'))
    for j, c in enumerate(col_lab):
        ax.text(x0 + j * CW + CW / 2, y0 + 0.07, c, ha='center', va='bottom',
                fontsize=8.8, color=color, zorder=3)
    for i, r in enumerate(row_lab):
        ax.text(x0 - 0.09, y0 - (i + 1) * CH + CH / 2, r,
                ha='right', va='center', fontsize=8.8, color=INK, zorder=3)


fig = plt.figure(figsize=(13.2, 4.6))
gs = fig.add_gridspec(1, 2, width_ratios=[1.0, 1.0], wspace=0.10)

# ── 左：w 与 z 共处一点 ────────────────────────────────────
ax = fig.add_subplot(gs[0, 0])
ax.axis('off')
PAIRS = ['$(w_1,z_1)$', '$(w_1,z_2)$', '$(w_2,z_1)$', '$(w_2,z_2)$']
table(ax, 0.0, 0.0, 2, 4, {(0, 0), (1, 3)},
      ['$i=1$', '$i=2$'], PAIRS, BLUE)
ax.text(-1.15, 0.60, '一个点：列标签是数对 $(w,z)$',
        ha='left', va='bottom', fontsize=10.4, color=INK, fontproperties=FP)
ax.text(2 * CW, 1.34,
        '数对已唯一决定 $y=w+z$；\n在此追加 $y$ 只是一次局部映射',
        ha='center', va='bottom', fontsize=9.0, color=GREEN,
        fontproperties=FP, linespacing=1.75)
ax.text(2 * CW, -2 * CH - 0.34, '代价 $=0$，几何值不变',
        ha='center', va='top', fontsize=11.0, color=GREEN,
        fontproperties=FP, fontweight='bold')
ax.set_xlim(-1.20, 4 * CW + 0.12)
ax.set_ylim(-2 * CH - 0.92, 2.30)

# ── 右：w 与 z 分处两点 ────────────────────────────────────
ax = fig.add_subplot(gs[0, 1])
ax.axis('off')
table(ax, 0.0, 0.0, 2, 2, MARK, ['$i=1$', '$i=2$'],
      ['$w_1$', '$w_2$'], ORANGE)
GAP = 0.66
X2 = 2 * CW + GAP
table(ax, X2, 0.0, 2, 2, MARK, ['$i=1$', '$i=2$'],
      ['$z_1$', '$z_2$'], BLUE)
ax.text(-0.95, 0.60, '两个点：一个映射管行，一个管列',
        ha='left', va='bottom', fontsize=10.4, color=INK, fontproperties=FP)
ax.add_patch(FancyArrowPatch((2 * CW + 0.08, CH * 0.5),
                             (X2 - 0.08, CH * 0.5),
                             arrowstyle='-|>', color=ORANGE, lw=1.4,
                             mutation_scale=13, zorder=6))
ax.text(2 * CW + GAP / 2, CH * 0.5 + 0.07, '各行共用\n同一个行映射',
        ha='center', va='bottom', fontsize=7.8, color=ORANGE,
        fontproperties=FP, linespacing=1.5)
ax.text(X2 / 2 + CW, 1.34,
        '谁也无法同时动 $w$ 与 $z$；\n$y=w+z$ 在此读不出来，要花代价',
        ha='center', va='bottom', fontsize=9.0, color=RED,
        fontproperties=FP, linespacing=1.75)
ax.text(X2 / 2 + CW, -2 * CH - 0.34,
        '代价 $\\leq (W(S\\cup T)-W(S))\\log d$',
        ha='center', va='top', fontsize=11.0, color=RED,
        fontproperties=FP, fontweight='bold')
ax.set_xlim(-1.00, X2 + 2 * CW + 0.12)
ax.set_ylim(-2 * CH - 0.92, 2.30)

fig.savefig(OUT, format='svg', bbox_inches='tight', pad_inches=0.14,
            metadata={'Date': None})

assert len(MARK) == 2 and len(set(PAIRS)) == 4
print('wrote', OUT)
