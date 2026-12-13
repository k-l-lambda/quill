"""iut-abc-scatter.svg — 互素三元组 a+b=c 的 (log rad(abc), log c) 散点。

断言：c ≤ N 的全部互素三元组里，绝大多数落在对角线 log c = log rad(abc) 下方；
      落在上方（c > rad(abc)，即质量 Q > 1）的只占极小一部分，并标出 Q 最大的几个。
数据性质：精确（穷举 c ≤ N 的全部互素三元组，筛法求 radical）；灰色是密度（对数色阶），橙点逐个画出。
输出：/home/camus/work/quill/source/images/iut/iut-abc-scatter.svg
"""
import numpy as np
import matplotlib
matplotlib.rcParams['svg.fonttype'] = 'path'
matplotlib.rcParams['axes.unicode_minus'] = False
import matplotlib.pyplot as plt
from matplotlib.font_manager import FontProperties
from math import gcd, log

FP = FontProperties(fname='/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc')
BLUE = '#2f6db5'
ORANGE = '#e08a1e'
GREY = '#9aa0a6'
INK = '#33363b'
OUT = '/home/camus/work/quill/source/images/iut/iut-abc-scatter.svg'

N = 3000

# 每个 n ≤ N 的 radical（筛法）
rad = np.ones(N + 1, dtype=np.int64)
for p in range(2, N + 1):
    if rad[p] == 1:  # p 是素数
        rad[p::p] *= p

below_x, below_y, above_x, above_y, hits = [], [], [], [], []
for c in range(3, N + 1):
    for a in range(1, c // 2 + 1):
        b = c - a
        if gcd(a, b) != 1:
            continue
        r = int(rad[a]) * int(rad[b]) * int(rad[c])  # 两两互素，radical 可乘
        x, y = log(r), log(c)
        if c > r:
            above_x.append(x); above_y.append(y); hits.append((y / x, a, b, c, r))
        else:
            below_x.append(x); below_y.append(y)

total = len(below_x) + len(above_x)
hits.sort(reverse=True)
print('triples', total, 'hits', len(above_x), 'top', hits[:4])

fig, ax = plt.subplots(figsize=(8.6, 6.0))
hb = ax.hexbin(below_x, below_y, gridsize=90, bins='log', cmap='Greys', mincnt=1,
               linewidths=0, alpha=0.75, zorder=1)
hb.set_rasterized(True)
ax.scatter(above_x, above_y, s=14, color=ORANGE, lw=0, zorder=4)
lim = max(max(below_x), max(above_x)) * 1.02
ax.plot([0, lim], [0, lim], color=BLUE, lw=1.5, zorder=3)
ax.text(2.6, 1.7, u'对角线 c = rad(abc)', color=BLUE, fontsize=10,
        fontproperties=FP, ha='left', va='center')

OFFS = [(-5.0, 1.05), (3.2, -1.0), (3.4, 0.45)]
for (q, a, b, c, r), (dx, dy) in zip(hits[:3], OFFS):
    ax.annotate('%d + %d = %d   Q = %.3f' % (a, b, c, q),
                xy=(log(r), log(c)), xytext=(log(r) + dx, log(c) + dy),
                fontsize=9, color=ORANGE,
                arrowprops=dict(arrowstyle='-', color=ORANGE, lw=0.7))

ax.set_xlim(0, lim)
ax.set_ylim(0, 9.4)
ax.set_xlabel('log rad(abc)', color=INK)
ax.set_ylabel('log c', color=INK)
ax.text(0.98, 0.10, u'c ≤ %d 的全部互素三元组：%d 个\n橙点（c > rad(abc)）：%d 个' % (N, total, len(above_x)),
        transform=ax.transAxes, va='bottom', ha='right', fontsize=10, color=INK, fontproperties=FP)
for s in ('top', 'right'):
    ax.spines[s].set_visible(False)
fig.savefig(OUT, format='svg', bbox_inches='tight', pad_inches=0.12, dpi=160)
