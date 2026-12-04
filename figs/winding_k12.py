"""winding-k12.svg — 沿基本域边界走一圈，数 f(z) 绕原点转了几圈。

断言：竖边抵消；底弧走过 pi/6，多乘 z^k，贡献 k/12 圈；锥点贡献 1/2 与 1/3。
数据性质：精确（k/12 是准确值；右侧像曲线是示意画法）。
"""
import matplotlib
matplotlib.rcParams['svg.fonttype'] = 'path'
matplotlib.rcParams['mathtext.fontset'] = 'stix'

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, Circle
from matplotlib.font_manager import FontProperties

CJK = FontProperties(fname='/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc')
BLUE, ORANGE, RED, GREY, INK = '#2f6db5', '#e08a1e', '#c8423b', '#9aa0a6', '#33363b'

K = 1.20                                   # 整体放大，让 viewBox 宽落在 760-960
W = 12
DEG = np.deg2rad

fig, (axL, axR) = plt.subplots(1, 2, figsize=(10.6 * K, 5.0 * K),
                               gridspec_kw={'width_ratios': [1.0, 0.92]})

# ---------------- 左：基本域 ----------------
axL.set_xlim(-0.95, 0.95)
axL.set_ylim(0.72, 1.95)
axL.set_aspect('equal')
axL.axis('off')

sx = np.linspace(-0.5, 0.5, 200)
sy = np.sqrt(1 - sx**2)
axL.fill(np.concatenate([sx, sx[::-1]]),
         np.concatenate([sy, np.full_like(sy, 1.85)]),
         color='#eef3f9', zorder=0)

# 边界：逆时针（右边上行、上边左行、左边下行、底弧自左向右）
axL.plot([0.5, 0.5], [np.sqrt(0.75), 1.85], color=INK, lw=2.2)
axL.plot([-0.5, 0.5], [1.85, 1.85], color=INK, lw=2.2)
axL.plot([-0.5, -0.5], [np.sqrt(0.75), 1.85], color=INK, lw=2.2)

th_or = np.linspace(DEG(60), DEG(90), 80)
th_gr = np.linspace(DEG(90), DEG(120), 80)
axL.plot(np.cos(th_or), np.sin(th_or), color=ORANGE, lw=3.2, zorder=3)
axL.plot(np.cos(th_gr), np.sin(th_gr), color=GREY, lw=2.0, ls=(0, (4, 3)), zorder=3)


def arrow(ax, p, q, color=INK, lw=1.6, scale=13):
    ax.add_patch(FancyArrowPatch(p, q, arrowstyle='-|>', color=color,
                                 lw=lw, mutation_scale=scale, zorder=4))


arrow(axL, (0.5, 1.35), (0.5, 1.50))                       # 右边向上
arrow(axL, (0.10, 1.85), (-0.08, 1.85))                    # 上边向左
arrow(axL, (-0.5, 1.50), (-0.5, 1.35))                     # 左边向下
# 底弧方向：自 rho_bar 经 i 到 rho，角度递减 —— 与左边下行的箭头接得上
arrow(axL, (np.cos(DEG(116)), np.sin(DEG(116))),
      (np.cos(DEG(110)), np.sin(DEG(110))), color=GREY)     # 刚离开 rho_bar
arrow(axL, (np.cos(DEG(104)), np.sin(DEG(104))),
      (np.cos(DEG(98)), np.sin(DEG(98))), color=GREY)       # 接近 i
arrow(axL, (np.cos(DEG(70)), np.sin(DEG(70))),
      (np.cos(DEG(64)), np.sin(DEG(64))), color=ORANGE)     # 橙色段通向 rho

axL.plot([np.cos(DEG(78))], [np.sin(DEG(78))], 'o', color=ORANGE, ms=7, zorder=6)
axL.text(np.cos(DEG(78)) - 0.30, np.sin(DEG(78)) + 0.06, '探针', fontproperties=CJK,
         fontsize=9.5 * K, color=ORANGE)

axL.text(0.03, 1.02, r'$i$', fontproperties=CJK, fontsize=12 * K, color=INK)
axL.text(0.56, 0.78, r'$\rho=e^{i\pi/3}$', fontproperties=CJK, fontsize=10.5 * K, color=INK)
axL.text(-0.56, 0.78, r'$\bar\rho$', fontproperties=CJK, fontsize=11 * K,
         color=INK, ha='right')
axL.text(0.22, 1.10, r'$\pi/6$', fontproperties=CJK, fontsize=11 * K, color=ORANGE)
axL.text(0.0, 1.93, '基本域 F（上端截断）', ha='center', va='bottom',
         fontproperties=CJK, fontsize=10 * K, color=INK)
axL.text(0.0, 0.70, '沿边界逆时针走一圈', ha='center', va='top',
         fontproperties=CJK, fontsize=10 * K, color=GREY)

# ---------------- 右：像曲线 ----------------
axR.set_xlim(-1.15, 1.15)
axR.set_ylim(-1.15, 1.15)
axR.set_aspect('equal')
axR.axis('off')

axR.add_patch(Circle((0, 0), 1.0, facecolor='none', edgecolor='#dfe4ea', lw=1.0))

t = np.linspace(0, 2 * np.pi, 400)
r = 0.62 + 0.10 * np.sin(3 * t)
xs, ys = r * np.cos(t + 0.3), r * np.sin(t + 0.3)
axR.plot(xs, ys, color=BLUE, lw=2.0, zorder=2)
arrow(axR, (xs[150], ys[150]), (xs[160], ys[160]), color=BLUE, lw=2.0, scale=15)

axR.plot([0], [0], 'o', color=INK, ms=4.5, zorder=4)
axR.text(0.06, -0.07, '0', fontproperties=CJK, fontsize=11 * K, color=INK)
axR.text(0, 1.10, 'f(z) 绕原点转一圈', ha='center', va='bottom',
         fontproperties=CJK, fontsize=10.5 * K, color=BLUE)
axR.text(0, -1.10, '像曲线是示意；圈数是精确的 k/12', ha='center', va='top',
         fontproperties=CJK, fontsize=9 * K, color=GREY)

# ---------------- 账本 ----------------
fig.text(0.5, 0.085,
         '竖边：方向相反、f 相同 → 抵消　　　'
         r'底弧：走过 $\pi/6$，多乘 $z^{k}$ → $k\pi/6=2\pi$（$k=12$）→ 整一圈'
         '　　　锥点：$i$ 处 $1/2$，$\\rho$ 处 $1/3$',
         ha='center', fontproperties=CJK, fontsize=10.5 * K, color=INK)
fig.text(0.5, 0.038,
         '顶部：$-\\mathrm{ord}_\\infty(f)$　　　'
         '合起来：$\\mathrm{ord}_\\infty+\\frac{1}{2}\\mathrm{ord}_i'
         '+\\frac{1}{3}\\mathrm{ord}_\\rho+\\sum\\mathrm{ord}_p=k/12$',
         ha='center', fontproperties=CJK, fontsize=10.5 * K, color=RED)
fig.text(0.5, 0.955, '沿基本域边界走一圈，数 f(z) 绕原点转了几圈',
         ha='center', fontproperties=CJK, fontsize=12.5 * K, color=INK)

fig.subplots_adjust(left=0.03, right=0.97, bottom=0.17, top=0.90, wspace=0.05)
fig.savefig('/home/camus/work/quill/source/images/automorphic/winding-k12.svg',
            format='svg', facecolor='white', bbox_inches='tight', pad_inches=0.15)
print('k*pi/6 in turns =', W / 12)
