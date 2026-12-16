"""wealth-peak.svg — 全球成年人财富排名，双对数坐标：左端马斯克，右端最贫困的人

断言（全部来自 figs/wealth-peak-data.json 的数据快照，除非注明）：
  1. 第 1 至第 ~3,300 名是 Forbes 实时富豪榜（抓取当日）中净资产 ≥ 10 亿美元的全部个人/家族，
     名次 = 按净资产降序的下标。
  2. 第 ~5.5 万名以后是 WID 世界（市场汇率）成年人净个人财富分位门槛 thweal992j：
     第 p 分位的门槛画在名次 (1 − p/100)·N 处，N 为同年成年人口（20 岁以上）。
     p99 以上按 0.1 / 0.01 / 0.001 分位细分，p99.999 是 WID 最细的一档。
  3. 两段之间（10 亿美元到 p99.999 门槛）没有逐人数据，画作虚线（对数–对数线性插值）。
  4. 净财富 = $1 的位置：在 p7（−$70.9）与 p8（$22.7）之间线性插值。
     更靠右的成年人净财富 ≤ $1，大多为负，对数轴画不出，改在插图（symlog）里画。
  5. 非 Forbes 人物按公开申报或 Forbes 单篇估计取值（见 OTHERS），名次由上面的曲线反查。
  6. 中产区间：瑞信《全球财富报告 2015》的财富口径，美国 5 万–50 万美元（2015 年中价格），
     中国下限 2.8 万美元、上限为下限的 10 倍。
  7. 贫困线：世界银行 2025 年 6 月更新的国际贫困线 $3.00/人/日（2021 PPP），联合国 SDG 1.1
     采用同一条线；折成年收入 $1,095。它是收入线而非财富线，这里只作量级参照。
     人数取世界银行《Poverty, Prosperity, and Planet Report 2026》：2026 年 8.11 亿人。
数据性质：Forbes 与 WID 为原始数据；虚线段为插值；人物名次（非 Forbes 者）为反查。
"""
import json

import numpy as np
import matplotlib
matplotlib.rcParams['svg.fonttype'] = 'path'
matplotlib.rcParams['axes.unicode_minus'] = False
matplotlib.rcParams['text.parse_math'] = False
import matplotlib.pyplot as plt
from matplotlib.font_manager import FontProperties
from matplotlib.ticker import FixedLocator, NullLocator, NullFormatter

FONT = '/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc'
FP = FontProperties(fname=FONT)
FPB = FontProperties(fname='/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc')
BLUE = '#2f6db5'
NAVY = '#1f3f73'
ORANGE = '#e08a1e'
GREEN = '#3a9e6e'
RED = '#c8423b'
PURPLE = '#7a4fb3'
GREY, INK, FAINT = '#9aa0a6', '#33363b', '#e9ebee'
DATA = '/home/camus/work/quill/figs/wealth-peak-data.json'
OUT = '/home/camus/work/quill/source/images/wealth-peak/wealth-peak.svg'

D = json.load(open(DATA))
FX = D['usdcny']['rate']
N = D['wid']['adults']
WYEAR = D['wid']['year']

# ---- Forbes：≥ $10 亿的部分
forbes = [(name, w * 1e6) for name, w in D['forbes']]
bill = [(i + 1, name, w) for i, (name, w) in enumerate(forbes) if w >= 1e9]
NB = len(bill)
f_rank = np.array([r for r, _, _ in bill], float)
f_w = np.array([w for _, _, w in bill])
BY_NAME = {name: (i + 1, w) for i, (name, w) in enumerate(forbes)}

# ---- WID：分位门槛
thr = sorted((float(p), v) for p, v in D['wid']['threshold_usd'].items())
P = np.array([p for p, _ in thr])
T = np.array([v for _, v in thr])
i7, i8 = np.searchsorted(P, 7), np.searchsorted(P, 8)
P_ONE = 7 + (1 - T[i7]) / (T[i8] - T[i7])          # 净财富 = $1 的分位
R_ONE = (1 - P_ONE / 100) * N
pos = P >= 8
w_rank = np.concatenate([[R_ONE], (1 - P[pos] / 100) * N])
w_w = np.concatenate([[1.0], T[pos]])
w_rank, w_w = w_rank[::-1], w_w[::-1]               # 名次升序

def thr_at(p):
    return float(np.interp(p, P, T))

# 全曲线（名次升序、财富降序），用于反查
all_r = np.concatenate([f_rank, w_rank])
all_w = np.concatenate([f_w, w_w])

def rank_of(w):
    lr, lw = np.log10(all_r), np.log10(all_w)
    return 10 ** float(np.interp(-np.log10(w), -lw, lr))

# ---- 人物
FORBES_PEOPLE = [
    ('Elon Musk', '埃隆·马斯克'), ('Jeff Bezos', '杰夫·贝索斯'), ('Mark Zuckerberg', '马克·扎克伯格'),
    ('Bill Gates', '比尔·盖茨'), ('Jensen Huang', '黄仁勋'), ('Zhang Yiming', '张一鸣'),
    ('Ma Huateng', '马化腾'), ('Jack Ma', '马云'), ('Lei Jun', '雷军'), ('Wang Xingxing', '王兴兴'),
    ('Donald Trump', '唐纳德·特朗普'), ('Michael Jordan', '迈克尔·乔丹'), ('Sam Altman', '萨姆·奥特曼'),
    ('Taylor Swift', '泰勒·斯威夫特'), ('Cristiano Ronaldo', 'C 罗'),
]
# (中文名, 美元, 依据)
INR_2024 = 83.4                                     # 2024 年 5 月前后的卢比/美元
OTHERS = [
    ('乔·拜登', 10e6, 'Forbes 2024 估计'),
    ('拉胡尔·甘地', (20.39e7 - 0.4979e7) / INR_2024, '2024 竞选申报'),
    ('莫迪', 3.02e7 / INR_2024, '2024 竞选申报'),
]


def usd(w):
    """$ 金额的中文短写。"""
    for unit, name in ((1e12, '万亿'), (1e8, '亿'), (1e4, '万')):
        if w >= unit:
            v = w / unit
            s = f'{v:,.0f}' if v >= 100 else (f'{v:.1f}' if v >= 10 else f'{v:.2f}')
            return f'${s.rstrip("0").rstrip(".") if "." in s else s} {name}'
    return f'${w:,.0f}'


def cn_count(n):
    if n >= 1e8:
        return f'{n / 1e8:.1f} 亿'
    if n >= 1e4:
        return f'{n / 1e4:,.0f} 万'
    return f'{n:,.0f}'


# ================= 画布
XMIN, XMAX = 0.7, 1.6e10
YMIN, YMAX = 0.35, 3e12
# 让横纵每个数量级（decade）的像素长度相等：坐标区的高/宽必须等于
# log10(YMAX/YMIN) / log10(XMAX/XMIN)，不能再用拍脑袋的 0.69 高度。
FIG_W, FIG_H = 13.5, 18.0
AX_LEFT, AX_WIDTH = 0.075, 0.83
AX_BOTTOM = 0.10
XDEC = np.log10(XMAX / XMIN)
YDEC = np.log10(YMAX / YMIN)
AX_PER_DECADE = FIG_W * AX_WIDTH / XDEC
AX_HEIGHT = AX_PER_DECADE * YDEC / FIG_H
fig = plt.figure(figsize=(FIG_W, FIG_H))
ax = fig.add_axes([AX_LEFT, AX_BOTTOM, AX_WIDTH, AX_HEIGHT])
ax.set_xscale('log')
ax.set_yscale('log')
ax.set_xlim(XMIN, XMAX)
ax.set_ylim(YMIN, YMAX)
for s in ax.spines.values():
    s.set_color(GREY)
ax.tick_params(colors=INK, which='both')

# 网格
for k in range(0, 11):
    ax.axvline(10 ** k, color='#dcdfe4', lw=0.9, zorder=0)
for k in range(0, 13):
    ax.axhline(10 ** k, color='#dcdfe4', lw=0.9, zorder=0)

# ---- 中产区间（瑞信 2015）
CN_LO, US_LO = 28000, 50000
ax.axhspan(CN_LO, CN_LO * 10, color=GREEN, alpha=0.10, lw=0, zorder=1)
ax.axhspan(US_LO, US_LO * 10, facecolor='none', edgecolor=BLUE, alpha=0.55, lw=0.9, ls=(0, (4, 3)), zorder=1)
ax.text(1.0, CN_LO / 1.06, f'中国中产  $2.8 万–28 万 / 成年人（≈ ¥{CN_LO * FX / 1e4:.1f} 万–{CN_LO * 10 * FX / 1e4:.0f} 万）',
        fontproperties=FP, fontsize=9.5, color=GREEN, va='top', zorder=6)
ax.text(1.0, US_LO * 10 / 1.25, '美国中产  $5 万–50 万 / 成年人（虚线框）',
        fontproperties=FP, fontsize=9.5, color=BLUE, va='top', zorder=6)
ax.text(1.0, CN_LO / 2.1, '城市中产区间：瑞信《全球财富报告 2015》财富口径，2015 年价格；中国上限 = 下限 × 10',
        fontproperties=FP, fontsize=8, color=GREY, va='top', zorder=6)

# ---- 国际贫困线
POV = 3.00 * 365
ax.axhline(POV, color=RED, lw=1.1, ls=(0, (6, 3)), zorder=2)
ax.text(1.0, POV * 1.18, f'联合国 / 世界银行国际贫困线  $3.00 / 人 / 日 → 年收入 ${POV:,.0f}（≈ ¥{POV * FX:,.0f}）',
        fontproperties=FP, fontsize=9.5, color=RED, va='bottom', zorder=6)
ax.text(1.0, POV / 1.18, '2026 年约 8.11 亿人低于此线；这是收入线（2021 PPP），不是财富线，只作量级参照',
        fontproperties=FP, fontsize=8, color=RED, alpha=0.85, va='top', zorder=6)

# ---- $1 线
ax.axhline(1, color=INK, lw=0.8, alpha=0.5, zorder=2)

# ---- 曲线
ax.step(f_rank, f_w, where='post', color=NAVY, lw=1.6, zorder=4,
        label=f'Forbes 实时富豪榜，{D["fetched"]}：净资产 ≥ $10 亿的 {NB:,} 人逐人画出')
gap_r = np.array([f_rank[-1], w_rank[0]])
gap_w = np.array([f_w[-1], w_w[0]])
ax.plot(gap_r, gap_w, color=GREY, lw=1.4, ls=(0, (3, 2)), zorder=3, label='两段之间无逐人数据：对数插值')
ax.plot(w_rank, w_w, color=BLUE, lw=2.0, zorder=4,
        label=f'WID 全球成年人净财富分位门槛，{WYEAR} 年（{N / 1e8:.1f} 亿成年人，市场汇率）')
ax.axvline(N, color=GREY, lw=0.9, ls=(0, (2, 2)), zorder=2)
ax.text(N / 1.06, 2.2e11, f'全部 {N / 1e8:.1f} 亿成年人', rotation=90, fontproperties=FP,
        fontsize=8.5, color=GREY, ha='right', va='top')

# ---- 分布标志点（WID）
marks = [
    (99.999, '前 0.001%', 'left'),
    (99.9, '前 0.1%', 'right'),
    (99, '前 1%：百万美元富翁', 'right'),
    (90, '前 10%', 'right'),
    (50, '中位数', 'left'),
    (10, '最穷 10% 的上沿', 'left'),
]
for p, name, side in marks:
    r, w = (1 - p / 100) * N, thr_at(p)
    ax.plot(r, w, 'o', ms=5.5, mfc='white', mec=BLUE, mew=1.5, zorder=5)
    right_side = side == 'right'
    ax.annotate(f'{name}  ≥ {usd(w)}\n第 {cn_count(r)} 名', (r, w),
                xytext=(8, 5) if right_side else (-9, -2), textcoords='offset points',
                ha='left' if right_side else 'right', va='bottom' if right_side else 'top',
                fontproperties=FP, fontsize=8.5, color=BLUE, zorder=6)

# $1 点
ax.plot(R_ONE, 1, 'o', ms=7, color=INK, zorder=6)
ax.annotate(f'净财富 = $1\n第 {R_ONE / 1e8:.1f} 亿名', (R_ONE, 1), xytext=(-10, 4),
            textcoords='offset points', ha='right', va='bottom', fontproperties=FPB, fontsize=9.5,
            color=INK, zorder=6)
ax.annotate('', xy=(R_ONE * 1.02, YMIN * 1.05), xytext=(R_ONE * 1.02, 0.85),
            arrowprops=dict(arrowstyle='-|>', color=INK, lw=1.2), zorder=6)
ax.text(R_ONE / 1.08, 0.52, f'此后还有 {(N - R_ONE) / 1e8:.1f} 亿人：净财富 ≤ $1，多数为负 →',
        fontproperties=FP, fontsize=9, color=INK, ha='right', va='center', zorder=6)

# ---- Forbes 人物：标签排成一列，引线连到点上
pts = []
for en, cn in FORBES_PEOPLE:
    r, w = BY_NAME[en]
    pts.append((r, w, f'{cn}  {usd(w)}  · 第 {r:,} 名'))
COL_X = 10 ** 4.55
ly = np.log10([w for _, w, _ in pts])
GAP = 0.225
lab = ly.copy()
for _ in range(500):                                # 简单排斥：保持最小间距，向两侧挤开
    moved = False
    for i in range(1, len(lab)):
        if lab[i - 1] - lab[i] < GAP:
            d = (GAP - (lab[i - 1] - lab[i])) / 2
            lab[i - 1] += d
            lab[i] -= d
            moved = True
    if not moved:
        break
for (r, w, text), y in zip(pts, lab):
    ax.plot(r, w, 'o', ms=6, color=ORANGE, mec='white', mew=0.8, zorder=7)
    ax.annotate(text, (r, w), xytext=(COL_X, 10 ** y), textcoords='data', ha='left', va='center',
                fontproperties=FP, fontsize=9, color=INK, zorder=7,
                arrowprops=dict(arrowstyle='-', color=ORANGE, lw=0.6, alpha=0.7,
                                shrinkA=0, shrinkB=3))

# ---- 其他人物：位置由曲线反查，标签放在点的左侧
others = []
for cn, w, basis in OTHERS:
    others.append((rank_of(w), w, f'{cn}  {usd(w)}（{basis}）· 约第 {cn_count(rank_of(w))} 名'))
oly = np.log10([w for _, w, _ in others])
olab = oly.copy()
for _ in range(500):
    moved = False
    for i in range(1, len(olab)):
        if olab[i - 1] - olab[i] < 0.2:
            d = (0.2 - (olab[i - 1] - olab[i])) / 2
            olab[i - 1] += d
            olab[i] -= d
            moved = True
    if not moved:
        break
for k, ((r, w, text), y) in enumerate(zip(others, olab)):
    ax.plot(r, w, 'D', ms=5.5, color=PURPLE, mec='white', mew=0.8, zorder=7)
    ax.annotate(text, (r, w), xytext=(r / 10 ** 0.55, 10 ** y), textcoords='data', ha='right',
                va='center', fontproperties=FP, fontsize=9, color=INK, zorder=7,
                arrowprops=dict(arrowstyle='-', color=PURPLE, lw=0.6, alpha=0.7, shrinkA=0, shrinkB=3))

# ---- 每个数量级的细分刻度：2–9 倍都画线，只标 2、3 两档
from matplotlib.ticker import LogLocator, FuncFormatter
SUBS_ALL = np.arange(2, 10)


def mantissa(v, pos):
    m = round(v / 10 ** np.floor(np.log10(v)))
    return f'{m}' if m in (2, 3) else ''


for axis in (ax.xaxis, ax.yaxis):
    axis.set_minor_locator(LogLocator(base=10, subs=SUBS_ALL, numticks=400))
    axis.set_minor_formatter(FuncFormatter(mantissa))
ax.tick_params(which='minor', length=2.5, width=0.5, colors=GREY, labelsize=6, pad=1.5)
for t in ax.get_xticklabels(minor=True):
    t.set_fontproperties(FP)
for t in ax.get_yticklabels(minor=True):
    t.set_fontproperties(FP)

ax.grid(which='minor', color=FAINT, lw=0.35, alpha=0.55, zorder=0)

# ---- 坐标轴：下 = 名次，上 = 分位，左 = 美元，右 = 人民币
xt = [10 ** k for k in range(0, 11)]
xl = ['1', '10', '100', '1 千', '1 万', '10 万', '100 万', '1000 万', '1 亿', '10 亿', '100 亿']
ax.xaxis.set_major_locator(FixedLocator(xt))
ax.set_xticklabels(xl, fontproperties=FP, fontsize=9.5)
ax.set_xlabel('财富名次（1 = 最富；对数；次刻度标注 2、3 倍）', fontproperties=FP, fontsize=11, color=INK)

top = ax.secondary_xaxis('top', functions=(lambda r: r / N * 100, lambda q: q / 100 * N))
qt = [1e-7, 1e-6, 1e-5, 1e-4, 1e-3, 1e-2, 1e-1, 1, 10, 50]
top.xaxis.set_major_locator(FixedLocator(qt))
top.xaxis.set_minor_locator(NullLocator())
top.set_xticklabels(['前 0.0000001%', '0.000001%', '0.00001%', '0.0001%', '0.001%', '0.01%', '0.1%', '1%', '10%', '50%'],
                    fontproperties=FP, fontsize=8.5, color=GREY)
top.tick_params(colors=GREY)
top.spines['top'].set_color(GREY)

yt = [10 ** k for k in range(0, 13)]
yl = ['$1', '$10', '$100', '$1 千', '$1 万', '$10 万', '$100 万', '$1000 万', '$1 亿', '$10 亿', '$100 亿',
      '$1000 亿', '$1 万亿']
ax.yaxis.set_major_locator(FixedLocator(yt))
ax.set_yticklabels(yl, fontproperties=FP, fontsize=9.5)
ax.set_ylabel('成年人净财富（美元，对数；次刻度标注 2、3 倍）', fontproperties=FP, fontsize=11, color=INK)

right = ax.secondary_yaxis('right', functions=(lambda u: u * FX, lambda c: c / FX))
right.set_yscale('log')
right.yaxis.set_major_locator(FixedLocator(yt))
right.yaxis.set_minor_locator(LogLocator(base=10, subs=SUBS_ALL, numticks=400))
right.yaxis.set_minor_formatter(NullFormatter())
right.set_yticklabels(['¥1', '¥10', '¥100', '¥1 千', '¥1 万', '¥10 万', '¥100 万', '¥1000 万', '¥1 亿', '¥10 亿',
                       '¥100 亿', '¥1000 亿', '¥1 万亿'], fontproperties=FP, fontsize=9.5)
right.set_ylabel(f'人民币（对数；1 美元 = {FX:.4g} 元，欧洲央行 {D["usdcny"]["date"]}）',
                 fontproperties=FP, fontsize=10, color=INK)
right.tick_params(colors=INK)

from matplotlib.lines import Line2D
h, l = ax.get_legend_handles_labels()
h += [Line2D([], [], marker='o', ls='', color=ORANGE, mec='white', ms=7),
      Line2D([], [], marker='D', ls='', color=PURPLE, mec='white', ms=6)]
l += ['人物：Forbes 实时榜', '人物：公开申报或 Forbes 单篇估计（名次由曲线反查）']
order = [0, 1, 2, 3, 4]
leg = fig.legend([h[k] for k in order], [l[k] for k in order], loc='lower left', bbox_to_anchor=(0.07, 0.9034),
                 ncol=2, prop=FP, frameon=False, columnspacing=1.6, handlelength=2.4)
for t in leg.get_texts():
    t.set_fontproperties(FP)
    t.set_fontsize(9)
    t.set_color(INK)

# ---- 插图：最底层 30%，symlog 画出负资产
ins = fig.add_axes([0.128, 0.1361, 0.387, 0.1329])
lo = P <= 30
ins.set_yscale('symlog', linthresh=10, linscale=0.6)
ins.axhspan(-2e5, 1, color=RED, alpha=0.06, lw=0)
ins.plot(P[lo], T[lo], '-o', ms=3, color=BLUE, lw=1.6, zorder=4)
ins.axhline(0, color=INK, lw=0.7)
ins.axhline(1, color=INK, lw=0.7, ls=(0, (2, 2)))
ins.axhline(POV, color=RED, lw=0.9, ls=(0, (6, 3)))
ins.axvline(P_ONE, color=INK, lw=0.7, ls=(0, (2, 2)))
ins.set_xlim(0, 30)
ins.set_ylim(-2e5, 1e4)
ins.set_yticks([-1e5, -1e3, -10, 0, 10, 1e3])
ins.set_yticklabels(['−$10 万', '−$1 千', '−$10', '0', '$10', '$1 千'],
                    fontproperties=FP, fontsize=7.5)
ins.set_xticks([0, 5, P_ONE, 10, 15, 20, 25, 30])
ins.set_xticklabels(['0', '5', f'{P_ONE:.1f}', '10', '15', '20', '25', '30'], fontproperties=FP, fontsize=7.5)
ins.set_title('放大最穷的 30%　横轴：从最穷数起的分位 %（线性）；纵轴：零点两侧各取对数，负值 = 负债大于资产', fontproperties=FP, fontsize=8.5,
              color=INK, loc='left', pad=4)
for s in ins.spines.values():
    s.set_color(GREY)
ins.tick_params(colors=INK, labelsize=7.5)
ins.text(9.0, -2.6e4, f'最穷 1%：净财富低于 −${-T[np.searchsorted(P, 1)]:,.0f}', fontproperties=FP,
         fontsize=7.5, color=RED, va='center')
ins.text(P_ONE + 0.6, -150, f'p0–p{P_ONE:.1f}：约 {(N - R_ONE) / 1e8:.1f} 亿人净财富 ≤ $1\n'
         '瑞信 2015：北美、欧洲有大量成年人落在最低十分位（年轻人容易借债）；\n非洲四成以上成年人位于全球最低的两个十分位',
         fontproperties=FP, fontsize=7.2, color=INK, va='center')
ins.text(29.5, POV / 1.4, '贫困线 $1,095/年', fontproperties=FP, fontsize=7.2, color=RED, ha='right', va='top')

# ---- 标题与出处
fig.text(0.075, 0.9743, '从马斯克到不名一文的人：全球成年人财富排名（双对数）', fontproperties=FPB, fontsize=17,
         color=INK, va='bottom')
fig.text(0.075, 0.9584, f'横轴是名次，纵轴是净财富（资产 − 负债）。左端一个人 {usd(f_w[0])}，'
         f'右端是 {N / 1e8:.1f} 亿成年人里的最后 {(N - R_ONE) / 1e8:.1f} 亿人，净财富不到 $1。',
         fontproperties=FP, fontsize=10.5, color=INK, va='bottom')
src = ('数据：Forbes Real-Time Billionaires（抓取于 {f}）；World Inequality Database，WID_data_WO-MER，thweal992j（{y} 年，'
       '20 岁以上成年人，夫妻均分，美元）；\n'
       '世界银行 June 2025 Update to Global Poverty Lines 与 Poverty, Prosperity, and Planet Report 2026；瑞信 Global Wealth Report 2015；\n'
       '拜登：Forbes 2024-06；莫迪、拉胡尔·甘地：2024 年人民院选举宣誓书（按 1 美元 = {inr} 卢比折算）。'
       'Forbes 段为 {d} 当日数据，WID 段为 {y} 年分布，两者口径与年份不同，衔接处以虚线示意；\n'
       '人物均为在世者。').format(f=D['fetched'], y=WYEAR, inr=INR_2024, d=D['fetched'])
fig.text(0.075, 0.011, src, fontproperties=FP, fontsize=7.6, color=GREY, va='bottom', linespacing=1.5)

fig.savefig(OUT, facecolor='white')
print(OUT)
print('NB', NB, 'P_ONE', round(P_ONE, 3), 'R_ONE', round(R_ONE), 'below $1', round(N - R_ONE))
for r, w, t in pts + others:
    print(t)
