---
title: 停在属和弦上的追忆
tags:
  - hisaishi
  - allie-reminiscence
  - music-analysis
subtitle: 久石让《アリー〜追憶〜》的和声、配器与记忆
categories:
  - 音乐
  - 音乐分析
date: 2026-12-10 11:28:16
headimg: /images/allie-reminiscence/cover.webp
title_display: true
---

```lyl
[staves ""]
[instrument-1 "harp" "Harp"]

\key e \minor \numericTimeSignature \time 4/4 \tempo 4=81 \clef "treble" \stemUp e,8 b'8 g'8 e'8 d8 fs,8 e8 c'8 | %1

\stemUp b'8 d,8 c8 a'8 g8 b,8 a8 fs'8 | %2
```


《アリー〜追憶〜》收在久石让为 NDS 游戏《二ノ国 漆黒の魔導士》写的原声带里，是第 5 轨，全长 2 分 10 秒。它紧接在第 4 轨「事件発生」之后：奥利弗的母亲阿莉在事故中去世，这首曲子替她说完了后面的话。

这张原声 2011 年 2 月 9 日由 Frame 发行（PKCF-1036），东京爱乐在横滨港未来音乐厅录制，专辑只收久石让的曲目；游戏内另一部分 BGM 由近藤岭负责。2013 年 Wayô 重发双 CD 版时，这首改题为 *In Loving Memory of Allie*；2019 年电影版又把第 5 轨与第 20 轨「奇跡〜再会〜」串成第 30 轨「守る覚悟」，但在曲中提前收束。

SquareEnixMusic 的乐评给整张原声打了满分，写到这一轨，特意提起竖琴之后那段美极了的钢琴旋律，又有点惋惜它没有得到更充分的发展。VGMO 则把它和《千与千寻》的《第六个车站》放在一起谈。两篇评论都把这首短短的插曲列在整张唱片最出色的几轨里。

久石让在唱片内页里谈到，这次先用七天把 21 首曲子全部写成钢琴小样，再着手配器。这样写，哪几个音碰在一起，和声怎么搭，主旋律怎样跟别的声部交织，都听得很清楚。

这首曲子最动人的地方，恰在第 5–12 小节。乐队退开，几乎只剩一架钢琴。第一句很轻，第二句开口带着一点急切，第三句像是有一个字说重了。三次开口，用的却是同一支曲调。**每唱一遍，旋律连同底下的小调和声，一起往下沉一个全音。**

最心酸的一笔，还在这趟下行的末尾。连续三小节，钢琴右手每次开口都在同一个 G 上。高处仿佛终于站稳了，底下的声音却还在往下走。

<!-- more -->

全曲 41 小节，4/4 拍。点击 ▶ 可以听全曲。下文小节号依这份转写谱，另有一例专为分辨内声而写的钢琴缩谱。

{% lilylet "lilylet/allie-reminiscence.lyl" %}

## 一、两次陈述，两种去处

| 段落 | 小节 | 旋律与和声 |
|---|---|---|
| 引子 | 1–4 | 竖琴从高处逐层回落，颤音琴和弦乐补成 E 小调的属七和弦 |
| A | 5–12 | 钢琴独奏，小调的重心从 E 移到 D，再移到 C；末尾折回 E 小调的门口 |
| A′ | 13–20 | 颤音琴重唱，竖琴在下面流动；最后两小节改道，转向 G 大调 |
| B | 21–34 | 钢琴和弦乐在 G 大调展开，第二次起句后多绕了一段路 |
| 尾声 | 35–41 | 竖琴回到开头，钢琴把下行音型加快一倍，最后在低音 E 上留下属和声 |

两遍主题最初几乎可以重叠起来唱。分岔的地方在句尾：头一遍，钢琴唱完，竖琴从空隙里接过去，又回到开头；第二遍，钢琴等不及颤音琴唱完，抢先用一串三连音把音乐送进了 G 大调。全曲最暖的一段，就从这次交接里长出来。

## 二、引子（m. 1–4）：慢慢低下头去

```lyl.play
[title "m. 1-4"]
[staves "vibraphone,harp,strings"]
[instrument-vibraphone "Vibraphone" "Vib."]
[instrument-harp "Harp" "Harp"]
[instrument-strings "Strings" "Str."]

\key e \minor \numericTimeSignature \time 4/4 \tempo 4 = 81 \clef "treble" ^\markup "高音向下，低音渐近" r1 \\\
\key e \minor \numericTimeSignature \time 4/4 \clef "treble" \stemUp e,8\p \chords "Em" b'8\< g'8 e'8\! d8 fs,8 e8 c'8 \\\
\key e \minor \numericTimeSignature \time 4/4 \clef "treble" r1 | % 1

r1 \\\
\stemUp b'8 \chords "Bm7" d,8 c8 a'8\> g8 b,8 a8 fs'8\! \\\
r1 | % 2

\tempo 4 = 68 r2 r4 r8 ds''8\p~ \\\
\clef "bass" \stemUp e8 g,8 fs8 d'8 c8 e,8 ds8 b'8 \\
\stemDown e,,1 \\\
\stemUp r2 r4 r8 <a'' fs'>8\pp~ | % 3

\tempo 4 = 81 ds''1 \chords "B7" \\\
\clef "treble" b8\< fs'8 b8 fs'8\mf\!~ fs2 \\\
\stemUp <a'' fs'>1 | % 4
```

起初是一声低低的嗡鸣，紧跟着，从里面冒出一串很圆的拨响。高处偶尔有一粒特别脆，像指甲轻轻碰了一下杯沿。竖琴用头四个八分音符，从低处的 E 爬到高了两个八度的 E。接下来还是一样匀的八分音符，几乎每走几步就往上跳一下。可那些跳起来的音，一次比一次低。第 1 小节末尾还够得到高音 C，第 2 小节两次跳起，先是 A，再是 F♯。到了第 3 小节，最清楚的已经是底下那个持续了整小节的低音 E。

脚步到这里略迟了一下，像走到一件熟悉的东西跟前，慢慢低下头去看。第 3 小节最后一个八分音符上，背后浮起一层很薄的亮声。颤音琴和弦乐把它带过小节线，竖琴从下面一连四次往上拨，越拨越亮。正要展开，后两拍却不再有新的拨响，只留一道细细的光悬在上面。

这时几件乐器才合拢成一个 B7。竖琴给出 B 和 F♯，颤音琴悬着 D♯，弦乐留下 A 和 F♯。D♯ 向上半音就是 E，A 往下一级便是 G。下一小节，两个音都在钢琴上听到了。这样亮的一个属和弦，等来的回答却出奇地轻。

## 三、钢琴的八小节（m. 5–12）：一句比一句低

### 第一次，等一句回答

```lyl.play
[title "m. 5-6"]
[staves "{pr-pl}"]
[instrument-pr-pl "Piano" "Pno."]

\key e \minor \numericTimeSignature \time 4/4 \tempo 4 = 75 \staff "1" \clef "treble" ^\markup "第一句：从 B 起" <g'' b>2\p \chords "Em" a4 g4 \\
\key e \minor \numericTimeSignature \time 4/4 \staff "2" \clef "treble" <e b'>1 | % 5

\tempo 4 = 81 \staff "1" ^\markup "小属七和弦" <a' d fs>2. \chords "Bm7" r8 fs'16\< g16\! \\
\staff "2" b1 | % 6
```

第 5 小节第一拍，钢琴两手轻轻落下，方才衬在后面的几件乐器同时退去。周围一下子显得很空。右手最高的 B 占了两拍，等琴音最清脆的那点响头已经过去，第三拍才落到 A，第四拍再落到 G。下面的 E 和 B 一直不动。三声里，头一声离低音最远，最后一声落进 E 小三和弦里，离那片回响最近。

第 6 小节第一拍，旋律从 G 再低半音，到了 F♯。原来可以在 G 上收住的一句话，偏要多说这一个音。底下也跟着换了和弦。还是引子末尾那个根音 B，还是 F♯ 和 A，决定大小调的三音 D♯ 却降回了 D。刚才 B7 的三音急着回到 E，现在换成 **Bm7**，小属和弦少了导音，那股向上牵引的力气也就撤掉了。钢琴把这声 F♯ 留了足足三拍。声音越轻，后面那点空白越长，几乎像在侧耳等一句小声的回答。

### 第二次，连调子也低了一层

```lyl.play
[title "m. 7-8"]
[staves "{pr-pl}"]
[instrument-pr-pl "Piano" "Pno."]

\key e \minor \numericTimeSignature \time 4/4 \tempo 4 = 81 \staff "1" \clef "treble" ^\markup "第二句：从 A 起" <d' f a>2\> \chords "Dm" g4 f4\! \\
\key e \minor \numericTimeSignature \time 4/4 \staff "2" \clef "treble" <d a'>1 | % 7

\staff "1" ^\markup "句末的 F♯" <e a c e>2. \chords "Am" r8 e'16\< fs16\! \\
\staff "2" \clef "bass" a1 | % 8
```

等了这么久，回答倒来得很急。第 6 小节第四拍后半，两个十六分音符 F♯、G 挤在一起，把第 7 小节的 A 托了出来。那一点急切很像孩子说话。A 落得圆而亮，比第一句开头还多了几分把握。可它一落下，底下已经换了天地。

前一句的 B、A、G、F♯，这一次唱成 A、G、F、E。两个长音之间怎样走，在哪一拍歇下来，都认得出。要紧的是第三个音。顺着 E 自然小调的音阶，从 A 往下走，本来会经过 F♯。这里却用了**本位 F**，而且没等旋律唱到它，第 7 小节第一拍的和弦里就已经有了它。前一小节悬了那么久的 F♯，这才刚消失，低半音的 F 已经在 A 下面响起来了。

为什么这个半音这么要紧？第一句从 E 小和弦走到 B 小七和弦；第二句从 D 小和弦走到 A 小和弦。两句都从小调的第五级起唱，先下行两个全音，临到句尾，再从降三级往二级挨近半音。若保留 F♯，D 上面就成了大三和弦，半音也会提前到 G 和 F♯ 之间，最后一步反而拉开了。换成本位 F，连这声叹息在句子里的位置都没变，整句话却低了一个全音。第 8 小节，左手只用一个低低的 A 托住右手宽开的和弦，深而闷的回响留在空处，起句那点急切也慢慢凉了。

### 第三次，有一个字说重了

```lyl.play
[title "m. 9-12"]
[staves "{pr-pl},harp"]
[instrument-pr-pl "Piano" "Pno."]
[instrument-harp "Harp" "Harp"]

\key e \minor \numericTimeSignature \time 4/4 \tempo 4 = 81 \staff "1" \clef "treble" ^\markup "第三句：从 G 起" <g' ef' g>2\mp~ \chords "Cm" <g ef' g>8\> f'4 ef8\! \\
\key e \minor \numericTimeSignature \time 4/4 \staff "2" \clef "bass" \stemDown <c, g' c>1 \\\
\key e \minor \numericTimeSignature \time 4/4 \clef "treble" r1 | % 9

\staff "1" ^\markup "D 藏在内声" <g' d' g>2~ \chords "Gm/B♭" <g d' g>8 ef'8\< ef8 f8\! \\
\staff "2" \stemDown <bf, g'>1 \\\
r1 | % 10

\staff "1" ^\markup "G 成了七音" \stemUp <g' c g'>2~ \chords "Am7(no5)" <g c g'>8\> f'8 f8 c8\! \\
\staff "2" \stemDown <a, g'>1 \\\
r1 | % 11

\staff "1" ^\markup "G 向下到 F♯" \stemUp <d g a d>2\p \chords "Dsus4" fs2 \chords "D" \\
\staff "2" \stemDown <d, a'>1 \\\
\stemUp r2 r8 d8\<\pp a'8 d8\! | % 12
```

第 8 小节又有两颗小音符赶在句尾出来。这回是 E、F♯，再往上半音，撞到第 9 小节的 G。**三次开口的音从 B 降到 A，再降到 G，偏偏最低的这一次，听来最像一声忍不住的呼唤。** 钢琴左手把低音 C 撑成八度，右手用相隔八度的两个 G，把 E♭ 夹在中间。两只手的距离拉开了，力度从弱转到中弱，连琴键敲下去时那一点硬边也露了出来。

这个 E♭ 和刚才的本位 F 做的是同一件事。上一句拖了三拍的 E，还是 A 小和弦里很安稳的五音；换到 C 低音上，只要留下 E，原可以听见一个温暖的 C 大三和弦。钢琴偏把它降了半音，第三次起句仍是小调。把两处小节线两边的和弦连起来弹：从 Bm7 到 Dm，D 和 A 是共同音，最贴近的一步是 F♯ 退到 F；从 Am 到 Cm，两个和弦共用 C，E 退到 E♭，A 也往下走到 G。**每一回，上一句拖得最长的那个音，到了下一句开头，都在和弦里面悄悄低了半音。** 旋律明明重新扬了起来，底下却一次比一次沉。

把这三次起落并排看，调性下移的轮廓便很清楚。表中只列主干，略去句尾引向下一句的短音。

| 小节 | 局部重心 | 起句与应句 | 旋律下行 |
|---|---|---|---|
| 5–6 | E 小调 | Em → Bm7 | B–A–G → F♯ |
| 7–8 | D 小调 | Dm → Am | A–G–F → E |
| 9–10 | C 小调 | Cm → Gm/B♭ | G–F–E♭ → D 转入内声，顶上重回 G |

三对和弦都从局部的小调主和弦走向小属和弦。下移一个全音的是这两小节的和声骨架，七音、转位和声部排列却可以变。这种写法叫模进。[^sequence]

单看 E、D、C 三个低音，全在 E 自然小调里。若顺着调内的音给它们配三和弦，依次是 E 小、D 大、C 大。低音虽然在下行，后两步却都会转亮。久石让把这两处本来可以亮起来的地方，接连写成了小和弦。于是每往下走一步，都像到了一个新的小调；每次刚唱到小属，还没等它回到自己的主和弦上，下一句就已经开口。**哀伤里那一点无着落的感觉，来自这两件事碰在一起：句子熟得像是原地重唱，落脚处却一直在变。**

第 9 小节的 G 比前两次起句都多留了半拍。等到第三拍后半才肯退到 F，E♭ 更是挨到最后一个八分音符才轻轻带过。照前两句的口气，接下来该是一个很长的 D。第 10 小节第一拍，D 果然响了，却在和弦中间。最上面重新响起的是 G。刚才那一声像是喊重了，后面几声立刻压低，轻得很，却字字清楚。

下面只取第 9、10、11 小节第一拍的钢琴和弦，各延长到一小节。三次都听得到同一对 G 八度。夹在这对八度中间的那条线，单独听也能唱。

```lyl.play
[title "m. 9-11"]
[staves "{pr-pl}"]
[instrument-pr-pl "Piano" "Pno."]

\key e \minor \numericTimeSignature \time 4/4 \tempo 4 = 81 \staff "1" \clef "treble" ^\markup "内声 E♭" <g' ef' g>1\mp \chords "Cm" \\
\key e \minor \numericTimeSignature \time 4/4 \staff "2" \clef "bass" <c, g' c>1 | % 9

\staff "1" ^\markup "D" <g' d' g>1 \chords "Gm/B♭" \\
\staff "2" <bf, g'>1 | % 10

\staff "1" ^\markup "C" <g' c g'>1 \chords "Am7(no5)" \\
\staff "2" <a, g'>1 | % 11
```

右手的两端钉在 G 上，里面却从 E♭ 退到 D，再退到 C。左手最低的一声也从 C 落到 B♭，再落到 A。两条线先后各走了一个半音：先是里面的 E♭ 到 D，随后才是底下的 B♭ 到 A。上面那声 G，起初是 C 小和弦的五音，随后成了 G 小和弦的根音，到 A 低音上，又成了小七度。**同一个音，起初只是被和弦托着，最后却成了和弦里最需要往下走的那一个。**

前两次，最轻的一声叹息都在旋律的末尾，G 落到 F♯，F 落到 E。第三次，E♭ 落到 D 的那声叹息还在，钢琴却把它藏进了两个 G 之间。上面仍然那样清楚地叫了一声，底下已经轻轻低下头去。

### 空隙里有了动静

```lyl.play
[title "m. 11-12"]
[staves "{pr-pl},harp"]
[instrument-pr-pl "Piano" "Pno."]
[instrument-harp "Harp" "Harp"]

\key e \minor \numericTimeSignature \time 4/4 \tempo 4 = 81 \staff "1" \clef "treble" ^\markup "G 成了七音" \stemUp <g' c g'>2~ \chords "Am7(no5)" <g c g'>8\> f'8 f8 c8\! \\
\key e \minor \numericTimeSignature \time 4/4 \staff "2" \clef "bass" \stemDown <a, g'>1 \\\
\key e \minor \numericTimeSignature \time 4/4 \clef "treble" r1 | % 11

\staff "1" ^\markup "G 向下到 F♯" \stemUp <d g a d>2\p \chords "Dsus4" fs2 \chords "D" \\
\staff "2" \stemDown <d, a'>1 \\\
\stemUp r2 r8 d8\<\pp a'8 d8\! | % 12
```

按前面的步子，第 11 小节该从 F 起唱，和声再往下降到 B♭ 小调。钢琴偏偏又从 G 起头，底下的 B♭ 却先退了半音，落到 A。原来每隔两小节就往下沉一级的模进，到这里停住了。旋律往下，轻轻碰了两次 F，随即拐到 C。

第 12 小节，低音从 A 走向 D。再听这一个 D，和第 7 小节的颜色已经不同了。上次一落下，就有本位 F 把它染成小和弦；这一次先用 G 挂在四度上，等了两拍，第三拍才退到 F♯，让 D 大三和弦亮出来。[^return]

F♯ 刚响了半拍，竖琴就从下面探进来，D、A、D，一声比一声近。先前每说完半句，总有一段空处等着琴音慢慢变暗。这一回，上一声还没凉，就有别的声音接住了它。

## 四、再唱一遍（m. 13–20）：隔着玻璃的琴声

```lyl.play
[title "m. 13-16"]
[staves "vibraphone,harp"]
[instrument-vibraphone "Vibraphone" "Vib."]
[instrument-harp "Harp" "Harp"]

\key e \minor \numericTimeSignature \time 4/4 \tempo 4 = 81 \clef "treble" ^\markup "旋律交给颤音琴" b''2\mf \chords "Em" a4\< g4\! \\\
\key e \minor \numericTimeSignature \time 4/4 \clef "treble" \stemUp e'2.\pp e4 \\
\stemDown e,8 b'8 fs'8 g8 e8 b4. | % 13

fs'2.\f \chords "Bm7" r8 fs16\mf g16 \\\
\stemUp d'2 d2 \\
\stemDown b,8 a'8 e'8 fs8 d8 a4. | % 14

\tempo 4 = 83 a''2\mf \chords "Dm" g4\> f4\! \\\
\stemUp d'1 \\
\stemDown d,8 a'8 e'8 f8 d8 a4. | % 15

e'2.\mp \chords "Am" r8 e16 fs16 \\\
\stemDown a,8 e'8 b'8 c8 a8 e4. | % 16
```

一声很脆的叮，尾巴细得近乎一缕哨音。旋律又从 B 开始，连音区都没变，却像隔着一层玻璃。钢琴弹的时候，旋律和低音一齐落下，等到第三拍旋律往下走，低音只剩一层很薄的余响。换成颤音琴，高处还在微微发颤，下面的竖琴已经换过好几个音。那几句贴得很近、说得很轻的话，忽然有了一架旧八音盒的口气。[^omt]

第 13 小节，竖琴从低音 E 往上，经过 F♯，在 G 上轻轻一荡，又退回去。第 15 小节，整趟起伏低了一个全音，从 D 出发，经过 E，荡到 F。前一遍藏在钢琴和弦里的小三音，这一遍要等竖琴走到第二拍后半，才一颗颗浮起来。旋律照旧往下，伴奏却总能荡上来迎它。先前显得怯生生的停留，这里听来有点甜，慢慢摇得人安心。

```lyl.play
[title "m. 17-20"]
[staves "vibraphone,{pr-pl},harp,strings"]
[instrument-vibraphone "Vibraphone" "Vib."]
[instrument-pr-pl "Piano" "Pno."]
[instrument-harp "Harp" "Harp"]
[instrument-strings "Strings" "Str."]

\key e \minor \numericTimeSignature \time 4/4 \tempo 4 = 83 \clef "treble" ^\markup "低处的降 E" g''2\mf~ \chords "Cm" g8 f4 ef8 \\\
\key e \minor \numericTimeSignature \time 4/4 \staff "1" \clef "treble" r1 \\
\key e \minor \numericTimeSignature \time 4/4 \staff "2" \clef "bass" r1 \\\
\key e \minor \numericTimeSignature \time 4/4 \clef "treble" \stemDown c,8 g'8 f'8 g8 ef8 c4. \\\
\key e \minor \numericTimeSignature \time 4/4 \clef "bass" \stemUp ef,1\pp | % 17

g''2~ \chords "Cm7/Bb" g8 ef4\< f8\! \\\
\staff "1" r1 \\
\staff "2" r1 \\\
\stemDown bf,8 g'8 f'8 g8 ef8 c4. \\\
\clef "treble" r1 | % 18

^\markup "C 换成 C♯" g''2\f~ \chords "A7" g8 g8\mf\< g8 fs8\!\f \\\
\staff "1" r1 \\
\staff "2" r1 \\\
\stemUp cs'1 \\
\stemDown a,8 g'8 e'8 g8 cs,8 a4. \\\
r1 | % 19

\tempo 4 = 78 ^\markup "钢琴接入" a''1 \chords "D7" \\\
\staff "1" r2 r4 \tuplet 3/2 { a'8\mf d8 a'8 } \\
\staff "2" r2 \tuplet 3/2 { d,8\mp a'8 d8 } r4 \\\
d,8\> c'8 fs8 a8 d,2\! \\\
\clef "bass" r2 r4 c4\p | % 20
```

到第三声招呼，亮音的边缘又有点发酸。第 17 小节，低处极轻的弦声托住 E♭。下一小节，低音仍像第一遍那样，从 C 退到 B♭，竖琴却把上一趟分解音型几乎原封不动地又拨了一遍。先前那个从 E♭ 落到 D 的内声，这回留在了 E♭ 上。一个是 G 小和弦的第一转位，一个是把 C 小七和弦的七音放在低处。隔着那层细亮的颤动，同一支小曲还认得出来，颜色却有些不同了，像认出一件小时候很喜欢的东西，也看见了它褪色的地方。

真正分路是在第 19 小节。又是低音 A，又是顶上那个 G。上一遍两者之间是本位 C，这回竖琴把它升成 C♯。A 小七和弦于是换成 A7，C♯ 有了向 D 走的急切。接下来的 D 也不再等到第三拍才露出大三音，竖琴上行时早早带出 F♯，还添了 C，成了把音乐推向 G 大调的属七和弦。第一次那趟下行，从一句到下一句，总有一个音降下去；第二次要从里面走出来，先把一个音升了上去。

第 20 小节后两拍，钢琴两手接力，三连音从低处一直翻到颤音琴正唱着的那个 A。最末一下，琴槌的响头和颤音琴还没消尽的余音贴在了一起。先前还要等一句回答，这里竟有点抢着把后半句说出来的欢喜。

## 五、G 大调（m. 21–34）：有那么一会儿，声音就在跟前

```lyl.play
[title "m. 21-24"]
[staves "vibraphone,{pr-pl},strings"]
[instrument-vibraphone "Vibraphone" "Vib."]
[instrument-pr-pl "Piano" "Pno."]
[instrument-strings "Strings" "Str."]

\key e \minor \numericTimeSignature \time 4/4 \tempo 4 = 81 \clef "treble" ^\markup "B 落在 G 大三和弦上" r1 \\\
\key e \minor \numericTimeSignature \time 4/4 \staff "1" \clef "treble" <b' g' b>2\mf~ \chords "G" <b g' b>8 <b b'>8\< <b d b'>8 <a a'>8\! \\
\key e \minor \numericTimeSignature \time 4/4 \staff "2" \clef "bass" g,8 d'8 g8 a8 b4 d8 b8 \\\
\key e \minor \numericTimeSignature \time 4/4 \clef "bass" <g, b'>2\<\mp <g, g'''>2\! | % 21

r1 \\\
\staff "1" <c' e c'>4 \chords "Em" <b b'>4~ <b b'>8 <b b'>8\> <b b'>8 <a a'>8\! \\
\staff "2" e,,8 b'8 e8 g8 b8 g8 e'8 b8 \\\
<e, g d' fs>2 <e, e''>2 | % 22

r1 \\\
\staff "1" <g' c c'>4 \chords "C" <b b'>2\< <a a'>8 <g g'>8\! \\
\staff "2" c,,8 g'8 c8 <e e'>8 g8 <e e'>8 c'8 g8 \\\
<c, d' e>2\< <c, c''>2\! | % 23

^\markup "颤音琴再入" r4 c'8\p g'8 fs2 \\\
\staff "1" <d a' d>4\> \chords "D7" c'8 g8 <fs d'>4 a8 <d fs>8\! \\
\staff "2" <d,, d'>8 <a' a'>8 d8 g8 d8 fs8 a8 d8 \\\
<a g'>2\> d,,2\! | % 24
```

第 21 小节第一拍，钢琴响亮地落稳。顶上还是 B，和第 5 小节第一声同样高。那时 B 是 E 小和弦的五音，清清冷冷，等了两拍才肯往下走。现在它是 G 大和弦的三音，大小调的暖意正落在这一声上。左手在下面不停地往上拨，钢琴最响的那一下已经过去，背后的弦乐还在渐强，连低处略粗的摩擦声都跟着近了。[^sustain]

前面的 E 小和弦也回来了，这回只在 G 大调里占一个很柔和的第六级。它和主和弦共有 G、B，又和下一小节的 C 大和弦共有 E、G，琴声从暖处稍稍一暗，就顺势铺开。到第 24 小节第二拍，钢琴和颤音琴一同点出 C，后面那声 G 却差开一个八度，轻轻亮了一下，再落到 D7 的三音 F♯。热闹里漏出这么几颗小铃声，很像一句话说到半截，忍不住笑了。

```lyl.play
[title "m. 25-28"]
[staves "vibraphone,{pr-pl},strings"]
[instrument-vibraphone "Vibraphone" "Vib."]
[instrument-pr-pl "Piano" "Pno."]
[instrument-strings "Strings" "Str."]

\key e \minor \numericTimeSignature \time 4/4 \tempo 4 = 81 \clef "treble" ^\markup "第二次起句" r1 \\\
\key e \minor \numericTimeSignature \time 4/4 \staff "1" \clef "treble" <b' d g b>2\mf~ \chords "G" <b d g b>8 <b b'>8\< <b b'>8 <a a'>8\! \\
\key e \minor \numericTimeSignature \time 4/4 \staff "2" \clef "bass" <g, g'>8 d'8 g8 b8 d8 b8 g'8 d8 \\\
\key e \minor \numericTimeSignature \time 4/4 \clef "bass" <b a'>2\< <g,, g'''>2\! | % 25

r1 \\\
\staff "1" <c' e c'>4\> \chords "Em" <b b'>2 <a a'>8 <g g'>8\! \\
\staff "2" <e,, e'>8 b'8 e8 g8 <e b'>8 g8 e'8 b8 \\\
<e, g fs'>2 <e, e''>2 | % 26

\tempo 4 = 80 ^\markup "低音停在 B" r8 fs'8\mf e8 b'8 a8 cs,4. \\\
\staff "1" <d' fs a d>2\mp \chords "Bm7" b8 cs,4. \\
\staff "2" b,,8 b'8 <d b'>8 fs8 b8 fs8 d8 b'8 \\\
<b, fs' d' a'>2\> <b, cs''>2\! | % 27

r8 fs'8 e8 cs'8 a8 fs4. \\\
\staff "1" <d' fs>4 \chords "Bm7" b4 r8 <fs' fs'>8\< <fs fs'>8 <g g'>8\! \\
\staff "2" b8 b,8 d8 fs8 <b, b'>8 fs'8 d8 fs8 \\\
<b, e' a>2 <b, d''>2 | % 28
```

第 25 小节，那声 G 大调的招呼又来了。头一次左手从一个低音 G 起身，这一回一上来就是八度。接着连 E 小和弦的低音也加厚了。刚才托在身后的暖声，这时从低处斜着穿过来，几乎跟右手一样清楚。两句起头这么像，到了该换 C 和弦的地方，才听出第二遍还想再多留一会儿。

低音拐到 B，和声在 B 小七和弦上多停了一小节。前一小节钢琴在 E 小和弦上把 B 唱了两拍，这时低音把它接过去，成了和弦的根音。颤音琴还在高处闪，钢琴右手却从一把铺得很宽的和弦往下撤，第 28 小节只在前两拍轻轻点了两下，歇了半拍，才又从高处起身。那一阵快活松开得很轻。周围的声音还很满，近处已经空出了一块。

```lyl.play
[title "m. 29-30"]
[staves "{pr-pl},strings"]
[instrument-pr-pl "Piano" "Pno."]
[instrument-strings "Strings" "Str."]

\key e \minor \numericTimeSignature \time 4/4 \tempo 4 = 80 \staff "1" \clef "treble" ^\markup "两次下行" <fs' fs'>8\>\mf \chords "C" <e e'>8 <e e'>4~ <e e'>8\! e'8 <e, e'>8 <fs fs'>8 \\
\key e \minor \numericTimeSignature \time 4/4 \staff "2" \clef "bass" c,,8 g'8 c8 e8 g8 c,8 c'8 g8 \\\
\key e \minor \numericTimeSignature \time 4/4 \clef "treble" fs2\p e2 | % 29

\staff "1" <e' e'>8 \chords "G" <d d'>8\> <g, g'>8 d8 d'4 <g b>8 <a, a'>8\! \\
\staff "2" g,8 d'8 <g b>8 b8 d8 b8 g'4 \\\
\clef "bass" g,,1 | % 30
```

第 29 小节，高处的八度亮得有点扎耳。F♯ 放在 C 低音上，隔着一个增四度，落到 E 才柔和下来。句尾再抬到 F♯，随即又有一次下落。第 30 小节，脚下换回 G，同样从上面挨下来的 E 这回要退到 D，紧跟着又跌到低处的 G。两次呼唤离得那么近，后一次却收得更低，像告别时已经走出几步，又回了一下头。

```lyl.play
[title "m. 31-34"]
[staves "vibraphone,{pr-pl},strings"]
[instrument-vibraphone "Vibraphone" "Vib."]
[instrument-pr-pl "Piano" "Pno."]
[instrument-strings "Strings" "Str."]

\key e \minor \numericTimeSignature \time 4/4 \tempo 4 = 77 \clef "treble" ^\markup "速度放缓" r1 \\\
\key e \minor \numericTimeSignature \time 4/4 \staff "1" \clef "treble" <cs' g' b>8\p \chords "A9" <e, fs'>8 a8 e'8 e,4\< e'8 g8\! \\
\key e \minor \numericTimeSignature \time 4/4 \staff "2" \clef "bass" a,8 g'8 b8 cs8~ cs2 \\\
\key e \minor \numericTimeSignature \time 4/4 \clef "bass" a,,2 b'''2 | % 31

\tempo 4 = 73 r1 \\\
\staff "1" <g' b c b'>8 \chords "D7sus4" d'8 c4\< <a c a'>4. g'8\! \\
\staff "2" <a c e>8 g4. <d c' e>2 \\\
<d,, d' b'>2\< a''2\! | % 32

\tempo 4 = 79 ^\markup "落在 G 上" r4 d'4\mf g2 \\\
\staff "1" <g' b d g>4\>\mf \chords "G" d'4 <g, b g'>4 <b d g>4\! \\
\staff "2" <g, g'>8 d'8 <g b>8 b8 g8 b8 <g d'>4 \\\
<g,, g' b'>2.\mf <d' d'>4 | % 33

r2 d'4\< g8 a8\! \\\
\staff "1" <d' g b d>4\> \chords "G" <b g' b>8 b'8 <g, b g'>8 e''8 d,4\! \\
\staff "2" <g, g'>8 d'8 b'8 b8 g8 b8 d4 \\\
<g,, g' a'>1 | % 34
```

这一下回头，正好给了钢琴两小节把脚步放慢。第 31 小节，A9 里的 C♯ 又把低音引向 D。第 32 小节，D 上方有 G、有 C，那颗能把方向说得很清楚的 F♯ 却迟迟没有出现。上面一个很轻的 B 从和弦里透出来，身旁就挨着 C。前面两次大声的呼唤过后，四周静下来，这么小的一点动静反而传得很远。

第 33 小节终于回到 G，暖意从低处翻上来，钢琴的和弦舒舒服服地展开。颤音琴等到第二拍才轻轻接一句，下一小节又等到第三拍，最后还从 G 向上多走一步，停在 A。和声已经有了着落，旋律还有一点舍不得。到这里，很像是已经好好道过一次别了。

## 六、尾声（m. 35–41）：那条下坡路原来这样陡

```lyl.play
[title "m. 35-36"]
[staves "vibraphone,{pr-pl},harp,strings"]
[instrument-vibraphone "Vibraphone" "Vib."]
[instrument-pr-pl "Piano" "Pno."]
[instrument-harp "Harp" "Harp"]
[instrument-strings "Strings" "Str."]

\key e \minor \numericTimeSignature \time 4/4 \tempo 4 = 79 \clef "treble" ^\markup "竖琴回到开头" e'2\p r2 \\\
\key e \minor \numericTimeSignature \time 4/4 \staff "1" \clef "treble" b''4.\pp \chords "Em" r8 r2 \\
\key e \minor \numericTimeSignature \time 4/4 \staff "2" \clef "bass" r1 \\\
\key e \minor \numericTimeSignature \time 4/4 \clef "treble" e,8\p b'8 g'8 e'8 d8 fs,8 e8 c'8 \\\
\key e \minor \numericTimeSignature \time 4/4 \clef "treble" r1 | % 35

r1 \\\
\staff "1" r1 \\
\staff "2" r1 \\\
\stemUp b'8\> \chords "Bm7" d,8 c8 a'8 g8 b,8\pp\! a8 fs'8 \\\
\clef "bass" \stemUp r2 r4 r8 <b,, e b'>8\mf | % 36
```

又是那一串小小的、圆圆的拨响。两小节里，竖琴的十六个音和开头一模一样。起先还有一层光悬在上面，颤音琴留下 E，钢琴留下 B。等它们相继退去，连弦被拨动时那一点木头似的响头都露了出来，仿佛又回到开头那间安静的屋子。

开头这串声音往低处走，临到最深的地方，脚步曾经迟了一下。到了第 36 小节最后一个八分音符，低弦却先压进来，沉沉地响了一声。

```lyl.play
[title "m. 37-38"]
[staves "{pr-pl},strings"]
[instrument-pr-pl "Piano" "Pno."]
[instrument-strings "Strings" "Str."]

\key e \minor \numericTimeSignature \time 4/4 \tempo 4 = 82 \staff "1" \clef "treble" ^\markup "两小节压进一小节" \stemUp e16\mf \chords "Em" b'16 g'16 e'16\> d16 fs,16 e16 c'16 b16 d,16 c16 a'16 g16 b,16 a16\! fs'16 \\
\key e \minor \numericTimeSignature \time 4/4 \staff "2" \clef "bass" \stemDown e,,1~ \\\
\key e \minor \numericTimeSignature \time 4/4 \clef "bass" \stemUp e,,,1~ | % 37

\staff "1" \stemUp e'16\mp \chords "Em" g,16 fs16 d'16 c16 e,16\< d16 b'16 a16 c,16 b16 g'16 fs16 a,16 g16 e'16\! \\
\staff "2" e,,1 \\\
\stemUp e,,,1 | % 38
```

紧接着，钢琴把竖琴刚刚用两小节弹完的十六个音，整个移高八度，挤在一小节里弹完。头几声甚至亮得有点俏皮。等它一路滚下去，才发觉中间没有一处可以换气。底下钢琴和弦乐把 E 隔着八度按住，上面每一趟回落，都离那一片低沉的响声更近。开头那条很温柔的下坡路，原来也可以这样陡。

```lyl.play
[title "m. 39-41"]
[staves "vibraphone,{pr-pl},strings,drums"]
[instrument-vibraphone "Vibraphone" "Vib."]
[instrument-pr-pl "Piano" "Pno."]
[instrument-strings "Strings" "Str."]
[instrument-drums "Drums (display pitches)" "Dr."]

\key e \minor \numericTimeSignature \time 4/4 \tempo 4 = 79 \clef "treble" ^\markup "E 持续音上的属和声" r4 c''4\mf \chords "B7/E" c2 \\\
\key e \minor \numericTimeSignature \time 4/4 \staff "1" \clef "treble" ds2\f~ ds8 ds4 ds8 \\
\key e \minor \numericTimeSignature \time 4/4 \staff "2" \clef "bass" <e,, e' fs a>2~ <e e' fs a>8 <e' fs>4 a8 \\\
\key e \minor \numericTimeSignature \time 4/4 \clef "bass" e,,2\f~ e8 <e b' a'>4 <e b' e fs>8 \\\
\key e \minor \numericTimeSignature \time 4/4 \clef "percussion" \ottava #-1 f,,1\mf | % 39

\tempo 4 = 75 c''4 \chords "B7/E" c4 fs,16 fs16 fs16 fs16~ fs4 \\\
\staff "1" ds2 <fs a ds>16\< <fs a ds>16 <fs a ds>16 <fs a ds>16\!~ <fs a ds>4 \\
\staff "2" <e, fs>2 r2 \\\
<e,, b' a'>2 <e b' e>16 <e b' e>16 <e b' e>16 <e b' e>16~ <e b' e>4 \\\
r2 f,,32\< f32 f32 f32 f32 f32 f32 f32\! r4 | % 40

\tempo 4 = 79 ^\markup "上方没有解决" r1 \\\
\staff "1" <a' ds fs>16\f \chords "B7/E" <a ds fs>16 <a ds fs>16 <a ds fs>16~ <a ds fs>2. \\
\staff "2" r1 \\\
\stemUp <a'' ds>16\f <a ds>16 <a ds>16 <a ds>16~ <a ds>4 r2 \\
\stemDown <e,,, e' b' e>16 <e' b' e>16 <e b' e>16 <e, e' b' e>16~ <e e' b' e>4 <e e' b' e>16 <e e' e'>16 e'4. \\\
f,,32\f f32 f32 f32 f32 f32 f32 f32 f32\< f32 f32 f32 f32 f32 f32 f32 f32 f32 f32 f32 f32 f32 f32 f32 f32\ff\! f32 f32 f32 f8 | % 41
```

第 39 小节，奔跑的琴音忽然被一大片低沉的响声盖住。第 40 小节第三拍，四下短促的齐奏挤在一起，稍稍让开，第 41 小节一开头又是四下。低处的滚动还在往上涌，钢琴却已经按住了最后一把和弦。响声截断以后，剩下一团很远、很暗的回音。

最后几下齐奏里，又有引子末尾那个 B7，下面却早有一个 E 在等着了。这个 **B7/E** 把本来该有先后的两个声音压在了一起。开头先有属和弦，接着钢琴轻轻一落，主和弦的三音 G 清清楚楚。结尾的 E 从低处响了这么久，上面仍是 D♯、F♯、A，直到最后也没有等来 G。低音已经回家，和声还留在门外。

最初那阵安静里，声音太轻，得凑近一点，才跟得上每一颗拨响。最后这阵安静里，响声已经散尽，却还在等钢琴像第 5 小节那样，轻轻答一句。

重听时，最难过的地方往往提前了，提前到竖琴刚回来的那两小节。那一刻还这么温柔，连低低的嗡鸣都跟开头一样。想起一个人，有时连那天屋里很小的声响都记得。正要顺着它再往下想，记忆却到这里为止了。

## 关于这份谱面

这份对照谱由录音自动转写后人工校订，并非原作总谱。文中的旋律、低音与和声分析以转写谱为据。细亮的独奏声部记作颤音琴，弦乐分部和尾声的打击乐也按混音听辨，具体乐器与演奏法不能仅凭这份谱面确定。谱例保留所讨论段落中发声的声部，速度按演奏分段近似。第 9–11 小节另附的和声缩谱只保留每小节第一拍的音，便于分辨声部进行。

## 参考资料

- 久石让《二ノ国 漆黒の魔導士 オリジナル・サウンドトラック》，Frame，PKCF-1036，2011-02-09，第 5 轨「アリー〜追憶〜」，2:10。
- 久石让粉丝站「響きはじめの部屋」专辑页（liner notes、制作说明、逐曲短评）：<https://hibikihajime.com/disc/1258/>
- 同站 2019 电影原声页（第 30 轨「守る覚悟」与第 5、20 轨的对照）：<https://hibikihajime.com/disc/31294/>
- Joe Hammond, “Ni no Kuni -The Sorcerer of Darkness- Original Soundtrack”, SquareEnixMusic（10/10）：<https://www.squareenixmusic.com/reviews/joehammond/ninokuni.shtml>
- “Ni no Kuni -Wrath of the White Witch- Original Soundtrack”, VGMO（4.5/5）：<https://vgmonline.net/ninokuni/>
- Patrick Gann, “Ni no Kuni: Shikkoku no Madoushi Original Soundtrack”, RPGFan, 2011-03-27：<https://www.rpgfan.com/music-review/ni-no-kuni-shikkoku-no-madoushi-original-soundtrack/>
- Robert Steinman, “Ni no Kuni: Wrath of the White Witch – The Original Soundtrack”, RPGFan, 2013-06-07：<https://www.rpgfan.com/music-review/ni-no-kuni-wrath-of-the-white-witch-the-original-soundtrack/>
- Sean Wilson, “Joe Hisaishi – Ni No Kuni Shikkoku No Madoush”, mfiles：<https://www.mfiles.co.uk/reviews/joe-hisaishi-ni-no-kuni.htm>
- “Why Ni no Kuni’s Soundtrack Is Absolutely Magical 10 Years Later”, GameGrooves, 2021：<https://gamegrooves.com/gazette/ni-no-kuni-10>
- 乐评与资料存档：`design.local/allie-reminiscence/`；谱面：`source/lilylet/allie-reminiscence.lyl`。

[^sequence]: John Peterson，[Diatonic Sequences](https://viva.pressbooks.pub/openmusictheory/chapter/diatonic-sequences/)，*Open Music Theory*，第 2 版。这里借用模进中原型和移位重复的区分。全音下移的是两小节的和声原型，并非每个和弦根音都下行五度；几个小调音组也不局限于同一调的自然音阶。
[^omt]: Mark Gotham，[Transcription from Piano](https://viva.pressbooks.pub/openmusictheory/chapter/transcription-from-piano/)，*Open Music Theory*，第 2 版。这里比较钢琴和配器中旋律与伴奏的分工，不据此推断钢琴小样的具体写法。
[^sustain]: Mark Gotham，[Subtle Color Changes](https://viva.pressbooks.pub/openmusictheory/chapter/subtle-color-changes/)，*Open Music Theory*，第 2 版，见关于起音与延续（attack–sustain）的讨论。
[^return]: 第 11 小节首拍的 A、C、G 省略了五音 E，可听作 Am7 的骨架。第 12 小节钢琴的挂四已经在第三拍解决为大三度；没有随之出现的是 G 大调的主和弦。接下来的 D 到 Em 也正是 E 自然小调里从降七级回到主和弦的走法。
