"""ch-category.svg — 柯里–霍华德同构的两张范畴图（面向有范畴论背景的读者）
左：笛卡尔闭范畴里的积 A × B 的泛性质（Lean 侧对应 ∧ / ×）。
右：指数对象 C^B 与 curry 的交换图（Lean 侧对应 → 的柯里化）。
"""
import matplotlib
matplotlib.rcParams['svg.fonttype'] = 'path'
matplotlib.rcParams['axes.unicode_minus'] = False
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch
from matplotlib.font_manager import FontProperties

FP = FontProperties(fname='/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc')
INK, BLUE, ORANGE, GREY = '#33363b', '#2f6db5', '#e08a1e', '#8a9198'

fig, (axL, axR) = plt.subplots(1, 2, figsize=(13.2, 4.9))
# Opaque light background: the blog renders figures over both light and dark
# page backgrounds, and the dark ink/lines need a light backing to stay legible.
fig.patch.set_facecolor('#fbfbfc')
fig.patch.set_edgecolor('none')
fig.subplots_adjust(left=0.02, right=0.98, top=0.81, bottom=0.11, wspace=0.05)

for ax in (axL, axR):
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 7)
    ax.axis('off')

def obj(ax, x, y, s, color=INK, fs=15):
    ax.text(x, y, s, ha='center', va='center', fontsize=fs, color=color,
            fontproperties=FP,
            bbox=dict(boxstyle='round,pad=0.42', fc='white', ec=color, lw=1.5),
            zorder=5)

def arrow(ax, p, q, label=None, color=INK, dashed=False, lw=1.7,
          rad=0.0, lpos=0.5, loff=(0, 0), fs=13):
    a = FancyArrowPatch(p, q, arrowstyle='-|>', mutation_scale=14,
                        lw=lw, color=color, linestyle=(0, (5, 3)) if dashed else '-',
                        connectionstyle=f'arc3,rad={rad}', shrinkA=15, shrinkB=15,
                        zorder=3)
    ax.add_patch(a)
    if label:
        lx = p[0] + (q[0] - p[0]) * lpos + loff[0]
        ly = p[1] + (q[1] - p[1]) * lpos + loff[1]
        ax.text(lx, ly, label, ha='center', va='center', fontsize=fs,
                color=color, fontproperties=FP,
                bbox=dict(fc='white', ec='none', pad=1.0), zorder=6)

# ---- 左：积 A × B 的泛性质 ----
axL.set_title('积 $A\\times B$：$\\mathrm{Hom}(X,A\\times B)\\cong\\mathrm{Hom}(X,A)\\times\\mathrm{Hom}(X,B)$',
              fontsize=13, fontproperties=FP, color=INK, pad=10)
A, B = (3.2, 6.2), (6.8, 6.2)
AB = (5.0, 1.3)
X = (1.6, 1.3)
obj(axL, *A, '$A$', BLUE)
obj(axL, *B, '$B$', BLUE)
obj(axL, *AB, '$A\\times B$', INK)
obj(axL, *X, '$X$', INK)
arrow(axL, AB, A, '$\\pi_1$', BLUE, lpos=0.50, loff=(-0.48, 0.15))
arrow(axL, AB, B, '$\\pi_2$', BLUE, lpos=0.50, loff=(0.48, 0.15))
arrow(axL, X, A, '$f$', ORANGE, lpos=0.50, loff=(-0.42, 0.10))
arrow(axL, X, B, '$g$', ORANGE, lpos=0.62, loff=(0.05, -0.42))
arrow(axL, X, AB, '$\\langle f,g\\rangle$', INK, dashed=True,
      rad=0.0, lpos=0.5, loff=(0, 0.48))
axL.text(5.0, 0.25, '$\\pi_1\\circ\\langle f,g\\rangle=f,\\quad \\pi_2\\circ\\langle f,g\\rangle=g$，且 $\\langle f,g\\rangle$ 唯一',
         ha='center', va='center', fontsize=11.5, color=GREY, fontproperties=FP)

# ---- 右：指数对象与 curry ----
axR.set_title('指数 $C^B$：$\\mathrm{Hom}(A\\times B,C)\\cong\\mathrm{Hom}(A,C^B)$',
              fontsize=13, fontproperties=FP, color=INK, pad=10)
A2, AxB = (1.3, 5.5), (1.3, 1.8)
CB, CBxB = (5.2, 5.5), (5.2, 1.8)
C = (8.9, 5.5)
obj(axR, *A2, '$A$', INK)
obj(axR, *AxB, '$A\\times B$', INK)
obj(axR, *CB, '$C^B$', BLUE)
obj(axR, *CBxB, '$C^B\\times B$', INK)
obj(axR, *C, '$C$', BLUE)
arrow(axR, A2, CB, '$\\bar f$', ORANGE, lpos=0.5, loff=(0, 0.42))
arrow(axR, AxB, CBxB, '$\\bar f\\times\\mathrm{id}_B$', INK, lpos=0.5, loff=(0, 0.42), fs=12)
arrow(axR, CBxB, C, '$\\mathrm{ev}$', BLUE, lpos=0.5, loff=(0.18, -0.38))
arrow(axR, AxB, C, '$f$', ORANGE, lpos=0.50, loff=(0.15, 0.48), rad=-0.0)
axR.text(5.0, 0.25, '$f=\\mathrm{ev}\\circ(\\bar f\\times\\mathrm{id}_B)$',
         ha='center', va='center', fontsize=12, color=GREY, fontproperties=FP)

fig.savefig('/home/camus/work/quill/source/images/machine-prove/ch-category.svg',
            format='svg', bbox_inches='tight', pad_inches=0.10, transparent=False,
            facecolor=fig.get_facecolor())
print('ok')
