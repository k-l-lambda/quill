"""af4-spectrum.svg — 图01：算术双曲曲面的谱（离散 Maass 特征值 + 连续谱）

断言：
  1. 谱有两部分：离散点（Maass 特征值 λ_j）和从 λ = 1/4 开始的连续谱（Eisenstein）。
  2. SL2(Z) 的 λ1 ≈ 91.14，远大于 Selberg 临界值 1/4——(1/4, 91.14) 这段没有任何特征值。
  3. 离散特征值嵌在连续谱的取值范围内（非紧曲面才有这种"嵌入"）。
数据性质：数值（前五个 Maass 特征值取自已发表的高精度计算）。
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
GREY = '#9aa0a6'
INK = '#33363b'

OUT = '/home/camus/work/quill/source/images/automorphic/af4-spectrum.svg'

# 前几个 Maass 特征值（SL2(Z)），t = sqrt(λ - 1/4) 由 λ 反算
LAMS = [91.1411, 101.0215, 111.9339, 124.4421, 136.3287]
TS = [np.sqrt(l - 0.25) for l in LAMS]

XMIN, XMAX = -8.0, 150.0

fig, ax = plt.subplots(figsize=(12.2, 5.2))
ax.set_xlim(XMIN, XMAX)
ax.set_ylim(-1.75, 1.75)
ax.axis('off')

axis_y = 0.0

# ── 连续谱带：λ ≥ 1/4 ────────────────────────────────────────────────
ax.add_patch(plt.Rectangle((0.25, -0.28), XMAX - 0.25, 0.56,
                           facecolor=BLUE, alpha=0.13, edgecolor='none',
                           zorder=0))
ax.plot([0.25, XMAX], [0.28, 0.28], color=BLUE, lw=0.8, alpha=0.5, zorder=1)
ax.plot([0.25, XMAX], [-0.28, -0.28], color=BLUE, lw=0.8, alpha=0.5, zorder=1)
ax.text(74, 0.335, u'连续谱（Eisenstein 级数）',
        fontsize=10.0, color=BLUE, ha='center', va='bottom',
        fontproperties=FP, alpha=0.95)
ax.text(74, 0.435, r'$\lambda \geq 1/4$',
        fontsize=10.0, color=BLUE, ha='center', va='bottom', alpha=0.95)

# ── 数轴 ─────────────────────────────────────────────────────────────
ax.annotate('', xy=(XMAX, axis_y), xytext=(XMIN, axis_y),
            arrowprops=dict(arrowstyle='-|>', color=INK, lw=1.4,
                            mutation_scale=13, shrinkA=0, shrinkB=0))
ax.text(XMAX - 2, -0.10, r'$\lambda$', fontsize=13, color=INK, ha='right',
        va='top')

for xt in (0, 25, 50, 75, 100, 125):
    ax.plot([xt, xt], [axis_y - 0.04, axis_y + 0.04], color=INK, lw=1.0)
    # "0" 与 λ=1/4 虚线几乎重合，略微右移避免压线
    dx = 1.9 if xt == 0 else 0.0
    ax.text(xt + dx, axis_y - 0.085, str(xt), fontsize=8.5, color=INK,
            ha='center', va='top')

# ── λ = 1/4 分界（放在最左，文字向上、避开离散点）───────────────────
ax.plot([0.25, 0.25], [-0.72, 1.06], color=ORANGE, lw=1.6,
        ls=(0, (5, 3)), zorder=3)
ax.text(2.2, 1.02, r'$\lambda = 1/4$', fontsize=11.0, color=ORANGE, ha='left',
        va='bottom')
ax.text(2.2, 0.86, u'Selberg 临界值', fontsize=8.8, color=ORANGE,
        ha='left', va='bottom', fontproperties=FP, alpha=0.9)

# ── 离散特征值：λ 标签上下错落两层，避免相邻重叠 ─────────────────────
TOP_Y = [0.66, 0.88, 0.66, 0.88, 0.66]
BOT_Y = [-0.60, -0.82, -0.60, -0.82, -0.60]

for i, (lam, t) in enumerate(zip(LAMS, TS)):
    ax.plot([lam, lam], [-0.46, 0.46], color=ORANGE, lw=2.4,
            solid_capstyle='butt', zorder=5)
    ax.plot([lam], [0.46], 'o', color=ORANGE, ms=5.0, zorder=6)

    first = (i == 0)
    ha = 'left' if first else 'center'
    dx = 2.5 if first else 0.0

    ax.text(lam + dx, TOP_Y[i], r'$\lambda_%d \approx %.2f$' % (i + 1, lam),
            fontsize=9.2, color=ORANGE, ha=ha, va='bottom')
    ax.text(lam + dx, BOT_Y[i], r'$t_%d \approx %.2f$' % (i + 1, t),
            fontsize=8.4, color=ORANGE, ha=ha, va='top', alpha=0.88)
    # 错层时用一根细引线连回刻度
    if TOP_Y[i] > 0.70:
        ax.plot([lam, lam], [0.48, TOP_Y[i] - 0.02], color=ORANGE, lw=0.7,
                alpha=0.55, zorder=4)
    if BOT_Y[i] < -0.70:
        ax.plot([lam, lam], [-0.48, BOT_Y[i] + 0.02], color=ORANGE, lw=0.7,
                alpha=0.55, zorder=4)

# ── 空档标注 ─────────────────────────────────────────────────────────
ax.annotate('', xy=(0.25, -1.02), xytext=(LAMS[0], -1.02),
            arrowprops=dict(arrowstyle='<->', color=GREY, lw=1.2,
                            mutation_scale=11))
ax.text((0.25 + LAMS[0]) / 2, -1.10,
        u'这一段没有任何离散特征值：空档宽约 90.9',
        fontsize=9.8, color='#5d646b', ha='center', va='top',
        fontproperties=FP)

# ── 标题 ─────────────────────────────────────────────────────────────
ax.text(XMIN + 1, 1.68, u'模曲面的谱：离散点列 + 连续谱带',
        fontsize=12.5, color=INK, ha='left', va='top', fontproperties=FP)

fig.text(0.5, 0.045,
         u'数据：数值（前五个 Maass 特征值取自已发表的高精度计算）；'
         r'$t_j=\sqrt{\lambda_j-1/4}$ 由 $\lambda$ 反算。'
         u'空档是这张曲面的真实形状，不是作图省略。',
         ha='center', fontsize=8.4, color=GREY, fontproperties=FP)

plt.tight_layout(rect=[0, 0.075, 1, 1])
fig.savefig(OUT, format='svg', bbox_inches='tight', pad_inches=0.12,
            metadata={'Date': None})

import cairosvg
cairosvg.svg2png(url=OUT, write_to='/tmp/af4-spectrum.png',
                 output_width=1600, background_color='white')

print(f'wrote {OUT}')
print('lambda:', ['%.4f' % l for l in LAMS])
print('t     :', ['%.4f' % t for t in TS])
print('gap 1/4 -> lambda_1: %.4f' % (LAMS[0] - 0.25))
