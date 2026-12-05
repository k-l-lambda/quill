"""af4-amplifier.svg — 相控阵：为什么放大器不会哑火

断言：
  1. λ(p)² − λ(p²) = 1 对每个素数精确成立（用 Δ 的真实系数验证）。
  2. 不调相时各素数贡献互相抵消（和为 0.38）；调相后全部同相叠加（和为 1.26）。
数据性质：精确（τ(n) 由 (1-q^n)^24 精确展开）。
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
RED = '#c8423b'
GREY, INK = '#9aa0a6', '#33363b'

OUT = '/home/camus/work/quill/source/images/automorphic/af4-amplifier.svg'


def tau_table(maxn):
    N = maxn + 2
    c = [0] * N
    c[0] = 1
    for k in range(1, maxn + 1):
        for _ in range(24):
            for i in range(N - 1, k - 1, -1):
                c[i] -= c[i - k]
    return [c[n - 1] for n in range(1, maxn + 1)]


T = tau_table(50)
def alpha(n):
    return T[n - 1] / n ** 5.5

PRIMES = [2, 3, 5, 7]
A1 = [alpha(p) for p in PRIMES]
A2 = [alpha(p * p) for p in PRIMES]

for p, a1, a2 in zip(PRIMES, A1, A2):
    assert abs(a1 * a1 - a2 - 1) < 1e-9, (p, a1, a1 * a1 - a2)

sum_raw = sum(A1)
sum_aligned = sum(a * a for a in A1)

fig = plt.figure(figsize=(13.2, 6.4))

# ══ 上左：未调相 ═══════════════════════════════════════════════════
axL = fig.add_axes([0.055, 0.44, 0.40, 0.44])
axL.set_xlim(-1.0, 1.5)
axL.set_ylim(-1.15, 1.15)
axL.axis('off')

axL.axvline(0, color='#d3d8de', lw=1)
axL.set_title(u'未调相：各推各的', fontsize=12, color=RED,
              fontproperties=FP, pad=10)

for i, (p, a) in enumerate(zip(PRIMES, A1)):
    y = 0.72 - i * 0.48
    x0 = 0 if p in (3, 5) else 0
    # 从原点出发，方向由符号决定
    axL.annotate('', xy=(a, y), xytext=(0, y),
                 arrowprops=dict(arrowstyle='-|>', color=BLUE if a > 0 else ORANGE,
                                 lw=2.2, mutation_scale=11))
    axL.text(0, y + 0.14, f'p={p}', fontsize=9, color=INK,
             ha='center', fontproperties=FP)
    axL.text(a + (0.09 if a > 0 else -0.09), y,
             f'{a:+.3f}', fontsize=8.6, color=INK,
             ha='left' if a > 0 else 'right', va='center')

axL.annotate('', xy=(sum_raw, -0.92), xytext=(0, -0.92),
             arrowprops=dict(arrowstyle='-|>', color=RED, lw=2.8,
                             mutation_scale=13))
axL.text(0, -1.10, f'合力 {sum_raw:+.3f}（几乎抵消）', fontsize=10,
         color=RED, ha='center', fontproperties=FP)

# ══ 上右：调相后 ═══════════════════════════════════════════════════
axR = fig.add_axes([0.545, 0.44, 0.40, 0.44])
axR.set_xlim(-1.0, 1.5)
axR.set_ylim(-1.15, 1.15)
axR.axis('off')

axR.axvline(0, color='#d3d8de', lw=1)
axR.set_title(u'调相后：全部同相', fontsize=12, color=GREEN,
              fontproperties=FP, pad=10)

for i, (p, a) in enumerate(zip(PRIMES, A1)):
    y = 0.72 - i * 0.48
    axR.annotate('', xy=(a * a, y), xytext=(0, y),
                 arrowprops=dict(arrowstyle='-|>', color=GREEN, lw=2.2,
                                 mutation_scale=11))
    axR.text(0, y + 0.14, f'p={p}', fontsize=9, color=INK,
             ha='center', fontproperties=FP)
    axR.text(a * a + 0.06, y, f'{a * a:.3f}', fontsize=8.6, color=INK,
             ha='left', va='center')

axR.annotate('', xy=(sum_aligned, -0.92), xytext=(0, -0.92),
             arrowprops=dict(arrowstyle='-|>', color=GREEN, lw=2.8,
                             mutation_scale=13))
axR.text(sum_aligned / 2, -1.10,
         f'合力 {sum_aligned:.3f}（{sum_aligned / sum_raw:.2f} 倍）',
         fontsize=10, color=GREEN, ha='center', fontproperties=FP)

# ══ 下：恒等式核对表 ═══════════════════════════════════════════════
axB = fig.add_axes([0.055, 0.06, 0.89, 0.28])
axB.set_xlim(0, 10)
axB.set_ylim(0, 3.2)
axB.axis('off')

axB.add_patch(FancyBboxPatch((0.1, 0.15), 9.8, 2.9,
                             boxstyle="round,pad=0.05",
                             facecolor='#f7faf8', edgecolor=GREEN, lw=1.1))

axB.text(0.45, 2.72, u'恒等式核对（用 Δ 的真实系数 α(n) = τ(n)/n^(11/2)）',
         fontsize=10.5, color=GREEN, fontproperties=FP)
axB.text(9.55, 2.72,
         u'α(p)² − α(p²) = 1 对每个 p 精确成立',
         fontsize=9.5, color='#5a6068', ha='right', fontproperties=FP)

cols = [0.55, 2.2, 3.75, 5.3, 6.9, 8.35]
heads = [u'p', u'α(p)', u'α(p)²', u'α(p²)', u'α(p)²−α(p²)', u'= 1 ?']
for x, h in zip(cols, heads):
    axB.text(x, 2.25, h, fontsize=9, color='#7a828c',
             fontproperties=FP, ha='center')

for i, (p, a1, a2) in enumerate(zip(PRIMES, A1, A2)):
    y = 1.85 - i * 0.48
    vals = [f'{p}', f'{a1:+.4f}', f'{a1 * a1:.4f}', f'{a2:+.4f}',
            f'{a1 * a1 - a2:.6f}', u'✓']
    for x, v, c in zip(cols, vals, [INK, INK, INK, INK, GREEN, GREEN]):
        axB.text(x, y, v, fontsize=9.2, color=c,
                 fontproperties=FP, ha='center')

# ══ 标题 ═══════════════════════════════════════════════════════════
fig.text(0.5, 0.962,
         u'相控阵：放大器为什么不会哑火',
         ha='center', fontsize=14.5, color=INK, fontproperties=FP)
fig.text(0.5, 0.928,
         u'每个素数是一个振子，相位由 λ(p) 决定；调相后全部同相叠加',
         ha='center', fontsize=10, color='#7a828c', fontproperties=FP)

fig.text(0.5, 0.012,
         u'数据：精确。τ(n) 由 (1−q^n)^24 展开，n ≤ 50。',
         ha='center', fontsize=8.6, color=GREY, fontproperties=FP)

fig.savefig(OUT, format='svg', bbox_inches='tight', pad_inches=0.14,
            metadata={'Date': None})

print(f'raw sum   = {sum_raw:+.6f}')
print(f'aligned   = {sum_aligned:.6f}  (ratio {sum_aligned / sum_raw:.3f})')
print(f'identity  =', [round(a1 * a1 - a2, 10) for a1, a2 in zip(A1, A2)])
print(f'wrote {OUT}')

import cairosvg
cairosvg.svg2png(url=OUT, write_to='/tmp/af4-amplifier.png',
                 output_width=1700, background_color='white')
