"""cone-holonomy.svg — 绕锥点一圈，标架转过的角度等于锥角。

断言：i 处锥角 π，ρ 处锥角 2π/3；绕行一圈标架转过的角度正是这个数。
数据性质：精确（角度按比例画）。锥面已沿一条母线剪开摊平，图上注明"展开图"。
"""
import numpy as np
import matplotlib
matplotlib.rcParams['svg.fonttype'] = 'path'
matplotlib.rcParams['axes.unicode_minus'] = False
import matplotlib.pyplot as plt
from matplotlib.patches import Wedge, Arc, FancyArrowPatch
from matplotlib.font_manager import FontProperties

FP = FontProperties(fname='/tmp/af-fonts/NotoSansSC-Regular.otf')

BLUE = '#2f6db5'
FILL = '#e8f0f9'
ORANGE = '#e08a1e'
INK = '#33363b'
GREY = '#9aa0a6'
RED = '#c8423b'

R = 1.0


def frame(ax, cx, cy, ang, size=0.11, colour=INK):
    """在 (cx, cy) 处画一个小标架（两根正交短线），整体转动 ang。"""
    ux, uy = np.cos(ang), np.sin(ang)
    vx, vy = -np.sin(ang), np.cos(ang)
    ax.plot([cx - size * ux, cx + size * ux], [cy - size * uy, cy + size * uy],
            color=colour, lw=1.8, solid_capstyle='round', zorder=8)
    ax.plot([cx - size * vx, cx + size * vx], [cy - size * vy, cy + size * vy],
            color=colour, lw=1.8, solid_capstyle='round', zorder=8)


def panel(ax, theta_deg, title, sub, label_xy):
    th = np.radians(theta_deg)
    # 扇形：对称地放在 x 轴上下
    ax.add_patch(Wedge((0, 0), R, -theta_deg / 2, theta_deg / 2,
                       facecolor=FILL, edgecolor=BLUE, lw=1.6, zorder=2))

    # 两条被粘合的半径
    for sgn in (-1, 1):
        a = sgn * th / 2
        ex, ey = R * np.cos(a), R * np.sin(a)
        ax.plot([0, ex], [0, ey], color=ORANGE, lw=2.2, zorder=4, solid_capstyle='round')

    # 标架 1（靠近下边缘），标架 2（靠近上边缘），朝向相同——平行移动保持方向
    ang0 = np.radians(35)
    a1 = -th / 2 + np.radians(8)
    a2 = th / 2 - np.radians(8)
    r_f = 0.62
    p1 = (r_f * np.cos(a1), r_f * np.sin(a1))
    p2 = (r_f * np.cos(a2), r_f * np.sin(a2))
    frame(ax, *p1, ang0)
    frame(ax, *p2, ang0)

    # 两个标架之间的回差弧
    arc = Arc((0, 0), 2 * 0.34, 2 * 0.34, angle=0,
              theta1=np.degrees(a1), theta2=np.degrees(a2),
              color=RED, lw=1.5, ls=(0, (4, 3)), zorder=6)
    ax.add_patch(arc)
    ax.text(label_xy[0], label_xy[1],
            f'{theta_deg}° = π' if theta_deg == 180 else f'{theta_deg}° = 2π/3',
            ha='center', va='center', fontsize=11.5, color=RED, fontproperties=FP,
            bbox=dict(facecolor='white', edgecolor='none', pad=2.0), zorder=9)

    # 粘合方向的小箭头（两条边沿同一方向）
    for sgn in (-1, 1):
        a = sgn * th / 2
        p_from = (0.78 * R * np.cos(a), 0.78 * R * np.sin(a))
        p_to = (0.97 * R * np.cos(a), 0.97 * R * np.sin(a))
        ax.add_patch(FancyArrowPatch(p_from, p_to, arrowstyle='-|>', mutation_scale=13,
                                     color=ORANGE, lw=1.4, zorder=5))

    ax.set_xlim(-1.25, 1.25)
    ax.set_ylim(-1.45, 1.02)
    ax.set_aspect('equal')
    ax.axis('off')
    ax.text(0, -1.10, title, ha='center', va='top', fontsize=11.5, color=INK,
            fontproperties=FP)
    ax.text(0, -1.25, sub, ha='center', va='top', fontsize=9.5, color=GREY,
            fontproperties=FP)


fig, axes = plt.subplots(1, 2, figsize=(8.4, 3.5))
fig.patch.set_facecolor('white')

panel(axes[0], 180, 'i 处：锥角 π', '绕一圈，标架转过半圈', (0.56, 0.30))
panel(axes[1], 120, 'ρ 处：锥角 2π/3', '绕一圈，标架转过三分之一圈', (0.62, 0.0))

fig.text(0.012, 0.965, '绕锥点一圈，标架转过的角度 = 锥角',
         fontsize=13, color=INK, fontproperties=FP)
fig.text(0.012, 0.905, '展开图：锥面沿一条母线剪开摊平；两条橙色边是同一处，箭头表示粘合方向',
         fontsize=9.5, color=GREY, fontproperties=FP)
fig.text(0.988, 0.02, '角度精确', ha='right', va='bottom', fontsize=9,
         color=GREY, fontproperties=FP)

fig.tight_layout(rect=(0, 0.01, 1, 0.88))
out = '/home/camus/work/quill/source/images/automorphic/cone-holonomy.svg'
fig.savefig(out, format='svg', facecolor='white', bbox_inches='tight', pad_inches=0.04)
print('wrote', out)
