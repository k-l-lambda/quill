"""af4-weyl-window.svg — 局部 Weyl 律：和能给出什么，给不出什么

断言：
  1. 宽 2 的谱窗里约有 ΔN = t/3 个特征值（Weyl 律 N(t)=t²/12，vol(X)=π/3）。
  2. 窗口里 Σ|f_j(z₀)|² ≈ t/π，而平均值只能是 1/vol = 3/π；两者之比恰是 t/3。
  3. 每项非负 ⇒ 单项 ≤ 整个和 ⇒ |f(z0)| ≪ t^{1/2} = λ^{1/4}。
  4. 逐点上界的阶梯：1/4（几何）→ 5/24（Iwaniec–Sarnak）→ ε（Sarnak 猜想）。
数据性质：位置按 Weyl 律精确排布；三条界的指数是精确的；
          柱高为示意——按 t/π 与 1/vol 的真实比例分配，不代表某个具体马斯形式的取值。
"""
import numpy as np
import matplotlib
matplotlib.rcParams['svg.fonttype'] = 'path'
matplotlib.rcParams['axes.unicode_minus'] = False
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
from matplotlib.font_manager import FontProperties

FP = FontProperties(fname='/tmp/af-fonts/NotoSansSC-Regular.otf')
BLUE = '#2f6db5'
ORANGE = '#e08a1e'
GREEN = '#3a9e6e'
RED = '#c8423b'
GREY, INK = '#9aa0a6', '#33363b'

OUT = '/home/camus/work/quill/source/images/automorphic/af4-weyl-window.svg'

# ── 这一节的账（全部由 vol(X)=π/3 推出，不调参）──────────────
VOL = np.pi / 3
T0 = 24.0                    # 取窗口中心 t
SUM = T0 / np.pi             # 窗口里的总和 ≈ 7.6394
TYP = 3 / np.pi              # 典型值 1/vol ≈ 0.9549
DN = T0 / 3                  # 窗内特征值个数 = 8

# 离散谱位置：N(t) = vol/(4π)·t² = t²/12  ⇒  t_j = sqrt(12 j)
J = np.arange(34, 65)
TJ = np.sqrt(12 * J)
TJ = TJ[(TJ > 20.06) & (TJ < 27.94)]
IN_WIN = (TJ >= T0 - 1) & (TJ <= T0 + 1)          # 恰好 8 个

# 柱高（示意）：权重按真实比例缩放到总和 = t/π
W = np.array([0.42, 1.85, 0.31, 3.60, 0.55, 0.24, 0.48, 0.19])
assert len(W) == IN_WIN.sum(), (len(W), IN_WIN.sum())
W = W * (SUM / W.sum())

fig = plt.figure(figsize=(13.4, 6.5))
axL = fig.add_axes([0.055, 0.175, 0.395, 0.640])
axR = fig.add_axes([0.560, 0.175, 0.385, 0.640])

# ══ 左：谱窗，和 / 典型 / 单项 ═════════════════════════════════════
axL.set_xlim(20, 28)
axL.set_ylim(0, 8.9)
axL.spines[['top', 'right']].set_visible(False)
axL.spines['left'].set_color(GREY)
axL.spines['bottom'].set_color(GREY)
axL.tick_params(colors=GREY, labelsize=9)
axL.set_xlabel('t（谱参数，λ = 1/4 + t²）', fontsize=10, color=INK,
               fontproperties=FP, labelpad=6)
axL.set_ylabel('|f(z0)|²', fontsize=10, color=INK, fontproperties=FP, labelpad=6)

# 连续谱：整条 t 轴都有
axL.add_patch(Rectangle((20, 0), 8, 0.24, facecolor='#dce7f2', edgecolor='none',
                        zorder=0))
axL.text(20.15, 0.38, '连续谱（Eisenstein）：整条 t 轴都有',
         fontsize=8.6, color='#5a6068', ha='left', va='bottom',
         fontproperties=FP, zorder=3,
         bbox=dict(boxstyle='round,pad=0.18', fc='white', ec='none', alpha=0.88))

# 离散谱：窗外的位置用细刻度表示密度
for t in TJ[~IN_WIN]:
    axL.plot([t, t], [0.24, 0.92], color=GREY, lw=0.9, alpha=0.42, zorder=1)

# 谱窗
axL.add_patch(Rectangle((T0 - 1, 0), 2, 8.9, facecolor=BLUE, alpha=0.07,
                        edgecolor=BLUE, lw=0.9, linestyle=(0, (4, 3)), zorder=0))

# 柱：窗内的 |f_j(z₀)|²
twin = TJ[IN_WIN]
for t, h in zip(twin, W):
    axL.add_patch(Rectangle((t - 0.105, 0), 0.21, h, facecolor=BLUE,
                            alpha=0.80, edgecolor='white', lw=0.8, zorder=4))

# 两条标线
axL.axhline(SUM, color=RED, lw=1.7, ls=(0, (6, 3)), zorder=5)
axL.axhline(TYP, color=GREEN, lw=1.7, ls=(0, (6, 3)), zorder=5)

axL.text(20.15, SUM + 0.30, '和 = t/π ≈ 7.64  ← 单项的上限', color=RED,
         fontsize=10.5, ha='left', va='bottom', fontproperties=FP, zorder=6,
         bbox=dict(boxstyle='round,pad=0.18', fc='white', ec='none', alpha=0.88))
axL.text(27.9, TYP + 0.16, '典型 = 1/vol = 3/π ≈ 0.955', color=GREEN,
         fontsize=10.5, ha='right', va='bottom', fontproperties=FP, zorder=6,
         bbox=dict(boxstyle='round,pad=0.18', fc='white', ec='none', alpha=0.88))

# 窗的标注
axL.text(T0, 8.72, '谱窗 |t_j − t| ≤ 1：里面约 t/3 = 8 个特征值',
         fontsize=9.8, color=BLUE, ha='center', va='top',
         fontproperties=FP, zorder=6)

# 落差说明
axL.annotate('', xy=(21.05, SUM), xytext=(21.05, TYP),
             arrowprops=dict(arrowstyle='<|-|>', color='#8a949e', lw=1.2,
                             mutation_scale=9), zorder=6)
axL.text(21.25, (SUM + TYP) / 2, '差 t/3 = 8 倍\n——这道缝就是墙',
         fontsize=9.6, color='#5a6068', ha='left', va='center',
         fontproperties=FP, zorder=6)

# ══ 右：逐点上界的阶梯 ════════════════════════════════════════════
lam = np.logspace(2, 8, 400)
axR.set_xscale('log')
axR.set_yscale('log')
axR.set_xlim(1e2, 1e8)
axR.set_ylim(0.5, 220)
axR.spines[['top', 'right']].set_visible(False)
axR.spines['left'].set_color(GREY)
axR.spines['bottom'].set_color(GREY)
axR.tick_params(colors=GREY, labelsize=9)
axR.set_xlabel('λ（特征值）', fontsize=10, color=INK, fontproperties=FP,
               labelpad=6)
axR.set_ylabel('|f(z0)|（逐点上界）', fontsize=10, color=INK,
               fontproperties=FP, labelpad=6)

BOX = dict(boxstyle='round,pad=0.20', fc='white', ec='none', alpha=0.90)

axR.plot(lam, lam ** 0.25, color=RED, lw=2.3, zorder=4)
axR.plot(lam, lam ** (5 / 24), color=ORANGE, lw=2.3, zorder=4)
axR.axhline(1 / np.sqrt(VOL), color=GREY, lw=1.3, ls=(0, (5, 4)), zorder=3)
# 猜想：不是任何固定幂次，画成一条几乎水平的虚线，位置在典型线之上
axR.plot(lam, 1.9 * lam ** 0.01, color=GREEN, lw=1.8, ls=(0, (7, 4)), zorder=3)

# 标签统一放进左上角空白三角区：不画白底、不压任何一条线
axR.text(1.30e2, 176, r'$\lambda^{1/4}$  几何的墙（只能控制"和"）',
         color=RED, fontsize=10.6, ha='left', va='center',
         fontproperties=FP, zorder=6)
axR.text(1.30e2, 128, r'$\lambda^{5/24}$  Iwaniec–Sarnak 1995',
         color=ORANGE, fontsize=10.2, ha='left', va='center',
         fontproperties=FP, zorder=6)
axR.text(1.30e2, 95, r'Sarnak 猜想 $\lambda^{\varepsilon}$（$\varepsilon$ 任意小）',
         color=GREEN, fontsize=10.0, ha='left', va='center',
         fontproperties=FP, zorder=6)
axR.text(1.30e2, 71, r'典型大小 $1/\sqrt{\mathrm{vol}} \approx 1.03$',
         color='#7a828c', fontsize=9.4, ha='left', va='center',
         fontproperties=FP, zorder=6)
axR.text(1.30e2, 52,
         r'$0.25-0.208=0.042$：差得不多，方向是决定性的',
         color='#5a6068', fontsize=9.2, ha='left', va='center',
         fontproperties=FP, zorder=6)
axR.text(1.30e2, 38,
         '注意：这里的 1/4 是逐点上界，不是特征值下界 λ1 ≈ 91.14（那是谱图里的数）',
         color='#9aa0a6', fontsize=8.6, ha='left', va='center',
         fontproperties=FP, zorder=6)

# ══ 标题与脚注 ═════════════════════════════════════════════════════
fig.text(0.5, 0.955, '局部 Weyl 律：和能给出什么，给不出什么',
         ha='center', fontsize=14.5, color=INK, fontproperties=FP)
fig.text(0.5, 0.918,
         r'窗口里的总和是 $t/\pi$；把和整个给一项，就只剩 $\lambda^{1/4}$',
         ha='center', fontsize=10.2, color='#7a828c', fontproperties=FP)

fig.text(0.5, 0.022,
         '位置按 Weyl 律 N(t) = t²/12 排布，三条界的指数是精确的；'
         '柱高为示意——按 t/π 与 1/vol 的真实比例分配，不是某个具体马斯形式的取值',
         ha='center', fontsize=8.4, color=GREY, fontproperties=FP)

fig.savefig(OUT, format='svg', bbox_inches='tight', pad_inches=0.14,
            metadata={'Date': None})

print(f'sum t/π      = {SUM:.6f}')
print(f'typical 3/π  = {TYP:.6f}')
print(f'ratio        = {SUM / TYP:.4f}   (should be t/3 = {DN:.1f})')
print(f'eigenvalues in window = {IN_WIN.sum()}')
print(f'bar heights  = {np.round(W, 4).tolist()}')
print(f'bar sum      = {W.sum():.6f}')
print(f'both ends of window: {twin[0]:.3f} .. {twin[-1]:.3f}')
print(f'wrote {OUT}')

import cairosvg
cairosvg.svg2png(url=OUT, write_to='/tmp/af4-weyl-window.png',
                 output_width=1700, background_color='white')
