"""af3-sublattices.svg — 图02：一个格分叉成 p+1 个指标 p 的子格（p=2）
断言：Λ = Z + Zz 的指标 2 子格恰有 3 个，形状各不相同但面积都是原格 2 倍：
      <1, 2z>（高瘦）, <z, 2>（右移）, <z+1, 2>（右移更多）。
      灰点 = 原格，橙点 = 子格，框 = 子格的基本平行四边形。
数据性质：精确（全部闭式算出；z = 0.5 + i 取定）。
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
GREY, INK = '#c3c8ce', '#33363b'

OUT = '/home/camus/work/quill/source/images/automorphic/af3-sublattices.svg'

z = 0.5 + 1.0j
P = 2

# 四个面板共用同一坐标窗口：等比例、同尺度，面积差别看得出来
XL, YL = (-0.7, 4.0), (-0.7, 2.6)

def grid(b1, b2):
    pts = np.array([i * b1 + j * b2 for i in range(-6, 7) for j in range(-5, 6)])
    keep = ((pts.real > XL[0] - 0.35) & (pts.real < XL[1] + 0.35) &
            (pts.imag > YL[0] - 0.35) & (pts.imag < YL[1] + 0.35))
    return pts[keep]

grey = grid(1.0 + 0j, z)

panels = [
    (1.0 + 0j, z,     u'原格 $\\Lambda=\\mathbb{Z}+\\mathbb{Z}z$', 1, BLUE),
    (1.0 + 0j, P * z, u'$\\Lambda_{\\infty}=\\mathbb{Z}+2\\mathbb{Z}z$', 2, ORANGE),
    (z,       P + 0j, u'$\\Lambda_{0}=\\mathbb{Z}z+2\\mathbb{Z}$', 2, ORANGE),
    (z + 1,   P + 0j, u'$\\Lambda_{1}=\\mathbb{Z}(z+1)+2\\mathbb{Z}$', 2, ORANGE),
]

fig, axes = plt.subplots(1, 4, figsize=(15.0, 3.7))
fig.subplots_adjust(left=0.012, right=0.988, top=0.755, bottom=0.135, wspace=0.05)

for ax, (b1, b2, label, area, color) in zip(axes, panels):
    ax.set_xlim(*XL); ax.set_ylim(*YL)
    ax.set_aspect('equal'); ax.axis('off')

    ax.scatter(grey.real, grey.imag, s=10, color=GREY, zorder=1)

    if area == 2:
        sub = grid(b1, b2)
        ax.scatter(sub.real, sub.imag, s=24, color=ORANGE, zorder=4)

    quad = [0, b1, b1 + b2, b2, 0]
    ax.plot([v.real for v in quad], [v.imag for v in quad],
            color=color, lw=2.0, zorder=3)

    ax.set_title(label + u'\n' + u'面积 $%d$' % area, fontsize=9.6,
                 fontproperties=FP, color=color, pad=7, linespacing=1.4)

# 原格面板的基向量标注
ax0 = axes[0]
ax0.scatter([0], [0], s=58, color=BLUE, zorder=6)
ax0.annotate(u'$0$', (0, 0), textcoords='offset points', xytext=(8, -16),
             fontsize=10, color=BLUE)
ax0.annotate(u'$1$', (1, 0), textcoords='offset points', xytext=(-4, -16),
             fontsize=10, color=BLUE)
ax0.annotate(u'$z$', (z.real, z.imag), textcoords='offset points',
             xytext=(9, 3), fontsize=10, color=BLUE)

# 面板 0 与 1 之间的分隔：一条竖线 + 一个"分叉"标签
sep = (axes[0].get_position().x1 + axes[1].get_position().x0) / 2
fig.add_artist(plt.Line2D([sep, sep], [0.16, 0.72], transform=fig.transFigure,
                          color=GREY, lw=0.9, ls=(0, (4, 4))))
fig.text(sep, 0.755, u'指标 $p$\n分叉', ha='center', va='bottom',
         fontsize=9, color=ORANGE, fontproperties=FP, linespacing=1.3)

fig.text(0.5, 0.955,
         u'一个格分叉成 $p+1$ 个指标 $p$ 的子格（图示 $p=2$，共 $3$ 个）',
         ha='center', fontsize=13, color=INK, fontproperties=FP)
fig.text(0.5, 0.028,
         u'灰点：原格 $\\Lambda$。橙点：子格。框：基本平行四边形——三者形状各异，'
         u'面积都是原格的 $p=2$ 倍。四个面板共用同一坐标尺度。    数据：精确',
         ha='center', fontsize=8.5, color=INK, fontproperties=FP)

fig.savefig(OUT, format='svg', bbox_inches='tight', pad_inches=0.14,
            metadata={'Date': None})

for b1, b2, _, _, _ in panels:
    det = abs(b1.real * b2.imag - b1.imag * b2.real)
    print(f'area = {det:.3f}')
print(f'wrote {OUT}')

import cairosvg
cairosvg.svg2png(url=OUT, write_to='/tmp/af3-sublattices.png',
                 output_width=1800, background_color='white')
