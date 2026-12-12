---
title: 角落里的光
tags:
  - lin-hai
  - glimmering-corner
  - music-analysis
subtitle: 林海《微光角落》的织体、调性与城市光影
categories:
  - 音乐
  - 音乐分析
date: 2026-12-09 19:10:38
---


```lyl
[staves "{--}"]

\staff "1" \key c \major \numericTimeSignature \time 4/4 \clef "treble" \tempo 4=112 b'4\rest b2\rest \stemDown e4\mf \\
\staff "2" \clef "bass" R1 | %1

\staff "1" \key c \major \numericTimeSignature \time 4/4 c''1 \\
\staff "2" \stemDown a,8([ e' b' c] <e a>2) | %2

\staff "1" \key c \major \numericTimeSignature \time 4/4 \stemDown b''2. e,4 \\
\staff "2" \stemDown g8([ b e <g b>~] <g b>2) | %3

\staff "1" \key c \major \numericTimeSignature \time 4/4 a''1 \\
\staff "2" \stemDown f,,8([ c' a' c] <e a>2) | %4

\staff "1" \key c \major \numericTimeSignature \time 4/4 \stemDown g''2 c,4 d8[ e] \\
\staff "2" \stemDown e,8([ c' d g] g2) | %5

\staff "1" \key c \major \numericTimeSignature \time 4/4 \stemDown <a' f'>2. <e' g>8[ <d f>] \\
\staff "2" \stemUp d,,8([ a' f' a] \stemDown d[ e] f4) | %6

\staff "1" \key c \major \numericTimeSignature \time 4/4 \stemDown d'8([ c b a] \stemUp <gs e'>[ <b gs'> <d b'> <f d'>)] \\
\staff "2" \stemDown <e, d'>2 <e, e'> \\
\staff "1" \stemUp e'4 s2. | %7

\staff "1" \key c \major \numericTimeSignature \time 4/4 s2. \stemDown gs'8[ g] \\
\staff "2" \stemDown a,8([ e' b' c] e[ a)] \stemUp a,,4 \\
\staff "1" \stemUp <f' d'>4 <e c'>2 e4 | %8
```

《微光角落》收在林海 2002 年的专辑《流动的城市》里。那是他与风潮唱片合作的唯一一张纯钢琴专辑，也是他唯一出版过乐谱的专辑；唱片入围了 2003 年第 14 届金曲奖“最佳流行音乐演奏专辑奖”。整张唱片写城市：一年四季、从早到晚不断变化的光影，街道、巷口、夜里的窗。标题里的“角落”不是地理意义上的偏僻，而是城市里光刚好落下的那一小块地方。

全曲 116 小节，4/4 拍，A 小调。第一小节几乎空着，只有第四拍的一个 E；第二小节主题才出现：右手从 C6 开始，一个音一个音地下行到 E5，左手在下面走一条 A–G–F–E–D–E 的下降低音。这条下行的线是整首曲子的骨架。

本文要说明的是：这首曲子的“微光”不是靠转调写出来的。它靠的是同一条下行线在不同音区、不同密度里的重复与加高；全曲只有一次真正的离开——中段十六小节的 D 大调，像一扇突然打开的窗。窗关上之后，音乐回到原来的角落，但尾声的和弦里多了两个音，光留在了和弦内部。

<!-- more -->

谱面如下（116 小节，4/4）：

{% lilylet "lilylet/glimmering-corner.lyl" %}

## 一、曲式：主歌、副歌与过门

如果把流行歌曲的术语借过来，这首 116 小节的曲子可以分成这样几块：

| 段落 | 小节 | 材料 |
|---|---|---|
| 主歌 | 1–18 | 主题两次：1–11；12–18（第二次结尾在第 18 小节出现变奏） |
| 副歌 | 19–34 | 高音区；19–20 进入，25–28 到高点，29–33 收束，34 与过门重叠 |
| 过门 | 34–37 | 四小节，37 小节只剩五个音 |
| 主歌再现 | 38–56 | 38–52 与 2–16 逐音相同；53–56 回到第 17 小节的尾句材料，54–56 有变化 |
| 过门二 | 57–73 | 新过渡，66–67 到全曲最高音，73 与副歌再现重叠 |
| 副歌再现 | 73–87 | 与 20–33 基本一致（74–85 与 20–31 逐音相同，86–87 为变化收尾） |
| 桥段 | 88–103 | D 大调；88 是入口，89–96 是新的第三主题，97–103 转向 |
| 尾段：中段主题再现 | 104–114 | 89–96 的主题移回 A 小调（106–108 与 92–94 逐音对位），109 到 ff，113 回到 p |
| 尾声 | 115–116 | 低音 A 持续，末和弦加七、九、十一音 |

从调性上看，全曲是一条“A 小调—D 大调—A 小调”的弧线。主歌与副歌都在 A 小调里（调号写作 C 大调），靠 G 与 G♯ 的交替区分自然小调与和声小调；桥段（88–103）转入 D 大调，是唯一的调性离开；尾段回到 A 小调。下面的分析用功能和声的术语：主功能 T、属功能 D、下属功能 S；正格终止（PAC/IAC）、半终止（HC）；调式交替（mixture）；副属和弦与临时主音化（tonicization）；下行五度模进与半音模进。所用框架依 Open Music Theory 第二版（下称 OMT）[^omt]。

主歌是整个结构的核心，它分两次陈述。第一次是第 1–11 小节：第 1 小节只有第四拍的一个 E，第 2–8 小节是主题本体，第 9–11 小节是主歌内部的抬升。第二次是第 12–18 小节：第 12 小节重述主题的开头，第 17 小节回到第 7 小节的主题尾句，第 18 小节用一个半减七色彩的新和弦收尾——这就是第二次陈述结尾的变奏。副歌从第 19 小节开始，标志是音区突然抬高；第 34–37 小节才是过门。把这三段的界线认清，后面的重复与再现才有意义。桥段（88–103）里还有第三个主题（89–96），它既不属于主歌，也不属于副歌；尾段（104–114）会把它移回 A 小调再现。

### 反复出现的动机

1. **下行六音** C–B–A–G–F–E：第 2–7 小节，38–43 小节原样重复；第 17、53 小节只回来后半句。
2. **抬升属链** B 大三 → E 大三 → A 小调：第 9–11 小节，45–47 小节原样重复。
3. **副歌高音区琶音**：第 19–20、25–28 小节，74–75、80–83 小节变化重复。
4. **中段主题**：第 89–96 小节（D 大调），第 104–114 小节移回 A 小调再现（106–108 与 92–94 逐音对位）。
5. **G♯ 减七与 2/4 拍**：第 97 小节（F–G♯–B–D 的四次重复）与第 99 小节（全曲唯一的 2/4），是 D 大调段转向 A 小调的铰链。
6. **收尾琶音**：第 116 小节，把 A 小调和弦从 E 向上铺开，最后落在 B。

前两个动机属于主歌，第三个属于副歌，第四个是中段主题，第五个是桥段的铰链，第六个是尾声。

## 二、主歌（m. 1–18）

```lyl.play
[title "m. 1-8"]

\staff "1" \key c \major \numericTimeSignature \time 4/4 \clef "treble" \tempo 4=112 b'4\rest b2\rest \stemDown e4\mf \\
\staff "2" \clef "bass" R1 | %1

\staff "1" \key c \major \numericTimeSignature \time 4/4 c''1 \\
\staff "2" \stemDown a,8([ e' b' c] <e a>2)_\markup "i" | %2

\staff "1" \key c \major \numericTimeSignature \time 4/4 \stemDown b''2. e,4 \\
\staff "2" \stemDown g8([ b e <g b>~]_\markup "v6" <g b>2) | %3

\staff "1" \key c \major \numericTimeSignature \time 4/4 a''1 \\
\staff "2" \stemDown f,,8([ c' a' c] <e a>2)_\markup "VI7" | %4

\staff "1" \key c \major \numericTimeSignature \time 4/4 \stemDown g''2_\markup "III6" c,4 d8[ e] \\
\staff "2" \stemDown e,8([ c' d g] g2) | %5

\staff "1" \key c \major \numericTimeSignature \time 4/4 \stemDown <a' f'>2._\markup "iv9" <e' g>8[ <d f>] \\
\staff "2" \stemUp d,,8([ a' f' a] \stemDown d[ e] f4) | %6

\staff "1" \key c \major \numericTimeSignature \time 4/4 \stemDown d'8([ c b a] \stemUp <gs e'>[_\markup "V7" <b gs'> <d b'> <f d'>)] \\
\staff "2" \stemDown <e, d'>2 <e, e'> \\
\staff "1" \stemUp e'4 s2. | %7

\staff "1" \key c \major \numericTimeSignature \time 4/4 s2. \stemDown gs'8[ g] \\
\staff "2" \stemDown a,8([ e' b' c] e[ a)] \stemUp a,,4 \\
\staff "1" \stemUp <f' d'>4_\markup "i" <e c'>2 e4 | %8
```

第 1 小节只留一个 E5 在第四拍上，像先亮起来的一粒光。第 2–8 小节的和声是 i–v6–VI7–III6–iv9–V7–i：低音从 A 逐级下行到 G、F、E、D、E，再回到 A。低音的级进让五个不同的和弦听起来只是一个主功能的延长（prolongation）：v6（Em/G）与 III6（C/E）都以三音为低音，避免低音跳进；VI7（Fmaj7）与 iv9（Dm 加九音、十一音）的七音、九音是色彩音，不改变功能。第 6 小节的 D 小调上叠了 E 与 G，第 7 小节的 E7 才把导音 G♯ 正式带出来。第 8 小节回到 i，但旋律停在 F（主和弦的六音）而不是 A，所以这是一个不完满正格终止（IAC），不是 PAC；属准备在第 7 小节，G♯ 在低音之上解决到 A。

第 3 小节的 v 是自然小调的 v（Em/G），不是和声小调的 V；导音 G♯ 直到第 7 小节才出现。自然小调与和声小调的交替（modal mixture）是这首曲子的第一种调式色彩：同一间屋子，有时点自然音的灯，有时点导音的灯。低音的下行 A–G–F–E–D–E–A 是一条级进线，和弦只是挂在这条线上的不同颜色。

```lyl.play
[title "m. 9-11"]

\staff "1" \clef "treble" \key c \major \numericTimeSignature \time 4/4 \stemDown \tempo 4=112 <fs ds'>4_\markup "V/V" <ds' c'> <e b'> <fs a> \\
\staff "2" \clef "bass" \stemDown b,8([ fs' a ds] fs a4.) | %9

\staff "1" \key c \major \numericTimeSignature \time 4/4 c2\rest \stemDown e8[ a b d] \\
\staff "2" \stemDown e,8([ a b d)] d,2\rest \\
\staff "1" <e' b'>1_\markup "i6/4" | %10

\staff "1" \key c \major \numericTimeSignature \time 4/4 \stemDown <gs' e'>2_\markup "V" b8\rest e( ds[ e)] \\
\staff "2" \stemDown <e, d'>2 \stemUp e, | %11
```

第 9–11 小节仍是主歌，但和声从主功能转向属功能：第 9 小节的 B 大三（B–D♯–F♯）是 V/V，把 E 临时主音化；第 10 小节的 Am/E 是 i6/4，即终止四六和弦（cadential 6/4），它在 OMT 的乐句模型里属于属功能的延长；第 11 小节的 E 大三（E–G♯–B）才是真正的 V。三个小节构成 V/V–i6/4–V 的属准备，第 12 小节回到 i。这里的 6/4 不是独立和弦，而是属上的双倚音（double appoggiatura），把 V 的到来推迟了两拍。

```lyl.play
[title "m. 12-18"]

\staff "1" \clef "treble" \key c \major \numericTimeSignature \time 4/4 \stemDown \tempo 4=112 c''2~ \chords "Am" c8[ e, a c] \\
\staff "2" \clef "bass" \stemDown a,8([ e' b' c] <e a>2)_\markup "i" | %12

\staff "1" \key c \major \numericTimeSignature \time 4/4 \stemDown b''2 \chords "Em/G" e,4 f8[ g] \\
\staff "2" \stemDown g,8([ b' e g] b2) | %13

\staff "1" \key c \major \numericTimeSignature \time 4/4 \stemDown c'8[_\markup "VI" b c d] \chords "F" c[ a' g f] \\
\staff "2" \stemDown f,,8([ c' a' c] a'2) \\
\staff "1" \stemUp a''2~ a8[ c b a] | %14

\staff "1" \key c \major \numericTimeSignature \time 4/4 \stemDown <f' g>8[_\markup "III" e e d] \stemUp \chords "C" c4 d8[ e] \\
\staff "2" \stemDown c,8([ g' d' e] g2) \\
\staff "1" \stemUp g''4 s2. | %15

\staff "1" \key c \major \numericTimeSignature \time 4/4 \stemDown <a' f'>2~_\markup "iv" \chords "Dm" <a f'>8[ <d f> <e g> <d f>] \\
\staff "2" \stemUp d,,8([ a' f' a] \stemDown d[ e] f4) | %16

\staff "1" \key c \major \numericTimeSignature \time 4/4 \stemDown e'8[ c b a] \chords "E7" gs[ b d f] \\
\staff "2" \stemDown <e, d'>2_\markup "V7" \stemUp e, \\
\staff "1" \stemUp d'2 e8[ gs b d] | %17

\staff "1" \key c \major \numericTimeSignature \time 4/4 <g'' bf cs f>1_\markup "iiø7/VI"\arpeggio \chords "Gm7b5" \\
\staff "2" \stemDown a,8[ g' a bf] c[ cs f g] | %18
```

第 12 小节开始主歌的第二次陈述，和声与第一次基本相同（i–v6–VI–III–iv–V7），但第 18 小节换成一个半减七和弦（G–B♭–D♭–F）。按功能读，它是 F 大调上的 iiø7，即 iiø7/VI：主歌在最后一小节临时主音化 VI（F），但没有解决到 F，而是直接被副歌的 A7（V7/iv）接走。两个段落在这里重叠（phrase overlap）：主歌的终止没有落地，副歌的属七已经响起。演奏上，这一段的低音级进要连，和弦转换不要另加重音；第 8 小节的终止前留一次呼吸，踏板在每次换和弦时抬起（第 3、4 小节的 v6 与 VI7 各换一次）。第 9–11 小节的 B 大三只是把灯调亮，力度要留给后面的副歌。

## 三、副歌（m. 19–34）

```lyl.play
[title "m. 19-24"]

\staff "1" \clef "treble" \key c \major \numericTimeSignature \time 4/4 \stemDown \tempo 4=112 <g'' a e'>2~_\markup "V7/iv" \chords "A7" <g a e'>8[ e'( f g)] \\
\staff "2" \clef "treble" \stemDown <a a'>8[ b' cs e] a2 | %19

\staff "1" \key c \major \numericTimeSignature \time 4/4 \stemDown g'''4 f~ f8[ e d c] \chords "Dm7" \\
\staff "2" \stemUp <d e'>8[_\markup "iv7" a' <f d'> a] d[ a f a] | %20

\staff "1" \key c \major \numericTimeSignature \time 4/4 \stemDown b''2 \chords "G" b,8\rest g'( fs[ g)] \\
\staff "2" \stemUp <g a'>8[_\markup "VII" d' g d] g[ d b d] | %21

\staff "1" \key c \major \numericTimeSignature \time 4/4 \stemDown f''4 \chords "C" e~ e8[ d c b] \\
\staff "2" \stemUp <c d'>8[_\markup "III" g' <e c'> g] c[ g e g] | %22

\staff "1" \key c \major \numericTimeSignature \time 4/4 \stemDown a''2 \chords "F" e8([ f a c)] \\
\staff "2" \stemUp <f, g'>8[_\markup "VI" c' <a f'> c] f[ c a c] | %23

\staff "1" \key c \major \numericTimeSignature \time 4/4 \stemDown e''4_\markup "iv" \chords "Dm" d2 a4 \\
\staff "2" \stemUp b8[ a' f a] d[ a f b,] | %24
```

副歌的和声核心是一条下行五度的模进（descending-fifths sequence）：A7–Dm7–G–C–F（第 19–23 小节），根音 A–D–G–C–F 每小节下行一个五度。A7 是 V7/iv，把 D 小调临时主音化；Dm7 是 iv7；G 是 VII；C 是 III；F 是 VI。除 A7 的 C♯（副属导音）与 G 的 F♯（多利亚六度）外，整条模进都在 A 小调/C 大调的自然音阶内。低音下行、旋律上行（E6–F6–G6），两条线反向拉开，这是副歌“抬升”的来源。

```lyl.play
[title "m. 25-34"]

\staff "1" \clef "treble" \key c \major \numericTimeSignature \time 4/4 \stemDown \tempo 4=112 gs''4 <gs f'>_\markup "V7♭9" <a e'> <b d> \\
\staff "2" \clef "bass" \stemDown e,8[ b'] d e4 e,8 \stemUp e,4 | %25

\staff "1" \key c \major \numericTimeSignature \time 4/4 <a'' e'>1_\markup "i" \chords "Am" \\
\staff "2" \stemDown a,8([ e' g a] b[ d e g)] | %26

\staff "1" \key c \major \numericTimeSignature \time 4/4 b'16\rest \stemDown a([ b cs] d[ e f g] a8)[ <g e'>( <a f'> <bf g'>)] \\
\staff "2" \stemDown <a cs g'>2 \stemUp a, | %27

\staff "1" \key c \major \numericTimeSignature \time 4/4 \stemDown <bf'' g'>4_\markup "♭VII" \chords "Gm/D" <a f'>~ <a f'>8[ <g e'> <f d'> <e c'>] \\
\staff "2" \stemUp d,,8[ a' f' a] \stemDown d[ e] f4 | %28

\staff "1" \key c \major \numericTimeSignature \time 4/4 \stemDown d'8[ e f g] \chords "G" a[ g fs g] \\
\staff "2" \stemDown g,8([ f' b d] <f g b>2) | %29

\staff "1" \key c \major \numericTimeSignature \time 4/4 \stemDown <a'' f'>4_\markup "VI" \chords "F" <g e'>~ <g e'>8[ <f d'> <e c'> <d b'>] \\
\staff "2" \stemDown c,8([ g' d' e] <g c>2) | %30

\staff "1" \key c \major \numericTimeSignature \time 4/4 \stemDown c'8[ b c d] \chords "Am" c2 \\
\staff "1" \stemUp a''2 a8\rest e ds[ e] \\
\staff "2" \stemDown f,,8([ c' a' c] <e a>2)_\markup "VI–i–V" | %31

\staff "1" \key c \major \numericTimeSignature \time 4/4 s4 \stemDown f'8[ f~] \chords "Am" f[ e d c] \\
\staff "1" \stemUp <g'' e'>4_\markup "i–V" d'~ d8[ c b a] \\
\staff "2" \stemDown b,8([ a' d e] f a4.) | %32

\staff "1" \key c \major \numericTimeSignature \time 4/4 \tempo 4=107 \stemDown b'8[\p c cs d] \chords "E7" ds e4 d8 \\
\staff "1" \stemUp gs''2 s4 c8[ b] \\
\staff "2" \stemDown <e, d'>2_\markup "V7" \stemUp e, | %33

\staff "1" \key c \major \numericTimeSignature \time 4/4 \stemDown <c' a'>2_\markup "i" s2 \chords "Am" \\
\staff "2" \stemDown a,8[ e' b' c] s2 | %34
```

第 25–28 小节是模进的继续与变体：第 25 小节的 E7♭9（E–G♯–B–D–F）把属功能加重；第 26 小节回到 i；第 27 小节是一段音阶跑动（A–B–C♯–D–E–F–G–A）；第 28 小节的 Gm/D 是 ♭VII 的借用（调式交替）。第 29–33 小节是副歌的终止区：F–G–C（VI–VII–III）、F–C–Am–E（VI–III–i–V）、Em–Dm–C–G/B–Am（v–iv–III–V6–i），最后停在第 33 小节的 E7 上。副歌以半终止（HC）收尾，属功能不解决，直接进入过门；第 34 小节前半的 i 仍是副歌的落点，后半才换过门的音型，所以副歌与过门在第 34 小节重叠，分解曲谱里副歌只给出这一小节的前半。副歌不必加快，靠音区与音色把音乐抬起来；左手五度模进每换一个和弦换一次踏板，句尾（第 23、28 小节）留呼吸。

## 四、过门（m. 34–37）

```lyl.play
[title "m. 34-37"]

\staff "1" \clef "treble" \key c \major \numericTimeSignature \time 4/4 \stemDown \tempo 4=107 <c' a'>2~_\markup "i" \stemUp <c a'>8[ c, c g'] \\
\staff "2" \clef "bass" \stemDown a,8[ e' b' c~] c2 | %34

\staff "1" \key c \major \numericTimeSignature \time 4/4 \stemUp fs4 d'8[ fs,] e2 \\
\staff "2" \stemDown <d, c'>2 <c g'> \\
\staff "1" \stemDown e2 <d e> | %35

\staff "1" \key c \major \numericTimeSignature \time 4/4 \stemUp d8[ f a c] <d, b'>4 a' \\
\staff "2" \stemDown <bf, f'>2 <b fs'> | %36

\staff "1" \key c \major \numericTimeSignature \time 4/4 \stemUp <e b'>2._\markup "V" \stemDown e'4 \\
\staff "2" \stemDown <e, gs>2. d4\rest | %37
```

第 34–37 小节是四小节的过门。第 34 小节还带着副歌的尾巴，第 35–36 小节只剩短小的音型，第 37 小节只有五个音，最后两拍完全空出来。和声上它停在属功能（第 37 小节的 E–G♯–B），不解决，把副歌的半终止延长到下一段主歌的入口。它的作用只有一个：把副歌的高音收回地面，让主歌再现从低处重新开始。这四小节本身就是呼吸：第 37 小节的两拍空出来，踏板在这里抬起，让下一段主歌从干净的和声开始。

## 五、主歌再现（m. 38–56）

```lyl.play
[title "m. 38-52"]

\staff "1" \clef "treble" \key c \major \numericTimeSignature \time 4/4 \tempo 4=107 c''1 \\
\staff "2" \clef "bass" \stemDown a,8([ e' b' c] <e a>2) | %38

\staff "1" \key c \major \numericTimeSignature \time 4/4 \stemDown b''2. e,4 \\
\staff "2" \stemDown g8([ b e <g b>~] <g b>2) | %39

\staff "1" \key c \major \numericTimeSignature \time 4/4 a''1 \\
\staff "2" \stemDown f,,8([ c' a' c] <e a>2) | %40

\staff "1" \key c \major \numericTimeSignature \time 4/4 \tempo 4=112 c4\rest \stemDown d8[\mp g(] g2) \\
\staff "2" \stemDown e,8[ c'] d,4\rest d2\rest \\
\staff "1" \stemUp g''2 c,4 d8[ e] | %41

\staff "1" \key c \major \numericTimeSignature \time 4/4 \stemDown <a' f'>2 b8\rest <d f> <e g>[ <d f>] \\
\staff "2" \stemUp d,,8([ a' f' a] \stemDown d[ e] f4) | %42

\staff "1" \key c \major \numericTimeSignature \time 4/4 \stemDown d'8[ c b a] gs[ b d f] \\
\staff "2" \stemDown <e, d'>2 <e, e'> \\
\staff "1" \stemUp e'4 s e8[ gs b d] | %43

\staff "1" \key c \major \numericTimeSignature \time 4/4 s2. \stemDown gs'8[ g] \\
\staff "2" \stemDown a,8[ e' b' c] e[ a] \stemUp a,,4 \\
\staff "1" \stemUp <f' d'>4 <e c'>2 e4 | %44

\staff "1" \key c \major \numericTimeSignature \time 4/4 \stemDown <fs ds'>4 <ef' c'> <e b'> <fs a> \\
\staff "2" \stemDown b,8[ fs' a ds] fs a4. | %45

\staff "1" \key c \major \numericTimeSignature \time 4/4 c2\rest \stemDown e8[ a b d] \\
\staff "2" \stemDown e,8([ a b d)] d,2\rest \\
\staff "1" <e' b'>1 | %46

\staff "1" \key c \major \numericTimeSignature \time 4/4 \stemDown <gs' e'>2 b8\rest f'16[ e] ds8[ e] \\
\staff "2" \stemDown <e, d'>2 \stemUp e, | %47

\staff "1" \key c \major \numericTimeSignature \time 4/4 \stemDown c''2~ c8[ e, a c] \\
\staff "2" \stemDown a,8([ e' b' c] <e a>2) | %48

\staff "1" \key c \major \numericTimeSignature \time 4/4 c4\rest \stemDown e8[ g] b2 \\
\staff "2" \stemDown g,8([ b')] d,4\rest d2\rest \\
\staff "1" \stemUp b''2 e,4 f8[ g] | %49

\staff "1" \key c \major \numericTimeSignature \time 4/4 \stemDown c'8[ b c d] b\rest a'[ g f] \\
\staff "2" \stemDown f,,8[ c' a' c] <a' c>2 \\
\staff "1" \stemUp a''2~ a8[ c b a] | %50

\staff "1" \key c \major \numericTimeSignature \time 4/4 \stemDown f'8[ e e d] e,2\rest \\
\staff "2" \stemDown c,8([ g' d' e] g2) \\
\staff "1" \stemUp g''2( c,4 d8[ e)] | %51

\staff "1" \key c \major \numericTimeSignature \time 4/4 \stemDown <a' f'>2~ <a f'>8[ <d f> <e g> <d f>] \\
\staff "2" \stemUp d,,8([ a' f' a] \stemDown d[ e] f4) | %52
```

第 38–52 小节与第 2–16 小节逐音相同（38 = 2，45 = 9，52 = 16）：主歌的两次陈述连同抬升段被原样搬了回来。全曲的结构因此不是“呈示—发展—再现”，而是一个循环；主题说完，走一段，再原样说一遍。和声也原样重复：i–v6–VI7–III6–iv9–V7–i，接着 V/V–i6/4–V。

```lyl.play
[title "m. 53-56"]

\staff "1" \clef "treble" \key c \major \numericTimeSignature \time 4/4 \stemDown \tempo 4=112 d'8[ c b a] gs[ b d f] \\
\staff "2" \clef "bass" \stemDown <e, d'>2 \stemUp e, \\
\staff "1" \stemUp e'2 e8[ gs b d] | %53

\staff "1" \key c \major \numericTimeSignature \time 4/4 \stemDown <f' d'>4 <e c'>2 <b e>4 \\
\staff "2" \stemDown a,8([ e' b' c] e g4.) | %54

\staff "1" \key c \major \numericTimeSignature \time 4/4 \stemDown <fs ds'>4( <ds' c'> <d b'> e) \\
\staff "2" \stemDown <b, a'>2 <e gs d' e> | %55

\staff "1" \key c \major \numericTimeSignature \time 4/4 <c' a'>1 \\
\staff "1" c2\rest \stemUp e8[ g b d] \\
\staff "2" \stemDown a,8[ e'( b' c)] d,2\rest | %56
```

第 53–56 小节回到第 17 小节的主题尾句，第 54–56 小节有变化；主歌再现因此比第一次长，结尾也不再是第 18 小节那个半减七，而是直接进入过门二。

## 六、过门二（m. 57–73）

```lyl.play
[title "m. 57-60"]

\staff "1" \clef "treble" \key c \major \numericTimeSignature \time 4/4 \tempo 4=106 \stemUp <fs b>4\mp( \chords "D13" a8[ b] <d, e>4) \chords "Cadd9" b'\rest \\
\staff "2" \clef "bass" \stemDown <d, c'>2 <c g'>4 d\rest | %57

\staff "1" \key c \major \numericTimeSignature \time 4/4 \stemDown <a' e'>4( \chords "Fmaj9" d8[ g] <b, e>4) \chords "G6" b\rest \\
\staff "2" \stemDown <f, c'>2 <g d'>4 d\rest | %58

\staff "1" \key c \major \numericTimeSignature \time 4/4 \stemDown <b' c>8([ \chords "Am" d e c] \stemUp <e, a>) \chords "Fmaj7" b'\rest <d, g> \chords "Em7" b'\rest \\
\staff "2" \stemDown <a e'>2 <f c'>8 d\rest <e b'> d\rest | %59

\staff "1" \key c \major \numericTimeSignature \time 4/4 \stemUp <e f a>2 \chords "Dm9" b'4\rest \stemDown e8[ g] \\
\staff "2" \stemDown <d, c'>2 d\rest | %60
```

第 57–60 小节是新的过渡：右手是几个短小的和弦音型，左手停在低音，力度降到 mp。这一段没有旋律，只有和声在换色，而且每个和弦都带着九音或六音，听起来很“软”：D13–Cadd9｜Fmaj9–G6｜Am–Fmaj7–Em7｜Dm9，放在 A 小调里是 IV–III｜VI–VII｜i–VI–v｜iv。开头的 D 和弦带 F♯，是多利亚调式的大 IV，不是自然小调的 iv；到第 60 小节又回到 D 小三和弦（Dm9）。同一个根音换了一次三音，这就是这四小节的“换色”。低音线也很清楚：D–C，F–G–A 上行，再 F–E–D 下行回到起点，四小节画了一个圈。第 59 小节的 Em7 是小属和弦，没有 G♯，所以整段都没有真正的属功能。

```lyl.play
[title "m. 61-63"]

\staff "1" \clef "treble" \key c \major \numericTimeSignature \time 4/4 \stemDown \tempo 4=106 <c' d a'>4. \chords "Bbmaj9" <a c>8~ <a c>4 e'8[ g] \\
\staff "2" \clef "bass" \stemDown bf,8([ f' d' f~] f2) | %61

\staff "1" \key c \major \numericTimeSignature \time 4/4 \stemDown <cs' ds a'>4. \chords "B9" \stemUp <fs, a cs>8~ <fs a cs>2 \\
\staff "2" \stemDown b,8([ fs' cs' ds~] ds2) | %62

\staff "1" \key c \major \numericTimeSignature \time 4/4 \stemDown <d' e b'>4 \chords "Cmaj9" a'8[ g] e4 g \\
\staff "2" \stemDown c,8([ g' d' e] g[ d')] d,,4\rest | %63
```

第 61–63 小节开始推进。左手改成八分音符的琶音，每小节换一个和弦：B♭maj9–B9–Cmaj9，低音 B♭–B–C 半音上行。B♭ 大七和弦是 A 小调的 ♭II（拿坡里和弦，这里用大七形式），一下子把颜色压暗；第 62 小节把同一个九和弦形状整体上移半音，变成 B9，也就是 V/V（E 的属和弦）。按功能它该去 E，却继续上滑半音到 Cmaj9（III）。三个和弦形状几乎一样，只是平行移动（平行和弦，planing）——这是德彪西式的写法：和弦不按功能连接，而是作为一块颜色整体滑动。右手的 A 一直是共同音：第 61 小节它是 B♭ 的大七音，第 62 小节是 B 的七音，第 63 小节是 C 的六音。同一个音没有动，身份却在三个和弦里不断改变。

```lyl.play
[title "m. 64-67"]

\staff "1" \clef "treble" \key c \major \numericTimeSignature \time 4/4 \tempo 4=106 \stemUp <g' a d>2(~ \chords "F6/9" \stemDown <g a d>8[ c d e)] \\
\staff "2" \clef "bass" \stemDown f,,8([ c' a' c] d[ a')] d,,4\rest | %64

\staff "1" \key c \major \numericTimeSignature \time 4/4 \tempo 4=114 \stemDown <a' b e>2\mf \chords "G6/9" b8\rest b( e[ g)] \\
\staff "2" \stemDown g,8([ \ottava #0 d' a' b] e2) | %65

\staff "1" \key c \major \numericTimeSignature \time 4/4 \stemUp <a' c e a>2 \chords "Fmaj7" <e a> \\
\staff "1" c8\rest c4\rest \stemUp a'''8~ <a a'>4 \stemDown e,8[ g] \\
\staff "2" \stemDown f,,8([ c' a' c)] d,2\rest | %66

\staff "1" \key c \major \numericTimeSignature \time 4/4 \stemUp <a' c e a>2 \chords "D9" <a c>4 e\rest \\
\staff "1" b4\rest b8\rest \stemUp a'''~ <a a'>4 <e, c'> \\
\staff "2" \stemDown d,,8([ fs' c' e)] d,2\rest | %67
```

第 64–67 小节是第一个高点：F6/9–G6/9｜Fmaj7–D9，即 VI–VII｜VI–IV（大 IV，多利亚色彩）。第 65 小节力度升到 mf，速度略推到 ♩=114。第 66–67 小节右手跳到全曲最高音 A，但下面的和声是 F 和 D，不是 A 小三和弦：最高音是主音，和声却刻意避开主和弦，主音被当成 F 的三音、D 的五音来用，高点因此是“亮”的，而不是“落地”的。D9 里的 F♯ 呼应第 57 小节开头的 D13，过门二的前两段都用这个大 IV 收住。

```lyl.play
[title "m. 68-73"]

\staff "1" \clef "treble" \key c \major \numericTimeSignature \time 4/4 \tempo 4=114 \stemDown <a' f'>2 \chords "B7#11" <e g b> \chords "Cmaj9" \\
\staff "1" \stemUp b''4 a8[ g] d4 g \\
\staff "2" \clef "bass" \stemDown <b, fs' ds'>2 <c g'> | %68

\staff "1" \key c \major \numericTimeSignature \time 4/4 \stemDown <e gs>2 \chords "C#m7" <e fs c'> \chords "D9" \\
\staff "1" \stemUp e'4 d8[ e] c2 \\
\staff "2" \stemDown <cs, b'>2 <d a'> | %69

\staff "1" \key c \major \numericTimeSignature \time 4/4 \stemDown <e a>2 \chords "F#7b5#9" <b e> \chords "G13" \\
\staff "1" \stemUp c'8([ d e c] a4 g) \\
\staff "2" \stemDown <fs,, bf'>2 <g f'> | %70

\staff "1" \key c \major \numericTimeSignature \time 4/4 \stemUp <cs fs a>2 \chords "A13" b'4\rest \stemDown a'8([ b)] \\
\staff "2" \stemDown <a, g'>2 d\rest | %71

\staff "2" \key c \major \numericTimeSignature \time 4/4 \clef "bass" s1 \\
\stemUp <f' c'>8[ d' e c] <g d'>4 g \\
\stemDown <d a'>2 \chords "Dm9" <e b'> \chords "Em7" | %72

\staff "2" \key c \major \numericTimeSignature \time 4/4 \clef "bass" <a e'>1 \chords "A5" | %73
```

第 68–73 小节是第二次推进，也是全曲和声最密的一段。第 68–70 小节每小节前半是一个变化和弦，后半落在一个自然音级的和弦上，低音都向上走半音：B7♯11→Cmaj9（B–C），C♯m7→D9（C♯–D），F♯7(♭5♯9)→G13（F♯–G）。前半的和弦都不按传统功能解决——B7♯11 本该去 E，C♯m7 和 F♯7 也都不是 D、G 的属和弦——它们靠的是低音的导音式半音上行，像一连串和弦层面的倚音。连起来看，低音从 B 半音爬到 D（B–C–C♯–D），再从 F♯ 爬到 G、A。第 71 小节的 A13（A–C♯–G–F♯）是全段第一个完整的属七和弦，但它是 iv 的属（V7/iv），指向 D；第 72 小节果然是 Dm9，接 Em7，第 73 小节落在 A–E 空五度上。iv–v–i 本身就是绕开导音的终止：Em7 没有 G♯，空五度没有三音，A 小调又一次没有被说死。这个空五度随即被副歌再现补全：右手先给出 D（挂四），再落到 C♯，A 成了大三和弦，也就是副歌开头 A7→Dm 的那个属。所以第 73 小节既是过门二的终点，也是副歌再现的起点；分解曲谱在这里只给出左手的持续和弦，右手的主题留给下一段，以显示两段的重叠。

过门二是全曲最长的一次过门，也是唯一一次“越走越高”的过渡。和声上它用三种办法离开 A 小调又回来：第 57–60 小节只用柔和的自然音级和弦，加上多利亚的大 IV；第 61–63 小节让九和弦平行滑动；第 68–70 小节用低音半音上行串起一组变化和弦。整整十七小节里没有一个 E 大三和弦：主调的属功能从未出现，出现的只是副属和弦——V/V（B9、B7♯11）两次都被半音上滑绕开，唯一按功能解决的是第 71 小节的 V7/iv。紧接着的副歌再现（73–87）就是从这条高音线上下来的。推进时不要赶，第 66–67 小节到最高音后放松；踏板跟着和声换，第 68–70 小节每小节要换两次，别让半音相邻的和弦糊在一起。

## 七、副歌再现（m. 73–87）

```lyl.play
[title "m. 73-87"]

\staff "2" \clef "bass" \key c \major \numericTimeSignature \time 4/4 \tempo 4=114 <a e'>1 \\
\staff "1" \clef "treble" \stemUp <d' a'>2\< a'8\rest e' f[ g] \\
\staff "1" \stemDown e'2 cs | %73

\staff "1" \key c \major \numericTimeSignature \time 4/4 \stemDown g'''4 f~ f8[ e d c] \\
\staff "2" \clef "treble" \stemUp <d e'>8[ a' <f d'> a] d[ a f a] | %74

\staff "1" \key c \major \numericTimeSignature \time 4/4 \stemDown b''2 b,8\rest g' fs[ g] \\
\staff "2" \stemUp <g a'>8[ d' <b g'> d] g[ d b d] | %75

\staff "1" \key c \major \numericTimeSignature \time 4/4 \stemDown f''4 e~ e8[ d c b] \\
\staff "2" \stemUp <c d'>8[ g' <e c'> g] c[ g e g] | %76

\staff "1" \key c \major \numericTimeSignature \time 4/4 \stemDown a''2 e8([ f a c)] \\
\staff "2" \stemUp <f, g'>8[ c' <a f'> c] f[ c a c] | %77

\staff "1" \key c \major \numericTimeSignature \time 4/4 \stemDown e''4 d2 a4 \\
\staff "2" \stemUp b8[ a' f a] d[ a f b,] | %78

\staff "1" \key c \major \numericTimeSignature \time 4/4 \stemDown gs''4 <gs f'> <a e'> <b d> \\
\staff "2" \clef "bass" \stemDown e,8[ b' d e] e[ e,] \stemUp e,4 | %79

\staff "1" \key c \major \numericTimeSignature \time 4/4 <a'' e'>1 \\
\staff "2" \stemDown a,8([ e' g a] b[ d e g)]\! | %80

\staff "1" \key c \major \numericTimeSignature \time 4/4 b'16\rest \stemDown a[\f b cs] d[ e f g] a8([ <g e'> <a f'> <bf g'>)] \\
\staff "2" \stemDown <a cs g'>2 \stemUp a, | %81

\staff "1" \key c \major \numericTimeSignature \time 4/4 \stemDown <bf'' g'>4 <a f'>~ <a f'>8[ <g e'> <f d'> <e c'>] \\
\staff "2" \stemUp d,,8([ a' f' a] \stemDown d[ e] f4) | %82

\staff "1" \key c \major \numericTimeSignature \time 4/4 \stemDown d'8[ e f g] a[ g fs g] \\
\staff "2" \stemDown g,8([ f' b d] <f g b>2) | %83

\staff "1" \key c \major \numericTimeSignature \time 4/4 \stemDown <a'' f'>4 <g e'>~ <g e'>8[ <f d'> <e c'> <d b'>] \\
\staff "2" \stemDown c,8([ g' d' e] <g c>2) | %84

\staff "1" \key c \major \numericTimeSignature \time 4/4 \stemUp a''2 a8\rest e ds[ e] \\
\staff "1" \stemDown c'8[ b c d] c2 \\
\staff "2" \stemDown f,,8([ c' a' c] <e a>2) | %85

\staff "1" \key c \major \numericTimeSignature \time 4/4 \stemDown <g'' e'>4 <f d'>~ <f d'>8[ d f a] \\
\staff "2" \stemDown b,8([ a' d f] a2) | %86

\staff "1" \key c \major \numericTimeSignature \time 4/4 \stemDown <f' bf df f>4 <fs bf df ef> ef8([ f bf ef)] \bar "||" \\
\staff "2" \stemUp ef,,8([ bf' gf' bf] \stemDown gf' bf4.) \bar "||" | %87
```

第 73–87 小节是副歌的再现：第 73 小节右手进入副歌主题，左手停在 A–E 的持续和弦上；第 74–85 与第 20–31 小节逐音相同，第 86–87 小节是变化收尾。和声也回到那条下行五度的模进（A7–Dm7–G–C–F），副歌第二次出现没有加花，也没有换配器；它只是把同一段高音区琶音原样搬回来，到第 87 小节停在 D 大调的门槛上。

## 八、桥段：D 大调（m. 88–103）

```lyl.play
[title "m. 88"]

\staff "1" \clef "treble" \key d \major \numericTimeSignature \time 4/4 \stemDown \tempo 4=114 <fs' g b d fs>4_\markup "ii9" \chords "Em9" <e g b e> <e g b d> <b d e g b> \\
\staff "2" \clef "bass" \stemUp e,,8([ b' g' b] \stemDown d e4.) | %88
```

第 88 小节是桥段的入口：调号换成 D 大调，织体突然变密——一小节二十四个音，右手是连续的三和弦与七和弦，左手是八分音符的琶音。这是全曲唯一一次真正的离开。第 88 小节本身是 E 小调的 Em9（D 大调的 ii9），低音 E 持续，旋律在 F♯5–G5–B5–D6 之间来回，音区比主题高出一个八度。它不承担主题，只负责把门推开：和声、音区、织体同时换了一间屋子。

```lyl.play
[title "m. 89-96"]

\staff "1" \clef "treble" \key d \major \numericTimeSignature \time 4/4 \stemUp \tempo 4=114 <fs g b d fs>4_\markup "IV7" \chords "Gmaj7" b8[ d] fs[ as cs e] \\
\staff "1" g2\rest \stemDown <fs' as cs> \\
\staff "2" \clef "bass" \stemDown <a, g'>2 <as fs' as> | %89

\staff "1" \key d \major \numericTimeSignature \time 4/4 \stemDown d''2~ \chords "Bm" d8[ fs, b d] \\
\staff "2" \stemDown b,8([ fs' cs' d] <fs b>2)_\markup "vi" | %90

\staff "1" \key d \major \numericTimeSignature \time 4/4 \stemDown cs''2 fs,4 g8[ a] \chords "Bm" \\
\staff "2" \stemDown a,8([ fs' cs' fs] <a cs>2) | %91

\staff "1" \key d \major \numericTimeSignature \time 4/4 \stemDown d'8[ cs d e] \chords "G" d[ b' a g] \\
\staff "1" \stemUp b''2~ b8[ d cs b] \\
\staff "2" \stemDown g,8([ d' b' d] <g b>2) | %92

\staff "1" \key d \major \numericTimeSignature \time 4/4 \stemDown <g'' a>8[_\markup "IV" fs fs e] \stemUp \chords "G" d4 e8[ fs] \\
\staff "1" \stemUp a''4 s2. \\
\staff "2" \stemDown d,8([ a' e' fs] a2) | %93

\staff "1" \key d \major \numericTimeSignature \time 4/4 \stemDown <b' g'>2(~_\markup "ii" <b g'>8[ <b g'> <cs a'> <b g'>)] \chords "Em" \\
\staff "2" \stemUp e,,8([ b' g' b] \stemDown e[ fs] g4) | %94

\staff "1" \key d \major \numericTimeSignature \time 4/4 \stemDown fs'8[ d cs b] as[ cs e g] \\
\staff "1" \stemUp fs'2 fs8[ as cs e] \chords "F#7" \\
\staff "2" \stemDown <fs, e'>2_\markup "V7/vi" \stemUp fs, | %95

\staff "1" \key d \major \numericTimeSignature \time 4/4 \stemDown <g'' e'>4_\markup "vi" \chords "Bm" <fs d'>2 <cs fs>4 \\
\staff "2" \stemDown b,8([ fs' cs' d] fs a4.) | %96
```

第 89–96 小节是第三主题的完整陈述。前一句（89–92）从 G 大调（IV，第 89 小节的 Gmaj7）走到 B 小调（vi，第 90–92 小节）；后一句（93–96）把同一材料接下去：第 93 小节回到 G（IV），第 94 小节是 E 小调（ii），第 95 小节的 F♯7（F♯–A♯–C♯–E）是 V7/vi，第 96 小节解决到 B 小调（vi）。和声始终在 D 大调的内部循环：IV–vi–IV–ii–V7/vi–vi，没有离开调性。这个主题既不属于主歌，也不属于副歌，它是全曲的第三主题；尾段（104–114）会把它移回 A 小调。

```lyl.play
[title "m. 97-103"]

\staff "1" \clef "treble" \key d \major \numericTimeSignature \time 4/4 \stemUp \tempo 4=114 <f gs b f'>4_\markup "vii°7" \stemDown \chords "G#dim7" <d' f gs d'> <cs f gs cs> \stemUp <f, gs b f'> \\
\staff "2" \clef "bass" \stemDown cs,8[ gs' b cs] e[ b gs cs,] | %97

\staff "1" \key d \major \numericTimeSignature \time 4/4 \stemDown <fs a c fs>4_\markup "V7" \chords "D7" <e' fs a c e> <d fs a d> <fs, a c fs> \\
\staff "2" \stemDown d,8[ a' e' fs] cs'[ e, a, d,] | %98

\staff "1" \key d \major \time 2/4 \stemDown <g' b cs g'>4_\markup "♭II" \chords "Eb" <f' bf cs f> \\
\staff "2" \stemDown ef,8([ bf' cs g')] | %99

\staff "1" \key d \major \numericTimeSignature \time 4/4 \stemDown <fs' g b d fs>4_\markup "ii9" \chords "Em9" <d fs g b d> <b d fs b> <b d g> \\
\staff "2" \stemUp e,,8([ b' g' b] \stemDown d[ e] g4) | %100

\staff "1" \key d \major \numericTimeSignature \time 4/4 \stemDown <g'' c ef g>4_\markup "iv6/4" \chords "Cm" <ef g c ef> <c ef g c> <af c ef af> \\
\staff "2" \stemDown f,,8[ c' af' c] ef[ g] d,4\rest | %101

\staff "1" \key d \major \numericTimeSignature \time 4/4 \stemDown <gs'' b ds gs>4_\markup "vi–I" \chords "G#m" <fs b ds fs> <ds fs b ds> <cs ds gs cs> \\
\staff "2" \stemUp b,,8[ b' fs' a] \stemDown b[ ds] fs4 | %102

\staff "1" \key d \major \numericTimeSignature \time 4/4 \stemDown <b' d>4_\markup "V7" \chords "E7" <gs b> <gs b>8 g\rest g4\rest \bar "||" \\
\staff "2" \stemUp e,,8([ b' gs' gs] \stemDown <d' e>4) \stemUp e,16[ d c b] \bar "||" \\
\staff "1" \stemUp <fs' b>4 <d gs> e8[ e] fs16[ gs a b] \bar "||" | %103
```

从第 97 小节开始，音乐进入全曲最密集、也最不稳定的一段。它的骨架是一条半音上行的低音：C♯–D–E♭–E–F（97–101），每一小节换一个和弦、换一种调性颜色。第 97 小节是 G♯ 减七（F–G♯–B–D）在 C♯ 低音上——它是 A 小调的导七和弦（vii°7），在 D 大调的中段里第一次明确地回头指向主调。第 98 小节是 D7/D9（D–F♯–A–C，九音 E），在 D 持续低音上，七音在 C 与 C♯ 之间摆动（D7 与 Dmaj7 的调式交替）。第 99 小节突然缩成 2/4 拍（全曲唯一一次变拍），低音到 E♭，和弦是 E♭–G–B–D♭ 的增六/那不勒斯色彩；这一小节的压缩让模进的步伐突然加快。第 100 小节回到 E 小调的 Em9（E–G–B–D–F♯），也就是第 88 小节的主题材料；第 101 小节低音到 F，和声转入 C 小调（Cm–A♭–Cm–A♭），是 A 小调与 D 小调之间的一个半音中音（chromatic mediant）。第 102 小节转到 B 低音上的 G♯ 小调与 B 大三（vi–I），第 103 小节回到 E：Bm/E–G♯dim–E7，最后停在 E7（A 小调的 V7）上。低音的半音上行到这里结束，和声从“连续转调”收束回主调的属功能；第 104 小节回到 A 小调，是这条长链的解决。

按 OMT 的说法，这是一条半音模进（chromatic sequence）：一个短小的和声模型在连续半音的级进上重复，每一站用副属和弦或减七和弦临时主音化一个新的和弦。它的密度（每小节 24–26 个音）、低音的半音级进、以及第 99 小节的 2/4 压缩，共同把桥段推到最高点。这一段最需要呼吸：半音上行的低音要听得清，每换一个和弦换一次踏板；第 99 小节的 2/4 是收缩，不是赶；第 103 小节的 E7 放宽，踏板在进入第 104 小节前抬起。

## 九、尾段：中段主题的再现（m. 104–114）

```lyl.play
[title "m. 104-108"]

\staff "1" \clef "treble" \key c \major \numericTimeSignature \time 4/4 \stemDown \tempo 4=114 e'8[ b c d] c,\rest d' c[ e] \\
\staff "2" \clef "bass" \stemDown a,8([ e' b' c] <e a>2)_\markup "i" \\
\staff "1" \stemUp c''2-> e,4 a8->[ c->] | %104

\staff "1" \key c \major \numericTimeSignature \time 4/4 \stemDown e'8[ b c d] g,2\rest \\
\staff "2" \stemDown g,8([ g' b e] <g b>2)_\markup "v" \\
\staff "1" \stemUp b''2-> e,4 f8->[ g->] | %105

\staff "1" \key c \major \numericTimeSignature \time 4/4 \stemDown c'8[ b c d] c[ a' g f] \\
\staff "2" \stemDown f,,8( c'[ a' c] <f a>2)_\markup "VI" \\
\staff "1" \stemUp a''2->~ a8[ c b a] | %106

\staff "1" \key c \major \numericTimeSignature \time 4/4 \stemDown <f' g>8[_\markup "III" e e d] \stemUp c4 d8[ e] \\
\staff "2" \stemDown c,8([ g' d' e] g4) d,\rest \\
\staff "1" \stemUp g''4-> s2. | %107

\staff "1" \key c \major \numericTimeSignature \time 4/4 \stemDown <a' f'>2~_\markup "iv" <a f'>8[ <a f'> <b g'> <a f'>] \\
\staff "2" \stemUp d,,16[ a' d e] \stemDown f[ a d e] f8[ d, a d,] | %108
```

第 104 小节回到 A 小调，接回的是第 89–96 小节那个中段主题。第 106–108 小节与第 92–94 小节逐音对位，整体低一个大二度：第 92 小节的 D–C♯–D–E / D–B–A–G 到第 106 小节变成 C–B–C–D / C–A–G–F，第 93 小节到第 107 小节、第 94 小节到第 108 小节的右手同样如此。第 104–105 小节是变体的引子，和声回到主歌的功能循环（i–v–VI–III–iv），第 109 小节起才转入属功能。这个主题既不属于主歌，也不属于副歌，它是全曲的第三主题。

```lyl.play
[title "m. 109-114"]

\staff "1" \clef "treble" \key c \major \numericTimeSignature \time 4/4 \stemUp \tempo 4=114 <e gs e'>2_\markup "V"\ff\accent \stemDown \chords "E" <e' gs e'>8([ <gs b gs'> <b d b'> <d f d'>)] \\
\staff "2" \clef "bass" \stemUp e,,8([ b' gs' b] \stemDown e4) <e,, e'> | %109

\staff "1" \key c \major \numericTimeSignature \time 4/4 \stemDown <d'' f d'>4_\markup "iv7"\accent \chords "Dm7" <c e c'>2 <e, g e'>4 \\
\staff "2" \stemDown <a,, a'>8([ e'' b' c] e[ g] b4) | %110

\staff "1" \key c \major \numericTimeSignature \time 4/4 \stemDown <ds' fs ds'>4_\markup "V/V"\accent \chords "B" <c' ef c'>\accent <b d b'> <e, gs e'> \\
\staff "2" \stemDown <b, a'>2 <e gs d' e> | %111

\staff "1" \key c \major \numericTimeSignature \time 4/4 \stemDown d'8[ c c b] \chords "Am" c4 <c, e>_\markup "i" \\
\staff "2" \stemDown <a e'>2 d,4\rest <a g'> \\
\staff "1" \stemUp <a'' c a'>2. a4\rest | %112

\staff "1" \key c \major \numericTimeSignature \time 4/4 \stemUp ds4\p \stemDown \chords "Am" c' \stemUp <d, b'>_\markup "i" e \\
\staff "2" \stemDown <b, fs' a>2 <e gs> | %113

\staff "1" \key c \major \numericTimeSignature \time 4/4 <b c a'>1_\markup "i" \chords "Am" \\
\staff "2" <a, e'>1 | %114
```

第 109–114 小节是全曲的高潮与收束，要连成一个整体来听。第 109 小节的 E 大三（V）在强拍上出现，右手从 E5 一路爬到 D7，力度到 ff；第 110 小节是 D 小七（iv7），第 111 小节是 B 大三（V/V）与 D 自然音并置。三小节的低音 E–D–B 一路下行，高音却一路向上，两个方向拉开，这是全曲张力最大的地方。第 112 小节收在 i 上，但旋律停在和弦的九音、十一音上，终止被柔化；第 113 小节力度降到 p，织体回到开头的稀疏，第 114 小节只剩一个 A 小调和弦（B–C–A 的叠置）。高潮的 ff 是全曲唯一一次，和弦要饱满但不要砸；第 112 小节立刻收回，像呼吸断了一下，第 113–114 小节让余音落地。

## 十、尾声（m. 115–116）

```lyl.play
[title "m. 115-116"]

\staff "2" \clef "bass" \key c \major \numericTimeSignature \time 4/4 \tempo 4=114 a,,1~ \\
\staff "1" \clef "treble" R1 | %115

\staff "1" \key c \major \numericTimeSignature \time 4/4 \stemDown \grace { e'16[ a c e] g16[ d'16] } b1\fermata \bar "|." \\
\staff "2" a,,1_\markup "i(add9,11)"\fermata \bar "|." | %116
```

第 115 小节低音 A 单独持续，右手完全空出来，是高潮与收束之后的最后一次呼吸。第 116 小节才是最后的和弦：A–C–E 之上加了 G、B、D——七音、九音与十一音。这些音不属于 A 小调的主三和弦，它们让最后的和弦没有真正“关上门”。收尾的琶音从 E 起，铺开 A、C、E、G、D，最后落在 B；全曲第一条下行的线，在这里被拆成向上散开的和声，停在半开的门上。尾声的琶音慢下来，踏板一直踩到最后一音，fermata 留足。

## 十一、听感

这首曲子的速度标记是中板；录音里的实际速度略有浮动：几处过门自然放慢一点，高潮前略向前推，第 109 小节到顶后再放宽。力度布局是 mf–p–mp–mf–f，到第 109 小节才第一次出现 ff，第 113 小节立刻回到 p。踏板几乎贯穿全曲，分解和弦之间不留缝，所以听起来没有“重音”，只有一层一层的光。乐评人给林海的评语——“右手东方、左手西方”“肖邦的气质，德彪西的慵懒与优雅”——用在这首曲子上，前半句说的是旋律的歌唱性，后半句说的是和声的模糊：它始终没有把 A 小调说死，直到最后一个和弦也没有。

## 参考资料

- 网易号《林海：右手东方、左手西方的天才音乐家，两张洗涤心灵的钢琴专辑》，2019-02-10。<https://m.163.com/dy/article/E7K6FG0E05370F2F.html>
- EveryonePiano《流动的城市》专辑页：风潮唱片唯一纯钢琴专辑、唯一发行乐谱；入围 2003 年第 14 届金曲奖最佳流行音乐演奏专辑。<https://www.everyonepiano.cn/audio-2658.html>
- EveryonePiano《灰蒙的天空》页（《流动的城市》专辑描述：一年四季、从早到晚不同的光影）。<https://www.everyonepiano.cn/audio-3022.html>
- 豆瓣音乐《不懂音乐的我的感悟（流动的城市）》，2017-06-02。<http://music.douban.com/review/8576784/>
- 搜狐《每晚的舒心钢琴声：〈流动的城市〉别走得太快，等一等灵魂》，2021-07-18。<https://www.sohu.com/a/478215855_121124708>
- 抖音百科“林海”条目（生平、金曲奖、影视配乐）。<https://m.baike.com/wikiid/3105368875128335105>
- 豆丁网《林海 微光角落 五线谱 钢琴谱》，2012-11-11。<https://www.docin.com/p-524070032.html>
- 《微光角落（降B调版）钢琴谱》，钢琴谱大全。<https://www.susanguitar.com/gangqin/28404>（此曲另有降 B 调流传版本；本文分析依据本地 A 小调 Lilylet 版。）
- 乐谱：本地 Lilylet 版 `design.local/lilylet/2362.微光角落.lyl`；参考网页存档见 `design.local/glimmering-corner/`。

[^omt]: Open Music Theory, 2nd ed. <https://viva.pressbooks.pub/openmusictheory/>。本文所用的功能记号（T/S/D）、终止分类（PAC/IAC/HC）、延长（prolongation）、调式交替、副属和弦与临时主音化、下行五度模进与半音模进，均依此书相应章节。
