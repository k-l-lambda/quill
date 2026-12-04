"""ruler-slider.svg — 保角度量 λ(y)=y^-α 在 S 下，同一小段长度的比值。

断言：比值 = |z|^{2(α−1)}，只有 α=1 时它处处等于 1（即 S 是等距）。
数据性质：精确（闭式计算）。
输出：/home/camus/work/quill/source/images/automorphic/ruler-slider.svg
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
RED = '#c8423b'
GREY = '#9aa0a6'
INK = '#33363b'

OUT = '/home/camus/work/quill/source/images/automorphic/ruler-slider.svg'

fig, ax = plt.subplots(figsize=(8.6, 4.6), facecolor='white')
ax.set_facecolor('#f8fafd')

r = np.logspace(np.log10(0.5), np.log10(8.0), 400)

curves = [
    (0.5, RED, r'$\alpha=0.5$', r'越往外越短'),
    (1.0, BLUE, r'$\alpha=1$', r'处处为 1'),
    (1.8, ORANGE, r'$\alpha=1.8$', r'越往外越长'),
]

for a, color, label, note in curves:
    y = r ** (2 * (a - 1))
    ax.plot(r, y, color=color, lw=2.2 if a == 1.0 else 1.8,
            zorder=3 if a == 1.0 else 2)

# 参考线：比值 = 1
ax.axhline(1.0, color=BLUE, lw=1.0, ls=(0, (6, 4)), zorder=1, alpha=0.8)
ax.text(0.55, 1.12, '比值 = 1：长度没变', fontsize=9.5, color=BLUE,
        fontproperties=FP)

# 曲线末端的标签
label_specs = [
    (0.5, 7.7, 0.5, RED),
    (1.0, 7.7, 1.18, BLUE),
    (1.8, 7.7, 5.2, ORANGE),
]
for a, x, ypos, color in label_specs:
    ax.text(x, ypos, rf'$\alpha={a}$', fontsize=11, color=color,
            ha='right', va='bottom')
for a, x, ypos, color, note in [
    (0.5, 7.7, 0.34, RED, '越往外越小'),
    (1.8, 7.7, 8.6, ORANGE, '越往外越大'),
]:
    ax.text(x, ypos, note, fontsize=8.5, color=color, ha='right', va='bottom',
            fontproperties=FP)

# 共同点 |z| = 1
ax.plot([1.0], [1.0], 'o', color=INK, ms=5, zorder=4)
ax.annotate('三条线都在这里过 1：\n|z| = 1 处看不出差别，差别在别处',
            xy=(1.0, 1.0), xytext=(1.35, 0.16),
            fontsize=8.5, color=INK, fontproperties=FP,
            arrowprops=dict(arrowstyle='-', color=GREY, lw=0.8))

ax.set_xscale('log')
ax.set_yscale('log')
ax.set_xlim(0.5, 8.0)
ax.set_ylim(0.12, 20)
ax.set_xlabel(r'位置 $|z|$（取同一小段的基准点）', fontsize=10,
              fontproperties=FP, color=INK)
ax.set_ylabel(r'$S$ 前后长度之比', fontsize=10, fontproperties=FP, color=INK)
ax.set_xticks([0.5, 1, 2, 4, 8])
ax.set_xticklabels(['0.5', '1', '2', '4', '8'])
ax.set_yticks([0.25, 0.5, 1, 2, 4, 8])
ax.set_yticklabels(['0.25', '0.5', '1', '2', '4', '8'])
ax.tick_params(colors=GREY, labelsize=8.5)
for s in ax.spines.values():
    s.set_color('#dfe4ea')

ax.set_title(r'同一小段被 $S$ 搬走，长度变了多少：比值 $=|z|^{\,2(\alpha-1)}$',
             fontsize=11.5, color=INK, pad=10, fontproperties=FP)
fig.text(0.5, 0.015, '只有 α = 1（λ=1/y）时，这条线是平的——那才是"长度不变"；数据：精确',
         ha='center', fontsize=8.5, color=GREY, fontproperties=FP)

plt.tight_layout(rect=[0, 0.04, 1, 0.97])
fig.savefig(OUT, format='svg', bbox_inches='tight', pad_inches=0.12,
            metadata={'Date': None})
import cairosvg
cairosvg.svg2png(url=OUT, write_to='/tmp/ruler-new.png', output_width=1400,
                 background_color='white')
print('wrote', OUT)
