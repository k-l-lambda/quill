"""ramanujan-pi-machine.svg — 拉马努金 π 级数：收敛速度与模形式机器

断言：
  1. 拉马努金 396^4 级数每项约多 8 位（误差比 ≈ 1/99^4）；Chudnovsky 每项约多 14 位。
  2. 在 CM 点 τ0=i√58/2 上，t+4096/t = 396^4-128，z0=1/99^4，√(1-z0)=1820√29/9801；
     G(z(τ))=M(τ)，zG'(z)=DM/(M√(1-z))；1103M0+26390 z0G'(z0)=9801/(2√2 π)。
数据性质：误差由 mpmath 高精度直接求和（精确到 40 位）；右侧框图是公式结构，不含数据。
"""
import numpy as np
import matplotlib
matplotlib.rcParams['svg.fonttype'] = 'path'
matplotlib.rcParams['axes.unicode_minus'] = False
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
from matplotlib.font_manager import FontProperties, fontManager
from mpmath import mp, mpf, pi, factorial, sqrt

mp.dps = 60
FONT_PATH = '/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc'
fontManager.addfont(FONT_PATH)
matplotlib.rcParams['font.family'] = 'sans-serif'
matplotlib.rcParams['font.sans-serif'] = ['Noto Sans CJK SC', 'DejaVu Sans']
matplotlib.rcParams['mathtext.fontset'] = 'dejavusans'
FP = FontProperties(fname=FONT_PATH)
BLUE = '#2f6db5'
ORANGE = '#e08a1e'
GREEN = '#3a9e6e'
GREY, INK = '#9aa0a6', '#33363b'

OUT = '/home/camus/work/quill/source/images/automorphic/ramanujan-pi-machine.svg'

# ── 左：误差（十进制位数） ───────────────────────────────────────
def ram(kmax):
    s = mpf(0); out = []
    for k in range(kmax):
        s += factorial(4*k)*(1103+26390*k)/(factorial(k)**4*mpf(396)**(4*k))
        out.append(-mp.log10(abs(1/pi - 2*sqrt(2)/9801*s)))
    return out

def chud(kmax):
    s = mpf(0); out = []
    for k in range(kmax):
        s += (-1)**k*factorial(6*k)*(13591409+545140134*k)/(
            factorial(3*k)*factorial(k)**3*mpf(640320)**(3*k+mpf(3)/2))
        out.append(min(58.0, float(-mp.log10(abs(1/pi - 12*s)))))
    return out

R = ram(6); C = chud(6)
for a, b in zip(R, R[1:]):
    assert 7.5 < b - a < 9.0, (a, b)
assert all(c == 58.0 or c > 13 for c in C[1:3])

fig = plt.figure(figsize=(13.2, 5.6))

ax = fig.add_axes([0.065, 0.14, 0.38, 0.72])
ks = np.arange(len(R))
ax.plot(ks, R, 'o-', color=BLUE, lw=2.0, ms=6, label=u'拉马努金 $396^{4}$ 公式')
ax.plot(ks[:4], C[:4], 's--', color=ORANGE, lw=2.0, ms=6, label='Chudnovsky')
for k, v in zip(ks[:5], R[:5]):
    lab = u'%.1f' % v if abs(v - round(v)) > 0.05 else u'%d' % round(v)
    ax.annotate(lab, (k, v), textcoords='offset points',
                xytext=(4, 6), fontsize=9, color=BLUE, fontproperties=FP)
ax.set_xlabel(u'$k$（$S_k$ 为从第 $0$ 项加到第 $k$ 项）', fontsize=11, color=INK, fontproperties=FP)
ax.set_ylabel(u'误差的负对数 $-\\log_{10}|1/\\pi-\\frac{2\\sqrt{2}}{9801}S_k|$', fontsize=10, color=INK, fontproperties=FP)
ax.set_title(u'每多一项，误差乘以 $1/99^{4}$（约 8 位）', fontsize=12, color=INK, fontproperties=FP)
ax.set_xticks(ks); ax.set_ylim(0, 60)
ax.grid(True, color='#e3e7ec', lw=0.8)
leg = ax.legend(prop=FontProperties(fname=FONT_PATH, size=10), frameon=False, loc='upper left')
for sp in ['top', 'right']:
    ax.spines[sp].set_visible(False)

# ── 右：公式结构框图 ────────────────────────────────────────────
ax2 = fig.add_axes([0.50, 0.04, 0.49, 0.90])
ax2.set_xlim(0, 10); ax2.set_ylim(0, 10); ax2.axis('off')

def box(x, y, w, h, lines, color, fs=10.5):
    p = FancyBboxPatch((x, y), w, h, boxstyle='round,pad=0.08,rounding_size=0.18',
                       fc='white', ec=color, lw=1.6)
    ax2.add_patch(p)
    ax2.text(x+w/2, y+h/2, '\n'.join(lines), ha='center', va='center',
             fontsize=fs, color=INK, fontproperties=FP, linespacing=1.45)

def arrow(x1, y1, x2, y2, color=GREY):
    ax2.add_patch(FancyArrowPatch((x1, y1), (x2, y2), arrowstyle='-|>',
                                  mutation_scale=13, lw=1.4, color=color))

box(0.1, 7.55, 4.7, 1.9,
    [u'$t(\\tau)=(\\eta(\\tau)/\\eta(2\\tau))^{24}$',
     u'$z(\\tau)=\\dfrac{256\\,t}{(t+64)^{2}}$',
     u'$M=2E_2(2\\tau)-E_2(\\tau)$'],
    BLUE, fs=10.5)
box(5.3, 7.4, 4.5, 2.05,
    [u'CM 点 $\\tau_0=\\frac{i\\sqrt{58}}{2}$',
     u'$t+\\frac{4096}{t}=396^{4}-128$',
     u'$\\Rightarrow\\ z_0=\\frac{1}{99^{4}}$',
     u'$E_2^{*}(\\tau_0)/M(\\tau_0),\\ E_4(2\\tau_0)/M(\\tau_0)^{2}\\in\\mathbb{Q}(\\sqrt{29})$'],
    ORANGE, fs=9.5)
box(0.1, 5.1, 4.0, 1.55,
    [u'$G(z(\\tau))=M(\\tau)$'],
    GREEN, fs=11)
box(5.3, 5.1, 4.0, 1.55,
    [u'$zG\'(z)=\\dfrac{DM}{M\\sqrt{1-z}}$',
     u'$D=q\\,d/dq$'],
    GREEN, fs=11)
box(1.0, 2.55, 7.6, 1.65,
    [u'$D\\log z = M\\sqrt{1-z}$，$E_2 = E_2^{*}+\\dfrac{3}{\\pi\\,\\mathrm{Im}\\,\\tau}$',
     u'$\\Rightarrow$ 唯一含 $1/\\pi$ 的项来自准模形式 $E_2$'],
    BLUE, fs=10.5)
box(0.1, 0.25, 9.7, 1.55,
    [u'$1103\\,M(\\tau_0)+26390\\,z_0G\'(z_0)=\\dfrac{9801}{2\\sqrt{2}\\,\\pi}$',
     u'$\\Rightarrow\\ \\dfrac{1}{\\pi}=\\dfrac{2\\sqrt{2}}{9801}\\sum_{k\\geq0}\\dfrac{(4k)!(1103+26390k)}{(k!)^{4}396^{4k}}$'],
    ORANGE, fs=10.5)

arrow(2.3, 7.5, 2.3, 6.75, BLUE)
arrow(4.55, 7.5, 4.55, 4.3, GREY)
arrow(4.8, 7.5, 5.8, 6.75, GREY)
arrow(4.8, 8.6, 5.25, 8.6, GREY)
arrow(7.3, 4.3, 7.3, 5.05, GREY)
arrow(4.15, 5.85, 5.25, 5.85, GREY)
arrow(4.8, 2.5, 4.8, 1.85, GREY)
arrow(0.55, 5.05, 0.55, 1.85, GREY)
arrow(8.95, 5.05, 8.95, 1.85, GREY)
arrow(9.6, 7.35, 9.6, 1.85, ORANGE)

fig.text(0.50, 0.985, u'拉马努金的 π 机器：模形式负责“为什么”，超几何负责“怎样算”',
         ha='center', va='top', fontsize=13, color=INK, fontproperties=FP)

fig.savefig(OUT, format='svg')
print("wrote", OUT)
