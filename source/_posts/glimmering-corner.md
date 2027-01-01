---
title: 角落里的光
tags:
  - lin-hai
  - glimmering-corner
  - music-analysis
subtitle: 林海《微光角落》里，一句旋律的几次重逢
categories:
  - 音乐
  - 音乐分析
date: 2026-12-09 19:10:38
---


```lyl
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
```

听林海的《微光角落》，我最喜欢第 109 小节忽然放声的那一下。整首曲子只有这里标了 **ff**。可这三小节最上面的旋律，早在将近两分钟前就轻轻唱过一次了。它藏在哪里？

先听开头。第一小节空了三拍，第四拍才落下一个 E。接下来，每小节只记住高处的第一个音，就能听见 C、B、A、G 一阶一阶往下走。低处却正忙着往上爬。到第四小节，左手从比先前更低的地方出发，最后竟停在和第二小节一模一样的两个琴键上。

《微光角落》收在林海 2002 年的专辑《流动的城市》里。这张纯钢琴专辑入围了 2003 年第 14 届金曲奖的“最佳流行音乐演奏专辑奖”。唱片写城市里从早到晚变化的光影。听这首曲子，我总想到同一扇窗：清早看见里面的陈设，傍晚看见玻璃上映出的街道。要认出曲子里几次出现的同一句话，有时得把耳朵从最亮的那个音上移开，去听它下面那条线。

<!-- more -->

全曲 116 小节，以 A 小调为中心。通常是四四拍，只有第 99 小节缩成两拍。下面是全谱；文中另有几组可以单独播放的声部对照，小节号都按这份谱子算。

{% lilylet "lilylet/glimmering-corner.lyl" %}

## 一、曲式：主歌、副歌与过门

借用歌曲里的“主歌”和“副歌”来称呼两段最容易认出的音乐。主歌的标志是高处慢慢落下的长音，副歌则有一条每小节换一个支点的五度链。两段都有自己的走法，却常常借用对方的一个声部。分析所用的动机、模进、和弦外音和局部主音化等概念，参照《开放音乐理论》第二版（Open Music Theory，简称 OMT）[^omt]。

| 段落 | 小节 | 可以跟着听的线索 |
|---|---|---|
| 主歌 | 1–18 | 第 2 小节的长音到第 12 小节有了流动的后半句 |
| 副歌 | 19–34 | 两轮八小节，同一条低音走两遍，第二遍旋律下方多出一条线 |
| 过门 | 34–37 | 第 34 小节前半接住副歌，后半转身；第 37 小节末只留一个 E |
| 主歌再现 | 38–56 | 同一串音在两手之间换了分工，第 53–55 小节埋下高潮的旋律 |
| 过门二 | 57–73 | 短句在变换的和声里重现；第 66–67 小节触及全曲最高音 |
| 副歌再现 | 73–87 | 第 73 小节兼作入口，第 86 小节起改写结尾 |
| 桥段 | 88–103 | 换成两个升号，主歌的第二次陈述升高全音，低音随后半音上行 |
| 尾段 | 104–114 | 旋律移回原高，内声部加密；第 109 小节才迎来最强音 |
| 尾声 | 115–116 | 一个低音 A 跨过小节线，上方琶音最后停在 B |

读谱时可以先试一个办法：听见熟悉的旋律，别急着找整段反复。先问，**是哪一条线回来了？** 比如第 28 小节，左手要回到第 6 小节找，右手却要回到第 20 小节找。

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

\staff "1" \key c \major \numericTimeSignature \time 4/4 \stemDown <a' f'>2._\markup "iv" <e' g>8[ <d f>] \\
\staff "2" \stemUp d,,8([ a' f' a] \stemDown d[ e] f4) | %6

\staff "1" \key c \major \numericTimeSignature \time 4/4 \stemDown d'8([ c b a] \stemUp <gs e'>[_\markup "V7" <b gs'> <d b'> <f d'>)] \\
\staff "2" \stemDown <e, d'>2 <e, e'> \\
\staff "1" \stemUp e'4 s2. | %7

\staff "1" \key c \major \numericTimeSignature \time 4/4 s2. \stemDown gs'8[ g] \\
\staff "2" \stemDown a,8([ e' b' c] e[ a)] \stemUp a,,4 \\
\staff "1" \stemUp <f' d'>4_\markup "i" <e c'>2 e4 | %8
```

第 2–7 小节，每小节只听第一拍，取右手最高音，依次是 **C–B–A–G–F–E**，左手每小节的第一个音是 **A–G–F–E–D–E**。前五站，两条线隔着几个八度，音名却一直保持三度关系。到第六站，低音从 D 折回 E，上方的 F 也落到 E。两条线终于对上了同一个音名。

听起来很平顺，手上却跳得很远。第 2–5 小节开头的低音实际弹的是 A2、G3、F2、E3。把八度拿掉，才是小调里常见的下行低音 A–G–F–E。第二小节和第四小节的分解和弦也走了不同的路，却都在第三拍停到 E4、A4 上。把这两个音单拎出来弹，听不出哪一次是 Am、哪一次是 Fmaj7；让低音回来，E 就从 A 小调主和弦的五音变成了 F 大七和弦的大七音。

第 3 小节的 Em/G 用的是 G 自然音。第 7 小节走到第三拍，G♯ 才和 E 一同出现，属和声一下子清晰起来。下一小节低音已经回到 A，右手却先给出 F、D 的双音，第二拍才一起下行到 E、C。**低音先到，旋律晚一拍才安顿下来。** 这一拍的迟疑，比单看和弦标记更容易听见。

```lyl.play
[title "m. 9-11"]

\staff "1" \clef "treble" \key c \major \numericTimeSignature \time 4/4 \stemDown \tempo 4=112 <fs ds'>4_\markup "V7/V" <ds' c'> <e b'> <fs a> \\
\staff "2" \clef "bass" \stemDown b,8([ fs' a ds] fs a4.) | %9

\staff "1" \key c \major \numericTimeSignature \time 4/4 c2\rest \stemDown e8[ a b d] \\
\staff "2" \stemDown e,8([ a b d)] d,2\rest \\
\staff "1" <e' b'>1_\markup "E–A–B–D" | %10

\staff "1" \key c \major \numericTimeSignature \time 4/4 \stemDown <gs' e'>2_\markup "V7" b8\rest e( ds[ e)] \\
\staff "2" \stemDown <e, d'>2 \stemUp e, | %11
```

第 9 小节的分解和弦里有 B、D♯、F♯、A，构成指向 E 的 B7（V7/V）。留意那个 D♯：在这里它是和弦的三音，到了第 11 小节末，又成了 E–D♯–E 中间那个低半音的邻音。一个音第一次出现时把和声引向别处，第二次出现时只让旋律离开原位半步，再折回来。

中间的第 10 小节很有意思。E、B 的空五度在上方响足四拍，下面的 E–A–B–D 先由左手走一遍，后两拍右手高八度接走。两只手交接得严丝合缝，听来像一条线从低处穿过了那对长音。直到第 11 小节的 G♯ 响起，E 的大三度才明朗，第 12 小节随即回到 Am。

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

\staff "1" \key c \major \numericTimeSignature \time 4/4 <g'' bf cs f>1_\markup "A7(♭9,♭13)"\arpeggio \chords "Gm7b5/A" \\
\staff "2" \stemDown a,8[ g' a bf] c[ cs f g] | %18
```

第二次陈述从第 12 小节开始。左手照弹第 2 小节，右手的 C6 却不再占满一整节。它延到第三拍的前半拍，尾巴上长出三个短音。到第 14 小节，A5 还在高处响，下面已经有一条八分音符的线绕着 C5 打转。

第 13 小节还有一个不容易察觉的借用。把第 5 小节右手的 G–C–D–E 沿音阶挪高三度，就得到这里的 B–E–F–G。长短和跳进的方向都没变。前两个音升了四个半音，后两个只升三个半音。这样的**调内移位**顺着琴键上原有的音阶走，和后面整句升高一个全音的做法不同。

走到第 17 小节，第 7 小节的八分音符又回来了，起头的 D5 换成了 E5。那个 D 并未消失，它在另一条线里拉长到两拍。

第 18 小节左手落到 A，右手用琶音弹出 G、B♭、C♯、F。把 C♯ 换写成 D♭，单看右手是 G 半减七和弦；连着低音 A 和下一小节听，C♯ 又恰好是 A7 的三音，G 是七音。这个 A 一面接住了前一句的属和声，一面已经在为 D 小调引路。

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

\staff "1" \key c \major \numericTimeSignature \time 4/4 \stemDown e''4_\markup "iiø7" \chords "Bm7b5" d2 a4 \\
\staff "2" \stemUp b8[ a' f a] d[ a f b,] | %24
```

从第 19 小节末的 E6、F6、G6 听上去，旋律像是一下子冲到了楼顶。接下来请换个听法，只跟左手每小节的第一个音走。走过 D、G、C、F 之后，还有 B、E、A。再往下听八小节，这七站竟然一个也没换。

### 两次走完同一圈

| 轮次 | A7 入口 | D | G | C | F | B | E | A |
|---|---|---|---|---|---|---|---|---|
| 第一轮 | 19 | 20 | 21 | 22 | 23 | 24 | 25 | 26 |
| 第二轮 | 27 | 28 | 29 | 30 | 31 | 32 | 33 | 34 |

两次入口都是 A 上的属七色彩，C♯ 把耳朵引向 D。随后七个低音沿着调内五度圈走回 A。这里的“五度”说的是音级关系：D 到 G 可以下五度，也可以上四度；F 到 B 则是这条自然音阶里特别的一步，下行是减五度。听第 24 小节就知道为什么表里写的是**低音**而非和弦名：B 在下面，A、F、D 在上面，合起来是 B 半减七的四个音。

第 20–23 小节，左手换一个起点，就把同一个动作重新做一遍。每节把起点当作 1，顺着白键往上数，八个位置的骨架依次是 **1、5、3、5、8、5、3、5**。最容易认的是第 2、4、6、8 个位置，总回到五音。第 20 小节回到 A，第 21 小节回到 D，第 22 小节回到 G，第 23 小节回到 C。其余的音在这个支点两边来回摆。第一下还叠着根音上方的九度，第三下通常叠着根音的高八度。第 21 小节第三下只有高处的 G，下面那个 B 要到副歌再现时才补上。

```lyl.play
[title "m. 25-34"]

\staff "1" \clef "treble" \key c \major \numericTimeSignature \time 4/4 \stemDown \tempo 4=112 gs''4 <gs f'>_\markup "V7♭9" <a e'> <b d> \\
\staff "2" \clef "bass" \stemDown e,8[ b'] d e4 e,8 \stemUp e,4 | %25

\staff "1" \key c \major \numericTimeSignature \time 4/4 <a'' e'>1_\markup "i" \chords "Am" \\
\staff "2" \stemDown a,8([ e' g a] b[ d e g)] | %26

\staff "1" \key c \major \numericTimeSignature \time 4/4 b'16\rest \stemDown a([ b cs] d[ e f g] a8)[ <g e'>( <a f'> <bf g'>)] \\
\staff "2" \stemDown <a cs g'>2 \stemUp a, | %27

\staff "1" \key c \major \numericTimeSignature \time 4/4 \stemDown <bf'' g'>4_\markup "iv" \chords "Dm" <a f'>~ <a f'>8[ <g e'> <f d'> <e c'>] \\
\staff "2" \stemUp d,,8[ a' f' a] \stemDown d[ e] f4 | %28

\staff "1" \key c \major \numericTimeSignature \time 4/4 \stemDown d'8[ e f g] \chords "G" a[ g fs g] \\
\staff "2" \stemDown g,8([ f' b d] <f g b>2) | %29

\staff "1" \key c \major \numericTimeSignature \time 4/4 \stemDown <a'' f'>4_\markup "III" \chords "C" <g e'>~ <g e'>8[ <f d'> <e c'> <d b'>] \\
\staff "2" \stemDown c,8([ g' d' e] <g c>2) | %30

\staff "1" \key c \major \numericTimeSignature \time 4/4 \stemDown c'8[ b c d] \chords "Fmaj7" c2 \\
\staff "1" \stemUp a''2 a8\rest e ds[ e] \\
\staff "2" \stemDown f,,8([ c' a' c] <e a>2)_\markup "VI7" | %31

\staff "1" \key c \major \numericTimeSignature \time 4/4 s4 \stemDown f'8[ f~] \chords "Bm7b5" f[ e d c] \\
\staff "1" \stemUp <g'' e'>4_\markup "iiø7" d'~ d8[ c b a] \\
\staff "2" \stemDown b,8([ a' d e] f a4.) | %32

\staff "1" \key c \major \numericTimeSignature \time 4/4 \tempo 4=107 \stemDown b'8[\p c cs d] \chords "E7" ds e4 d8 \\
\staff "1" \stemUp gs''2 s4 c8[ b] \\
\staff "2" \stemDown <e, d'>2_\markup "V7" \stemUp e, | %33

\staff "1" \key c \major \numericTimeSignature \time 4/4 \stemDown <c' a'>2_\markup "i" s2 \chords "Am" \\
\staff "2" \stemDown a,8[ e' b' c] s2 | %34
```

两轮之间的接缝在第 26、27 小节。前一节低音回到 A，暂时可以停下来；后一节仍是 A，左手却带上了 C♯ 和 G，马上又有了往 D 走的倾向。右手空出一个十六分音符，从 A4 跑到 A5。中间有 B 自然音和 C♯，也有 F 自然音，正好是从第五级起步的 **D 旋律小调上行**片段。第三拍到达高处的 A，时值从十六分放宽到八分，接着单音变成双音。第二轮还没正式开始，右手已经换好了走法。

### 再走一遍，旋律下面多了一条线

下面只听右手。谱例的前两节取自第 20、28 小节，接着两节取自第 22、30 小节。每一对里，先听单音，再跟着双音哼一遍刚才的旋律。

```lyl.play
[title "m. 20, 28, 22, 30, 32"]

\clef treble \time 4/4 \tempo 4=112 g'''4 f~ f8[ e d c] | %20
<bf'' g'>4 <a f'>~ <a f'>8[ <g e'> <f d'> <e c'>] | %28
f''4 e~ e8[ d c b] | %22
<a'' f'>4 <g e'>~ <g e'>8[ <f d'> <e c'> <d b'>] | %30
e''4 d~ d8[ c b a] | %32
```

两次都能原封不动地哼下去。连第二拍开始、延到第三拍后半拍才换的那个音，长短也一样。第 28、30 小节在旋律下方加了一条六度的声部，时而大六度，时而小六度。第 27 小节上行时还是 B 自然音，到这里，G6 下面已经换成了 B♭5。两个音随后一起往下挪，落到 F6 和 A5。与此同时，左手弹的却是主歌第 6 小节那串从 D2 往上走的分解和弦。

对照谱例的最后一节只取第 32 小节的最高音线。把第 28、30、32 小节连起来看，开头是 G、F、E，收尾是 C、B、A。**低音每次换一站，旋律却每隔两小节才往下走一级。** 两种不同的步幅，恰好在这里走到了一起。

### 第 31 小节，从三处借来

夹在两句之间的第 31 小节，值得把三条线分开听：

- 左手从 F2 起，整小节照用主歌第 4 小节的音型。
- 右手内声部从第 14 小节取前五个音。走到第五个音 C5 就停住，把它留足两拍，省掉原来向上跳的尾巴。
- 上方的 A5 响过两拍，空出半拍，接进第 11 小节末尾的 E5–D♯5–E5。三个音连出现的拍位都没变。

听到这里，主歌已经悄悄回来了一次。只是第 4、14、11 小节原本相隔很远，现在各拿出一条线，同时响了起来。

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

第 33 小节的低声部停在 E，右手却有一条线从 B4 开始，沿半音爬过 C、C♯、D、D♯，终于够到 E5。低音在等它。下一小节两只手才一起回到 A 小调，第二轮五度链也到此走完。

第 34 小节是两段共用的一个小节。右手 C、A 的双音从前半节连到第三拍，接着往下跳到两个短促的 C，过门就从这个长音里接了出来。左手也只走主歌第 2 小节的头四个音，到了 C4 就停住了。

第 37 小节听起来有一大块空白。仔细数拍，E 大三和弦一直留到第三拍结束。第四拍只有左手休止，右手恰好又弹了一个 E5。回想全曲开头，第一小节也是第四拍才响起这一个 E5。主歌还没回来，引它进门的那个音已经先到了。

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

第 38 小节一到，开头那个 C6 果然又响了。第 38–40 小节与第 2–4 小节的音高、节奏都相同。到第 41 小节，请看左手：只弹了两个音就停了。原来第 5 小节左手接着要弹的 D、G、G，此刻全由右手接过去，放在旋律下面。第 49 小节对第 13 小节也做了同样的事。**耳朵听到的音没少，弹这些音的手换了。**

另几处连音符也变了。第 42 小节右手在第三拍先空了一下才接上双音；第 47 小节在第 11 小节末的 E–D♯–E 前添了一个 F，把 F、E 挤进原来一个 E 的时间里。第 51 小节最巧：上声部唱的是第 5 小节的整句，下面却保留了第 15 小节开头的 F–E–E–D。主歌的两次陈述，唱到这里叠在了一起。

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

在第 17 小节开头，高处的 E5 是一个八分音符，下面的 D5 保持两拍。第 53 小节把这两个音的长短对调了：D5 随着短音往下走，E5 留在上面，等到第三拍才重新出发。第一下按的还是同一对琴键，接下来能一直听见的却换了一个音。

请记住第 53–55 小节最上面那条线。第 53 小节先留住 E，再一路向上；第 54 小节的长短是“一拍、两拍、一拍”；第 55 小节收成均匀的四拍。到第 56 小节，上方的 C、A 一直不动，下面的八分音符走到一半，又从左手交给右手。等到全曲最响的时候，我们还会遇见刚才这三小节。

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

第 57 小节速度放到 ♩=106，力度收至 mp。第 57、58 小节都在第四拍腾出一整拍。第 59 小节把空隙切成两半，第三、第四拍各弹一下就松开。第 60 小节又把休止往前挪到第三拍，第四拍反而有两个短音向前接。这里可以不数音符，专门听音乐在哪儿换气。

低音从 D 到 C，转向 F、G、A，再经 F、E 回到 D。开头 D 上面有 F♯，末尾 D 上面换成 F 自然音，四小节绕了一圈，和声也从明亮的大三度换回了小三度。第 59 小节最上面那四个短音 C–D–E–C 很容易漏听，先记住它们。

```lyl.play
[title "m. 61-63"]

\staff "1" \clef "treble" \key c \major \numericTimeSignature \time 4/4 \stemDown \tempo 4=106 <c' d a'>4. \chords "Bbmaj9" <a c>8~ <a c>4 e'8[ g] \\
\staff "2" \clef "bass" \stemDown bf,8([ f' d' f~] f2) | %61

\staff "1" \key c \major \numericTimeSignature \time 4/4 \stemDown <cs' ds a'>4. \chords "B9" \stemUp <fs, a cs>8~ <fs a cs>2 \\
\staff "2" \stemDown b,8([ fs' cs' ds~] ds2) | %62

\staff "1" \key c \major \numericTimeSignature \time 4/4 \stemDown <d' e b'>4 \chords "Cmaj9" a'8[ g] e4 g \\
\staff "2" \stemDown c,8([ g' d' e] g[ d')] d,,4\rest | %63
```

第 61–63 小节，低音从 B♭ 到 B 再到 C，连走两个半音。右手每小节第一下都按三个音。若把三个和弦竖着拆开，横着听，每条线走的路很不一样：

| 首拍的声部 | 61 | 62 | 63 |
|---|---|---|---|
| 右手上层 | A5 | A5 | B5 |
| 右手中层 | D5 | D♯5 | E5 |
| 右手下层 | C5 | C♯5 | D5 |
| 左手低音 | B♭2 | B2 | C3 |

下面三条线齐步上行，最上面的 A 却在原地多等了一小节。于是它先是 B♭maj9 的大七音，接着成了 B9 的小七音。B9 可以把音乐带向 E，这里低音偏偏继续上行到 C，最高音这才从 A 跨到 B，落在 Cmaj9 的大七音上。第 63 小节第二拍还能听见 A，已经是从 B 往下走时经过的音了。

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

这几次变化，可以在键盘上做个小试验。先弹第 64、65 小节右手开头的三音和弦，整只手向右平移一个全音，三个音一个也不用单独调整。低音也从 F 上行到 G。再弹第 66、67 小节，右手开头的和弦干脆留在了原位：两次都从 A4、C5、E5、A5 起步，连跳到最高处的时机都一样。

这两次起奏，区别在左手。第一次左手从 F 出发，上面的 A 是三音；第二次换成带 F♯ 的 D 和声，A 成了五音。第二拍后半，A6 先露面，到第三拍才叠上高八度的 A7。**全曲最高的音出现在这里，最强的音量却要等到第 109 小节。**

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

第 68–70 小节，每小节内部都有一次半音上行：B 到 C、C♯ 到 D、F♯ 到 G。把前两节连起来，左手就走出 B–C–C♯–D 四个相邻的半音阶音级。右手却没有跟着这条线平移。下面换一次和弦，上面常常已经唱完了好几个音。

### 两个空隙，后来被谁填上了？

现在回到第 59 小节那四个短音。下面依次取第 59、70、72 小节的旋律，去掉其余声部，统一速度。留心每一节的后两拍。

```lyl.play
[title "m. 59, 70, 72"]

\clef treble \time 4/4 \tempo 4=110 c'8[ d e c] a r g r | %59
c'8[ d e c] a4 g | %70
c''8[ d e c] d4 g, | %72
```

第 59、70 小节的六个音，按下的琴键和按下去的时刻都相同。差别在什么时候松手。第 59 小节的 A 和 G 弹完各空半拍，第 70 小节把它们各留满一拍，恰好填平了那两个空隙。再把伴奏放回去听，前一次脚下是 A、F、E，后一次却从 F♯ 走向 G。同一句旋律，第二次听来连贯得多。

第 72 小节又把头四个音整个抬高八度，后面改走 D、G。把这四个音放到高处，副歌的音区就近了。第 73 小节左手终于停在 A、E 的空五度上。光听左手，连大小调都分不出；等右手的 D 让给 C♯，A 大三和弦才显出来，随后 E、F、G 三个八分音符把我们送回副歌。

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

第 19 和第 73 小节，最容易认出的是最后三个八分音符：两次都是高处的 E、F、G。第一次左手从相隔八度的两个 A 起步，继续往上走；第二次那对 A、E 从第一拍起就没有动过。相同的入口，第一次是爬上来的，第二次像是悬在空中等我们。

接下来的十二小节相似到什么程度？把第 20–31 小节的和弦拆开，一个音头算一个，连延音线后面的音头也算进去，共 179 个。在第 74–85 小节，**这 179 个音头全能在同一拍位、同一音高找到**，另多两个。一个是第 75 小节第二拍补进的 B3，正好把五度链里那一处空缺填上；另一个是第 79 小节第三拍重弹的 E4，在第 25 小节，前一个 E4 还在延续。

到第 86 小节，右手开头还像第 32 小节，后半却转向上行。第 87 小节低音突然落到 E♭，离下一小节的 E 只差半音。

## 八、桥段：两个升号里的主歌（m. 88–103）

```lyl.play
[title "m. 88"]

\staff "1" \clef "treble" \key d \major \numericTimeSignature \time 4/4 \stemDown \tempo 4=114 <fs' g b d fs>4_\markup "ii9" \chords "Em9" <e g b e> <e g b d> <b d e g b> \\
\staff "2" \clef "bass" \stemUp e,,8([ b' g' b] \stemDown d e4.) | %88
```

第 88 小节，调号从没有升降号换成了两个升号。左手还是熟悉的上行分解和弦，右手却一下变得很厚，四拍按下四组和弦。第一组从 F♯5 一直叠到 F♯6。把这一小节的音合起来，是 Em9。它可以是 D 大调的 ii9，也可以是 B 小调的 iv9。两个调共用一个调号，究竟往哪里落，要再听两小节。

```lyl.play
[title "m. 89-96"]

\staff "1" \clef "treble" \key d \major \numericTimeSignature \time 4/4 \stemUp \tempo 4=114 <fs g b d fs>4 \chords "Gmaj7/A" b8[ d] fs[ as cs e] \\
\staff "1" g2\rest \chords "F#7/A#" \stemDown <fs' as cs> \\
\staff "2" \clef "bass" \stemDown <a, g'>2 <as fs' as> | %89

\staff "1" \key d \major \numericTimeSignature \time 4/4 \stemDown d''2~ \chords "Bm" d8[ fs, b d] \\
\staff "2" \stemDown b,8([ fs' cs' d] <fs b>2)_\markup "vi" | %90

\staff "1" \key d \major \numericTimeSignature \time 4/4 \stemDown cs''2 fs,4 g8[ a] \chords "F#m/A" \\
\staff "2" \stemDown a,8([ fs' cs' fs] <a cs>2) | %91

\staff "1" \key d \major \numericTimeSignature \time 4/4 \stemDown d'8[ cs d e] \chords "G" d[ b' a g] \\
\staff "1" \stemUp b''2~ b8[ d cs b] \\
\staff "2" \stemDown g,8([ d' b' d] <g b>2) | %92

\staff "1" \key d \major \numericTimeSignature \time 4/4 \stemDown <g'' a>8[_\markup "I" fs fs e] \stemUp \chords "D" d4 e8[ fs] \\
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

第 89 小节后半，低音从 A 升到 A♯，上面有 F♯、A♯、C♯，最后又添了 E。这个 F♯7 把低音引到下一节的 B。第 95–96 小节再走一次 F♯7–Bm。若从 D 大调看，这是副属和弦两次指向 vi；若把耳朵放在这几小节里，B 小调本身就很像落脚处。还有一条线索，比调号更容易听出来。

### 把左手暂时拿走

下面先弹主歌第 12–15 小节，再弹桥段第 90–93 小节。只留右手，两遍用同一个速度。听到第三小节时，除了长音，也请听它下面那条八分音符的线。

```lyl.play
[title "m. 12-15, 90-93"]

\staff "1" \key c \major \numericTimeSignature \time 4/4 \clef treble \tempo 4=112 \stemDown c''2~ c8[ e, a c] | %12

\staff "1" \key c \major \numericTimeSignature \time 4/4 \stemDown b''2 e,4 f8[ g] | %13

\staff "1" \key c \major \numericTimeSignature \time 4/4 \stemDown c'8[ b c d] c[ a' g f] \\
\staff "1" \stemUp a''2~ a8[ c b a] | %14

\staff "1" \key c \major \numericTimeSignature \time 4/4 \stemDown <f' g>8[ e e d] \stemUp c4 d8[ e] \\
\staff "1" \stemUp g''4 s2. | %15

\staff "1" \key d \major \numericTimeSignature \time 4/4 \stemDown d''2~ d8[ fs, b d] | %90

\staff "1" \key d \major \numericTimeSignature \time 4/4 \stemDown cs''2 fs,4 g8[ a] | %91

\staff "1" \key d \major \numericTimeSignature \time 4/4 \stemDown d'8[ cs d e] d[ b' a g] \\
\staff "1" \stemUp b''2~ b8[ d cs b] | %92

\staff "1" \key d \major \numericTimeSignature \time 4/4 \stemDown <g'' a>8[ fs fs e] \stemUp d4 e8[ fs] \\
\staff "1" \stemUp a''4 s2. | %93
```

把第一遍的每一个音都升高一个全音，就是第二遍。四小节里，连双音和内声部一起数，**右手的 31 个音头，音高一一相差两个半音，拍位、时值、延音线也一一对应**。第 13 小节借第 5 小节的旋律时，有的音移大三度，有的移小三度；这里连原来相邻的半音也原封不动地带走了。

再听后面三节。第 94 小节把第 16 小节的最高音线也升高全音，改动了下方的配音。第 95 小节更妙：下面的八分音符取自第 17 小节，上面的长音和后四个短音却取自第 53 小节，两条线一起升高全音。第 96 小节干脆把第 54 小节的两只手都升高全音。还记得第 54 小节那句“一拍、两拍、一拍”吗？换了音高，这个节奏一点没动。

这就解释了桥段里那种既陌生又熟悉的感觉。两个升号、密集的和弦和两次落向 B 小调的进行，给了它独立的段落感。真正开始唱的时候，唱的却是主歌第二遍的旋律，连收尾都从后来的主歌再现里借了过来。

```lyl.play
[title "m. 97-103"]

\staff "1" \clef "treble" \key d \major \numericTimeSignature \time 4/4 \stemUp \tempo 4=114 <f gs b f'>4\stemDown <d' f gs d'> <cs f gs cs> \stemUp <f, gs b f'> \\
\staff "2" \clef "bass" \stemDown cs,8[ gs' b cs] e[ b gs cs,] | %97

\staff "1" \key d \major \numericTimeSignature \time 4/4 \stemDown <fs a c fs>4 \chords "D7" <e' fs a c e> <d fs a d> <fs, a c fs> \\
\staff "2" \stemDown d,8[ a' e' fs] cs'[ e, a, d,] | %98

\staff "1" \key d \major \time 2/4 \stemDown <g' b cs g'>4 <f' bf cs f> \\
\staff "2" \stemDown ef,8([ bf' cs g')] | %99

\staff "1" \key d \major \numericTimeSignature \time 4/4 \stemDown <fs' g b d fs>4_\markup "ii9" \chords "Em9" <d fs g b d> <b d fs b> <b d g> \\
\staff "2" \stemUp e,,8([ b' g' b] \stemDown d[ e] g4) | %100

\staff "1" \key d \major \numericTimeSignature \time 4/4 \stemDown <g'' c ef g>4\chords "Cm/F" <ef g c ef> <c ef g c> <af c ef af> \\
\staff "2" \stemDown f,,8[ c' af' c] ef[ g] d,4\rest | %101

\staff "1" \key d \major \numericTimeSignature \time 4/4 \stemDown <gs'' b ds gs>4\chords "G#m/B" <fs b ds fs> <ds fs b ds> <cs ds gs cs> \\
\staff "2" \stemUp b,,8[ b' fs' a] \stemDown b[ ds] fs4 | %102

\staff "1" \key d \major \numericTimeSignature \time 4/4 \stemDown <b' d>4 \chords "E7" <gs b> <gs b>8 g\rest g4\rest \bar "||" \\
\staff "2" \stemUp e,,8([ b' gs' gs] \stemDown <d' e>4) \stemUp e,16[ d c b] \bar "||" \\
\staff "1" \stemUp <fs' b>4 <d gs> e8[ e] fs16[ gs a b] \bar "||" | %103
```

第 97–101 小节，低音从 C♯3 走到 D3、E♭3，突然落到 E2，再接 F2。把那个 E 和 F 挪回上方八度试试，五个音就排在五个相邻的琴键上：**C♯–D–E♭–E–F**。再按谱上的节拍来弹：前两步各用四拍，到了 E♭，才过两拍就轮到 E。全曲唯一的二四拍放在这里，速度没改，脚下的路却突然短了一半。

右手也在试着贴住这条半音线。第 97 小节第一拍的四个音整体升半音，恰是第 98 小节第一拍；两节的最后一拍也是这样。中间两拍就分开了。第 97 小节右手的 F、G♯、B、D 在前两拍先后出现，合起来可以听成指向 A 的减七和弦；到第三拍，D 已经让给 C♯。第 98 小节有 D7 的 C 自然音，左手却又在第三拍够到 C♯。所以最稳定的规律在低音，不能把上面每一组和弦都按同一个模型平移。

等到第 100 小节，第 88 小节开头的五音和弦又出现了，连左手前六个音的落键位置都一样。这一次右手的高音很快往下走。第 101 小节把 C 小三和弦放在 F 低音之上，第 102 小节转到 B 低音。到第 103 小节，E 低音和上方的 G♯、D 又把方向指回了 A。最后一拍，两手同时跑十六分音符，左手 E–D–C–B 往下，右手 F♯–G♯–A–B 往上。两条线越走越远，偏偏都停在 B 上。

## 九、尾段：一句话的三个音区（m. 104–114）

```lyl.play
[title "m. 104-108"]

\staff "1" \clef "treble" \key c \major \numericTimeSignature \time 4/4 \stemDown \tempo 4=114 e'8[ b c d] c,\rest d' c[ e] \\
\staff "2" \clef "bass" \stemDown a,8([ e' b' c] <e a>2)_\markup "i" \\
\staff "1" \stemUp c''2-> e,4 a8->[ c->] | %104

\staff "1" \key c \major \numericTimeSignature \time 4/4 \stemDown e'8[ b c d] g,2\rest \\
\staff "2" \stemDown g,8([ g' b e] <g b>2)_\markup "v6" \\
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

第 104 小节，两个升号撤掉，A2 和 C6 又在第一拍一起出现。把第 2、12、104 小节的左手单独弹出来，三次按的是同一组琴键，连节奏都相同。第一次上面只有一个长 C，第二次 C 的尾巴动起来了，第三次，C 下面又钻出一条从 E5 开始的短句。第 105 小节这条短句再说一遍，说到一半便停住。

到第 106–108 小节，右手正好是第 92–94 小节整体降低一个全音，三个小节里的 32 个音头一个也不差。仍然能认出第 14–16 小节的轮廓，但第 108 小节双音下面那条线，跟的是桥段第 94 小节的版本。左手已经等不及了：第 16 小节原来用八分音符攀上去的地方，如今一口气跑过八个十六分音符，再往低处折返。

```lyl.play
[title "m. 109-114"]

\staff "1" \clef "treble" \key c \major \numericTimeSignature \time 4/4 \stemUp \tempo 4=114 <e gs e'>2_\markup "V"\ff\accent \stemDown \chords "E" <e' gs e'>8([ <gs b gs'> <b d b'> <d f d'>)] \\
\staff "2" \clef "bass" \stemUp e,,8([ b' gs' b] \stemDown e4) <e,, e'> | %109

\staff "1" \key c \major \numericTimeSignature \time 4/4 \stemDown <d'' f d'>4\accent <c e c'>2 <e, g e'>4 \\
\staff "2" \stemDown <a,, a'>8([ e'' b' c] e[ g] b4) | %110

\staff "1" \key c \major \numericTimeSignature \time 4/4 \stemDown <ds' fs ds'>4\accent <c' ef c'>\accent <b d b'> <e, gs e'> \\
\staff "2" \stemDown <b, a'>2 <e gs d' e> | %111

\staff "1" \key c \major \numericTimeSignature \time 4/4 \stemDown d'8[ c c b] \chords "Am" c4 <c, e>_\markup "i" \\
\staff "2" \stemDown <a e'>2 d,4\rest <a g'> \\
\staff "1" \stemUp <a'' c a'>2. a4\rest | %112

\staff "1" \key c \major \numericTimeSignature \time 4/4 \stemUp ds4\p \stemDown c' \stemUp <d, b'> e \\
\staff "2" \stemDown <b, fs' a>2 <e gs> | %113

\staff "1" \key c \major \numericTimeSignature \time 4/4 <b c a'>1_\markup "i(add9)" \chords "Amadd9" \\
\staff "2" <a, e'>1 | %114
```

### 第 109 小节的旋律，在哪里听过？

现在可以回答开头的问题了。先听第 53–55 小节的高声部，再听第 109–111 小节每个右手和弦的最高音，最后单听第 113 小节的上方旋律。下面把这三处接在一起，统一速度，去掉强弱的差别。

```lyl.play
[title "m. 53-55, 109-111, 113"]

\clef treble \time 4/4 \tempo 4=112 e'2 e8[ gs b d] | %53
d''4 c2 e,4 | %54
ds'4 c' b e, | %55
e'2 e'8[ gs b d] | %109
d'''4 c2 e,4 | %110
ds''4 c' b e, | %111
ds4 c' b e, | %113
```

两句都从同一个 E5 开始，都等了两拍。到第三拍，第 53 小节在原地再弹一个 E，第 109 小节却一下跳到上方八度。**把两句的十二个音一一对齐，只有第一个音同高，其余十一个音全都相差一个八度。** 每个音进来的时刻、留在那里的时间，丝毫不差。

把下面的音放回来，会听见另一件事。这三小节右手一共弹了十二组和弦，每一组的外面都是八度，里面放一个比底音高三度的音。第 110、111 小节尤其好认：第 54、55 小节原来的高音就留在原来的琴键上，只是现在成了右手和弦的底音。第 55、111 小节连左手的两组和弦都一样。低音每节从 E、A、B 起步，最高声部却已经在第 109 小节末冲到了 D7。

第 112 小节，右手上层把 A、C、A 留了三拍，让下面的短句走过。到第 113 小节，力度忽然收成 **p**。这时再听那四个四分音符：以第 55 小节为准，第 111 小节高八度，第 113 小节低八度。隔着第 112 小节，同一句话一下子落了两个八度。

第 114 小节，低音 A、E 上方只剩 B、C、A。B 和 C 靠得很近，小二度的摩擦留在和弦里面。再等一小节，这个 B 会在高出三个八度的地方单独留下来。

## 十、尾声（m. 115–116）

```lyl.play
[title "m. 115-116"]

\staff "2" \clef "bass" \key c \major \numericTimeSignature \time 4/4 \tempo 4=114 a,,1~ \\
\staff "1" \clef "treble" R1 | %115

\staff "1" \key c \major \numericTimeSignature \time 4/4 \stemDown \grace { e'16[ a c e] g16[ d'16] } b1\fermata \bar "|." \\
\staff "2" a,,1_\markup "i11"\fermata \bar "|." | %116
```

第 115 小节，右手整节休止。低音 A1 上的延音线一直穿过小节线，第 116 小节并不再敲一次。右手这才从 E5 出发，把 A、C、E、G、D 依次铺开，最后落在 B6 上。若让踏板把它们收在一起，A 小三和弦的七音、九音、十一音都能听见。最后留得最久的高音，是九音 B。

## 十一、同一束光，照在不同的地方

再听一遍，可以只等两处。一次等第 37 小节第四拍，左手刚一松开，开头那个 E5 就回来了。另一次等第 109 小节第三拍，还是 E，手却突然要往上多走一个八度。

我喜欢这两个时刻之间的差别。前一次，周围的声音退去，熟悉的音才露出来。后一次，新的声音层层叠上来，熟悉的音反倒藏进了和弦。听到这里，我才明白自己为什么总想回去听第 55 小节。那时，后来响彻高音区的那四个音，还是一小节很轻的收尾。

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
