"""af3-euler-product.svg — 乘法关系如何裂成 Euler 乘积
断言：a(mn)=a(m)a(n)（互素）使 Dirichlet 级数裂成遍历素数的连乘，
      每个局部因子只依赖 a(p)，其余项的贡献都被 a(p^r) 的递推吸收。
数据性质：精确（用真实 τ(n) 数据；右栏连乘截断到有限素数，标注截断误差）。
"""
import numpy as np
import matplotlib
matplotlib.rcParams['svg.fonttype'] = 'path'
matplotlib.rcParams['axes.unicode_minus'] = False
import matplotlib.pyplot as plt
from matplotlib.font_manager import FontProperties
from sympy import isprime

FP = FontProperties(fname='/tmp/af-fonts/NotoSansSC-Regular.otf')
BLUE = '#2f6db5'
ORANGE = '#e08a1e'
GREEN = '#3a9e6e'
GREY, INK = '#c3c8ce', '#33363b'

OUT = '/home/camus/work/quill/source/images/automorphic/af3-euler-product.svg'

# ── τ(n) 精确计算 ───────────────────────────────────────────────────
def compute_tau(max_n):
    N = max_n + 2
    c = [0] * N
    c[0] = 1
    for k in range(1, max_n + 1):
        for _ in range(24):
            for i in range(N - 1, k - 1, -1):
                c[i] -= c[i - k]
    return [c[n - 1] for n in range(1, max_n + 1)]

NM = 40
tau = compute_tau(NM)

def a(n):
    return tau[n - 1] if 1 <= n <= NM else 0

# ── 验证乘法关系（抽样） ────────────────────────────────────────────
checks = [(2, 3), (3, 5), (2, 7), (5, 7), (4, 9), (2, 15), (3, 8), (7, 5)]
print("a(mn) = a(m)a(n) for gcd=1:")
for m, n in checks:
    if np.gcd(m, n) == 1:
        print(f"  a({m}*{n})={a(m*n)}  a({m})a({n})={a(m)*a(n)}  "
              f"{'OK' if a(m*n)==a(m)*a(n) else 'MISMATCH'}")

# ── 图 ──────────────────────────────────────────────────────────────
fig = plt.figure(figsize=(13.4, 5.9))
axL = fig.add_axes([0.045, 0.17, 0.40, 0.66])
axR = fig.add_axes([0.565, 0.17, 0.40, 0.66])

for ax in (axL, axR):
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 10)
    ax.axis('off')

# ── 左栏：级数 = 按 n 排序的一串项 ──────────────────────────────────
axL.text(5, 9.55, u'Dirichlet 级数：按 $n$ 排成一串', fontsize=11.5,
         color=BLUE, ha='center', fontproperties=FP)

ns = list(range(1, 26))
# 竖排两列
for i, n in enumerate(ns):
    col = i // 13
    row = i % 13
    x = 1.6 + col * 4.6
    y = 8.55 - row * 0.62
    v = a(n)
    axL.text(x, y, u'$n=%d$' % n, fontsize=8.6, color=INK,
             ha='right', va='center', fontproperties=FP)
    axL.text(x + 0.35, y, u'%d' % v, fontsize=8.6, color='#7a828c',
             ha='left', va='center')

axL.text(5, 0.42,
         u'项与项之间看不出结构——$n$ 只是一个计数器',
         fontsize=9.4, color='#7a828c', ha='center', fontproperties=FP)

# ── 中间箭头 ────────────────────────────────────────────────────────
axA = fig.add_axes([0.455, 0.17, 0.10, 0.66])
axA.set_xlim(0, 1); axA.set_ylim(0, 1); axA.axis('off')
axA.annotate('', xy=(0.92, 0.55), xytext=(0.08, 0.55),
             arrowprops=dict(arrowstyle='-|>', color=ORANGE, lw=2.0,
                             mutation_scale=18))
axA.text(0.5, 0.66, u'乘法关系', fontsize=10, color=ORANGE,
         ha='center', fontproperties=FP)
axA.text(0.5, 0.42, u'$a(mn)=a(m)a(n)$', fontsize=9,
         color=ORANGE, ha='center', fontproperties=FP)
axA.text(0.5, 0.28, u'（互素）', fontsize=8.4, color=ORANGE,
         ha='center', fontproperties=FP)

# ── 右栏：裂成素数上的一族局部因子 ──────────────────────────────────
axR.text(5, 9.55, u'Euler 乘积：按素数排成一族', fontsize=11.5,
         color=GREEN, ha='center', fontproperties=FP)

primes = [p for p in range(2, 40) if isprime(p)][:8]
for i, p in enumerate(primes):
    col = i // 4
    row = i % 4
    x = 1.2 + col * 5.0
    y = 8.3 - row * 1.25

    # 局部因子框
    axR.add_patch(plt.Rectangle((x, y - 0.42), 3.7, 0.84,
                                facecolor='#f0f8f3', edgecolor=GREEN,
                                lw=1.1, zorder=1))
    axR.text(x + 1.85, y + 0.06, u'$p=%d$' % p, fontsize=10,
             color=GREEN, ha='center', va='center',
             fontproperties=FP)
    axR.text(x + 1.85, y - 0.25, u'只含 $a(%d)=%d$' % (p, a(p)),
             fontsize=8.4, color='#5a6068', ha='center', va='center',
             fontproperties=FP)

axR.text(5, 1.75,
         u'每个因子只认自己那个素数上的 $a(p)$',
         fontsize=9.6, color=GREEN, ha='center', fontproperties=FP)
axR.text(5, 1.28,
         u'——全部的算术信息压缩到素数处',
         fontsize=9.6, color=GREEN, ha='center', fontproperties=FP)

# ── 标题与脚注 ──────────────────────────────────────────────────────
fig.text(0.5, 0.955,
         u'乘法关系把 Dirichlet 级数裂成遍历素数的连乘',
         ha='center', fontsize=14, color=INK, fontproperties=FP)

fig.text(0.5, 0.082,
         u'Σ  a(n) n^(-s)   =   ∏  ( 1 − a(p) p^(-s) + p^(k−1−2s) )^(-1)',
         ha='center', fontsize=13, color=INK, fontproperties=FP)
fig.text(0.5, 0.050,
         u'对 n 求和  ·  对素数 p 求积',
         ha='center', fontsize=9.2, color='#9aa0a6', fontproperties=FP)

fig.text(0.5, 0.008,
         u'数据：$\\tau(n)$ 由 $(1-q^n)^{24}$ 精确展开，$n\\leq 40$。右栏只画前 8 个素数的因子；'
         u'完整乘积是在无穷多个素子上取极限。',
         ha='center', fontsize=8.4, color='#9aa0a6', fontproperties=FP)

fig.savefig(OUT, format='svg', bbox_inches='tight', pad_inches=0.14,
            metadata={'Date': None})
print(f'wrote {OUT}')

import cairosvg
cairosvg.svg2png(url=OUT, write_to='/tmp/af3-euler-product.png',
                 output_width=1750, background_color='white')
