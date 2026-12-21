"""hodge-pairing.svg — 第 1 篇配图：圆 S^1 上的闭路与 dθ 的配对
断言：
  左：单位圆上的定向闭路 γ 绕一圈；dθ 是沿圆切向的 1-形式。
  右：S^1 上 γ 不围出圆盘（有洞），∫_γ dθ = 2π ≠ 0，所以 dθ 闭的但不是恰当的；
      圆盘 D^2 上闭路围出圆盘（无洞），任何闭 1-形式的积分都是 0。
数据性质：几何与积分值都是精确的；橙色切向箭头是 dθ 的示意画法，
          不是按比例画的向量场。
"""
import os
import numpy as np
import matplotlib
matplotlib.rcParams['svg.fonttype'] = 'path'
matplotlib.rcParams['axes.unicode_minus'] = False
import matplotlib.pyplot as plt
from matplotlib.font_manager import FontProperties
from matplotlib.patches import Circle, FancyArrowPatch

FP = FontProperties(
    fname='/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc')

BLUE = '#2f6db5'
ORANGE = '#e08a1e'
GREEN = '#3a9e6e'
RED = '#c8423b'
GREY = '#9aa0a6'
INK = '#33363b'

OUT = '/home/camus/work/quill/source/images/hodge/pairing.svg'
os.makedirs(os.path.dirname(OUT), exist_ok=True)

fig = plt.figure(figsize=(12.2, 5.0))
axL = fig.add_axes([0.03, 0.10, 0.43, 0.80])
axR = fig.add_axes([0.48, 0.08, 0.50, 0.84])

# ---------------------------------------------------------------
# 左面板：S^1、闭路 γ、1-形式 dθ
# ---------------------------------------------------------------
axL.set_xlim(-1.55, 1.55)
axL.set_ylim(-1.42, 1.55)
axL.set_aspect('equal')
axL.axis('off')

# 单位圆（空间 S^1）
axL.add_patch(Circle((0, 0), 1.0, fill=False, ec=BLUE, lw=2.6, zorder=3))

# 闭路 γ 的定向：圆外一段绿色弧形箭头（逆时针）
arc = FancyArrowPatch(
    (0.55, 1.10), (-0.55, 1.10),
    connectionstyle='arc3,rad=0.32',
    arrowstyle='-|>,head_length=9,head_width=5',
    color=GREEN, lw=2.0, zorder=4)
axL.add_patch(arc)
axL.text(0.0, 1.38, u'$\\gamma$ 的方向：逆时针', fontsize=13.5, color=GREEN,
         ha='center', va='center', fontproperties=FP)

# dθ 的示意：圆周上的切向箭头（逆时针）
for ang in np.deg2rad([15, 75, 135, 195, 255, 315]):
    p = np.array([np.cos(ang), np.sin(ang)])
    t = np.array([-np.sin(ang), np.cos(ang)])  # 逆时针切向
    q0 = p - 0.045 * t
    q1 = p + 0.125 * t
    axL.add_patch(FancyArrowPatch(
        q0, q1, arrowstyle='-|>', mutation_scale=9,
        color=ORANGE, lw=1.7, shrinkA=0, shrinkB=0, zorder=5))

axL.text(0.93, 0.52, u'$d\\theta$', fontsize=15, color=ORANGE,
         ha='left', va='center', fontproperties=FP)

# 角度 θ 的示意
th = np.deg2rad(58)
axL.plot([0, np.cos(th)], [0, np.sin(th)], color=GREY, lw=1.2, ls=(0, (4, 3)))
ang_arc = np.linspace(0, th, 60)
axL.plot(0.33 * np.cos(ang_arc), 0.33 * np.sin(ang_arc), color=GREY, lw=1.4)
axL.text(0.43, 0.23, u'$\\theta$', fontsize=12.5, color=GREY,
         ha='left', va='center', fontproperties=FP)

# 起点 p（θ = 0，也是 θ = 2π）
axL.scatter([1.0], [0.0], s=52, color=BLUE, zorder=6)
axL.text(1.08, -0.16, u'$p$：$\\theta=0$（也即 $2\\pi$）', fontsize=10.5,
         color=BLUE, ha='left', va='top', fontproperties=FP)

axL.text(0.0, -1.28,
         u'圆上 $d\\theta$ 闭（$d(d\\theta)=0$），但绕一圈积分不为零',
         fontsize=11.0, color=INK, ha='center', va='center',
         fontproperties=FP)

# ---------------------------------------------------------------
# 右面板：配对与「洞」的对比
# ---------------------------------------------------------------
axR.set_xlim(0, 1)
axR.set_ylim(0, 1)
axR.axis('off')

axR.text(0.5, 0.965, u'配对：$\\int_\\gamma d\\theta$ 测量洞',
         fontsize=14.0, color=INK, ha='center', va='top',
         fontproperties=FP)

# 第一行：S^1（有洞）
cy1 = 0.70
axR.add_patch(Circle((0.13, cy1), 0.095, fill=False, ec=BLUE, lw=2.2))
# 绿色定向弧（逆时针，与左面板一致）
axR.add_patch(FancyArrowPatch(
    (0.13 + 0.095 * np.cos(np.deg2rad(55)),
     cy1 + 0.095 * np.sin(np.deg2rad(55))),
    (0.13 + 0.095 * np.cos(np.deg2rad(125)),
     cy1 + 0.095 * np.sin(np.deg2rad(125))),
    connectionstyle='arc3,rad=0.45',
    arrowstyle='-|>', mutation_scale=7,
    color=GREEN, lw=1.5))
# 橙色切向箭头（在圆的最右点，沿逆时针切向向上）
axR.add_patch(FancyArrowPatch(
    (0.13 + 0.095, cy1 - 0.035), (0.13 + 0.095, cy1 + 0.045),
    arrowstyle='-|>', mutation_scale=8, color=ORANGE, lw=1.4))
axR.text(0.13, cy1 - 0.155, u'$S^1$（有洞）', fontsize=10.0, color=BLUE,
         ha='center', va='top', fontproperties=FP)

axR.text(0.28, cy1 + 0.055,
         u'$\\gamma$ 不围出圆盘，不是边缘',
         fontsize=11.0, color=INK, ha='left', va='center',
         fontproperties=FP)
axR.text(0.28, cy1 - 0.075,
         u'$\\int_\\gamma d\\theta = 2\\pi \\ne 0$',
         fontsize=15.0, color=GREEN, ha='left', va='center',
         fontproperties=FP)
axR.text(0.70, cy1 - 0.075,
         u'闭的但不是恰当的',
         fontsize=11.0, color=GREEN, ha='left', va='center',
         fontproperties=FP)

# 分隔线
axR.plot([0.05, 0.95], [0.475, 0.475], color='#d8dce1', lw=1.2)

# 第二行：D^2（无洞）
cy2 = 0.30
axR.add_patch(Circle((0.13, cy2), 0.095, fc='#eef4fb', ec=BLUE, lw=2.0))
# 盘内闭路
tt = np.linspace(0, 2 * np.pi, 200)
axR.plot(0.13 + 0.055 * np.cos(tt), cy2 + 0.055 * np.sin(tt),
         color=GREEN, lw=1.5)
axR.add_patch(FancyArrowPatch(
    (0.13 + 0.055 * np.cos(0.0), cy2 + 0.055 * np.sin(0.0)),
    (0.13 + 0.055 * np.cos(0.25), cy2 + 0.055 * np.sin(0.25)),
    arrowstyle='-|>', mutation_scale=7, color=GREEN, lw=1.5))
axR.text(0.13, cy2 - 0.155, u'$D^2$（无洞）', fontsize=10.0, color=BLUE,
         ha='center', va='top', fontproperties=FP)

axR.text(0.28, cy2 + 0.055,
         u'$\\gamma$ 围出圆盘，是边缘',
         fontsize=11.0, color=INK, ha='left', va='center',
         fontproperties=FP)
axR.text(0.28, cy2 - 0.075,
         u'对任意闭 1-形式 $\\omega$，$\\int_\\gamma \\omega = 0$',
         fontsize=12.0, color=GREY, ha='left', va='center',
         fontproperties=FP)
axR.text(0.74, cy2 - 0.075,
         u'闭即恰当',
         fontsize=11.0, color=GREY, ha='left', va='center',
         fontproperties=FP)

axR.text(0.5, 0.075,
         u'非零积分说明 $d\\theta$ 闭的但不是恰当的：洞被量出来了。',
         fontsize=11.5, color=INK, ha='center', va='center',
         fontproperties=FP)

fig.savefig(OUT, format='svg', bbox_inches='tight', pad_inches=0.14,
            metadata={'Date': None})

try:
    import cairosvg
    cairosvg.svg2png(url=OUT, write_to='/tmp/hodge-pairing.png',
                     output_width=1800, background_color='white')
    print('wrote', OUT, 'and /tmp/hodge-pairing.png')
except Exception as exc:
    print('wrote', OUT, '; preview skipped:', exc)
