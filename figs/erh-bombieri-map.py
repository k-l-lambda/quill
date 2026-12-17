"""erh-bombieri-map.svg — Bombieri 那一步的两本账

断言（全部取 r=4, g=0, Q=r²=16 的真实数值，脚本末尾核对）：
  1. 源空间 dim(U⊗L_b0) ≥ (r-g)(r+g+1) = 20；像空间 dim L_{ar+b0} ≤ Q+g+1 = 17。
     所以核维数 ≥ 20-17 = 3，正好等于 r-(g+1)² = 3。
  2. 极点账 D = ar+b0Q = 3·4+4·16 = 76；零点账 rN = 4·16 = 64。
  3. 64 ≤ 76：零点被极点界住，这就是 Stepanov 的计数。
"""
import numpy as np
import matplotlib
matplotlib.rcParams['svg.fonttype'] = 'path'
matplotlib.rcParams['axes.unicode_minus'] = False
import matplotlib.pyplot as plt
from matplotlib.font_manager import FontProperties
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

FP = FontProperties(fname='/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc')
BLUE = '#2f6db5'
ORANGE = '#e08a1e'
GREEN = '#3a9e6e'
RED = '#c8423b'
INK = '#33363b'
GREY = '#9aa1aa'
OUT = '/home/camus/work/quill/source/images/erh/erh-bombieri-map.svg'

R, G, Q = 4, 0, 16
A, B0 = R - 1, R + 2 * G
SRC = (R - G) * (R + G + 1)
IMG = Q + G + 1
KER = R - (G + 1) ** 2
D = A * R + B0 * Q
ZER = R * Q

fig = plt.figure(figsize=(12.4, 4.6))
fig.patch.set_facecolor('white')

# ── 左：维数账 ─────────────────────────────────────────────
ax = fig.add_subplot(1, 2, 1)
ax.set_xlim(0, 10)
ax.set_ylim(0, 10)
ax.axis('off')
ax.set_title('维数账：像空间装不下源空间', fontproperties=FP, fontsize=12, color=INK, pad=10)


def box(x, y, w, h, text, color, fs=11.0, fill=0.10):
    ax.add_patch(FancyBboxPatch((x, y), w, h,
                                boxstyle='round,pad=0.06,rounding_size=0.12',
                                facecolor=color, alpha=fill,
                                edgecolor=color, lw=1.5, zorder=2))
    ax.text(x + w / 2, y + h / 2, text, ha='center', va='center',
            fontproperties=FP, fontsize=fs, color=INK, zorder=3,
            linespacing=1.6)


box(4.5, 7.4, 4.2, 1.5, '源空间  $U\\otimes L_{b_0}$\n20 维', BLUE)
box(4.5, 3.3, 4.2, 1.5, '像空间  $\\subseteq L_{ar+b_0}$\n17 维', BLUE)
box(0.2, 4.9, 3.5, 1.3, '核 $\\ker\\Psi$\n至少 $20-17=3$ 维', GREEN, fs=10.6)
box(0.2, 0.6, 5.0, 2.0,
    '$f^{\\,r}\\neq 0$：16 个点各消失 4 重\n$\\Rightarrow$ 零点账 $=64$', GREEN, fs=10.6)

ax.add_patch(FancyArrowPatch((6.6, 7.36), (6.6, 4.86), arrowstyle='-|>',
                             mutation_scale=18, lw=1.8, color=INK, zorder=4))
ax.text(6.78, 6.05, '$\\Psi: w\\otimes v\\mapsto wv$',
        fontproperties=FP, fontsize=10.6, color=INK, va='center')
ax.text(6.78, 5.62, '（乘起来）', fontproperties=FP, fontsize=9.2,
        color=GREY, va='center')

ax.add_patch(FancyArrowPatch((3.7, 4.9), (5.4, 4.86), arrowstyle='-',
                             mutation_scale=10, lw=1.1, color=GREY,
                             linestyle=(0, (3, 2)), zorder=1))
ax.text(3.9, 5.28, '被杀掉的那部分', fontproperties=FP, fontsize=9.0,
        color=GREY, va='bottom')

ax.add_patch(FancyArrowPatch((2.0, 4.86), (2.4, 2.66), arrowstyle='-|>',
                             mutation_scale=18, lw=1.8, color=GREEN, zorder=4,
                             connectionstyle='arc3,rad=0.18'))
ax.text(0.55, 3.62, '$\\Phi$', fontproperties=FP, fontsize=13, color=GREEN)
ax.text(1.05, 3.62, '（取 $r$ 次幂）', fontproperties=FP, fontsize=9.0,
        color=GREY, va='center')

# ── 右：零点与极点两本账 ───────────────────────────────────
ax = fig.add_subplot(1, 2, 2)
ax.set_title('两本账：零点不能多于极点', fontproperties=FP, fontsize=12,
             color=INK, pad=10)

labels = ['零点账  $rN$', '极点账  $D$']
vals = [ZER, D]
colors = [BLUE, ORANGE]
ypos = [1.0, 0.0]
bars = ax.barh(ypos, vals, height=0.42, color=colors, alpha=0.75,
               edgecolor=colors, lw=1.5)
for y, v, c in zip(ypos, vals, colors):
    ax.text(v / 2, y, f'{v}', ha='center', va='center', fontsize=13,
            color='white', fontweight='bold')
ax.axvline(D, color=ORANGE, lw=1.6, ls=(0, (5, 3)), zorder=1)
ax.set_yticks(ypos)
ax.set_yticklabels(labels, fontproperties=FP, fontsize=11)
ax.set_xlim(0, 100)
ax.set_xlabel('按重数计的阶数（$r=4,\\ g=0,\\ Q=16$）',
              fontproperties=FP, fontsize=10.5, color=INK)
ax.set_ylim(-0.55, 1.55)
for s in ('top', 'right'):
    ax.spines[s].set_visible(False)
for s in ('left', 'bottom'):
    ax.spines[s].set_color('#c3c8cf')
ax.tick_params(colors=INK, labelsize=10)
ax.text(ZER + 2, 1.0, '$64\\leq 76$，装得下', fontproperties=FP, fontsize=11,
        color=GREEN, va='center')
ax.text(2, -0.36, '一般式：$rN\\leq D=rQ+(2g+1)Q-r$',
        fontproperties=FP, fontsize=10.0, color=INK, va='center')

# ── 断言核对 ───────────────────────────────────────────────
assert SRC == 20 and IMG == 17 and KER == 3
assert SRC - IMG == KER
assert D == 76 and ZER == 64 and ZER <= D

fig.tight_layout()
fig.savefig(OUT, bbox_inches='tight', facecolor='white',
            metadata={'Date': None})
print('wrote', OUT)
