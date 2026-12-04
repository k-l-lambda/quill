"""af4-trace-ledger.svg — 图02：Selberg 迹公式的双栏账本

断言：迹公式把"谱的和"与"几何的和"整体划等号；左栏是听到的声音，
      右栏是曲面的形状（面积、测地线、锥点、尖点）。
      等式画在【整栏】之间，不是项与项之间——这是最容易读错的地方，
      图里用两组极性标记（✓ 整栏相等 / ✗ 逐项相等）明确否定后者。

数据性质：示意（迹公式是整体等式，图中连线只表示"左栏各项汇成整栏"）。
"""
import matplotlib
matplotlib.rcParams['svg.fonttype'] = 'path'
matplotlib.rcParams['axes.unicode_minus'] = False
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Circle, Polygon, Wedge, Rectangle
from matplotlib.lines import Line2D
from matplotlib.font_manager import FontProperties

FP = FontProperties(fname='/tmp/af-fonts/NotoSansSC-Regular.otf')
BLUE = '#2f6db5'
ORANGE = '#e08a1e'
GREY = '#9aa0a6'
INK = '#33363b'
DIM = '#8a8f96'

OUT = '/home/camus/work/quill/source/images/automorphic/af4-trace-ledger.svg'

W, H = 11.0, 6.2
fig = plt.figure(figsize=(W, H))
ax = fig.add_axes([0, 0, 1, 1])
ax.set_xlim(0, W)
ax.set_ylim(0, H)
ax.set_aspect('equal')
ax.axis('off')


def cn(x, y, s, size=10, color=INK, ha='left', va='center', weight='normal'):
    ax.text(x, y, s, fontsize=size, color=color, ha=ha, va=va,
            fontproperties=FP, fontweight=weight)


# ── 标题 ────────────────────────────────────────────────────────────
cn(W / 2, 5.92, u'Selberg 迹公式：一本两栏的账', 15, INK, ha='center',
   weight='bold')
cn(W / 2, 5.63, u'左边是听到的声音，右边是曲面的形状', 9.5, DIM, ha='center')

# ── 两个容器 ────────────────────────────────────────────────────────
LX0, LY0, CW, CH = 0.45, 0.95, 4.40, 4.42
RX0 = 6.15
for x0, face, edge in ((LX0, '#f2f6fb', BLUE), (RX0, '#fdf5ec', ORANGE)):
    ax.add_patch(FancyBboxPatch(
        (x0, LY0), CW, CH,
        boxstyle='round,pad=0,rounding_size=0.18',
        facecolor=face, edgecolor=edge, lw=1.5, zorder=1, alpha=0.9))

cn(LX0 + 0.20, LY0 + CH - 0.26, u'谱这边', 12.5, BLUE, weight='bold')
cn(LX0 + 1.28, LY0 + CH - 0.27, u'（听到的声音）', 9.5, BLUE)
cn(RX0 + 0.20, LY0 + CH - 0.26, u'几何这边', 12.5, ORANGE, weight='bold')
cn(RX0 + 1.42, LY0 + CH - 0.27, u'（曲面的形状）', 9.5, ORANGE)

# ── 左栏两条（与右栏同一套栅格：图标列 + 文字列）────────────────────
LY1, LY2 = 4.62, 2.30
IXL = LX0 + 0.44          # 图标中心 x
TXL = LX0 + 0.82          # 文字起点 x

# 1 离散谱 = 一列越来越密的点（离散但这个序列本身稠密向上）
for k, dy in enumerate((0.26, 0.08, -0.10, -0.28)):
    ax.add_patch(Circle((IXL, LY1 + dy), 0.05, color=BLUE, zorder=3))
cn(TXL, LY1 + 0.17, u'离散谱', 11, INK, weight='bold')
cn(TXL + 0.70, LY1 + 0.17, u'Maass 形式，可数多个', 9.2, DIM)
ax.text(TXL, LY1 - 0.19, r'$\sum_{j} h(t_j)$', fontsize=11.5, color=BLUE,
        ha='left', va='center')

# 2 连续谱 = 一条向右无限延伸的阴影带
ax.add_patch(Rectangle((IXL - 0.22, LY2 - 0.09), 0.44, 0.18,
                       facecolor=BLUE, alpha=0.30, edgecolor=BLUE, lw=0.9,
                       hatch='///', zorder=3))
cn(TXL, LY2 + 0.17, u'连续谱', 11, INK, weight='bold')
cn(TXL + 0.70, LY2 + 0.17, u'Eisenstein 级数', 9.2, DIM)
cn(TXL, LY2 - 0.19, u'积分项，含 $\\log\\zeta$', 9.5, BLUE)

# 加号：两条合成整栏
cn(LX0 + CW / 2, (LY1 + LY2) / 2, u'+', 20, BLUE, ha='center')

# 说明：左栏为什么只有两条（放在容器内偏下的空白处）
cn(LX0 + 0.26, 1.30, u'谱只有两类：离散的点与连续的带。', 8.8, DIM)
cn(LX0 + 0.26, 1.12, u'几何有四种共轭类，各贡献一项。', 8.8, DIM)

# ── 右栏四条 ────────────────────────────────────────────────────────
RY = [4.60, 3.60, 2.60, 1.62]
IX = RX0 + 0.34          # 图标中心 x
TX = RX0 + 0.66          # 文字起点 x

# 1 恒等元 → 面积：实心块
ax.add_patch(FancyBboxPatch((IX - 0.20, RY[0] - 0.20), 0.40, 0.34,
                            boxstyle='round,pad=0,rounding_size=0.05',
                            facecolor=ORANGE, alpha=0.55, edgecolor=ORANGE,
                            lw=1.0, zorder=3))
cn(TX, RY[0] + 0.14, u'恒等元  →  面积（Weyl 律）', 10.5, INK)
ax.text(TX, RY[0] - 0.16,
        r'$\frac{\mathrm{Area}(X)}{4\pi}\int h(t)\,t\tanh(\pi t)\,dt$',
        fontsize=9, color=ORANGE, ha='left', va='center')

# 2 双曲元 → 闭测地线：一个闭合环
ax.add_patch(Circle((IX, RY[1] + 0.02), 0.19, facecolor='none',
                    edgecolor=ORANGE, lw=1.5, zorder=3))
cn(TX, RY[1] + 0.14, u'双曲元  →  闭测地线求和', 10.5, INK)
ax.text(TX, RY[1] - 0.16,
        r'$\sum_{\gamma} \frac{\ell(\gamma)}{2\sinh(\ell(\gamma)/2)}\,\hat{h}(\ell(\gamma))$',
        fontsize=9, color=ORANGE, ha='left', va='center')

# 3 椭圆元 → 锥点：两条射线夹一个小扇形
ax.add_patch(Wedge((IX - 0.18, RY[2] - 0.14), 0.40, 8, 62,
                   facecolor=ORANGE, alpha=0.28, edgecolor=ORANGE, lw=1.0,
                   zorder=3))
ax.plot([IX - 0.18, IX + 0.22], [RY[2] - 0.14, RY[2] - 0.14],
        color=ORANGE, lw=1.2, zorder=4)
ax.plot([IX - 0.18, IX + 0.16], [RY[2] - 0.14, RY[2] + 0.17],
        color=ORANGE, lw=1.2, zorder=4)
cn(TX, RY[2] + 0.10, u'椭圆元  →  锥点（锥角）', 10.5, INK)
cn(TX, RY[2] - 0.22, u'$i$ 处 $\\pi$，$\\rho$ 处 $2\\pi/3$', 9, ORANGE)

# 4 抛物元 → 尖点：上窄下宽的一只喇叭
ax.add_patch(Polygon([(IX - 0.26, RY[3] - 0.20), (IX + 0.26, RY[3] - 0.20),
                      (IX + 0.09, RY[3] + 0.20), (IX - 0.09, RY[3] + 0.20)],
                     closed=True, facecolor=ORANGE, alpha=0.28,
                     edgecolor=ORANGE, lw=1.0, zorder=3))
cn(TX, RY[3] + 0.10, u'抛物元  →  尖点（个数）', 10.5, INK)
cn(TX, RY[3] - 0.22, u'模曲面有 1 个尖点', 9, ORANGE)

# ── 中间的等号 ──────────────────────────────────────────────────────
cn(W / 2, 3.35, u'=', 34, INK, ha='center')
cn(W / 2, 2.66, u'整栏相等', 9.5, BLUE, ha='center')

# 左栏两项各自汇入整栏（虚线），再由整栏引出（实线）
for sy in (LY1 - 0.02, LY2 - 0.02):
    ax.add_line(Line2D([LX0 + CW + 0.06, W / 2 - 0.24], [sy, 3.35],
                       color=BLUE, lw=1.1, ls=(0, (4, 3)), alpha=0.75,
                       zorder=2))
ax.annotate('', xy=(RX0 - 0.06, 3.35), xytext=(W / 2 + 0.24, 3.35),
            arrowprops=dict(arrowstyle='-|>', color=ORANGE, lw=1.6,
                            shrinkA=0, shrinkB=0, mutation_scale=13))

# ── 极性标记：✓ 整栏相等 / ✗ 逐项相等（否定）────────────────────────
def mark(x, y, kind, color):
    ax.add_patch(Circle((x, y), 0.105, facecolor='none', edgecolor=color,
                        lw=1.1, zorder=5))
    if kind == 'check':
        ax.plot([x - 0.055, x - 0.012, x + 0.058],
                [y + 0.005, y - 0.050, y + 0.052],
                color=color, lw=1.7, solid_capstyle='round', zorder=6)
    else:
        ax.plot([x - 0.045, x + 0.045], [y - 0.045, y + 0.045],
                color=color, lw=1.5, solid_capstyle='round', zorder=6)
        ax.plot([x - 0.045, x + 0.045], [y + 0.045, y - 0.045],
                color=color, lw=1.5, solid_capstyle='round', zorder=6)

mark(0.64, 0.60, 'check', '#3a8a5e')
cn(0.84, 0.60, u'整栏相等：左边全部 = 右边全部', 9.5, INK)
mark(0.64, 0.30, 'cross', DIM)
cn(0.84, 0.30, u'逐项相等：离散谱 ≠ 闭测地线（错误读法）', 9.5, DIM)

# ── 数据性质 ────────────────────────────────────────────────────────
cn(RX0, 0.66, u'数据性质：示意', 9, DIM)
cn(RX0, 0.42, u'迹公式是整体等式；图中的线只表示"左栏各项汇成整栏"，', 8.8, DIM)
cn(RX0, 0.22, u'不表示任何一项与右边某一项相等。', 8.8, DIM)

fig.savefig(OUT, format='svg', bbox_inches='tight', pad_inches=0.10,
            metadata={'Date': None})
print(f'wrote {OUT}')

import cairosvg
cairosvg.svg2png(url=OUT, write_to='/tmp/af4-trace-ledger.png',
                 output_width=1700, background_color='white')
print('png -> /tmp/af4-trace-ledger.png')
