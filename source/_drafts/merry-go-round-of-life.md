---
title: 转了一圈，高了一个全音
tags:
  - hisaishi
  - merry-go-round-of-life
  - music-analysis
subtitle: 久石让《人生的旋转木马》里，主题怎样从 G 小调转到 E 大调
categories:
  - 音乐
  - 音乐分析
---


```lyl
[title "m. 1-3"]
[staves "{Pf1-Pf2}"]
[instrument-Pf1-Pf2 "Piano" "Pf."]

\staff "1" \key bf \major \time 3/4 \clef "treble" \tempo 4=115 d'8[ ef] d[ ef] d[ ef] \\
\staff "2" \key bf \major \time 3/4 \clef "treble" bf'8[ c] bf[ c] bf[ c] | %1

\staff "1" c'8[ d] c[ d] c[ d] \\
\staff "2" a'8[ bf] a[ bf] a[ bf] | %2

\staff "1" \tempo 4=100 bf'8[ c] bf[ c] bf[ c] \\
\staff "2" g'8[ a] g[ a] g[ a] | %3
```

如果在钢琴上弹《人生的旋转木马》，不妨等最后一个和弦的余音散了，再用右手接着弹一遍开头那三个大家都会哼的音：D、G、B♭。

很不合适。

把手往右挪一个全音，弹 E、A、C，就像是要接着往下唱了。翻到总谱的后几页，会发现弦乐已经替我们做过这个试验，而且挪得更小心：先奏出居中的三个音，E♭、A♭、C♭，把末音多拉了一小节，才又往上走了半音。

我最喜欢这首圆舞曲的地方就在这里。要辨认它的主题，一小节就够；要说清这一小节究竟把我们带到哪个调上去，有时得把后面十几小节听完。

<!-- more -->

以下是 Andrew Odom 编配的管弦乐版，共 166 小节，3/4 拍。点击 ▶ 可以听全曲。下文的小节号都依这份谱，分段谱例只抽出当时要听的几行。

{% lilylet "lilylet/merry-go-round-of-life.lyl" %}

## 一、第三首没有弹

久石让带了三首曲子去见宫崎骏。平时送小样，这一次决定自己弹。宫崎骏搬了把椅子坐到钢琴旁边。第一首弹完，宫崎骏点头微笑。久石让临时改了顺序，把本来要放在最后的圆舞曲提到第二首，中间还紧张得弹断了。弹完，宫崎骏请他再弹一遍。结果第三首没有机会弹了。[^interview][^book]

这一趟试奏有个相当具体的难题。苏菲从十八岁一下变成九十岁，随后在不同的场景里，连脸上的年纪都在变。宫崎骏希望观众始终能认出是同一个苏菲，提出尽量用一首主题贯穿全片。久石让在访谈里谈到自己的为难：平常写配乐，跟着走的是场景。如今场景换了，人物的外貌也换了，偏偏有一件东西不能换。按久石让在书里的计数，影片的 33 段配乐中，有 18 段用到了这个主题。[^book]

前岛秀国在电影上映那年写过一篇很有意思的评论。他把圆舞曲的旋转和故事里“取回”的动作联系起来：哈尔拿回心脏的时候，音乐也回到开场，甚至退到了钢琴弹出主题**以前**的那几小节序奏。[^eureka] 电影里这条线索要隔很久才听得出来。单听这份管弦乐编曲，有个方便得多的办法：每逢认出旋律，就转去听低音。

| 小节 | 先听哪一行 | 要辨认的变化 |
|---|---|---|
| 1–6 | 钢琴两手 | 高音区的三度往下走，低音 D 出现 |
| 7–26 | 钢琴，随后是弦乐和双簧管 | 从 G 小调走到降 B 大调、D 小调，停在 D 上 |
| 27–64 | 手风琴、曼陀林，再听木管 | 两轮主题从同一个地方岔开，第二轮绕到降 E 大调 |
| 65–98 | 钢琴低音、大提琴和木管 | 降 B 大调、D 小调，接着一串五度进行 |
| 99–132 | 弦乐与铜管 | 前面的两轮重来，最后四小节留在 D 大三和弦上 |
| 133–153 | 弦乐，尤其是低音提琴进来的那一拍 | 主题分两次升高半音，经 A 小调走到 E 大调 |
| 154–166 | 中提琴、大提琴、竖琴 | A 小三和弦最后露一次面，终止在 E6/9 |

## 二、右手弹的是 G 小调，左手从 C 开始

开头三个小节，两手相隔三度，一起摇动。每小节只听第一对音，自下而上是 B♭–D、A–C、G–B♭。再听每小节的第二对音。第 2 小节弹回了第 1 小节的起音，第 3 小节又弹回了第 2 小节的起音。到第 4 小节，下方走 F♯–E♭–D，上方走 A–G–F♯，两只手终于肯停下来。第 5–6 小节低音 D 和上面的 A–D–F♯ 连过小节线。照理说，下面该有个结结实实的 G 小调了。

```lyl.play
[title "m. 7-14"]
[staves "{Pf1-Pf2}"]
[instrument-Pf1-Pf2 "Piano" "Pf."]

\staff "1" \key bf \major \time 3/4 \clef "treble" \tempo 4=90 d4\mf g bf \\
\staff "2" \key bf \major \time 3/4 \clef "bass" R2. | %7

\staff "1" d'2 d4 \\
\staff "2" c,,4 <ef' g bf d>2 | %8

\staff "1" c'4 bf a \\
\staff "2" d,,4 <f' a c ef>2 | %9

\staff "1" bf'2. \\
\staff "2" g,4 <f' a bf d>2 | %10

\staff "1" bf'4.\rest g8 bf[ d] \\
\staff "2" g4 <bf d>2 | %11

\staff "1" g''2 g4 \\
\staff "2" c,,4 <ef' g bf d>2 | %12

\staff "1" g''4 a f8[ ef] \\
\staff "2" f,,4 <a' c ef g>2 | %13

\staff "1" f'2. \\
\staff "2" bf,4 <f' a d>2 | %14
```

第 7 小节右手果然弹了 D–G–B♭，却没有左手。等到旋律再往上翻到高八度的 D，左手第一下弹的是 C。第二拍，E♭–G–B♭–D 一齐进来，合起来是 **Cm9**。刚才还在替 G 小调分解主和弦的 D，一到句子的最高处，成了另一个和弦的九音。这个音足足占两拍，第三拍又弹一次，生怕你没听见。

第 9 小节也值得低头看一眼。Hooktheory 的和弦表在对应的地方（Verse 的第二小节）写 D7(♭9)。[^hook] 若用这份谱伴奏，左手要弹的却是 D 低音和 F–A–C–E♭，**F 没有升号**。试着只把 F 升高半音，其余一个音不动：右手的 C–B♭–A 一样能唱，左手却忽然催着它回 G。先记住这一点差别，乐队稍后就要这么弹。

再往下四小节，左手把第 8 小节的 Cm9 原样搬到第 12 小节，连音区也没变。上一回往 D 去，这一回往 F 去。F 低音上方的 A–C–E♭–G 是属九和弦的上四音，第 14 小节落到 B♭maj7。于是同一个 Cm9，往前听是 G 小调的 iv，往后听又能当降 B 大调的 ii。**听到 C 的时候，两个方向都还来得及。**

## 三、D 做了几次主音？

```lyl.play
[title "m. 16-21"]
[staves "{Pf1-Pf2}"]
[instrument-Pf1-Pf2 "Piano" "Pf."]

\staff "1" \key bf \major \time 3/4 \clef "treble" \tempo 4=95 <bf' d a'>2 g'4 \\
\staff "2" \key bf \major \time 3/4 \clef "bass" e,,4 <e' g bf d>2 | %16

\staff "1" <g' bf cs f>4 <g bf cs e> <g f'> \\
\staff "2" a,4 <g' bf cs e>2 | %17

\staff "1" <a' c d g>2\arpeggio f'4 \\
\staff "2" d,4 <f a d>2 | %18

\staff "1" <f a e'>2 d'4 \\
\staff "2" c,4 <f a>2 | %19

\staff "1" <d f c'>4\arpeggio bf' c \\
\staff "2" bf,4 <f' bf>2 | %20

\staff "1" <e g d'>4\arpeggio c' g \\
\staff "2" a,4 <e' g>2 | %21
```

把第 16 小节的钢琴左手单独拿出来，最低的 E 是个很醒目的还原音。前面降 B 大调里的 E♭ 升成了 E，和 G、B♭、D 组成 Eø7（半减七和弦）。第 17 小节低音跳到 A，上面的 G、B♭ 留着，D 降到 C♯。第二拍的和弦最清楚：A–C♯–E–G–B♭，即 A7(♭9)。

有了这一对 iiø7–V7，D 小调已经呼之欲出。第 18 小节的低音 D 也准时到了，右手却还按着 G。左手第二拍先弹出小三度 F，右手到第三拍才把 G 放到 F 上。这里有一种弹钢琴时很容易觉察的错落：左手已经到了，右手还在犹豫。等到两手都同意是 D 小调了，低音马上又往下走，D–C–B♭–A，每小节一级。

```lyl.play
[title "m. 22-24"]
[staves "Vn,Va,Vc,Cb"]
[instrument-Vn "Violin" "Vn."]
[instrument-Va "Viola" "Va."]
[instrument-Vc "Cello" "Vc."]
[instrument-Cb "Contrabass" "Cb."]

\key bf \major \time 3/4 \clef "treble" \tempo 4=101 bf'2\rest <c, ef>4~ \\\
\key bf \major \time 3/4 \clef "alto" c2\rest <g a>4~ \\\
\key bf \major \time 3/4 \clef "bass" s2 <d, g>4~ \\\
\key bf \major \time 3/4 \clef "bass" r2 <d,, d'>4~ | %22

<c ef>2 <c d>4~ \\\
<g a>2 <fs a>4~ \\\
<d, g>2 <d fs>4~ \\\
<d,, d'>2 <d d'>4~ | %23

\tempo 4=111 <c d>2 bf'4\rest \\\
<fs, a>2 c4\rest \\\
<d, fs>2 d4\rest \\\
<d,, d'>2 d'4\rest | %24
```

下一次低音回 D，情形恰好反过来。第 22 小节头两拍钢琴只给 D 和 A，大小调都说得通。第三拍弦乐进来，盯住小提琴双音的上面一个音和中提琴双音的下面一个音：到第 23 小节第三拍，E♭ 降到 D，G 降到 F♯。其余的 C、A 和低音 D 不妨都按住不动。两个半音一落，剩下的就是 D–F♯–A–C。

这样听，前后两个 D 的身份便倒了个个儿。第 18 小节，C♯ 是来找 D 的，D 是临时的主音；第 23 小节，D 自己带上 F♯，成了要去找 G 的属和弦。弦乐把它一直拉到第 24 小节，双簧管接着从高处落到 D。直到第 27 小节低音 G 和弦乐的两个弱拍都进来，才真正可以踩着拍子跳舞。

## 四、同一个 G，第一次是五音，第二次是三音

```lyl.play
[title "m. 30-37"]
[staves "Ac1,Vn,Va,Vc"]
[instrument-Ac1 "Accordion" "Ac."]
[instrument-Vn "Violin" "Vn."]
[instrument-Va "Viola" "Va."]
[instrument-Vc "Cello" "Vc."]

\key bf \major \time 3/4 \clef "treble" \tempo 4=180 d4 g bf \\\
\key bf \major \time 3/4 \clef "treble" bf'4\rest <bf, d g> <c d fs> \\\
\key bf \major \time 3/4 \clef "alto" c4\rest a bf-. \\\
\key bf \major \time 3/4 \clef "bass" d,,4 d'2\rest | %30

d'2 d4 \\\
bf'4\rest <d, ef g> <d ef g> \\\
c4\rest bf-. bf-. \\\
c,,4 d'2\rest | %31

c'4 bf a \\\
bf'4\rest <c, d fs> <c d fs> \\\
c4\rest bf a \\\
d,,4 d'2\rest | %32

bf'2. \\\
bf'4\rest <bf, d f> <bf d f> \\\
c4\rest a a \\\
g,4 d'2\rest | %33

g'4 bf d \\\
bf'4\rest <bf, d f> <bf d f> \\\
c4\rest g g \\\
g,4 d'2\rest | %34

g''2 g4 \\\
bf'4\rest <d, ef g> <d ef g> \\\
c4\rest bf bf \\\
c,4 d2\rest | %35

g''4 f ef \\\
bf'4\rest <c, ef f> <c ef g> \\\
c4\rest a a \\\
f,4-. d2\rest | %36

f'2. \\\
bf'4\rest <d, f> <d f> \\\
c4\rest <a bf> <a bf> \\\
bf,4 d2\rest | %37
```

第 30 小节，手风琴和曼陀林一起接过钢琴的 D–G–B♭。这回伴奏有了明白的分工：大提琴拉第一拍，小提琴和中提琴补第二、三拍，班卓琴也跟着补这两下。第 32 小节就是前面那个小试验的答案。手风琴还在唱 C–B♭–A，小提琴的双弱拍里却两次都有 F♯，和 C 构成三全音。到第 33 小节，F♯ 回到 F♮，已经是 G 小和弦上的七音了。

接下来先记住两个长音：第 35 小节的 G，第 37 小节的 F。下面走的是 **Cm9–F7–B♭maj7**。G 是 C 的五音，F 是 B♭ 的五音。旋律两次都坐在很稳当的地方。

```lyl.play
[title "m. 46-53"]
[staves "Ob,Vn,Va,Bn"]
[instrument-Ob "Oboe" "Ob."]
[instrument-Vn "Violin" "Vn."]
[instrument-Va "Viola" "Va."]
[instrument-Bn "Bassoon" "Bn."]

\key bf \major \time 3/4 \clef "treble" \tempo 4=180 d4 g bf \\\
\key bf \major \time 3/4 \clef "treble" bf'4\rest <c, d g> <d ef fs> \\\
\key bf \major \time 3/4 \clef "alto" c4\rest a a \\\
\key bf \major \time 3/4 \clef "bass" R2. | %46

d'2 d4 \\\
bf'4\rest <d, ef g> <d ef g> \\\
c4\rest bf bf \\\
c,4 d2\rest | %47

c'4 bf a \\\
bf'4\rest <c, d fs> <c d fs> \\\
c4\rest bf a \\\
d,4 d2\rest | %48

bf'2. \\\
bf'4\rest <bf, d f> <bf d f> \\\
c4\rest a a \\\
g,4 d'2\rest | %49

g'4 bf d \\\
<c ef g>4.-> <c d f>-> \\\
<af c>4.-> <af c>-> \\\
f,,4.-> bf-> | %50

g''2 g4 \\\
bf'4\rest <bf, d g> <bf d g> \\\
c4\rest g g \\\
ef,4 d2\rest | %51

g''4 a f8[ ef] \\\
bf'4\rest <c, ef g> <c ef g> \\\
c4\rest a a \\\
ef,2. | %52

f'2. \\\
bf'4\rest <c, d f> <c d f> \\\
c4\rest a a \\\
d,4 d2\rest | %53
```

十六小节后，长笛和双簧管唱到同一句。第 50 小节仍是 G、B♭、D 三个四分音符。现在请跟着巴松数六个八分音符：**一**二三、**四**五六。F 和 B♭ 各占三个，第二个重音恰好夹在旋律第二、三拍之间。上面分成三份，下面分成两份，低音趁这半拍的错身，多换了一次和弦。

第一下，F 上面是 A♭–C–E♭–G；第二下，A♭、C 不动，E♭ 和 G 换成 D 和 F，低音已是 B♭。这两下的骨架是 **Fm9–B♭9**。A♭ 一出来，前一轮的终点 B♭maj7 就待不住了：它的大七音 A 降了半音，B♭ 从主和弦的根音变成了属和弦的根音。第 51 小节，低音落到 E♭。

| 听旋律的长音 | 手风琴这一轮 | 双簧管这一轮 |
|---|---|---|
| G | m. 35，Cm9 的五音 | m. 51，E♭maj7 的大三音 |
| F | m. 37，B♭maj7 的五音 | m. 53，Dm7 的小三音 |

我觉得第二个长音更妙。第 52 小节巴松把 E♭ 留了整整三拍，弦乐弱拍上有 A–C–E♭–G。等到第 53 小节，低音 E♭ 向下让半音给 D，A、C 都可以留在原处，旋律从 E♭ 回到 F。这一下没再去降 B 大调。把两段的最后一个 F 单拿出来唱，听不出什么分别；连底下一起弹，第二次连和弦的大小都换了。

```lyl.play
[title "m. 55-61"]
[staves "Ob,Vn,Va,Bn"]
[instrument-Ob "Oboe" "Ob."]
[instrument-Vn "Violin" "Vn."]
[instrument-Va "Viola" "Va."]
[instrument-Bn "Bassoon" "Bn."]

\key bf \major \time 3/4 \clef "treble" \tempo 4=180 a''2 g4~ \\\
\key bf \major \time 3/4 \clef "treble" bf'4\rest <d, e a> <d e g> \\\
\key bf \major \time 3/4 \clef "alto" c4\rest bf-. bf-. \\\
\key bf \major \time 3/4 \clef "bass" e,4 d2\rest | %55

g''4 f8[ e] ds[ e] \\\
bf'4\rest <bf, cs f> <bf cs g'> \\\
c4\rest g g \\\
a,4 d2\rest | %56

g''2 f4~ \\\
bf'4\rest <c, e g> <c d f> \\\
c4\rest a a \\\
d,4 d2\rest | %57

f'4 e8[ d] cs[ d] \\\
bf'4\rest <a, c e> <a c f> \\\
c4\rest f, f \\\
c,4 d2\rest | %58

d'4 c8[ d] c[ bf] \\\
bf'4\rest <bf, d f> <bf d f> \\\
c4\rest a a \\\
bf,4 d2\rest | %59

a'4. b8 cs4 \\\
bf'4\rest <a, cs e> <a cs e> \\\
c4\rest g g \\\
a,4 d2\rest | %60

d'2. \\\
bf'4\rest <a, d fs> <d fs a> \\\
c4\rest fs, a \\\
d,4 d2\rest | %61
```

到了第 55 小节，巴松又把刚才钢琴走过的路走了一遍：E–A–D–C–B♭–A。走到一半，第 57 小节第三拍还是 Dm7；走到头，第 60 小节 A7 再请出 D，第 61 小节双簧管停在 D 上，单簧管却把 **F♯** 一直吹了下去。这一次 D 是大三和弦。它足足响了四小节，既够在本句末尾听成一次大调收束，也够让熟悉开头的人等着下一个 G。

## 五、五度圈走到一半，拐了两个弯

```lyl.play
[title "m. 65-68"]
[staves "{Pf1-Pf2}"]
[instrument-Pf1-Pf2 "Piano" "Pf."]

\staff "1" \key bf \major \time 3/4 \clef "treble" \tempo 4=180 ef'2 d4 \\
\staff "2" \key bf \major \time 3/4 \clef "bass" f,,4\mf <g' bf ef>-! <g bf ef> | %65

\staff "1" c'4 bf a \\
\staff "2" f,,4 <g' a c ef> <f a c ef> | %66

\staff "1" bf'4 c d \\
\staff "2" bf,4 <f' a bf d>-! <f a bf d>-! | %67

\staff "1" f4 bf\rest f \\
\staff "2" bf,4 <f' a bf d> <f a bf d> | %68
```

等来的是钢琴的 E♭。第 65 小节低音已经换成 F，上面 G–B♭–E♭，单听很像把降 E 大三和弦搁在 F 上；第 66 小节仍是这个低音，旋律 C–B♭–A，左手也露出 A 和 E♭，这才听清是降 B 大调的属功能。第 67 小节的 B♭maj7 把它接住。开头钢琴第一次唱 C–B♭–A，落在 Gm 上；连这三个音，现在也有了第二种去处。

第 73–80 小节像一道出了两遍的题。先是两小节 Dm，两小节 A7，第 77 小节按规矩回 Dm。重来一次，第 79–80 小节又是 A7，第 81 小节低音照旧回 D，小提琴却拉 D–F♯，圆号再补上 C。答案换成了 **D7**。就在该结束的那一拍，下一句的属和弦已经开始了。

往后八小节很适合只弹根音，每个音留两小节：**D–G–C–F**。和弦依次是 D7、Gm7、C9、Fmaj7。听到第三个就明白，Gm7 有两份差事：前面的 D7 把它当 G 小调的家，后面的 C9 却把它接过去，当作 F 大调 ii–V–I 的第一步。一个五度接一个五度，走得很从容。总谱上最忙的地方，恰好在这儿。

```lyl.play
[title "m. 83-85"]
[staves "Ob,Vn,Ac1,Vc"]
[instrument-Ob "Oboe" "Ob."]
[instrument-Vn "Violin" "Vn."]
[instrument-Ac1 "Accordion" "Ac."]
[instrument-Vc "Cello" "Vc."]

\key bf \major \time 3/4 \clef "treble" \tempo 4=180 bf'4\rest\mf \tuplet 3/2 { <d' f>8[ <cs e> <c ef>] } \tuplet 3/2 { <b d>8[ <bf df> <a c>] } \\\
\key bf \major \time 3/4 \clef "treble" <g'' bf>2.~ \\\
\key bf \major \time 3/4 \clef "treble" bf'4\rest <bf, d f g> <d f g bf> \\\
\key bf \major \time 3/4 \clef "bass" g2. | %83

<g'' bf>8-. r8 \tuplet 3/2 { <g bf>8[ <fs a> <f af>] } \tuplet 3/2 { <e g>8[ <ef gf> <d f>] } \\\
<g'' bf>2. \\\
bf'4\rest <bf, d f g> <d f g bf> \\\
g4 a bf | %84

<c' e>8-. bf2\rest bf8\rest \\\
<c' e>2. \\\
bf'4\rest <g, bf d e> <bf d e g> \\\
c2. | %85
```

第 83 小节，短笛、双簧管、单簧管、巴松隔着八度一起往下跑。谱例只留双簧管这一行。第 84 小节第二、三拍，下面一个音是 G–F♯–F–E–E♭–D，上面一个音是 B♭–A–A♭–G–G♭–F，六副小三度，每次各降半音。如果给这六下各标一个和弦，手风琴和弦乐恐怕第一个不同意：手风琴在两拍上都弹 Gm7，小提琴从上小节起就没松开 G–B♭。

真正换和声的是下一小节的第一拍。大提琴在木管往下冲的时候正往上走，G–A–B♭，接到 C；双簧管最后的 D–F 落到 C–E，两个声部迎面碰在一起。尤其是这个 E♮，把前面一连串临时升降号都撇在身后，清清楚楚给了新和弦一个大三度。

```lyl.play
[title "m. 89-94"]
[staves "Ac1,Pf2"]
[instrument-Ac1 "Accordion" "Ac."]
[instrument-Pf2 "Piano" "Pf."]

\key bf \major \time 3/4 \clef "treble" \tempo 4=180 bf'4\rest <b, d f a> <b d f a> \\\
\key bf \major \time 3/4 \clef "bass" b,4 d2\rest | %89

bf'4\rest <gs, b d f> <gs b d f> \\\
<e,, e'>4 d'2\rest | %90

bf'4\rest <g, a cs e> <g a cs e> \\\
a,4 d2\rest | %91

bf'4\rest <g, a cs e> <g a cs e> \\\
a,4 d2\rest | %92

bf'4\rest <d, ef g c> <d ef g bf> \\\
<c,, c'>4 d'2\rest | %93

bf'4\rest <d, ef g a> <bf d ef g> \\\
<c,, c'>4 d'2\rest | %94
```

F 大七和弦以后，照五度走，下一个根音该是 B♭。第 89 小节钢琴偏偏落在 **B♮** 上。这里把满页的总谱省到只剩两行：左手听钢琴，右手听手风琴。

- 第 89 小节，B–D–F–A，Bø7。下一小节只要把 A 降到 G♯，其余三个音照旧，下面换成 E，便是 E7(♭9)。这是 A 小调最熟悉的一对 iiø7–V7。
- 第 91 小节，低音到了 A，手风琴弹的却是 G–A–C♯–E。该来的小三音 C 升高了，连七音 G 也带着。A 和刚才的 D 一样，一落地就成了属七和弦。
- 第 93 小节，A7 盼来的 D 也没按时到。钢琴跳到 C，手风琴把 C♯ 还原，添上 E♭。一直到第 95 小节，低音才回到 D。中间插进来的两小节 C 小和声，已经把耳朵带回 G 小调的下属一边了。

一份演奏用和弦简表把这段归纳成 D7–Gm7–C7–Fmaj7 和 Bø7–E7–A7 两串五度进行。[^chords] 照着弹一遍，再试试把第 89 小节的 Bø7 换成 B♭maj7，把第 91–92 小节的 A7 换成 Am。改动的音不多，后半段那股非得接着走的劲儿却没了。

## 六、双纵线以前，主题已经回来了

```lyl.play
[title "m. 98-101"]
[staves "Vn,Hn,Tu"]
[instrument-Vn "Violin" "Vn."]
[instrument-Hn "Horn" "Hn."]
[instrument-Tu "Tuba" "Tu."]

\key bf \major \time 3/4 \clef "treble" \tempo 4=180 d4 g bf \\\
\key bf \major \time 3/4 \clef "treble" <d, d'>2. \\\
\key bf \major \time 3/4 \clef "bass" d,,4 d'2\rest | %98

\tempo 4=176 d'2\f~ d4 \\\
bf'4\rest <bf, d ef g> <bf d ef g> \\\
c,,4\f d'2\rest | %99

c'4 bf a \\\
bf'4\rest <bf, c d fs>4 s \\\
d,,4 s2 | %100

bf'2. \\\
bf'4\rest <a, bf d f> <a bf d f> \\\
g,4 d'2\rest | %101
```

第 95–98 小节，定音鼓和低音弦乐反复守着 D，圆号也把 D 连成长音。速度换到每分钟 176 拍的标记写在第 99 小节。若从这里才开始听再现，听到的第一个旋律音就已经是高音 D 了。主题头三个音呢？小提琴、中提琴和大提琴早在双纵线左边，趁大家还在等属和弦解决，整整齐齐地拉完了 D–G–B♭。

这样数，两轮的关系便很整齐。手风琴第 30 小节的起句，对着弦乐的第 98 小节；双簧管第 46 小节的起句，对着第 114 小节手风琴和曼陀林的 D–G–B♭。往后找那两个附点四分音符，果然，第 50 小节巴松的 F–B♭，在第 118 小节可以从低音提琴里找到。两次都把下一小节的 G 托成了降 E 大调的三音。两组相隔 68 小节，连这个小小的节奏机关都保留了。

```lyl.play
[title "m. 122-129"]
[staves "Vn,Hn,Tu"]
[instrument-Vn "Violin" "Vn."]
[instrument-Hn "Horn" "Hn."]
[instrument-Tu "Tuba" "Tu."]

\key bf \major \time 3/4 \clef "treble" \tempo 4=176 <d' f a>4 <f a d> <a d f> \\\
\key bf \major \time 3/4 \clef "treble" bf'4\rest <bf, c d f> <bf d f g> \\\
\key bf \major \time 3/4 \clef "bass" g,,4 d''2\rest | %122

<bf'' f' a>2 <bf e g>4~ \\\
bf'4\rest <bf, d e a> <bf d e g> \\\
e,,4 d'2\rest | %123

<bf'' e g>4 <d f>8[ <cs e>] <bs ds>[ <cs e>] \\\
bf'4\rest <g, bf cs f> <g bf cs g'> \\\
a,,4 d'2\rest | %124

<a'' e' g>2 <a d f>4~ \\\
bf'4\rest <a, c d g> <a c d f> \\\
d,,4 d'2\rest | %125

<a'' d f>4 <c e>8[ <bf d>] <a cs>[ <g d'>] \\\
bf'4\rest <f, a c e> <f a c f> \\\
c,,4 d'2\rest | %126

<f' d'>4 <e c'>8[ <f d'>] <e c'>[ <d bf'>] \\\
bf'4\rest <a, bf d f> <a bf d f> \\\
bf,,4 d'2\rest | %127

<cs' a'>4. <d b'>8 <e cs'>4 \\\
bf'4\rest <g, a cs e> <g a cs e> \\\
a,,4 d'2\rest | %128

<fs' d'>2. \\\
bf'4\rest <fs, a d fs> <a d fs a> \\\
d,,4 d'2\rest | %129
```

这八小节请先听最下面的大号。第 123 小节起，**E–A–D–C–B♭–A–D**，和第 55 小节起的巴松一样。第 125 小节结尾，圆号有 F♮；第 129 小节，小提琴把 F♯ 和高处的 D 一起拉住。又是先小后大，又在 D 大三和弦上停四小节。上一次，从这里接出去的是第 65 小节钢琴的 E♭。这一次，接出去的居然还是 E♭。

## 七、那个降 C 为什么要拉这么久？

```lyl.play
[title "m. 132-138"]
[staves "Vn,Hn,Cb"]
[instrument-Vn "Violin" "Vn."]
[instrument-Hn "Horn" "Hn."]
[instrument-Cb "Contrabass" "Cb."]

\key bf \major \time 3/4 \clef "treble" \tempo 4=176 <fs' d'>4 <e e'>8[ <d d'>] <cs cs'>[ <d d'>] \\\
\key bf \major \time 3/4 \clef "treble" bf'4\rest <fs, a d fs> <a d fs a> \\\
\key bf \major \time 3/4 \clef "bass" d,,2 s4 | %132

\key c \major \tempo 4=80 ef4\ff af cf~ \\\
\key c \major R2. \\\
\key c \major R2. | %133

\tempo 4=180 cf'2. \\\
R2. \\\
e,,2.~ | %134

e4\mf a c \\\
R2. \\\
e,,2. | %135

e'2\f~ e4 \\\
b'4\rest <c, e f a> <c e f a> \\\
d,,2. | %136

d'4 c b \\\
b'4\rest <c, d e gs> <b d e gs> \\\
e,,2. | %137

c'2. \\\
b'4\rest <b, c e g> s \\\
a,2. | %138
```

最好把第 132 小节也一起听。结尾小提琴顶上绕了一下，E–D–C♯–D。双纵线后，两个降号撤掉，速度从 ♩=176 掉到 80。铜管不响了，低音提琴也不响了。小提琴、中提琴和大提琴只剩一条八度重叠的线，第一步从 D 往上挪到 E♭。

| 起句 | 第一拍 | 第二拍 | 第三拍 | 把三个音按三度重新排好 |
|---|---|---|---|---|
| m. 7 | D | G | B♭ | G–B♭–D |
| m. 133 | E♭ | A♭ | C♭ | A♭–C♭–E♭ |
| m. 135 | E | A | C | A–C–E |

三次都是先上行纯四度，再上行小三度。照第一行的唱法，第 133 小节以后该往上唱到高音 E♭ 了。弦乐没有唱。它把第三拍的 C♭ 拖过小节线，一直拖满下一小节。就在它一动不动的时候，第 134 小节的低音提琴和定音鼓落在 E 上。

**C♭ 和 B 在钢琴上是同一个键。** 顺着刚才的 E♭–A♭ 往上唱，它是降 A 小三和弦的小三音；听见底下的 E，它又成了 E 上方的纯五度。听觉上的转弯发生在这个音的正中间。你若在小节线上松开再弹一个 B，反而少了一半趣味。这里有降 A 小三和弦的轮廓，却没有必要郑重其事地宣布转入了降 A 小调，连用来确认这个调的下一句都没等到。

第 135 小节重起，E–A–C。低音 E 还在，竖琴另有一个 D。这一次旋律顺利翻到了高处的 E，接着 D–C–B，停在 C 上。下面三小节的 Dm9–E7–Am9，正是开头那句向上移了一个全音的乐队写法。到这里才算有了 A 小调的凭据。把调号上的两个降号擦掉，足以让人想到 C 大调；单看调号，可听不出这一段有多曲折。

这次搬家，搬的是前面两轮里的哪一轮？

```lyl.play
[title "m. 118-121"]
[staves "Ac1,Cb"]
[instrument-Ac1 "Accordion" "Ac."]
[instrument-Cb "Contrabass" "Cb."]

\key bf \major \time 3/4 \clef "treble" \tempo 4=176 g'4 bf d \\\
\key bf \major \time 3/4 \clef "bass" f,,4. bf-> | %118

g''2 g4 \\\
ef,,4 d'2\rest | %119

g''4 a f8[ ef] \\\
ef,,4 d'2\rest | %120

f'2. \\\
d,,4 d'2\rest | %121
```

```lyl.play
[title "m. 139-142"]
[staves "Vn,Cb"]
[instrument-Vn "Violin" "Vn."]
[instrument-Cb "Contrabass" "Cb."]

\key c \major \time 3/4 \clef "treble" \tempo 4=180 a'4 c e \\\
\key c \major \time 3/4 \clef "bass" g,4.-> c-> | %139

a''2~ a4 \\\
f,,2. | %140

a''4 b g8[ f] \\\
f,,2. | %141

g''2. \\\
e,,2. | %142
```

听低音提琴就能认出来。第 118 小节的 F–B♭，各三个八分音符；第 139 小节变成 G–C，仍旧是三加三。上面的手风琴原先唱 G–B♭–D，现在换成小提琴唱 A–C–E，正好三拍对两拍。下一小节长音 G 配低音 E♭，变成了长音 A 配低音 F。连后面那一对小三度也搬过来了：第 121 小节的 D 和 F，对着第 142 小节的 E 和 G。这样一比就清楚了：**第 135–153 小节的主旋律，正是第 114–132 小节这十九小节移高一个全音**。回来的时候，径直挑了那条绕道的路。

```lyl.play
[title "m. 143-150"]
[staves "Vn,Hn,Tu"]
[instrument-Vn "Violin" "Vn."]
[instrument-Hn "Horn" "Hn."]
[instrument-Tu "Tuba" "Tu."]

\key c \major \time 3/4 \clef "treble" \tempo 4=180 <e' g b>4 <g b e> <b e g> \\\
\key c \major \time 3/4 \clef "treble" b'4\rest <c, d e g> <c e g a> \\\
\key c \major \time 3/4 \clef "bass" a,,4 d'2\rest | %143

<c'' g' b>2 <c fs a>4~ \\\
b'4\rest <c, e fs b> <c e fs a> \\\
fs,,4 d'2\rest | %144

<c'' fs a>4 <e g>8[ <ds fs>] <css es>[ <ds fs>] \\\
b'4\rest <a, c ds g> <a c ds a'> \\\
b,,4 d'2\rest | %145

<b'' fs' a>2 <b e g>4~ \\\
b'4\rest <b, d e a> <b d e g> \\\
e,,4 d'2\rest | %146

<b'' e g>4 <d fs>8[ <c e>] <b ds>[ <a e'>] \\\
b'4\rest <g, b d fs> <g b d g> \\\
d,,4 d'2\rest | %147

<g'' e'>4 <fs d'>8[ <g e'>] <fs d'>[ <e c'>] \\\
b'4\rest <b, c e g> <b c e g> \\\
c,,4 d'2\rest | %148

<ds' b'>4. <e cs'>8 <fs ds'>4 \\\
b'4\rest <a, b ds fs> <a b ds fs> \\\
b,,4 d'2\rest | %149

<gs'' e'>2. \\\
b'4\rest <gs, b e gs> <b e gs b> \\\
e,,4 d'2\rest | %150
```

接下来，把第 143 小节和上一节的第 122 小节轮流放。小提琴先把三个和弦往上翻，然后长音、短音、再绕一个小弯。连绕弯用的下邻音也搬了家：第 124 小节的 D♯–E，到第 145 小节成了 E♯–F♯。下面是大号第一拍和几个和声落点的对照：

| | 起步 | 第一次落地 | 低音走下去 | 第二次落地 |
|---|---|---|---|---|
| m. 123–129 | Eø7 → A7(♭9) | Dm7 | C–B♭–A | A7 → D 大三和弦 |
| m. 144–150 | F♯ø7 → B7(♭9) | Em7 | D–C–B | B7 → E 大三和弦 |

表里相隔整整一个全音。这里特意选大号来听，因为第 148 小节大号和巴松给了 C，低音提琴却还拉着 D。再往上，圆号的 B–C–E–G 里也挤着一对二度。主干移得很齐，内外声部却有这些互相擦过的地方。

最要紧的是第 146 和第 150 小节。前者到了 E，第三拍圆号和弦乐都给了 G♮；后者再到 E，小提琴和中提琴把 G♯ 一直留到第 153 小节。到这里，开头的问题有了一半答案：旋律从 G 小调搬到了 A 小调，原先句尾等着回 G 的 D 大三和弦，照样搬高一个全音，当然就成了 E 大三和弦。可它现在是 A 小调的属，还是已经可以自己作主了？

## 八、还给 A 小调一次机会

```lyl.play
[title "m. 154-159"]
[staves "Hn,Vn,Va,Vc,Cb"]
[instrument-Hn "Horn" "Hn."]
[instrument-Vn "Violin" "Vn."]
[instrument-Va "Viola" "Va."]
[instrument-Vc "Cello" "Vc."]
[instrument-Cb "Contrabass" "Cb."]

\key c \major \time 3/4 \clef "treble" \tempo 4=110 R2. \\\
\key c \major \time 3/4 \clef "treble" <e' a c e>4. <d g b d>8 <c e a c>4 \\\
\key c \major \time 3/4 \clef "alto" <e a>4. <d g>8 c4\rest \\
\key c \major \time 3/4 \clef "alto" c'4 b <c, e a> \\\
\key c \major \time 3/4 \clef "bass" a,4. e'8 b'[ c] \\\
\key c \major \time 3/4 \clef "bass" a,2. | %154

R2. \\\
<b' ds fs b>4. <cs e a cs>8 <ds fs b ds>4~ \\\
<b ds fs>4. <cs e g>8 <ds fs a>4~ \\\
a4 b a~ \\\
b,2.~ | %155

\tempo 4=170 R2. \\\
<ds' fs b ds>2.~ \\\
<ds fs a>2.~ \\\
a2.~ \\\
b,2.~ | %156

b'4\rest <b, ds fs b>2->\f \\\
<ds' fs b ds>2. \\\
<ds fs a>2. \\\
a2. \\\
b,2. | %157

\tempo 4=177 b'4\rest <e,, gs b e> <b e gs b> \\\
<e' e'>2.~ \\\
e'2.~ \\\
e2.~ \\\
e,2.~ | %158

b'4\rest <e,, gs b e> <b e gs b> \\\
<e' e'>2. \\\
e'2. \\\
e2. \\\
e,2. | %159
```

第 154 小节竟真回了 Am。低音提琴拉 A，小提琴先落在 E–A–C–E，中间轻轻碰一下 D–G–B–D，第三拍又回来。如果在这里停下，第 150 小节以来的 E 大三和弦就都可以听成 A 小调的属和弦了。

只多听一小节，形势就变了。低音从 A 走到 B。第 155 小节第三拍起，小提琴拉 D♯–F♯–B–D♯，中提琴补上 A，大提琴也守住 A，底下是 B。这个 B7 从第三拍一直连过后面两个整小节。等到第 158 小节，弦乐一齐收拢到 E 的几个八度，圆号在第二拍把 G♯ 补进来。回头再听，刚才的 Am 已经兼了另一个差事：**E 大调里借来的小下属和弦**。Am–B7–E，iv–V7–I。方才那个要把我们送回 A 的和弦，到这里有了自己的属和弦，也有了自己的终止。

```lyl.play
[title "m. 163-166"]
[staves "{Hp1-Hp2},Vn,Va,Vc"]
[instrument-Hp1-Hp2 "Harp" "Hp."]
[instrument-Vn "Violin" "Vn."]
[instrument-Va "Viola" "Va."]
[instrument-Vc "Cello" "Vc."]

\staff "1" \key c \major \time 3/4 \clef "treble" \tempo 4=150 R2. \\
\staff "2" \key c \major \time 3/4 \clef "bass" R2. \\\
\key c \major \time 3/4 \clef "treble" \tuplet 3/2 { e''8\ff[ <ds gs cs>\mf <b e a> } \tuplet 3/2 { <cs fs b>8 <as ds gs> <b e a>] } \tuplet 3/2 { <gs cs fs>8[ <as ds gs> <fs b e>] } \\\
\key c \major \time 3/4 \clef "alto" \tuplet 3/2 { e'8\ff[ <es as>\mf <cs fs> } \tuplet 3/2 { <ds gs>8 <c f> <cs fs>] } \tuplet 3/2 { <as ds>8[ <bs es> <gs cs>] } \\\
\key c \major \time 3/4 \clef "bass" e8 d,2\rest d8\rest | %163

\staff "1" \tempo 4=140 R2. \\
\staff "2" R2. \\\
<gs'' cs fs>16[ <e a d> <fs b e> <d g c>] <e a d>[ <cs fs b> <d g c> <b e a>] <cs fs b>[ <a d g> <b e a> <g cs fs>\ff] \\\
<as' ds>16[ <fs b> <gs cs> <e a>] <fs b>[ <ds gs> <e a> <cs fs>] <ds gs>[ <b e> <cs fs> <as ds>\ff] \\\
d,16\rest b''\ff[ a g] fs[ e d c] b[ g a f\ff] | %164

\staff "1" \tempo 4=180 <cs' fs b>2.\fermata\arpeggio \\
\staff "2" <e,, b' e b' e>2.\fermata\arpeggio \\\
<b' cs e b'>2.\fermata \\\
<cs e fs>2.\fermata \\\
<e, gs b>2.\fermata | %165

\staff "1" R2.\fermata \\
\staff "2" R2.\fermata \\\
R2.\fermata \\\
R2.\fermata \\\
R2.\fermata | %166
```

最后还有一个配器上的小玩笑。第 163 小节小提琴把三音和弦一把一把地往下撒，D♯–G♯–C♯、B–E–A、C♯–F♯–B，都是两个纯四度摞在一起。第 164 小节，八分音符三连音换成了十六分音符，一拍从三下加到四下。到了第 165 小节，刚才飞过去的 **C♯–F♯–B** 又出现了，交给竖琴右手，用琶音慢慢摊开。这次有了延长号，可以从容听清里面的每一个音。

底下大提琴恰好给了最朴素的 E–G♯–B。把竖琴和弦乐的音合起来，是 E–G♯–B–C♯–F♯，一个添了六音和九音的 E 大三和弦。再下一小节，连全休止也有延长号。

回头看第一小节，钢琴两手忙着把三度往上推，又落回来。到最后，竖琴把刚才奔跑的四度留在了空中。现在可以再试一遍开头那个小实验了：唱 E–A–C，唱到 C，别急着换气，接一个高八度的 E。圆舞曲还转得下去。只是这一回，开头那架钢琴得跟着你搬高一个全音。

## 关于谱面

本文依据 [Andrew Odom 编配的管弦乐谱](https://flat.io/score/642978cb5fb644023aa1f7d6-the-merry-go-round-of-life-orchestra)，由印刷谱识别、对照录音并人工校订为 Lilylet。总谱含 22 个声部组、25 行谱表。分谱例为便于比较，省去了部分力度、奏法和乐句线，个别大谱表只取一只手；和弦名按低音与一小节内先后出现的音归纳，并不表示所有音都在第一拍同时按下。

电影《哈尔的移动城堡》于 2004 年 11 月 20 日在日本上映。德间日本在前一天发行的原声 CD（TKCA-72775）由新日本爱乐交响乐团演奏，第 1 轨以《人生的旋转木马》开场，第 26 轨把《世界的约定》和这首圆舞曲接在一起。[^film] 文中提到的电影场景依据访谈和评论，具体配器与小节号只指上面的编曲，不把这 166 小节当作电影录音的原始总谱。

## 参考资料

[^interview]: 久石让谈《哈尔的移动城堡》配乐，《哈尔的移动城堡》Roman Album 访谈，[Hibikihajime 转录](https://hibikihajime.com/blog/8479/)。
[^book]: 久石让《能创造感动吗？》（书名中译），角川，2006 年，[关于用一个主题贯穿影片的章节摘录](https://hibikihajime.com/blog/25526/)。
[^eureka]: 前岛秀国，论《人生的旋转木马》与电影音乐的回归，《Eureka》2004 年 12 月号，[转载节选](https://hibikihajime.com/blog/15947/)。
[^hook]: Hooktheory, [Merry-Go-Round Of Life: Chords and Melody](https://www.hooktheory.com/theorytab/view/joe-hisaishi/merry-go-round-of-life)，参看 Verse 与 Chorus 两份和弦表。
[^chords]: [《人生的旋转木马》的爵士和弦进行](https://chords-memo.seesaa.net/article/454158195.html)，2017-10-14，参看 C 段。两份和弦表所据版本与本文不尽相同。
[^film]: [吉卜力工作室影片资料](https://www.ghibli.jp/works/howl/)；[德间日本原声唱片目录与曲目](https://www.tkma.co.jp/jpop_release_detail/hisaishi.html?rid=3534)。
