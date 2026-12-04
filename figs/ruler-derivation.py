"""ruler-derivation.svg — 条件二（S 保距、保角），用有刻度的尺子量。

断言：
  1. S(z) = -1/z 是单位圆的内外翻转：|z|>1 的点落到圆内。
  2. S 保角：z 处夹角 θ 的两小段，像在 S(z) 处夹角仍是 θ，且两段等长。
  3. 同一小段放在两把刻度不同的尺子上，读出的格数相同——这才是保距。
     一格 = 1 个双曲单位；高处一格画得更长（纸面长 y），所以 λ = 1/y。
数据性质：精确（全部闭式算出）。
"""
import numpy as np
import matplotlib
matplotlib.rcParams['svg.fonttype'] = 'path'
matplotlib.rcParams['axes.unicode_minus'] = False
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Arc, FancyArrowPatch
from matplotlib.font_manager import FontProperties

FP = FontProperties(fname='/tmp/af-fonts/NotoSansSC-Regular.otf')
BLUE = '#2f6db5'
ORANGE = '#e08a1e'
GREY, INK = '#9aa0a6', '#33363b'

OUT = '/home/camus/work/quill/source/images/automorphic/ruler-derivation.svg'

# ── 数字 ─────────────────────────────────────────────────────────────
z = 0.42 + 1.12j
rz = abs(z) ** 2
sz = -1 / z
y, y2 = z.imag, sz.imag
L, L2 = 0.34, 0.34 / rz
lam, lam2 = 1 / y, 1 / y2
read1, read2 = L / y, L2 / y2          # 两把尺子上的读数，应当相等
th0, th1 = 0.0, 70.0
shift = np.degrees(np.angle(1 / z ** 2))

fig, ax = plt.subplots(figsize=(9.6, 5.4))
ax.set_xlim(-1.24, 1.62)
ax.set_ylim(-0.98, 1.82)
ax.set_aspect('equal')
ax.axis('off')

# ── 实轴、单位圆 ─────────────────────────────────────────────────────
ax.plot([-1.24, 1.62], [0, 0], color=GREY, lw=0.9, zorder=0)
ax.text(1.60, -0.03, '实轴', fontsize=8, color=GREY, ha='right', va='top',
        fontproperties=FP)
ax.add_patch(Circle((0, 0), 1.0, facecolor='none', edgecolor='#b9c2cc',
                    lw=1.2, ls=(0, (5, 4)), zorder=1))
ax.text(-0.76, 0.78, '单位圆', fontsize=8.5, color='#8a949e',
        fontproperties=FP, ha='center')

# ── 向量 z 与 S(z) ───────────────────────────────────────────────────
ax.annotate('', xy=(z.real, z.imag), xytext=(0, 0),
            arrowprops=dict(arrowstyle='-|>', color=BLUE, lw=1.5,
                            shrinkA=0, shrinkB=0, mutation_scale=11))
ax.text(z.real * 0.54 + 0.03, z.imag * 0.54 - 0.02, r'$z$', fontsize=12,
        color=BLUE, ha='left', va='top')

ax.annotate('', xy=(sz.real, sz.imag), xytext=(0, 0),
            arrowprops=dict(arrowstyle='-|>', color=ORANGE, lw=1.5,
                            shrinkA=0, shrinkB=0, mutation_scale=11))
ax.text(sz.real * 0.40 - 0.03, sz.imag * 0.40, r'$S(z)$', fontsize=12,
        color=ORANGE, ha='right', va='center')

# ── 高度与 λ ─────────────────────────────────────────────────────────
ax.plot([z.real, z.real], [0, z.imag], color=BLUE, lw=3.0,
        solid_capstyle='butt', zorder=2, alpha=0.40)
ax.plot([z.real], [z.imag], 'o', color=BLUE, ms=5.5, zorder=6)
ax.text(z.real + 0.06, z.imag * 0.80, r'$y=%.2f$' % y, fontsize=9.5,
        color=BLUE, va='center')
ax.text(z.real + 0.06, z.imag * 0.64, r'$\lambda=1/y=%.2f$' % lam,
        fontsize=8.5, color=BLUE, va='center', alpha=0.9)

ax.plot([sz.real, sz.real], [0, sz.imag], color=ORANGE, lw=3.0,
        solid_capstyle='butt', zorder=2, alpha=0.40)
ax.plot([sz.real], [sz.imag], 'o', color=ORANGE, ms=5.5, zorder=6)
ax.text(sz.real - 0.06, sz.imag * 0.80, r"$y'=%.2f$" % y2, fontsize=9.5,
        color=ORANGE, ha='right', va='center')
ax.text(sz.real - 0.06, sz.imag * 0.64,
        r"$\lambda'=1/y'=%.2f$" % lam2, fontsize=8.5, color=ORANGE,
        ha='right', va='center', alpha=0.9)

# ── 夹角 θ 与两小段 ──────────────────────────────────────────────────
def vee(px, py, ln, a0, a1, color, col2=None):
    for th in (a0, a1):
        a = np.radians(th)
        ax.plot([px, px + ln * np.cos(a)], [py, py + ln * np.sin(a)],
                color=color, lw=3.0, solid_capstyle='round', zorder=5)
    ax.add_patch(Arc((px, py), 0.26, 0.26, theta1=a0, theta2=a1,
                     color=col2 or color, lw=1.1, zorder=5))

vee(z.real, z.imag, L, th0, th1, INK)
vee(sz.real, sz.imag, L2, th0 + shift, th1 + shift, ORANGE)

mid = np.radians((th0 + th1) / 2)
ax.text(z.real + 0.19 * np.cos(mid) + 0.015, z.imag + 0.19 * np.sin(mid),
        r'$\theta$', fontsize=12, color=INK)
mids = np.radians((th0 + th1) / 2 + shift)
ax.text(sz.real + 0.21 * np.cos(mids) - 0.01, sz.imag + 0.21 * np.sin(mids),
        r'$\theta$', fontsize=12, color=ORANGE, ha='right', va='top')

ax.text(z.real - 0.02, z.imag + L * np.sin(np.radians(th1)) + 0.04,
        r'$dz$（读数 %.2f）' % read1, fontsize=9, color=INK,
        ha='center', va='bottom', fontproperties=FP)
ax.text(sz.real - 0.07, sz.imag + 0.11, r"$dz'$（读数 %.2f）" % read2,
        fontsize=9, color=ORANGE, ha='right', va='bottom', fontproperties=FP)

# ── S 的箭头 ─────────────────────────────────────────────────────────
arr = FancyArrowPatch((z.real - 0.14, z.imag + 0.06),
                      (sz.real + 0.13, sz.imag + 0.08),
                      arrowstyle='->', mutation_scale=13, color=GREY, lw=1.3,
                      connectionstyle='arc3,rad=0.30')
ax.add_patch(arr)
ax.text(0.12, 1.12, r'$S$', fontsize=12, color=GREY, ha='center')

# ── 两把有刻度的尺（一格 = 1 单位）────────────────────────────────────
def ruler(xc, unit, yy, color):
    lo, hi = xc - unit, xc + unit
    ax.plot([lo, hi], [yy, yy], color=color, lw=1.8, zorder=4)
    for k in (-1, 0, 1):
        xx = xc + k * unit
        ax.plot([xx, xx], [yy - 0.06, yy + 0.06], color=color, lw=1.6, zorder=4)
    ax.text(xc, yy - 0.10, '一格 = 1 单位（纸上 %.2f）' % unit, fontsize=8,
            color=color, ha='center', va='top', fontproperties=FP)

ruler(z.real, y, -0.30, BLUE)
ruler(sz.real, y2, -0.62, ORANGE)

ax.text(-1.22, 1.78, '条件二：$S$ 必须保距，且保角', fontsize=12, color=INK,
        ha='left', fontproperties=FP)

fig.text(0.5, 0.035,
         r'同一个 $dz$，放在两把刻度不同的尺子上，读出的格数相同：$0.30 = 0.30$'
         '    数据：精确',
         ha='center', fontsize=9.5, color=INK, fontproperties=FP)

plt.tight_layout(rect=[0, 0.06, 1, 1])
fig.savefig(OUT, format='svg', bbox_inches='tight', pad_inches=0.12,
            metadata={'Date': None})
import cairosvg
cairosvg.svg2png(url=OUT, write_to='/tmp/ruler-derivation.png', output_width=1500,
                 background_color='white')
print(f'wrote {OUT}\n  |z|={abs(z):.3f} |S(z)|={abs(sz):.3f}  y={y:.2f} '
      f"y'={y2:.2f}  lam={lam:.2f} lam'={lam2:.2f}  "
      f'readings={read1:.4f}/{read2:.4f}')
