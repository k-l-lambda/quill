"""erh-two-bounds.svg — 同一个量，两个界

断言：
  1. 左：e(T) = (J(T⁺) − H(T) − B_low)/n 是"每一条输出买到的额外信息"。
     若 ERH 不成立，素数过量给出 e(T) ≤ o(1)（对所有容许族）。
     而纯几何构造给出某个容许族满足 e(T) ≥ (Δ log q/100)·A − o(A)，
     A = ⌊√log m⌋ → ∞，Δ = (1/2)∫₂³ dt/(1+t²)^{3/2} ≈ 0.027128。
     两条界不可能同时成立。
  2. 右：A 只能取 √log m 量级，因为一个频率 1/m 的信号在高度估计里
     要付 m² 的费用。这里 m ≍ X^{1/2−δ}，需要 m^{2+50ξ} = o(X)，
     即 (2+50ξ)(1/2−δ) < 1，ξ = δ/1000。δ = 0 时左边恰为 1，
     所以 δ 必须取得极小（论文取 δ < 10⁻³）。
数据性质：Δ 与右边的不等式精确；两条界的斜率按公式给出，m 的取法为示意。
"""
import numpy as np
import matplotlib
matplotlib.rcParams['svg.fonttype'] = 'path'
matplotlib.rcParams['axes.unicode_minus'] = False
import matplotlib.pyplot as plt
from matplotlib.font_manager import FontProperties

FP = FontProperties(fname='/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc')
BLUE = '#2f6db5'
ORANGE = '#e08a1e'
GREEN = '#3a9e6e'
RED = '#c8423b'
GREY, INK = '#9aa0a6', '#33363b'
OUT = '/home/camus/work/quill/source/images/erh/erh-two-bounds.svg'

# Δ = (1/2)∫₂³ dt/(1+t²)^{3/2} = (1/2)[t/√(1+t²)]₂³
DELTA = 0.5 * (3 / np.sqrt(10) - 2 / np.sqrt(5))
assert abs(DELTA - 0.027128) < 1e-6, DELTA

fig = plt.figure(figsize=(13.0, 4.6))
gs = fig.add_gridspec(1, 2, width_ratios=[1.22, 1.0], wspace=0.26)

# ── 左：两条界 ────────────────────────────────────────────
ax = fig.add_subplot(gs[0, 0])
A = np.linspace(0, 60, 400)
for q, col in ((1e3, GREY), (1e6, BLUE), (1e12, ORANGE)):
    slope = DELTA * np.log(q) / 100
    ax.plot(A, slope * A, lw=2.2, color=col, zorder=4,
            label='几何下界，$q=10^{%d}$：斜率 %.4f' % (round(np.log10(q)), slope))

ax.axhline(0.0, color=RED, lw=2.2, zorder=5)
ax.fill_between(A, -0.06, 0.06, color=RED, alpha=0.14, zorder=2)
ax.text(58, 0.075, '算术上界 $e(T)\\leq o(1)$', ha='right', va='bottom',
        fontsize=10.0, color=RED, fontproperties=FP)

ax.annotate('两条界之间的空隙\n随 $A$ 无限拉大',
            xy=(26, 0.12), xytext=(43, 0.86),
            fontproperties=FP, fontsize=9.4, color=RED, ha='center',
            va='bottom', linespacing=1.7,
            arrowprops=dict(arrowstyle='-|>', color=RED, lw=1.1,
                            shrinkA=8, shrinkB=4,
                            connectionstyle='arc3,rad=0.18'))

ax.set_xlabel('额外位数 $A=\\lfloor\\sqrt{\\log m}\\rfloor$',
              fontproperties=FP, fontsize=10.0, color=INK)
ax.set_ylabel('每条输出的额外信息 $e(T)$', fontproperties=FP,
              fontsize=10.0, color=INK)
ax.set_title('$\\Delta=\\frac{1}{2}\\int_2^3\\frac{dt}{(1+t^2)^{3/2}}=%.6f$'
             % DELTA, fontproperties=FP, fontsize=10.4, color=INK, pad=6)
ax.legend(prop=FP, frameon=False, fontsize=8.6, loc='upper left')
ax.set_xlim(0, 60)
ax.set_ylim(-0.12, 1.45)
ax.tick_params(labelsize=9)
for sp in ('top', 'right'):
    ax.spines[sp].set_visible(False)
ax.grid(alpha=0.15, lw=0.7)

# ── 右：δ 为什么必须极小 ─────────────────────────────────
ax = fig.add_subplot(gs[0, 1])
DEL = np.linspace(0.0, 0.0012, 600)
XI = DEL / 1000
VAL = (2 + 50 * XI) * (0.5 - DEL)
ax.plot(DEL * 1e3, VAL, color=BLUE, lw=2.4, zorder=4)
ax.axhline(1.0, color=RED, lw=1.6, ls=(0, (5, 3)), zorder=3)
ax.fill_between(DEL * 1e3, VAL, 1.0, where=(VAL < 1.0), color=GREEN,
                alpha=0.16, zorder=2)
ax.text(0.55, 1.00004, '恰等于 1：$\\delta=0$ 时没有余地',
        fontproperties=FP, fontsize=8.8, color=RED, va='bottom')
ax.text(0.62, 0.99935, '只要 $\\delta>0$ 就有余量，\n而且 $\\delta$ 越大余量越大',
        fontproperties=FP, fontsize=8.8, color=GREEN, va='top',
        linespacing=1.7)
ax.plot([0.0], [1.0], 'o', ms=7, color=RED, zorder=5,
        markeredgecolor='white', markeredgewidth=1.2)

ax.set_xlabel('$\\delta$（千分位显示）', fontproperties=FP, fontsize=10.0,
              color=INK)
ax.set_ylabel('$(2+50\\xi)(\\frac{1}{2}-\\delta)$，$\\xi=\\delta/1000$',
              fontproperties=FP, fontsize=10.0, color=INK)
ax.set_title('需要它 $<1$：$m^{2+50\\xi}=o(X)$', fontproperties=FP,
             fontsize=10.4, color=INK, pad=6)
ax.set_xlim(0, 1.2)
ax.set_ylim(0.9980, 1.0002)
ax.tick_params(labelsize=9)
for sp in ('top', 'right'):
    ax.spines[sp].set_visible(False)
ax.grid(alpha=0.15, lw=0.7)

fig.savefig(OUT, format='svg', bbox_inches='tight', pad_inches=0.14,
            metadata={'Date': None})

# 断言核对
assert (2 + 50 * 0) * 0.5 == 1.0
for d in (1e-4, 1e-3):
    assert (2 + 50 * d / 1000) * (0.5 - d) < 1.0
# 值随 δ 单调下降；余量 1−值 随 δ 单调上升（δ=0 处恰为 1）
vals = [(2 + 50 * d / 1000) * (0.5 - d) for d in np.linspace(1e-4, 1e-3, 50)]
assert np.all(np.diff(vals) < 0)
print('wrote', OUT, ' Delta =', DELTA)
