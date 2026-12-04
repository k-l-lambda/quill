"""fourier-disk.svg — q = e^{2 pi i z} 把竖条卷成圆盘。

断言：宽 1 的竖条卷成挖心圆盘；y -> infinity（尖点）对应 q -> 0；
      在尖点全纯 = 在 q=0 处无负幂次。
数据性质：精确（半径是真实的 |q|；连线只表示对应关系，是示意）。
"""
import matplotlib
matplotlib.rcParams['svg.fonttype'] = 'path'
matplotlib.rcParams['mathtext.fontset'] = 'stix'

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyArrowPatch, Rectangle
from matplotlib.font_manager import FontProperties

CJK = FontProperties(fname='/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc')
BLUE, ORANGE, RED, GREY, INK = '#2f6db5', '#e08a1e', '#c8423b', '#9aa0a6', '#33363b'

K = 1.78                                   # 整体放大，让 viewBox 宽落在 760-960
YS = [0.05, 0.1, 0.2, 0.4, 0.8]
YMIN, YMAX = 0.03, 1.0
RADII = [np.exp(-2 * np.pi * y) for y in YS]


def yy(y):
    """竖条的纵轴取对数尺度：等比的一组 y 于是等距排列，标签不会挤在一起。"""
    return (np.log10(y) - np.log10(YMIN)) / (np.log10(YMAX) - np.log10(YMIN))


fig, ax = plt.subplots(figsize=(9.4 * K, 4.6 * K))
ax.set_xlim(-0.42, 3.30)
ax.set_ylim(-1.30, 1.30)
ax.set_aspect('equal')
ax.axis('off')

# ---------- 左：竖条 ----------
ax.add_patch(Rectangle((0.0, 0.0), 1.0, 1.0, facecolor='#eef3f9',
                       edgecolor=GREY, lw=0.9, zorder=1))
for y in YS:
    ax.plot([0.0, 1.0], [yy(y), yy(y)], color=BLUE, lw=1.5, zorder=2)
    ax.text(-0.06, yy(y), f'{y:g}', ha='right', va='center',
            fontproperties=CJK, fontsize=9.5 * K, color=BLUE)
ax.annotate('', xy=(0.0, 1.14), xytext=(0.0, 1.0),
            arrowprops=dict(arrowstyle='-|>', color=GREY, lw=1.0, mutation_scale=10))
ax.text(0.05, 1.10, r'$y$', fontproperties=CJK, fontsize=10 * K, color=GREY)
ax.text(0.5, -0.06, r'$x$ 从 0 到 1；纵轴为对数尺度', ha='center', va='top',
        fontproperties=CJK, fontsize=9.5 * K, color=GREY)

# ---------- 右：圆盘 ----------
cx, cy, R = 2.05, 0.0, 0.80
ax.add_patch(Circle((cx, cy), R, facecolor='none', edgecolor=INK, lw=1.0, zorder=1))
for r in RADII:
    ax.add_patch(Circle((cx, cy), R * r, facecolor='none', edgecolor=BLUE, lw=1.5, zorder=2))
ax.plot([cx], [cy], 'o', color=RED, ms=5, zorder=4)
ax.text(cx, cy + 0.24, r'$q=0$：尖点', ha='center', va='bottom',
        fontproperties=CJK, fontsize=10.5 * K, color=RED)
ax.text(cx, cy + R + 0.08, r'圆盘 $|q|<1$', ha='center', va='bottom',
        fontproperties=CJK, fontsize=11 * K, color=INK)

# ---------- 连线（示意）：接到各圆最左点 ----------
for y, r in zip(YS, RADII):
    ax.add_patch(FancyArrowPatch((1.0, yy(y)), (cx - R * r, cy),
                                 connectionstyle='arc3,rad=0.22',
                                 arrowstyle='-', color=GREY, lw=0.8,
                                 ls=(0, (3, 3)), zorder=0))

# ---------- 断言 ----------
ax.text(1.60, 1.24, r'$q=e^{2\pi iz}$：$y\to\infty$ 对应 $q\to 0$',
        ha='center', va='bottom', fontproperties=CJK, fontsize=13 * K, color=INK)
ax.text(1.60, -0.98, r'在尖点全纯 $\Leftrightarrow$ $q=0$ 处无负幂次；有负幂次就是极点，不是尖形式',
        ha='center', va='top', fontproperties=CJK, fontsize=10.5 * K, color=RED)
ax.text(1.60, -1.24, '半径按真实的 |q| 画；虚线只表示对应关系，不是映射的轨迹',
        ha='center', va='top', fontproperties=CJK, fontsize=9 * K, color=GREY)

fig.subplots_adjust(left=0.02, right=0.98, bottom=0.04, top=0.96)
fig.savefig('/home/camus/work/quill/source/images/automorphic/fourier-disk.svg',
            format='svg', facecolor='white', bbox_inches='tight', pad_inches=0.15)
print('radii:', [round(r, 5) for r in RADII])
