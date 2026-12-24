"""hodge-classes.svg — 第 0 篇配图：Hodge 类的来源与霍奇猜想

断言：
  左：大空间 V = H^{2p}(X,C) 里有两个子空间：
      H^{p,p}(X)（复结构挑出来的块，蓝）与 H^{2p}(X,Q)（有理系数，橙）。
      两者相交得到 Hdg^{2p}(X)（透镜）；H^{2p}(X,Z) 的格点落在
      H^{2p}(X,Q) 里，落在透镜中的那些是整系数 Hodge 类（蓝点）。
      代数类（子簇的类作有理线性组合）是透镜里的一块（绿）。
      霍奇猜想：绿块铺满整个透镜。
  右：H^{2p}(X,C) 按 (a,b) 分块，a+b=2p；H^{p,p} 是中间那一块（p=2 示意）。
数据性质：示意图。椭圆大小、格点位置只表示包含关系，不表示维数或比例；
          绿色代数类画成透镜内的一块，表示"已知包含"，不是其真实形状。
"""
import os
import numpy as np
import matplotlib
matplotlib.rcParams['svg.fonttype'] = 'path'
matplotlib.rcParams['axes.unicode_minus'] = False
import matplotlib.pyplot as plt
from matplotlib.font_manager import FontProperties
from matplotlib.patches import Ellipse, FancyBboxPatch

FP = FontProperties(
    fname='/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc')

BLUE = '#2f6db5'
ORANGE = '#e08a1e'
GREEN = '#3a9e6e'
RED = '#c8423b'
GREY = '#9aa0a6'
INK = '#33363b'

OUT = '/home/camus/work/quill/source/images/hodge/classes.svg'
os.makedirs(os.path.dirname(OUT), exist_ok=True)

fig = plt.figure(figsize=(13.0, 5.8))
axL = fig.add_axes([0.02, 0.04, 0.58, 0.90])
axR = fig.add_axes([0.64, 0.06, 0.35, 0.84])

# ---------------------------------------------------------------
# 左面板：V = H^{2p}(X,C) 里的两个子空间与它们的交
# ---------------------------------------------------------------
axL.set_xlim(-2.05, 2.05)
axL.set_ylim(-1.55, 1.55)
axL.set_aspect('equal')
axL.axis('off')

# 大空间 V
axL.add_patch(FancyBboxPatch(
    (-1.95, -1.18), 3.90, 2.56,
    boxstyle='round,pad=0.02,rounding_size=0.10',
    fc='#f7f8fa', ec=GREY, lw=1.2, ls=(0, (5, 4)), zorder=0))
axL.text(-1.86, 1.28, u'$V = H^{2p}(X,\\mathbb{C})$', fontsize=14.0,
         color=INK, ha='left', va='center', fontproperties=FP)

# 两个子空间：椭圆
a, b = 1.02, 0.74            # 半轴
cx1, cx2, cy = -0.32, 0.32, -0.02
d = cx2 - cx1
axL.add_patch(Ellipse((cx1, cy), 2 * a, 2 * b, fc=BLUE, alpha=0.10,
                      ec=BLUE, lw=2.0, zorder=1))
axL.add_patch(Ellipse((cx2, cy), 2 * a, 2 * b, fc=ORANGE, alpha=0.10,
                      ec=ORANGE, lw=2.0, zorder=1))

# 标签（放在椭圆上方外侧，避免压线）
axL.text(-0.98, 0.93, u'$H^{p,p}(X)$', fontsize=13.5, color=BLUE,
         ha='center', va='center', fontproperties=FP)
axL.text(-0.98, 0.76, u'复结构挑出的块', fontsize=9.4, color=BLUE,
         ha='center', va='center', fontproperties=FP)
axL.text(0.98, 0.93, u'$H^{2p}(X,\\mathbb{Q})$', fontsize=13.5, color=ORANGE,
         ha='center', va='center', fontproperties=FP)
axL.text(0.98, 0.76, u'有理系数', fontsize=9.4, color=ORANGE,
         ha='center', va='center', fontproperties=FP)

# 透镜（两椭圆的交）
t0 = np.arccos((d / 2) / a)
tl = np.linspace(-t0, t0, 160)
tr = np.linspace(np.pi - t0, np.pi + t0, 160)
lx = np.concatenate([cx1 + a * np.cos(tl), cx2 + a * np.cos(tr)])
ly = np.concatenate([cy + b * np.sin(tl), cy + b * np.sin(tr)])
axL.fill(lx, ly, fc='#fff3c9', ec=RED, lw=1.8, ls=(0, (4, 2)), zorder=2)

# 整数格点：落在右椭圆（有理子空间）里的一张格
gx = np.arange(-0.70, 1.01, 0.20)
gy = np.arange(-0.58, 0.61, 0.20)
n_in = 0
for X in gx:
    for Y in gy:
        inQ = ((X - cx2) / a) ** 2 + ((Y - cy) / b) ** 2 <= 0.86
        if not inQ:
            continue
        inHdg = ((X - cx1) / a) ** 2 + ((Y - cy) / b) ** 2 <= 1.0
        if inHdg:
            n_in += 1
            axL.scatter([X], [Y], s=16, color=BLUE, zorder=5, linewidths=0)
        else:
            axL.scatter([X], [Y], s=6, color=ORANGE, alpha=0.45, zorder=3,
                        linewidths=0)

# 代数类：透镜里已知的一块（绿），其余部分标“？”
s = 0.52
gx0, gy0 = -0.20, -0.30
axL.fill(gx0 + s * (lx - 0.0) * 0.42, gy0 + s * (ly - cy) * 0.70,
         fc=GREEN, alpha=0.30, ec=GREEN, lw=1.6, zorder=4)
axL.text(gx0, gy0 + 0.08, u'代数类', fontsize=10.6, color='#1f6b47',
         ha='center', va='center', fontproperties=FP, zorder=6)
axL.text(gx0, gy0 - 0.10, u'子簇的类', fontsize=8.4, color='#1f6b47',
         ha='center', va='center', fontproperties=FP, zorder=6)

# 标签：Hdg
axL.annotate(u'$\\mathrm{Hdg}^{2p}(X)$：交集\n' + u'猜想：没有剩余',
             xy=(0.42, -0.52), xytext=(1.06, -0.96),
             fontsize=12.0, color=RED, ha='center', va='center',
             fontproperties=FP, linespacing=1.5,
             arrowprops=dict(arrowstyle='-|>', color=RED, lw=1.1,
                             shrinkA=3, shrinkB=3))
axL.text(0.30, 0.10, u'？', fontsize=17, color=RED, ha='center',
         va='center', fontproperties=FP, zorder=6)

# 格点说明
axL.annotate(u'蓝点：$H^{2p}(X,\\mathbb{Z})$ 格点中\n落在交集里的（整系数 Hodge 类）',
             xy=(0.86, 0.28), xytext=(1.34, 0.42),
             fontsize=8.6, color=BLUE, ha='left', va='center',
             fontproperties=FP, linespacing=1.5,
             arrowprops=dict(arrowstyle='-|>', color=BLUE, lw=0.9,
                             shrinkA=2, shrinkB=2))

axL.text(0.0, -1.34,
         u'霍奇猜想：绿色代数类铺满整个交集 $\\mathrm{Hdg}^{2p}(X) = H^{p,p}(X) \\cap H^{2p}(X,\\mathbb{Q})$',
         fontsize=10.4, color=INK, ha='center', va='center',
         fontproperties=FP)

# ---------------------------------------------------------------
# 右面板：H^{2p}(X,C) 的 Hodge 分块（p = 2 示意）
# ---------------------------------------------------------------
axR.set_xlim(0, 5.0)
axR.set_ylim(0, 5.2)
axR.axis('off')

axR.text(2.5, 4.95, u'$H^{2p}(X,\\mathbb{C})$ 的 Hodge 分块（$p=2$ 示意）',
         fontsize=11.6, color=INK, ha='center', va='center',
         fontproperties=FP)

labels = [u'$H^{4,0}$', u'$H^{3,1}$', u'$H^{2,2}$', u'$H^{1,3}$', u'$H^{0,4}$']
for i, lab in enumerate(labels):
    x0 = 0.12 + i * 0.98
    hot = (i == 2)
    axR.add_patch(FancyBboxPatch(
        (x0, 3.45), 0.86, 0.72,
        boxstyle='round,pad=0.02,rounding_size=0.08',
        fc=(BLUE if hot else '#f2f3f5'),
        alpha=(0.22 if hot else 1.0),
        ec=(BLUE if hot else GREY), lw=(1.8 if hot else 1.0), zorder=2))
    axR.text(x0 + 0.43, 3.81, lab, fontsize=12.5,
             color=(BLUE if hot else GREY), ha='center', va='center',
             fontproperties=FP, zorder=3)

axR.text(2.5, 2.95,
         u'$H^{2p}(X,\\mathbb{C}) = \\bigoplus_{a+b=2p} H^{a,b}$',
         fontsize=11.5, color=INK, ha='center', va='center',
         fontproperties=FP)
axR.text(2.5, 2.42,
         u'只取 $a=b$ 的中间一块：$H^{p,p}(X)$',
         fontsize=10.4, color=BLUE, ha='center', va='center',
         fontproperties=FP)

axR.plot([0.35, 4.65], [1.95, 1.95], color='#d8dce1', lw=1.1)

axR.text(2.5, 1.58,
         u'$H^{2p}(X,\\mathbb{Z}) \\subset H^{2p}(X,\\mathbb{Q}) \\subset H^{2p}(X,\\mathbb{C})$',
         fontsize=10.6, color=INK, ha='center', va='center',
         fontproperties=FP)
axR.text(2.5, 1.05,
         u'$\\mathrm{Hdg}^{2p}(X) = H^{p,p}(X) \\cap H^{2p}(X,\\mathbb{Q})$',
         fontsize=11.5, color=RED, ha='center', va='center',
         fontproperties=FP)
axR.text(2.5, 0.52,
         u'代数类 $\\subseteq \\mathrm{Hdg}^{2p}(X)$，猜想取等号',
         fontsize=10.4, color=GREEN, ha='center', va='center',
         fontproperties=FP)

fig.savefig(OUT, format='svg', bbox_inches='tight', pad_inches=0.14,
            metadata={'Date': None})

try:
    import cairosvg
    cairosvg.svg2png(url=OUT, write_to='/tmp/hodge-classes.png',
                     output_width=1900, background_color='white')
    print('wrote', OUT, 'and /tmp/hodge-classes.png; lattice points in Hdg:',
          n_in)
except Exception as exc:
    print('wrote', OUT, '; preview skipped:', exc)
