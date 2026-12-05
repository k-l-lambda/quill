"""af3-functional-equation.svg — 函数方程来自积分域的对折

断言：
  1. 在 y 的对数轴上，替换 y ↦ 1/y 就是以 y=1 为轴的镜像。
  2. 对折后，被积函数是 y^{s-1} + i^k y^{k-s-1} 的组合，对 s ↦ k−s 对称。
  3. 因此 Λ(s) = ∫₀^∞ f(iy)y^{s-1}dy 满足 Λ(s) = i^k Λ(k−s)，k 为偶数时 i^k=(−1)^{k/2}。
数据性质：精确（图示 k=12；指数关系是代数恒等式）。
"""
import numpy as np
import matplotlib
matplotlib.rcParams['svg.fonttype'] = 'path'
matplotlib.rcParams['axes.unicode_minus'] = False
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch
from matplotlib.font_manager import FontProperties

FP = FontProperties(fname='/tmp/af-fonts/NotoSansSC-Regular.otf')
BLUE = '#2f6db5'
ORANGE = '#e08a1e'
GREEN = '#3a9e6e'
GREY, INK = '#9aa0a6', '#33363b'

OUT = '/home/camus/work/quill/source/images/automorphic/af3-functional-equation.svg'

K = 12          # 权，用 Δ 做例子

fig = plt.figure(figsize=(12.6, 6.2))

# ══ 左：y 轴上的对折 ═══════════════════════════════════════════════
axL = fig.add_axes([0.055, 0.16, 0.40, 0.68])
axL.set_xlim(-2.3, 2.3)
axL.set_ylim(-2.15, 2.15)
axL.axis('off')

axL.text(0, 1.98, u'积分域：把 (0,1) 对折到 (1,∞)', fontsize=12,
         color=INK, ha='center', fontproperties=FP)

# 竖轴代表 y（对数坐标：位置 = log10 y）
axL.plot([0, 0], [-1.75, 1.75], color='#c8ccd2', lw=1.6, zorder=1)

# 下半段 (0,1)
axL.plot([0, 0], [-1.75, 0], color=BLUE, lw=4, solid_capstyle='butt', zorder=2)
# 上半段 (1,∞)
axL.plot([0, 0], [0, 1.75], color=ORANGE, lw=4, solid_capstyle='butt', zorder=2)

# y=1 的镜面
axL.plot([-1.5, 1.5], [0, 0], color=GREEN, lw=1.4, ls=(0, (6, 4)), zorder=3)
axL.text(1.55, 0, u'y = 1', fontsize=10.5, color=GREEN, va='center',
         ha='left', fontproperties=FP)

# 端点标注
axL.text(0.16, -1.66, u'y → 0', fontsize=9.5, color=BLUE, ha='left',
         va='center', fontproperties=FP)
axL.text(0.16, 1.66, u'y → ∞', fontsize=9.5, color=ORANGE, ha='left',
         va='center', fontproperties=FP)

# 对折箭头：y 与 1/y
for lg in (0.35, 0.7, 1.05, 1.4):
    x0 = 0
    a = FancyArrowPatch((-0.10, -lg), (-0.10, lg),
                        arrowstyle='-|>', mutation_scale=10,
                        color='#b4bcc5', lw=1.0,
                        connectionstyle='arc3,rad=-0.35')
    axL.add_patch(a)
    axL.text(-0.30, lg, f'1/y', fontsize=8.4, color='#8a949e',
             ha='right', va='center')
    axL.text(-0.30, -lg, f'y', fontsize=8.4, color='#8a949e',
             ha='right', va='center')

axL.text(-2.25, -2.02,
         u'对数轴上，y → 1/y 就是以 y = 1 为轴的镜像',
         fontsize=9, color='#7a828c', ha='left', fontproperties=FP)

# ══ 右：s 平面上的镜面 ═════════════════════════════════════════════
axR = fig.add_axes([0.545, 0.16, 0.40, 0.68])
axR.set_xlim(0, 12.8)
axR.set_ylim(-1.35, 3.6)

axR.set_xticks([0, 2, 4, 6, 8, 10, 12])
axR.set_yticks([])
axR.spines[['top', 'right', 'left']].set_visible(False)
axR.spines['bottom'].set_color(GREY)
axR.tick_params(colors=GREY, labelsize=9)
axR.set_xlabel(u'Re(s)', fontsize=10, color=INK, fontproperties=FP)

axR.text(6.4, 3.42, u's 平面：镜面在 s = k/2', fontsize=12,
         color=INK, ha='center', fontproperties=FP)

# 镜面
axR.plot([6, 6], [-1.2, 3.1], color=GREEN, lw=1.6, ls=(0, (6, 4)), zorder=2)
axR.text(6.18, 2.85, u's = k/2 = 6', fontsize=10, color=GREEN,
         ha='left', fontproperties=FP)

# 例子：s0 与 k - s0
s0 = 3.4
axR.annotate('', xy=(K - s0, 1.0), xytext=(s0, 1.0),
             arrowprops=dict(arrowstyle='<|-|>', color=ORANGE, lw=1.6,
                             mutation_scale=10))
axR.scatter([s0], [1.0], s=70, color=BLUE, zorder=4)
axR.scatter([K - s0], [1.0], s=70, color=ORANGE, zorder=4)
axR.text(s0, 1.22, f's = {s0:.1f}', fontsize=9.5, color=BLUE,
         ha='center', fontproperties=FP)
axR.text(K - s0, 1.22, f'k − s = {K - s0:.1f}', fontsize=9.5, color=ORANGE,
         ha='center', fontproperties=FP)

# 对称说明
axR.text(3.5, 0.30,
         u'Λ(s) = i^k Λ(k − s)', fontsize=13, color=INK,
         ha='center', fontproperties=FP)
axR.text(3.5, -0.22,
         u'k 为偶数时 i^k = (-1)^(k/2)',
         fontsize=9.5, color='#7a828c', ha='center', fontproperties=FP)

# ══ 标题与脚注 ═════════════════════════════════════════════════════
fig.text(0.5, 0.955,
         u'函数方程不是猜出来的：把积分域对折就看见了',
         ha='center', fontsize=14.5, color=INK, fontproperties=FP)

fig.text(0.5, 0.062,
         u'Λ(s) = ∫[0,∞] f(iy) y^(s-1) dy   =   ∫[1,∞] f(iy) [ y^(s-1) + i^k y^(k-s-1) ] dy',
         ha='center', fontsize=12, color=INK, fontproperties=FP)

fig.text(0.5, 0.020,
         u'数据：精确（代数恒等式）。图示取 k = 12，即 Δ。',
         ha='center', fontsize=8.6, color=GREY, fontproperties=FP)

fig.savefig(OUT, format='svg', bbox_inches='tight', pad_inches=0.14,
            metadata={'Date': None})
print(f'wrote {OUT}')

import cairosvg
cairosvg.svg2png(url=OUT, write_to='/tmp/af3-funceq.png',
                 output_width=1650, background_color='white')
