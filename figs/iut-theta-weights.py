"""iut-theta-weights.svg — Θ-pilot 在各标签 j 上的权重 j²，与 q-pilot 的权重 1 对比。

断言：取 ℓ = 13（ℓ* = 6），theta 值 q^{j²} 在标签 j 上贡献 j² 份 q 的"体积"；
      六个标签的平均是 s = ℓ(ℓ+1)/12 = 91/6 ≈ 15.17，而 q-pilot 只贡献 1 份。
数据性质：精确（整数）。
输出：/home/camus/work/quill/source/images/iut/iut-theta-weights.svg
"""
import matplotlib
matplotlib.rcParams['svg.fonttype'] = 'path'
matplotlib.rcParams['axes.unicode_minus'] = False
import matplotlib.pyplot as plt
from matplotlib.font_manager import FontProperties

FP = FontProperties(fname='/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc')
BLUE = '#2f6db5'
ORANGE = '#e08a1e'
INK = '#33363b'
OUT = '/home/camus/work/quill/source/images/iut/iut-theta-weights.svg'

ELL = 13
LS = (ELL - 1) // 2
js = list(range(1, LS + 1))
w = [j * j for j in js]
s = sum(w) / LS
assert abs(s - ELL * (ELL + 1) / 12) < 1e-12

fig, ax = plt.subplots(figsize=(8.0, 4.6))
ax.bar(js, w, width=0.62, color=ORANGE, alpha=0.85, zorder=2)
for j, v in zip(js, w):
    ax.text(j, v + 0.6, r'$%d^2=%d$' % (j, v), ha='center', fontsize=9.5, color=ORANGE)
ax.axhline(s, color=ORANGE, lw=1.4, ls=(0, (5, 3)), zorder=3,
           label=u'Θ-pilot：平均 s = ℓ(ℓ+1)/12 = %.2f' % s)
ax.axhline(1, color=BLUE, lw=1.8, zorder=3, label=u'q-pilot：每个标签都是 1')
ax.legend(loc='upper left', prop=FP, frameon=False, fontsize=10)
ax.set_xticks(js)
ax.set_xticklabels(['j=%d' % j for j in js])
ax.set_xlim(0.3, LS + 0.7)
ax.set_ylim(0, max(w) * 1.15)
ax.set_ylabel(u'以 q 为单位的"体积"份数', fontproperties=FP, color=INK)
ax.set_title(u'ℓ = 13：theta 值 q 的 j² 次幂在各标签上的权重', fontproperties=FP, color=INK, fontsize=11)
for sp in ('top', 'right'):
    ax.spines[sp].set_visible(False)
fig.savefig(OUT, format='svg', bbox_inches='tight', pad_inches=0.12)
