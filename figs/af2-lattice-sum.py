"""af2-lattice-sum.svg — 格点求和：为什么 k>2 才收敛、为什么奇 k 为零

断言：
  1. 半径 R 的圆盘里格点数 N(R) ≈ πR²/Area(Λ)，即 O(R²)（实测 N(3)=32 对 29.8）。
  2. 每个格点贡献 R^(-k)，一圈合计 R^(2-k)；k>2 部分和有极限，k=2 按 log R 发散。
  3. 格点成对 ω 与 −ω，奇 k 时 1/ω^k 与 1/(−ω)^k 精确抵消，整个级数为零。
数据性质：精确（格点为闭式 mz+n，部分和逐点实算）。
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

OUT = '/home/camus/work/quill/source/images/automorphic/af2-lattice-sum.svg'

Z = 0.5 + 0.95j            # 格的形状；Area(Λ) = Im z
AREA = Z.imag

# ── 格点（闭式）────────────────────────────────────────────────────
MM = np.arange(-140, 141)
NN = np.arange(-140, 141)
MX, MY = np.meshgrid(MM, NN, indexing='ij')
W = (MX * Z + MY).ravel()
MOD = np.abs(W)
MOD = MOD[MOD > 1e-9]
MOD.sort()

fig = plt.figure(figsize=(13.4, 5.6))

# ══ 左：格点与圆盘 ═════════════════════════════════════════════════
axL = fig.add_axes([0.035, 0.20, 0.27, 0.60])

RMAX = 3.25
sel = np.abs(W) <= RMAX
axL.set_xlim(-RMAX, RMAX)
axL.set_ylim(-RMAX, RMAX)
axL.set_aspect('equal')
axL.axis('off')

for R in (1, 2, 3):
    axL.add_patch(plt.Circle((0, 0), R, fill=False, ec='#c8ccd2', lw=1.0,
                             ls=(0, (4, 3)), zorder=1))

pts = W[sel]
axL.scatter(pts.real, pts.imag, s=18, color=BLUE, zorder=3)
axL.scatter([0], [0], s=26, color=INK, zorder=4)

axL.text(0.05, -0.30, '0', fontsize=9, color=INK, ha='left', va='top')

# 圆上的计数：标签放在圆的左上方外侧，避开格点与虚线
for R in (1, 2, 3):
    n = int(((np.abs(W) <= R) & (np.abs(W) > 1e-9)).sum())
    axL.text(-R * 0.74 - 0.10, R * 0.74 + 0.12,
             'R=%d：%d 个' % (R, n), fontsize=8.6, color='#5a6068',
             ha='right', va='bottom', fontproperties=FP,
             bbox=dict(boxstyle='round,pad=0.18', fc='white', ec='none',
                       alpha=0.85), zorder=6)

axL.text(0, RMAX + 0.06, 'N(R) ≈ πR²/Area', fontsize=9.4, color=INK,
         ha='center', va='bottom', fontproperties=FP)
axL.text(0, -RMAX - 0.22, '格点 ω = mz + n，z = 0.5 + 0.95i',
         fontsize=9, color=GREY, ha='center', va='top', fontproperties=FP)

axL.set_title('① 数得出来的一圈', fontsize=12, color=BLUE,
              fontproperties=FP, pad=16)

# ══ 中：奇 k 的配对抵消 ════════════════════════════════════════════
axM = fig.add_axes([0.345, 0.20, 0.255, 0.60])
axM.set_xlim(-2.6, 2.6)
axM.set_ylim(-2.3, 2.3)
axM.set_aspect('equal')
axM.axis('off')

small = W[np.abs(W) <= 2.35]
for w in small:
    if abs(w) < 1e-9:
        continue
    axM.plot([w.real], [w.imag], 'o', color='#c3c9d1', ms=4, zorder=2)

axM.plot([0], [0], 'o', color=INK, ms=5, zorder=4)

# 只突出这一对：z 与 −z，一根虚线穿过原点
axM.plot([-Z.real, Z.real], [-Z.imag, Z.imag], ls=(0, (4, 3)),
         color='#9aa4b0', lw=1.1, zorder=1)
axM.plot([Z.real], [Z.imag], 'o', color=BLUE, ms=8, zorder=5)
axM.plot([-Z.real], [-Z.imag], 'o', color=ORANGE, ms=8, zorder=5)
axM.text(Z.real + 0.14, Z.imag + 0.10, 'ω', fontsize=12, color=BLUE,
         ha='left', va='bottom', fontproperties=FP)
axM.text(-Z.real - 0.14, -Z.imag - 0.10, '−ω', fontsize=12, color=ORANGE,
         ha='right', va='top', fontproperties=FP)

axM.text(0, 2.24, '格点关于原点成对', fontsize=9.4, color=INK,
         ha='center', va='bottom', fontproperties=FP)
axM.text(0, -2.12, '1/ω^k + 1/(−ω)^k = (1 + (−1)^k)/ω^k',
         fontsize=9.6, color=INK, ha='center', va='top', fontproperties=FP)
axM.text(0, -2.50, 'k 为奇数 → 精确等于 0', fontsize=9.8, color=RED,
         ha='center', va='top', fontproperties=FP)

axM.set_title('② 奇 k：成对抵消', fontsize=12, color=ORANGE,
              fontproperties=FP, pad=16)

# ══ 右：部分和随 R 的行为 ══════════════════════════════════════════
axR = fig.add_axes([0.665, 0.225, 0.315, 0.575])

Rs = np.array([0.6, 0.8, 1, 1.3, 1.8, 2.4, 3, 4, 5.5, 7.5, 10, 14, 20, 28, 40, 60])
idx = np.searchsorted(MOD, Rs, side='right')
KEEP = [(10, GREEN), (6, BLUE), (4, '#7aa7d8'), (2, RED)]
for k, col in KEEP:
    cum = np.cumsum(MOD.astype(float) ** (-k))
    vals = cum[np.clip(idx - 1, 0, None)]
    lw = 2.4 if k == 2 else 1.9
    axR.plot(Rs, vals, '-o', color=col, lw=lw, ms=3.2,
             label='k = %d' % k, zorder=3)

SLOPE = 2 * np.pi / AREA          # 2π/0.95 ≈ 6.613
# 渐近线带一个常数偏移：C 取 R=1 处的实测值，这样虚线与红线平行而非错位
cum2 = np.cumsum(MOD.astype(float) ** (-2))
S2_1 = cum2[np.searchsorted(MOD, 1.0, side='right') - 1]
OFF = S2_1 - SLOPE * np.log(1.0)

axR.plot(Rs, SLOPE * np.log(Rs) + OFF, '--', color='#d9a3a0', lw=1.3,
         label='%.2f·log R + %.2f' % (SLOPE, OFF), zorder=2)

axR.set_xscale('log')
axR.set_xlim(0.6, 62)
axR.set_ylim(0, 30)
axR.set_xlabel('R（圆盘半径）', fontsize=10, color=INK, fontproperties=FP)
axR.set_ylabel('Σ_{0<|ω|≤R} 1/|ω|^k', fontsize=10, color=INK,
               fontproperties=FP)
axR.grid(alpha=0.25, lw=0.7)
for s in ('top', 'right'):
    axR.spines[s].set_visible(False)
axR.tick_params(colors='#5a6068', labelsize=9)
axR.legend(fontsize=9, frameon=False, loc='upper left',
           prop=FP, handlelength=1.6)

axR.annotate('k=2：log R，没有极限',
             xy=(20.0, cum2[np.searchsorted(MOD, 20.0, 'right') - 1]),
             xytext=(2.2, 26.5), fontsize=9, color=RED,
             fontproperties=FP, ha='left', va='center',
             arrowprops=dict(arrowstyle='-|>', color=RED, lw=1.0,
                             shrinkA=2, shrinkB=3))

cum4 = np.cumsum(MOD.astype(float) ** (-4))
axR.annotate('k>2：R² × R^(−k) = R^(2−k)，停在有限值',
             xy=(30.0, cum4[np.searchsorted(MOD, 30.0, 'right') - 1]),
             xytext=(4.5, 1.6), fontsize=9, color=GREEN,
             fontproperties=FP, ha='left', va='center',
             arrowprops=dict(arrowstyle='-|>', color=GREEN, lw=1.0,
                             shrinkA=2, shrinkB=4))

axR.set_title('③ 部分和：收敛 / 发散', fontsize=12, color=INK,
              fontproperties=FP, pad=10)

# ══ 标题 ═══════════════════════════════════════════════════════════
fig.text(0.5, 0.955,
         'Eisenstein 级数：对着整个格点集合求和',
         ha='center', fontsize=15, color=INK, fontproperties=FP)
fig.text(0.5, 0.905,
         'G_k(z) = Σ 1/(mz+n)^k —— 三件事各占一格：数得清、消得掉、收得住',
         ha='center', fontsize=10.2, color='#7a828c', fontproperties=FP)

# ══ 底部：系数与 Δ ═════════════════════════════════════════════════
axB = fig.add_axes([0.035, 0.050, 0.93, 0.092])
axB.set_xlim(0, 10)
axB.set_ylim(0, 1)
axB.axis('off')
axB.add_patch(FancyBboxPatch((0.02, 0.03), 9.96, 0.94,
                             boxstyle='round,pad=0.02',
                             facecolor='#f7faf8', edgecolor=GREEN, lw=1.0))
axB.text(0.18, 0.70,
         'E4 = 1 + 240·σ3(n)·q^n = 1 + 240q + 2160q² + 6720q³ + 17520q⁴ + ⋯',
         fontsize=9.6, color=INK, fontproperties=FP, va='center')
axB.text(0.18, 0.26,
         'Δ = (E4³ − E6²)/1728 = q − 24q² + 252q³ − 1472q⁴ + 4830q^5 − 6048q^6 + ⋯',
         fontsize=9.6, color=INK, fontproperties=FP, va='center')

fig.text(0.5, 0.004,
         '数据：精确。格点为闭式 mz+n；部分和逐个格点实算（|ω| ≤ 140）；σ3、σ5 与 τ 均为整数精确值。',
         ha='center', fontsize=8.4, color=GREY, fontproperties=FP)

fig.savefig(OUT, format='svg', bbox_inches='tight', pad_inches=0.14,
            metadata={'Date': None})

print('N(1)=%d N(2)=%d N(3)=%d  (πR²/Area: %.1f %.1f %.1f)' % (
    ((MOD <= 1) & (MOD > 1e-9)).sum(), (MOD <= 2).sum(), (MOD <= 3).sum(),
    np.pi / AREA, 4 * np.pi / AREA, 9 * np.pi / AREA))
for k in (2, 4, 6, 10):
    cum = np.cumsum(MOD ** (-k))
    print('k=%2d  S(10)=%.4f  S(30)=%.4f  S(60)=%.4f' % (
        k, cum[np.searchsorted(MOD, 10, 'right') - 1],
        cum[np.searchsorted(MOD, 30, 'right') - 1],
        cum[np.searchsorted(MOD, 60, 'right') - 1]))
print('dashed line: %.4f*log(R) + %.4f  (Area=%.4f)' % (SLOPE, OFF, AREA))
print('  at R=10: %.3f   at R=60: %.3f' % (SLOPE*np.log(10)+OFF, SLOPE*np.log(60)+OFF))
print('wrote', OUT)

import cairosvg
cairosvg.svg2png(url=OUT, write_to='/tmp/af2-lattice-sum.png',
                 output_width=1700, background_color='white')
