"""erh-vandermonde.svg — 第一次尝试：一个行列式在所有的素数处同时消失

断言：
  1. 左：Vandermonde 行列式 n = ∏_{i<j}(y_j − y_i)。在第 j 列对每个素数 p 做
     换基 Y^j ↦ Y^s (Y^p − Y)^k（j = kp + s），换基矩阵三角且对角为 1，所以 n 不变，
     而 Fermat 同余保证 p^{⌊j/p⌋} 整除该列。每个素数各自换一次基，|n| 只界一次。
  2. 中：于是 Σ_{p≤M} (log p)·⌊j/p⌋ 的累积不超过 C(M+1,2)·log H。
     除以总次数 d = C(M+1,2) 后每个素数的系数夹在 1/p − M/d 与 1/p 之间。
  3. 右：把点取在 [0, H] 里就得到 Mertens 型界 Σ_{p≤M}(log p)/p ≤ log M + O(1)，
     实测常数 E = −γ − Σ_p (log p)/(p(p−1)) ≈ −1.3326。
  4. 这条界已经用尽：它说的就是 Σ_{p≤M}(log p)/p 本身，拿不出 m 倍的重数。
     想要的重数是 m log q，而这里能付的余量只有 A log q，A = ⌊√log m⌋。
数据性质：精确（曲线由筛法逐项求和；夹逼系数逐项核对）。
"""
import numpy as np
import matplotlib
matplotlib.rcParams['svg.fonttype'] = 'path'
matplotlib.rcParams['axes.unicode_minus'] = False
import matplotlib.pyplot as plt
from matplotlib.font_manager import FontProperties
from sympy import primerange

FP = FontProperties(fname='/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc')
BLUE = '#2f6db5'
ORANGE = '#e08a1e'
GREEN = '#3a9e6e'
RED = '#c8423b'
GREY, INK = '#9aa0a6', '#33363b'
OUT = '/home/camus/work/quill/source/images/erh/erh-vandermonde.svg'

fig = plt.figure(figsize=(13.4, 4.5))
gs = fig.add_gridspec(1, 3, width_ratios=[1.02, 1.0, 1.22], wspace=0.30)

# ── 左：一个 5×5 的 Vandermonde，标出 p = 2 时每列能拿到几次 ──────────
ax = fig.add_subplot(gs[0, 0])
ax.axis('off')
M = 5
P0 = 2
DIV = [j // P0 for j in range(M)]         # 列 j 被 p=2 整除的次数
SHOW = 5
for j in range(SHOW):
    for i in range(SHOW):
        # 只画形状：幂次在指数上，内容无意义
        ax.add_patch(plt.Rectangle((j * 0.62, -i * 0.62), 0.56, 0.56,
                                   facecolor=BLUE, alpha=0.06 + 0.05 * (i == 0),
                                   edgecolor='#c8ccd2', lw=0.9, zorder=2))
        ax.text(j * 0.62 + 0.28, -i * 0.62 + 0.28,
                '$y_{%d}^{%d}$' % (i, j) if i != 0 else '$1$',
                ha='center', va='center', fontsize=8.2, color=INK, zorder=3)
    k = DIV[j] if j < SHOW else 0
    ax.text(j * 0.62 + 0.28, -SHOW * 0.62 - 0.06,
            ('$p^{%d}$' % k) if k else '$1$',
            ha='center', va='top', fontsize=9.4,
            color=(RED if k else GREY), zorder=3)
ax.text(SHOW * 0.62 + 0.10, -SHOW * 0.62 / 2 - 0.05,
        '第 $j$ 列拿到的\n$p$-整除次数\n$\\lfloor j/p\\rfloor$',
        ha='left', va='center', fontsize=8.8, color=RED, linespacing=1.7,
        fontproperties=FP)
ax.text(SHOW * 0.62 / 2 - 0.02, 0.44,
        '换基 $Y^{j}\\mapsto Y^{s}(Y^{p}-Y)^{k}$，$j=kp+s$',
        ha='center', va='bottom', fontsize=9.0, color=INK, fontproperties=FP)
ax.text(SHOW * 0.62 / 2 - 0.02, -SHOW * 0.62 - 0.52,
        '三角换基，对角为 1：$n$ 不变，$|n|$ 只界一次',
        ha='center', va='top', fontsize=9.0, color=GREEN, fontproperties=FP)
ax.set_xlim(-0.18, SHOW * 0.62 + 1.30)
ax.set_ylim(-SHOW * 0.62 - 0.98, 0.80)
ax.set_title('一个行列式，在每个 $p$ 处各自消失', fontproperties=FP,
             fontsize=10.5, color=INK, pad=2)

# ── 中：系数夹在 1/p − M/d 与 1/p 之间 ────────────────────────────
ax = fig.add_subplot(gs[0, 1])
PRIMES = [2, 3, 5, 7, 11, 13, 17, 19]
for M in (80, 400):
    d = M * (M + 1) / 2
    coef = [sum(j // p for j in range(1, M + 1)) / d for p in PRIMES]
    lo = [1 / p - M / d for p in PRIMES]
    col = BLUE if M == 80 else ORANGE
    ax.plot(PRIMES, coef, 'o-', ms=5.5, lw=1.6, color=col, zorder=4,
            label='$M=%d$ 的实际系数' % M)
    ax.plot(PRIMES, lo, ':', lw=1.4, color=col, alpha=0.85, zorder=3)
ax.plot(PRIMES, [1 / p for p in PRIMES], 's--', ms=5, lw=1.2, color=GREY,
        zorder=3, label='上限 $1/p$')
ax.plot([], [], ':', lw=1.4, color=GREY, label='下限 $1/p-M/d$')
ax.set_xlabel('素数 $p$', fontproperties=FP, fontsize=9.6, color=INK)
ax.set_ylabel('$\\log p$ 在界里的系数', fontproperties=FP, fontsize=9.6, color=INK)
ax.set_title('系数挤在 $1/p-M/d$ 与 $1/p$ 之间', fontproperties=FP,
             fontsize=10.5, color=INK, pad=6)
ax.legend(prop=FP, frameon=False, fontsize=8.4, loc='upper right')
ax.set_xticks(PRIMES)
ax.tick_params(labelsize=8.6)
ax.grid(alpha=0.15, lw=0.7)
for sp in ('top', 'right'):
    ax.spines[sp].set_visible(False)

# ── 右：Mertens 曲线，说明这条界已经用尽 ──────────────────────────
ax = fig.add_subplot(gs[0, 2])
XS = np.geomspace(10, 3e6, 70).astype(int)
SUM, LOGX, EXTRAP = [], [], []
GAMMA = 0.5772156649015329
for X in XS:
    ps = list(primerange(2, X + 1))
    SUM.append(float(np.sum([np.log(p) / p for p in ps])))
    LOGX.append(np.log(X))
E = -GAMMA - float(np.sum([np.log(p) / (p * (p - 1))
                           for p in primerange(2, 400000)]))
ax.plot(LOGX, SUM, 'o', ms=3.2, color=BLUE, zorder=4,
        label='$\\sum_{p\\leq x}\\log p\\,/\\,p$（筛法实测）')
ax.plot(LOGX, [l + E for l in LOGX], '-', lw=2.0, color=ORANGE, zorder=3,
        label='$\\log x + E$，$E=%.4f$' % E)
ax.text(0.04, 0.93, '算到 $x=10^{6}$ 也只差 $10^{-2}$：\n这条界说的就是它自己',
        transform=ax.transAxes, fontproperties=FP, fontsize=8.6,
        color=GREY, va='top', linespacing=1.7)
ax.set_xlabel('$\\log x$', fontproperties=FP, fontsize=9.6, color=INK)
ax.set_ylabel('累积值', fontproperties=FP, fontsize=9.6, color=INK)
ax.set_title('用尽的地方：Mertens 界', fontproperties=FP, fontsize=10.5,
             color=INK, pad=6)
ax.legend(prop=FP, frameon=False, fontsize=8.4, loc='lower right')
ax.tick_params(labelsize=8.6)
ax.grid(alpha=0.15, lw=0.7)
for sp in ('top', 'right'):
    ax.spines[sp].set_visible(False)

fig.savefig(OUT, format='svg', bbox_inches='tight', pad_inches=0.14,
            metadata={'Date': None})

# 断言核对
Mchk = 1000
dchk = Mchk * (Mchk + 1) // 2
for p in (2, 3, 5, 7, 11):
    c = sum(j // p for j in range(1, Mchk + 1)) / dchk
    assert 1 / p - Mchk / dchk <= c <= 1 / p + 1e-12, (p, c)
assert abs(SUM[-1] - (LOGX[-1] + E)) < 0.02, (SUM[-1], LOGX[-1] + E)
print('wrote', OUT, ' E =', E, ' top diff =', SUM[-1] - LOGX[-1] - E)
