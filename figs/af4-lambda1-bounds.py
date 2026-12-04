"""af4-lambda1-bounds.svg — 图03：λ1 下界的历史推进

断言：
  Selberg 1956 给出 λ1 ≥ 3/16 = 0.1875；
  Kim–Sarnak 2003 推进到 λ1 ≥ 975/4096 ≈ 0.2380；
  Selberg 猜想的目标是 λ1 ≥ 1/4 = 0.2500（未完全证明）。
  注意：这些界是对一般算术双曲曲面的；对 SL2(Z) 本身，λ1 ≈ 91.14 已被证明，
  远好于这里的任何界（这一点由图 01 承担，本图只讲一般曲面上的历史）。
数据性质：精确（数值来自文献）。
"""
import numpy as np
import matplotlib
matplotlib.rcParams['svg.fonttype'] = 'path'
matplotlib.rcParams['axes.unicode_minus'] = False
import matplotlib.pyplot as plt
from matplotlib.font_manager import FontProperties

FP = FontProperties(fname='/tmp/af-fonts/NotoSansSC-Regular.otf')
BLUE = '#2f6db5'
ORANGE = '#e08a1e'
GREEN = '#3a9e6e'
GREY = '#9aa0a6'
INK = '#33363b'

OUT = '/home/camus/work/quill/source/images/automorphic/af4-lambda1-bounds.svg'

X0, X1 = 0.154, 0.264
axis_y = 0.0

# (值, 数值标签, 作者年份, 颜色, 标签高度, 水平对齐, 水平偏移)
MARKS = [
    (3 / 16,     r'$3/16 = 0.1875$',      u'Selberg, 1956',      ORANGE, 0.98, 'center', 0.000),
    (975 / 4096, r'$975/4096 \approx 0.2380$', u'Kim–Sarnak, 2003', GREEN, 1.30, 'center', 0.000),
    (0.25,       r'$1/4 = 0.2500$',       u'Selberg 猜想（未证明）', BLUE, 0.62, 'left', 0.0022),
]

fig, ax = plt.subplots(figsize=(12.0, 4.6))
ax.set_xlim(X0 - 0.003, X1 + 0.003)
ax.set_ylim(-1.30, 1.95)
ax.axis('off')

# ── 数轴 ─────────────────────────────────────────────────────────────
ax.annotate('', xy=(X1, axis_y), xytext=(X0, axis_y),
            arrowprops=dict(arrowstyle='-|>', color=INK, lw=1.4,
                            mutation_scale=13, shrinkA=0, shrinkB=0))
ax.text(X1 + 0.0006, axis_y, r'$\lambda_1$', fontsize=12.5, color=INK,
        ha='left', va='center', fontproperties=FP)

for xt in (0.16, 0.18, 0.20, 0.22, 0.24, 0.26):
    ax.plot([xt, xt], [axis_y - 0.040, axis_y + 0.040], color=INK, lw=1.0)
    ax.text(xt, axis_y - 0.070, u'%.2f' % xt, fontsize=8.6, color=INK,
            ha='center', va='top')

# ── 已证明区间底色 ───────────────────────────────────────────────────
ax.add_patch(plt.Rectangle((X0, -0.145), 975 / 4096 - X0, 0.29,
                           facecolor=GREEN, alpha=0.12, edgecolor='none',
                           zorder=0))
ax.text((X0 + 975 / 4096) / 2, -0.215, u'已被证明的区间',
        fontsize=8.8, color=GREEN, ha='center', va='top',
        fontproperties=FP, alpha=0.95)

# ── 三个标记 ─────────────────────────────────────────────────────────
for val, num, who, col, h, ha, dx in MARKS:
    ls = (0, (5, 3)) if col is BLUE else 'solid'
    ax.plot([val, val], [-0.30, h * 0.66], color=col, lw=1.9, ls=ls, zorder=3)
    ax.plot([val], [h * 0.66], 'o', color=col, ms=7.0, zorder=4)
    ax.text(val + dx, h * 0.74, num, fontsize=9.6, color=col, ha=ha,
            va='bottom', fontproperties=FP)
    ax.text(val + dx, h * 0.74 + 0.105, who, fontsize=8.7, color=col,
            ha=ha, va='bottom', fontproperties=FP, alpha=0.92)

# ── 推进箭头 ─────────────────────────────────────────────────────────
ax.annotate('', xy=(975 / 4096 - 0.0015, 0.52), xytext=(3 / 16 + 0.0015, 0.52),
            arrowprops=dict(arrowstyle='-|>', color=GREY, lw=1.3,
                            mutation_scale=12,
                            connectionstyle='arc3,rad=-0.30'))
ax.text(0.2128, 0.395, u'推进 47 年', fontsize=8.8, color='#5d646b',
        ha='center', va='top', fontproperties=FP)

# ── 易忽略的说明：一般曲面 vs 本曲面 ─────────────────────────────────
ax.text(X0 + 0.002, -0.62,
        u'注意：这三条界针对一般算术双曲曲面。',
        fontsize=8.6, color='#5d646b', ha='left', va='top',
        fontproperties=FP)
ax.text(X0 + 0.002, -0.76,
        r'对 $\mathrm{SL}_{2}(\mathbb{Z})$ 本身，$\lambda_1 \approx 91.14$ 已被证明，远好于这三条界（见前图）。',
        fontsize=8.6, color='#5d646b', ha='left', va='top', fontproperties=FP)

# ── 标题 ─────────────────────────────────────────────────────────────
ax.text(X0 - 0.003, 1.88,
        r'$\lambda_1$ 的下界：从 $3/16$ 到猜想的 $1/4$',
        fontsize=12.8, color=INK, ha='left', va='top', fontproperties=FP)

fig.text(0.5, 0.045,
         u'数据：精确（数值来自文献）。',
         ha='center', fontsize=8.4, color=GREY, fontproperties=FP)

plt.tight_layout(rect=[0, 0.075, 1, 1])
fig.savefig(OUT, format='svg', bbox_inches='tight', pad_inches=0.12,
            metadata={'Date': None})

import cairosvg
cairosvg.svg2png(url=OUT, write_to='/tmp/af4-lambda1-bounds.png',
                 output_width=1600, background_color='white')

print(f'wrote {OUT}')
print('3/16        = %.6f' % (3 / 16))
print('975/4096    = %.6f' % (975 / 4096))
print('1/4         = %.6f' % 0.25)
print('gap to 1/4  = %.6f' % (0.25 - 975 / 4096))
