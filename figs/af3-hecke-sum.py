"""af3-hecke-sum.svg — Hecke 算子在做什么：p+1 个子格上的取值求和
断言：T_p f 把 f 在 p+1 个指标 p 子格上的"读数"加起来。
      图示 p=2：原格 f(z) 一项，三个子格各一项，共 p+1 = 3 项相加。
数据性质：子格坐标精确；读数值为示意量级。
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
GREY, INK = '#c3c8ce', '#33363b'

OUT = '/home/camus/work/quill/source/images/automorphic/af3-hecke-sum.svg'

z = 0.5 + 1.0j
P = 2
reads = [0.62, 0.28, 0.41]

panels = [
    (1.0 + 0j, z,       u'原格 $\\Lambda$',                       BLUE,   '#a8bfd8'),
    (1.0 + 0j, P * z,   u'$\\mathbb{Z}+2\\mathbb{Z}z$',            ORANGE, '#e6b06a'),
    (z,        P + 0j,  u'$\\mathbb{Z}z+2\\mathbb{Z}$',            ORANGE, '#e6b06a'),
    (z + 1,    P + 0j,  u'$\\mathbb{Z}(z+1)+2\\mathbb{Z}$',        ORANGE, '#e6b06a'),
]

fig, axes = plt.subplots(1, 4, figsize=(13.6, 4.35))
fig.subplots_adjust(left=0.02, right=0.98, top=0.745, bottom=0.245, wspace=0.10)

# 所有面板共用窗口（等比例、同尺度）
XL, YL = (-0.30, 3.90), (-0.55, 2.40)

def grid(b1, b2, rng):
    pts = [i * b1 + j * b2 for i in range(*rng) for j in range(*rng)]
    pts = np.array(pts)
    keep = ((pts.real >= XL[0]) & (pts.real <= XL[1]) &
            (pts.imag >= YL[0]) & (pts.imag <= YL[1]))
    return pts[keep]

for ax, (b1, b2, title, color, dotc) in zip(axes, panels):
    ax.set_xlim(*XL)
    ax.set_ylim(*YL)
    ax.set_aspect('equal')
    ax.axis('off')

    pts = grid(b1, b2, (-2, 5))
    ax.scatter(pts.real, pts.imag, s=15, color=dotc, zorder=2, linewidths=0)

    q = [0, b1, b1 + b2, b2, 0]
    ax.plot([v.real for v in q], [v.imag for v in q],
            color=color, lw=2.0, zorder=3)

    ax.set_title(title, fontsize=10.2, fontproperties=FP, color=color, pad=8)

# 左侧加号，右侧等号——用 figure 坐标
ax0, ax1 = axes[0].get_position(), axes[1].get_position()
yline = ax0.y0 + 0.42 * (ax0.y1 - ax0.y0)
fig.text((ax0.x1 + ax1.x0) / 2, yline, u'+', fontsize=24, color=GREY,
         ha='center', va='center')

# 读数标注
for ax, rd in zip(axes[1:], reads):
    p = ax.get_position()
    fig.text((p.x0 + p.x1) / 2, p.y0 - 0.075, u'读数 $%.2f$' % rd,
             fontsize=9.8, color=ORANGE, ha='center', va='top',
             fontproperties=FP)

p0 = axes[0].get_position()
fig.text((p0.x0 + p0.x1) / 2, p0.y0 - 0.075, u'$f(z)$ 一项',
         fontsize=9.8, color=BLUE, ha='center', va='top',
         fontproperties=FP)

total = sum(reads)
fig.text(0.5, 0.048,
         u'$T_2 f $：以上 $p+1 = 3$ 项相加 $= %.2f$，它必须等于 $\\lambda_2\\cdot f$ ——'
         u'这个"必须"就是 $f$ 是特征函数的含义' % total,
         ha='center', fontsize=11, color=GREEN, fontproperties=FP)

fig.text(0.5, 0.935,
         u'Hecke 算子：把 $f$ 在 $p+1$ 个子格上的读数加起来',
         ha='center', fontsize=13.5, color=INK, fontproperties=FP)

fig.text(0.5, 0.004,
         u'子格坐标精确（$z=0.5+i$，$p=2$），四面板共用同一尺度。读数值为示意量级，不代表某个具体的 $f$。',
         ha='center', fontsize=8.4, color='#9aa0a6', fontproperties=FP)

fig.savefig(OUT, format='svg', bbox_inches='tight', pad_inches=0.14,
            metadata={'Date': None})

print(f'sum = {total:.2f}, wrote {OUT}')

import cairosvg
cairosvg.svg2png(url=OUT, write_to='/tmp/af3-hecke-sum.png',
                 output_width=1750, background_color='white')
