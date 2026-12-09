---
title: 一个迟到的主音
tags:
  - debussy
  - clair-de-lune
  - music-analysis
subtitle: 德彪西《月光》的和声、织体与比例
categories:
  - 音乐
  - 音乐分析
date: 2026-12-08 18:40:13
---


```lyl
\staff "1" \clef "treble" \key df \major \time 9/8 \time 9/8 \tempo "Andante très expressif" r8\pp \staff "2" <f af>( \staff "1" <f' af>~ <f af>4. <df f>)~ \\
\staff "1" \stemDown s2. s4. \\
\staff "2" \clef "treble" \key df \major \stemUp r8 <f af>4~ <f af>2. \\
\staff "2" \stemDown s2. s4. | %1

\staff "1" \time 9/8 <df' f>8[( <c ef> <df f>] <c ef>2.)~ \\
\staff "2" <gf' bff>2.~ <gf bff>4. | %2
```

《月光》大概是钢琴文献里最不需要介绍的一首。它被改编、被引用、被放进电影和广告，久到人们不再把它当作一首需要听的曲子。可只要把谱子摊开，第一小节就提出一个问题：这里没有主音。

右手是 F 与 A♭ 两个音，左手在更低的八度重复同一对音。降 D 大调的根音 D♭ 要等到第三拍才第一次出现，而且是在内声，不在低音。此后七十个小节，主和弦以根音位置完整出现的次数屈指可数；它最常出现的样子，是缺少 D♭ 的 F–A♭，或者被 iii 替换掉的假主音。

本文要说明的就是这件事：这首曲子听起来“没有方向”，不是因为它用了多少异国音阶，而是因为它的主音一直被推迟。德彪西把月光的朦胧写进了和声的句法——不是靠音阶的色彩，而是靠主音的缺席与迟到。

<!-- more -->

谱面如下（共 72 小节，9/8）：

```lyl.play
[title "Suite Bergamasque – Clair de Lune"]
[composer "Claude Debussy"]

\staff "1" \clef "treble" \key df \major \time 9/8 \time 9/8 \tempo "Andante très expressif" r8\pp \staff "2" <f af>( \staff "1" <f' af>~ <f af>4. <df f>)~ \\
\staff "1" \stemDown s2. s4. \\
\staff "2" \clef "treble" \key df \major \stemUp r8 <f af>4~ <f af>2. \\
\staff "2" \stemDown s2. s4. | %1

\staff "1" \time 9/8 <df' f>8[( <c ef> <df f>] <c ef>2.)~ \\
\staff "2" <gf' bff>2.~ <gf bff>4. | %2

\staff "1" \time 9/8 <c' ef>8( <bf df> <c ef> \stemUp \times 3/2 { df8[ f~] } \times 3/2 { f8[ df~] } \\
\staff "1" s4. bf'2.~ \\
\staff "2" <f af>2.~ <f af>4. | %3

\staff "1" \time 9/8 df'8 <af c> <bf df> <af c>2.)~ \\
\staff "1" bf'8 s1 \\
\staff "2" <ef gf>2.~ <ef gf>4. | %4

\staff "1" \time 9/8 c'8[( bf c] bf[ ef bf] af[ bf af~] \\
\staff "1" gf'2. gf4. \\
\staff "2" ef2. ef4. \\
\staff "2" df2. c4. | %5

\staff "1" \time 9/8 af'8[ gf af] gf4. f)~ \\
\staff "1" ef2. ef4. \\
\staff "2" \clef "bass" df2. c4. \\
\staff "2" bf2. a4. | %6

\staff "1" \time 9/8 f8[( f gf] f[ bf f] ef[ f ef~] \\
\staff "1" df2.~ df4. \\
\staff "2" bf2.~ bf4. \\
\staff "2" af2. gf4. | %7

\staff "1" \time 9/8 ef8[ df ef] df4. c \\
\staff "1" bf2. af4. \\
\staff "2" af2. gf4. \\
\staff "2" f,2. \times 3/2 { ef8[ af,~] } | %8

\staff "1" \time 9/8 r8 <f, af>4 \stemNeutral <f'' af>4. <df f>)~ \\
\staff "2" \stemNeutral <df, af'>8 \staff "1" <f' af> \staff "2" \clef "treble" <f' af>~ <f af>2. | %9

\staff "1" \time 9/8 \stemUp <df' f>8[( ef f] ef2.)~ \\
\staff "1" r8 <gf' bf>4~ <gf bf>2. \\
\staff "2" \clef "bass" r8 <df, gf bf df>4~ <df gf bf df>2. \\
\staff "2" \stemDown <gf, df'>2. s4. | %10

\staff "1" \time 9/8 ef'8[( <df df,> <ef ef,>] <af df, af>4. <f df f,>)~ \\
\staff "1" s8 af'4 s2. \\
\staff "2" r8 <f, af>4 <df' f>4. <af df> \\
\staff "2" <f,, df'>2. s4. | %11

\staff "1" \time 9/8 f'8[( ef f] ef4. df)~ \\
\staff "1" r8 <gf' bf>4~ <gf bf>2. \\
\staff "2" r8 <df, gf bf df>4~ <df gf bf df>2. \\
\staff "2" <gf, df'>2. s4. | %12

\staff "1" \time 9/8 df'8[( <df df,>\< <ef ef,>] \times 3/2 { <bf' bf,>8\![ <af af,>~] } \times 3/2 { <af af,>8[ <f f,>] } \\
\staff "1" s8 af'4 f'2. \\
\staff "2" r8 <f, cf'>4 <cf' df f>4.~ <cf df f>8 r r \\
\staff "2" af,2.~ af4. | %13

\staff "1" \time 9/8 f'8[ ef f] \times 3/2 { ef8[ df\>~] } \times 3/2 { df8[ bf]\!) } \\
\staff "1" r8 <f bf>4~ <f bf>2. \\
\staff "2" r8 ef4~ \times 3/2 { ef8[ df~] } df4. \\
\staff "2" bf,2. \\
\staff "2" s8 <f, bf>4~ <f bf>2. | %14

\staff "1" \time 9/8 \tempo "Tempo rubato" \stemNeutral \times 3/2 { r8 <f' bf f'>-_(~ } <f bf f'>8[ <ef bf' ef>-_ <ef bf' ef>-_] <ef bf' ef>-_[ <df bf' df>-_ <df bf' df>-_] \\
\staff "2" \times 3/2 { r8\pp <f gf bf>-_~ } <f gf bf>[ <ef gf bf>-_ <ef gf bf>-_] <ef gf bf>-_[ <df gf bf>-_ <df gf bf>-_] \\
\staff "2" <ef,, ef,>2. s4. | %15

\staff "1" \time 9/8 <df' bf' df>8-_[ <c gf' bf c>-_ <c gf' bf c>-_] \times 3/2 { <c gf' bf c>8-_ <df bf' df>-_ } <bf gf' bf>4.-_) \\
\staff "2" <df gf bf>8-_[ <c gf' bf>-_ <c gf' bf>-_] \times 3/2 { <c gf' bf>8-_ <df gf bf>-_ } <bf df gf>4.-_ | %16

\staff "1" \time 9/8 \times 3/2 { r8 <f' bf f'>-_(~ } <f bf f'>8[ <gf bf gf'>-_ <f bf f'>-_] <ef bf' ef>-_[ <f bf f'>-_ <ef bf' ef>-_] \\
\staff "2" \stemUp bf,2. s4. \staff "1" \stemDown \\
\staff "2" \times 3/2 { r8 <f gf bf>-_~ } <f gf bf>8[ <gf bf ef>-_ <f gf bf>-_] <ef gf bf>-_[ <f gf bf>-_ <ef gf bf>-_] \\
\staff "2" <ef,, ef,>2. s4. | %17

\staff "1" \time 9/8 <df' bf' df>8-_[ <ef bf' ef>-_ <df bf' df>-_] \times 3/2 { <bf' c>8-_ <df, bf' df>-_ } <bf gf' bf>4.-_)~ \\
\staff "2" <df gf bf>8-_[ <ef gf bf>-_ <df gf bf>-_] \times 3/2 { <c gf' bf>8-_ <df gf bf>-_ } <bf ef gf>4.-_ | %18

\staff "1" \time 9/8 \times 3/2 { <bf' gf' bf>8[( <gf gf'> <af ef' af> <c c'> <bf gf' bf> <gf gf'>]) } \\
\staff "2" r8. \stemDown \times 3/2 { gf8[ af c bf gf] } \\
\staff "2" <af, af,>2. s4. \\
\staff "2" s4. \stemUp <c ef>4. <ef gf>4. | %19

\staff "1" \time 9/8 r8 <gf' c ef gf>-_[ <gf c ef gf>-_ <gf c ef gf>-_] <gf c ef gf>-_[ <af c ef af>-_ <gf c ef gf>4.-_] \\
\staff "2" \stemUp r8 \stemNeutral <gf c ef>-_[( <gf c ef>-_ <gf c ef>-_] <gf c ef>-_[ <af c ef>-_ <gf c ef>4.-_]) \\
\staff "2" \stemDown <bff, bff,>2. s4. | %20

\staff "1" \time 9/8 \stemUp r8. \times 3/2 { <gf' gf'>8[( <af af'> <df df'> <bf bf'> <gf gf'>]) } \\
\staff "1" s8. df'4. s8. gf4. \\
\staff "2" \stemUp r8. \stemDown \times 3/2 { gf8[ af df bf gf] } \\
\staff "2" <bf, bf,>2. s4. \\
\staff "2" s8. \stemUp <bf df>4. s8. <df gf>4. | %21

\staff "1" \time 9/8 \stemNeutral r8 <gf' bf ef gf>-_[ <gf bf ef gf>-_ <gf bf ef gf>-_] <gf bf ef gf>-_[ <af c f af>-_ <gf bf ef gf>4.-_] \\
\staff "2" \stemUp r8 \stemNeutral <gf bf ef>-_[( <gf bf ef>-_ <gf bf ef>-_] <gf bf ef>-_[ <af c f>-_ <gf bf ef>4.-_]) \\
\staff "2" \stemDown <c c,>2. s4. | %22

\staff "1" \time 9/8 \stemUp r8. \times 3/2 { <gf' gf'>8[( <af af'> <ef' ef'> <df df'> <bf bf'>]) } \\
\staff "1" s8. \times 3/2 { <bf' df>4. } <gf' bf>4. \\
\staff "2" \stemUp r8. \stemDown \times 3/2 { gf8[ af ef' df bf] } \\
\staff "2" <df, df,>2. s4. \\
\staff "2" s8. \stemUp \times 3/2 { <bf df>4. } <gf' bf>4. | %23

\staff "1" \time 9/8 \stemNeutral r8 <bf' gf' bf>-_[ <bf gf' bf>-_ <bf gf' bf>-_] <bf gf' bf>-_[ <c af' c>-_ <bf gf' bf>-_] <df bf' df>-_[ <ef bf' ef>-_] \\
\staff "2" \clef "treble" \stemUp r8 <bf df gf>-_[( <bf df gf>-_ <bf df gf>-_] <bf df gf>-_[ <c ef af>-_ <bf df gf>-_] <df gf bf>-_[ <ef gf bf>-_]) \\
\staff "2" \stemDown <ef, ef,>2. s4. | %24

\staff "1" \time 9/8 \stemNeutral \ottava #1 <af'' df af'>2.-_\arpeggio <af df af'>4.-_\arpeggio \\
\staff "2" <f af df f>2.-_\arpeggio <ff af bf df ff>4.-_\arpeggio | %25

\staff "1" \time 9/8 <af'' df af'>2.-_\arpeggio \ottava #0 <af, ef' af>4.-_\arpeggio \\
\staff "2" <ef gf af df ef>2.-_\arpeggio <af, ef' gf c>4.-_\arpeggio | %26

\staff "1" \time 9/8 \tempo "Un poco mosso" \stemUp \pp <f af>2.( <af cf>4 df8) \\
\staff "2" \clef "bass" \stemNeutral df,,16[( af' df f \staff "1" af df] \staff "2" f,,16[( c' f \staff "1" af c f] \staff "2" af,,16[( ff' af \staff "1" cf ff af] \staff "2" \\
\staff "2" df,,4. f af | %27

\staff "1" \time 9/8 <f af>2.( <af cf>4 af8) \\
\staff "2" df,,16[( af' df f \staff "1" af df] \staff "2" f,,16[( c' f \staff "1" af c f] \staff "2" af,,16[( ff' af \staff "1" cf af' ff] \staff "2" \\
\staff "2" df,,4. f af | %28

\staff "1" \time 9/8 <f df'>4(\< <af ef'>8 <df f>4. <f, df'>4 <df' f>8) \\
\staff "2" df,,16[( af' df f af df] f[ af f df af f] af[ f df af df af]) | %29

\staff "1" \time 9/8 <ef' g>8\!( <df f> <bf df> <bf df>4.) r \\
\staff "1" s4. \stemUp \staff "2" g'8[( \staff "1" \stemDown f df df8. bf] \\
\staff "2" ef,,16[( bf' ef g bf ef] g[ ef bf g ef bf] \stemDown ef,[bf' ef g ef bf]) | %30

\staff "1" \time 9/8 bf'2.(\p c4 f8) \\
\staff "1" \stemDown s2. s4 af'16 f \\
\staff "2" \stemNeutral af,16[( ef' gf bf \staff "1" c gf'] \staff "2" gf,,16[( df' gf bf \staff "1" df gf] \staff "2" f,,16[(\< c' f af\! c8] \\
\staff "2" af,4. gf f | %31

\staff "1" \time 9/8 bf'2.(\p c4 f8) \\
\staff "1" \stemDown s2. s4 af'16 f \\
\staff "2" af,16[( ef' gf bf \staff "1" c gf'] \staff "2" gf,,16[( df' gf bf \staff "1" df gf] \staff "2" f,,16[(\< c' f af\! c8] \\
\staff "2" af,4. gf f | %32

\staff "1" \time 9/8 gf''4.(~ gf8.[ f8. d8. ef8.] \\
\staff "1" s4. gf''16[ gf, bf f' gf, bf] d[ gf, bf ef gf, bf] \\
\staff "2" ef,,16[( bf' ef gf bf ef] s2. \\
\staff "2" ef,,4. gf''8.[ f8. d8. ef8.] | %33

\staff "1" \time 9/8 bf''2. af4.) \\
\staff "2" \clef "treble" \stemNeutral d16[( gf bf \staff "1" bf gf' bf] \staff "2" ef,,16[( gf bf \staff "1" bf gf' bf] \staff "2" c,,16[( e af \staff "1" c e af] \staff "2" \\
\staff "2" d4. ef af, | %34

\staff "1" \time 9/8 <f' af>2.( <af cf>4 df8) \\
\staff "1" s2. s4. \\
\staff "2" \clef "bass" df,16[( af' df f \staff "1" af df] \staff "2" af,16[( c f \staff "1" af c f] \staff "2" cf,16[( ff af \staff "1" cf ff af] \staff "2" \\
\staff "2" df,4. f af | %35

\staff "1" \time 9/8 <f' af>2.( <af cf>4 af8) \\
\staff "2" df,16[( af' df f \staff "1" af df] \staff "2" af,16[( c f af \staff "1" c f] \staff "2" cf,16[( ff af \staff "1" cf af' ff] \staff "2" \\
\staff "2" df,4. f af | %36

\staff "1" \key cs \minor \time 9/8 \ottava #1 \tempo "En animant" \key cs \minor cs''4( gs8) e'4( cs8) gs'4( e8) \\
\staff "1" cs''8.[ cs,16 gs' e] e'8.[ e,16 cs' gs] gs'8.[ gs,16 e' b] \\
\staff "2" \clef "treble" \key cs \minor \stemUp cs16[ e gs b8.] e,16[ gs b cs8.] gs16[ b cs e8.] \\
\staff "2" b4. cs e | %37

\staff "1" \key cs \minor \time 9/8 \ottava #1 gs'''4.( fs2.) \\
\staff "2" \stemNeutral gs'16[( a cs \staff "1" gs' cs a] \staff "2" fs,16[( a cs \staff "1" fs cs' a] \staff "2" fs,16[( a cs \staff "1" fs cs' a] \staff "2" \\
\staff "2" gs'4. fs es | %38

\staff "1" \key cs \minor \time 9/8 \ottava #1 fs''2.( a4 cs8) \\
\staff "2" fs16[( a cs \staff "1" fs cs' a] \staff "2" fs,16[( a cs \staff "1" fs cs' a] \staff "2" e,16[( a cs e \staff "1" cs' cs,] \staff "2" \\
\staff "2" e4. ds cs | %39

\staff "1" \key cs \minor \time 9/8 \ottava #0 fs'2.( a4 cs8) \\
\staff "2" b16[( ds fs \staff "1" fs cs' a] \staff "2" a,16[( cs e \staff "1" fs cs' a] \staff "2" gs,16[( cs e a \staff "1" e' a] \staff "2" \\
\staff "2" b4. a gs | %40

\staff "1" \key cs \minor \time 9/8 \ottava #1 \f <cs'' e>8[( <b ds> <a cs>] \times 3/2 { <gs b>8[ <fs a>~] } <fs a> <e gs> <ds fs>) \ottava #0 \\
\staff "2" fs,16[( cs' e fs a cs] e[ fs e cs a fs] e[( fs e cs a fs]) \\
\staff "2" fs,2.~ fs4. | %41

\staff "1" \key cs \minor \time 9/8 <cs' e>8[( <b ds> <a cs>] <gs b>[ <fs a> <e gs>~] <e gs>[ <ds fs> <cs e>]) \\
\staff "1" s2.\> a4.\! \\
\staff "2" \clef "bass" fs,,16[( cs' e fs a cs] e[ cs a fs e cs]) fs,[( cs' fs, cs' fs, cs']) | %42

\staff "1" \key df \major \time 9/8 \tempo "Calmato" \key df \major <df ef>2.( <ef gf>4 <ef gf bf>8) \\
\staff "1" gf4(\pp af8 bf4 df8 c4.) \\
\staff "2" \key df \major af,16[( ef' af, ef' af, ef'] af,[ ef' af, ef' af, ef'] af,[ ef' af, ef' af, ef'] | %43

\staff "1" \key df \major \time 9/8 <df ef>2.( <ef gf>4 <ef gf bf>8)~ \\
\staff "1" gf4( af8 bf4 df8 c4.) \\
\staff "2" af,16[ ef' af, ef' af, ef'] af,[ ef' af, ef' af, ef'] af,[ ef' af, ef' af, ef']) | %44

\staff "1" \key df \major \time 9/8 <df gf bf>8( <af' c f> <gf bf ef> <gf bf>4. <gf af>) \\
\staff "1" s4. df8[ bf df] bf[ c ef] \\
\staff "2" af,16[( ef af ef' af, ef'] af[ ef af ef' af, ef] af[ ef af, ef' af, ef]) | %45

\staff "1" \key df \major \time 9/8 <df gf bf>8( <af' c f> <gf bf ef> <gf bf>4. <gf af>) \\
\staff "1" s4. df8[ bf df] bf[ c ef] \\
\staff "2" af,16[( ef af ef' af, ef'] af[ ef af ef' af, ef] af[ ef af ef af ef]) | %46

\staff "1" \key df \major \time 9/8 ef'2.( gf4 bf8) \\
\staff "1" \stemDown ef'16[ ef,( gf bf gf ef)] r ef[( gf bf gf ef)] s4. \\
\staff "2" \clef "treble" \stemUp df2. \stemNeutral c16[( ef gf bf \staff "1" c ef] \staff "2" \\
\staff "2" gf4( af8 bf4 df8 c4.) | %47

\staff "1" \key df \major \time 9/8 ef'2.( gf4 bf8) \\
\staff "1" \stemDown ef'16[ ef,( gf bf gf ef)] r ef[( gf bf gf ef)] s4. \\
\staff "2" \stemUp df2. \stemNeutral c16[( ef gf bf \staff "1" c ef] \staff "2" \\
\staff "2" gf4( af8 bf4 df8 c4.) | %48

\staff "1" \ottava #1 \key df \major \time 9/8 ef''2.(~ ef4.~ \\
\staff "2" gf'16[( bf df \staff "1" ef gf bf] \staff "2" gf,16[( bf df \staff "1" ef gf c) \staff "2" gf,16[( bf df \staff "1" ef gf bf) \staff "2" \\
\staff "2" gf'2.~ gf4. | %49

\staff "1" \ottava #1 \key df \major \time 9/8 ef''4. df ef) \ottava #0 \\
\staff "2" gf'16[( a df \staff "1" ef gf a] \staff "2" gf,16[( a df \staff "1" ef gf cf) \staff "2" gf,16[( a df \staff "1" ef gf a) \staff "2" \\
\staff "2" gf'2.~ gf4. | %50

\staff "1" \key df \major \time 9/8 \tempo "a Tempo 1º" \stemNeutral r4.\ppp \ottava #1 <f'' af>( f~ \\
\staff "2" \stemUp f16[( af c f af c] \staff "1" af'4. \staff "2" r \\
\staff "2" f2.__ f4.__ | %51

\staff "1" \ottava #1 \key df \major \time 9/8 f''8[ <c ef> <df f>] <c ef>2.)~ \\
\staff "2" f16[( a c ef f a] r4. r \\
\staff "2" f2.__ f4.__ | %52

\staff "1" \ottava #1 \key df \major \time 9/8 \stemUp <c'' ef>8[( <bf df> <c ef>] \times 3/2 { <bf df>8[ <df f>~] } \times 3/2 { <df f>8[ <bf df>~] } \\
\staff "1" s4. bf''2.~ \\
\staff "2" f16[( af bf df f af] r4. r \\
\staff "2" f2.__ f4.__ | %53

\staff "1" \ottava #1 \key df \major \time 9/8 <bf'' df>8[ <af c> <bf df>] <af c>2.) \\
\staff "1" bf''8 s1 \\
\staff "2" ef16[( gf af c ef gf] r4. r \\
\staff "2" ef2.__ ef4.__ | %54

\staff "1" \ottava #0 \key df \major \time 9/8 r8 <gf'' bf>[( <af c> bf] ef[ bf af] bf[ af~ \\
\staff "1" s4. gf'' f~ \\
\staff "2" df16[( ef gf bf df ef] r4. <c, ef f af c>\arpeggio \\
\staff "2" df2.( c4.) | %55

\staff "1" \key df \major \time 9/8 af''8[ <ef gf> <f af>] <ef gf>4. <f a,>)~ \\
\staff "1" f'8 s1 \\
\staff "2" \clef "bass" c,16[( gf' bf c ef gf] bf4. <c, ef> \\
\staff "2" c,2.( f4.) | %56

\staff "1" \key df \major \time 9/8 f'8[( <df f> <ef gf>] f[ bf f] ef[ f ef~] \\
\staff "1" s4. df' df \\
\staff "2" af16[( bf df f af bf] r4. <gf, bf df ef>\arpeggio \\
\staff "2" af2.( gf4.) | %57

\staff "1" \key df \major \time 9/8 ef'8[ <bf df> <c ef>] <bf df>4. <af c> \\
\staff "2" f,16[( af bf \clef "treble" df f af] \clef "bass" r4. <gf, c> \\
\staff "2" f,2. \times 3/2 { ef8[ af,] } | %58

\staff "1" \key df \major \time 9/8 r8 <f, af>4 \stemNeutral <f'' af>4. <df f>)~ \\
\staff "2" \stemNeutral <df, af'>8[ \staff "1" <f' af> \staff "2" \clef "treble" <f' af>]~ <f af>2. \\
\staff "2" s4. cf'2._> | %59

\staff "1" \key df \major \time 9/8 \stemUp <df' f>8[( ef f] ef2.)~ \\
\staff "1" r8 <gf' bf>4~ <gf bf>2. \\
\staff "2" \clef "bass" \stemUp r8 <df, gf bf df>4~ <df gf bf df>2. \\
\staff "2" <gf, df'>2. s4. | %60

\staff "1" \key df \major \time 9/8 ef'8[( <df df,> <ef ef,>] <af f af,>4. <f df f,>)~ \\
\staff "1" r8 af'4 s2. \\
\staff "2" r8 <f, af>4 <df' f>4. df \\
\staff "2" af,2. s4. \\
\staff "2" s4. cf2. | %61

\staff "1" \key df \major \time 9/8 f'8[( ef f] ef4. df) \\
\staff "1" r8 <f bf>4~ <f bf>2. \\
\staff "2" r8 ef4~ ef4. df \\
\staff "2" bf,2. s4. \\
\staff "2" s8 <f, bf>4~ <f bf>2. | %62

\staff "1" \key df \major \time 9/8 r8 df( ef <f bf>4. <f df af>) \\
\staff "1" s8 af4( df4.) s \\
\staff "2" f,,2.~ f4. | %63

\staff "1" \key df \major \time 9/8 r8 gf'( af <bf df>4. <bf gf df>) \\
\staff "1" s8 <df bf>4( gf4.) s \\
\staff "2" ef,,4. ef'4.( ef') | %64

\staff "1" \key df \major \time 9/8 r8 bf'( c <c f>4. <af gf c,>) \\
\staff "1" s8 <gf' c,>4( af4.) s \\
\staff "2" \times 3/2 { af,8( ef' } \stemNeutral \clef "treble" af''4. \clef "bass" af,,) \\
\staff "2" af,2. s4. | %65

\staff "1" \key df \major \time 9/8 r4\ppp s8 r4 s8 r4 s8 \\
\staff "2" \stemNeutral df,,16[( af' df f \staff "1" af df] \staff "2" f,,16[( c' f \staff "1" af c f] \staff "2" df,,16[( af' df f \staff "1" af df] \staff "2" \\
\staff "2" df,,4. f df | %66

\staff "1" \key df \major \time 9/8 r4 s8 cf'4.( df) \\
\staff "1" s4 s8 af'4. ff \\
\staff "2" f,,16[( c' f \staff "1" af c f] \staff "2" \stemUp af,,16[( ff' af cf ff gf af4.] \\
\staff "2" f,,4. af2. | %67

\staff "1" \key df \major \time 9/8 r4 s8 r4 s8 r4 s8 \\
\staff "2" \stemNeutral df,16[( af' df f \staff "1" af df] \staff "2" f,,16[( c' f \staff "1" af c f] \staff "2" df,,16[( af' df f \staff "1" af df] \staff "2" \\
\staff "2" df,4. f df | %68

\staff "1" \ottava #1 \key df \major \time 9/8 r4 s8 cf''4.( df) \\
\staff "1" s4 s8 af''2. \\
\staff "2" f,16[( c' f \staff "1" af c f] \staff "2" \clef "treble" \stemUp af,,16[( cf ff af cf ff~ ff4.] \\
\staff "2" f,4. af2. | %69

\staff "1" \ottava #1 \key df \major \time 9/8 cf''4.( df ff) \\
\staff "1" af''2. s4. \\
\staff "2" af16[( cf ff af cf ff~ ff4.] \clef "bass" af,,, \\
\staff "2" af2. s4. | %70

\staff "1" \key df \major \time 9/8 <f'' af>2.~ <f af>4. \ottava #0 \\
\staff "2" df,,16[( af' df f af df] f8[ af df] \clef "treble" f[ af df]) \\
\staff "2" df,,2. s4. | %71

\staff "1" \key df \major \time 9/8 <af'' df f af>2.\arpeggio r4. \\
\staff "2" <df af' df f>2.\arpeggio r4. | %72
```

## 一、两个调号，一个主音

《贝加莫组曲》作于 1890 年前后，1905 年出版；第三首《月光》的标题与组曲名都取自魏尔伦《华宴集》中的同名诗（“Votre âme est un paysage choisi / Que vont charmant masques et bergamasques”）。诗分三节，乐曲也分三段，这一点常被提及（Stone）。9/8 的复三拍让旋律按三拍一组呼吸，不必像组曲里的舞曲那样落回强拍（Stone）。

三段的比例是 26 : 24 : 22——每段比前一段少两小节（Stone；London）。这个递减是理解末段的关键：再现不是原样返回，而是被压缩过的返回。

| 段落 | 小节 | 长度 | 调号 |
|---|---|---|---|
| A | 1–26 | 26 | 五个降号（D♭） |
| B | 27–50 | 24 | 27–36 五个降号；37–42 四个升号；43 起回到五个降号 |
| A′ | 51–72 | 22 | 五个降号 |

所谓“两个调号”，指的就是 B 段中间那次改写：从五个降号换成四个升号，再换回来。多数分析把它称作“转 E 大调”（Stone；马承华），也有分析按记谱读作升 c 小调（Shi）。两种说法并不互相排斥，它们对应这段音乐的两个面向，第六节会回到这里。

## 二、织体：左手是水面

左手几乎从不承担主题。它的工作是提供一个连续运动的表面：分解和弦、琶音，靠踏板连成一片。开篇的左手只是两音一组的双音，在 F–A♭ 与 G♭–B𝄫 之间来回；第 27 小节之后，它变成三拍一组的琶音；第 51 小节之后，又回到开头的样子。旋律可以换，和声可以换，这块表面基本不变。

这种分工带来两个效果。第一是音区的距离：左手的低音在第 27 小节落到 D♭₂，琶音一路摸到 F⁴ 以上，右手旋律还在更高处，中间留出一段空。第二是时间的连续性：分解和弦没有停顿，听众听到的不是一个个和弦，而是一条不断流的水；和声变化因此被听成水面的光影，而不是梁柱的替换。

这也是它与肖邦夜曲最直接的区别。肖邦的左手同样提供连续音型，但那条音型通常有明确的低音与和声轮廓；这里的左手更多是一种姿态，它的音高组织有时甚至不构成完整的和弦——第 15–18 小节在 E♭ 持续音上滑动的平行和弦就是例子。织体在这里不是伴奏，而是形式本身。

## 三、开篇：没有根音的主和弦（1–8）

```lyl.play
[title "m. 1"]

\staff "1" \clef "treble" \key df \major \time 9/8 \time 9/8 \tempo "Andante très expressif" 4=92 r8\pp \staff "2" <f af>(_\markup "T" \staff "1" <f' af>~ <f af>4. <df f>)~ \chords "D♭" \\
\staff "1" \stemDown s2. s4. \\
\staff "2" \clef "treble" \key df \major \stemUp r8 <f af>4~ <f af>2. \\
\staff "2" \stemDown s2. s4. | %1
```

按 OMT 的说法，主音可以被回避、被延迟，只在段末或曲末出现，这种情形称为“缺席的主音”（absent tonic）[^omt-fragile]。这首曲子的开篇是教科书式的例子：第 1 小节只给出 F–A♭，即三音与五音；D♭ 直到第三拍才作为 F 下方的音进入，而且仍不在低音。主功能（T）在这里不是一个和弦，而是一对音[^omt]。

```lyl.play
[title "m. 2-4"]

\staff "1" \time 9/8 \key df \major \tempo 4=92 <df' f>8[( <c ef> <df f>] <c ef>2.)~ \\
\staff "2" <gf' bff>2.~_\markup "vii°7/vi" \chords "A°7" <gf bff>4. | %2

\staff "1" \time 9/8 <c' ef>8( <bf df>_\markup "vi7" \chords "B♭m7" <c ef> \stemUp \times 3/2 { df8[ f~] } \times 3/2 { f8[ df~] } \\
\staff "1" s4. bf'2.~ \\
\staff "2" <f af>2.~ <f af>4. | %3

\staff "1" \time 9/8 df'8 <af c> <bf df> <af c>2.)~ \\
\staff "1" bf'8 s1 \\
\staff "2" <ef gf>2.~_\markup "ii7" \chords "E♭m7" <ef gf>4. | %4
```

第 2 小节把这对音换成 G♭–B𝄫，一个增二度（Stone），随后补成 A–C–E♭–G♭，即 A°7。A°7 是降 B 小调的导七和弦，在降 D 大调里记作 vii°7/vi[^omt-tonicization]；它要解决的 vi（B♭ 小调）在第 3 小节到达，谱面写成 B♭–D♭–F–A♭，即 vi7。第 4 小节再落到 E♭m7，即 ii7。

于是开篇四小节的功能是：一个没有根音的主和弦，一个指向 vi 的减七，两个下属方向的小七和弦。主音始终没有以根音位置出现，而两次“解决”都落在别的功能上。

```lyl.play
[title "m. 5-8"]

\staff "1" \time 9/8 \key df \major \tempo 4=92 c'8[( bf c] bf[ ef bf] af[ bf af~] \\
\staff "1" gf'2. gf4. \\
\staff "2" ef2. ef4. \\
\staff "2" df2. c4. | %5

\staff "1" \time 9/8 af'8[ gf af] gf4. f)~ \\
\staff "1" ef2. ef4. \\
\staff "2" \clef "bass" df2. c4. \\
\staff "2" bf2. a4. | %6

\staff "1" \time 9/8 f8[( f gf] f[ bf f] ef[ f ef~] \\
\staff "1" df2.~ df4. \\
\staff "2" bf2.~ bf4. \\
\staff "2" af2. gf4. | %7

\staff "1" \time 9/8 ef8[ df ef] df4. c_\markup "HC" \chords "A♭" \\
\staff "1" bf2. af4. \\
\staff "2" af2. gf4. \\
\staff "2" f,2. \times 3/2 { ef8[ af,~] } | %8
```

第 5–8 小节是两小节一组的模进：第 5–6 与第 7–8 用同一节奏型、相似的音集，第二次把旋律压低，收在 A♭ 上。第 8 小节末，低音从 E♭ 进到 A♭，上方停在 C——也就是降 D 大调的导音。按 OMT 的终止分类，这是半终止（HC）：乐句以根音位置的属收尾，不解决[^omt-cadence]。

## 四、副句：模进、平行和弦与升高的低音（9–26）

```lyl.play
[title "m. 9"]

\staff "1" \time 9/8 \key df \major \tempo 4=92 r8 <f, af>4 \stemNeutral <f'' af>4. <df f>)~ \\
\staff "2" \stemNeutral <df, af'>8_\markup "I" \chords "D♭" \staff "1" <f' af> \staff "2" \clef "treble" <f' af>~ <f af>2. | %9
```

半终止之后，第 9 小节把 F–A♭ 原样搬回来，这一次低音是 D♭。同一对音从“没有根音”变成“有根音”，听感立刻不同：前八小节一直在漂，这里第一次落地。这是全曲第一次以根音位置出现主和弦，但它只有三拍，上方随即接上 IV。

```lyl.play
[title "m. 10-14"]

\staff "1" \time 9/8 \key df \major \tempo 4=92 \stemUp <df' f>8[( ef f] ef2.)~ \\
\staff "1" r8 <gf' bf>4~ <gf bf>2. \\
\staff "2" \clef "bass" r8 <df, gf bf df>4~_\markup "IVmaj7" \chords "G♭maj7" <df gf bf df>2. \\
\staff "2" \stemDown <gf, df'>2. s4. | %10

\staff "1" \time 9/8 ef'8[( <df df,> <ef ef,>] <af df, af>4. <f df f,>)~ \\
\staff "1" s8 af'4 s2. \\
\staff "2" r8 <f, af>4_\markup "I6" \chords "D♭/F" <df' f>4. <af df> \\
\staff "2" <f,, df'>2. s4. | %11

\staff "1" \time 9/8 f'8[( ef f] ef4. df)~ \\
\staff "1" r8 <gf' bf>4~ <gf bf>2. \\
\staff "2" r8 <df, gf bf df>4~_\markup "IV" \chords "G♭maj7" <df gf bf df>2. \\
\staff "2" <gf, df'>2. s4. | %12

\staff "1" \time 9/8 df'8[( <df df,>\< <ef ef,>] \times 3/2 { <bf' bf,>8\![ <af af,>~] } \times 3/2 { <af af,>8[ <f f,>] } \\
\staff "1" s8 af'4 f'2. \\
\staff "2" r8 <f, cf'>4 <cf' df f>4.~_\markup "I7" \chords "D♭7/A♭" <cf df f>8 r r \\
\staff "2" af,2.~ af4. | %13

\staff "1" \time 9/8 f'8[ ef f] \times 3/2 { ef8[ df\>~] } \times 3/2 { df8[ bf]\!) } \\
\staff "1" r8 <f bf>4~_\markup "vi7" \chords "B♭m7" <f bf>2. \\
\staff "2" r8 ef4~ \times 3/2 { ef8[ df~] } df4. \\
\staff "2" bf,2. \\
\staff "2" s8 <f, bf>4~ <f bf>2. | %14
```

第 10 小节是 G♭–B♭–D♭–F，即 IVmaj7；第 11 小节回到 I6（低音 F）；第 12 小节又是 IV。第 13 小节的和弦是 A♭–D♭–F–C♭：把三音上方的空间让给 C♭，得到 D♭7 的音集，落在 A♭ 低音上。第 14 小节落到 B♭ 小调（B♭–D♭–F，加 E♭）。这一段与开篇的差别在功能次序：开篇是 T–vii°7/vi–vi7–ii7，这里换成 T–IV–I6–IV–I7–vi7[^omt-tsd]。主音出现了，却没有稳住——两次 IV 把它推开，D♭7 又把三音之上的空间让出去。

```lyl.play
[title "m. 15-18"]

\staff "1" \time 9/8 \key df \major \tempo "Tempo rubato" 4=92 \stemNeutral \times 3/2 { r8 <f' bf f'>-_(~ } <f bf f'>8[ <ef bf' ef>-_ <ef bf' ef>-_] <ef bf' ef>-_[ <df bf' df>-_ <df bf' df>-_] \\
\staff "2" \clef "bass" \times 3/2 { r8\pp <f gf bf>-_~ } <f gf bf>[_\markup "parallel" <ef gf bf>-_ <ef gf bf>-_] <ef gf bf>-_[ <df gf bf>-_ <df gf bf>-_] \\
\staff "2" <ef,, ef,>2._\markup "E♭ pedal" s4. | %15

\staff "1" \time 9/8 <df' bf' df>8-_[ <c gf' bf c>-_ <c gf' bf c>-_] \times 3/2 { <c gf' bf c>8-_ <df bf' df>-_ } <bf gf' bf>4.-_) \\
\staff "2" <df gf bf>8-_[ <c gf' bf>-_ <c gf' bf>-_] \times 3/2 { <c gf' bf>8-_ <df gf bf>-_ } <bf df gf>4.-_ | %16

\staff "1" \time 9/8 \times 3/2 { r8 <f' bf f'>-_(~ } <f bf f'>8[ <gf bf gf'>-_ <f bf f'>-_] <ef bf' ef>-_[ <f bf f'>-_ <ef bf' ef>-_] \\
\staff "2" \stemUp bf,2. s4. \staff "1" \stemDown \\
\staff "2" \times 3/2 { r8 <f gf bf>-_~ } <f gf bf>8[ <gf bf ef>-_ <f gf bf>-_] <ef gf bf>-_[ <f gf bf>-_ <ef gf bf>-_] \\
\staff "2" <ef,, ef,>2. s4. | %17

\staff "1" \time 9/8 <df' bf' df>8-_[ <ef bf' ef>-_ <df bf' df>-_] \times 3/2 { <bf' c>8-_ <df, bf' df>-_ } <bf gf' bf>4.-_)~ \\
\staff "2" <df gf bf>8-_[ <ef gf bf>-_ <df gf bf>-_] \times 3/2 { <c gf' bf>8-_ <df gf bf>-_ } <bf ef gf>4.-_ | %18
```

第 15–18 小节是另一种写法：内声部固定一个 F♯（=G♭），上方三声部按同一节奏平行移动，下面在第 15、17 小节各有一次 E♭ 八度持续（E♭₁+E♭₂）。三层各走各的：固定音不动，平行层同向滑动，持续音隔小节回来。功能在这里退到背景，剩下的是色彩与运动。这段音乐之所以不像和声进行，是因为没有一个声部承担根音。

```lyl.play
[title "m. 19-24"]

\staff "1" \time 9/8 \key df \major \tempo 4=92 \times 3/2 { <bf' gf' bf>8[( <gf gf'> <af ef' af> <c c'> <bf gf' bf> <gf gf'>]) } \\
\staff "2" \clef "bass" r8. \stemDown \times 3/2 { gf8[ af c bf gf] } \\
\staff "2" <af, af,>2._\markup "V7" \chords "A♭7" s4. \\
\staff "2" s4. \stemUp <c ef>4. <ef gf>4. | %19

\staff "1" \time 9/8 r8 <gf' c ef gf>-_[_\markup "CT°7/IV" \chords "A°7" <gf c ef gf>-_ <gf c ef gf>-_] <gf c ef gf>-_[ <af c ef af>-_ <gf c ef gf>4.-_] \\
\staff "2" \stemUp r8 \stemNeutral <gf c ef>-_[( <gf c ef>-_ <gf c ef>-_] <gf c ef>-_[ <af c ef>-_ <gf c ef>4.-_]) \\
\staff "2" \stemDown <bff, bff,>2. s4. | %20

\staff "1" \time 9/8 \stemUp r8. \times 3/2 { <gf' gf'>8[( <af af'> <df df'> <bf bf'> <gf gf'>]) } \\
\staff "1" s8. df'4. s8. gf4. \\
\staff "2" \stemUp r8. \stemDown \times 3/2 { gf8[ af df bf gf] } \\
\staff "2" <bf, bf,>2._\markup "IV6" \chords "G♭/B♭" s4. \\
\staff "2" s8. \stemUp <bf df>4. s8. <df gf>4. | %21

\staff "1" \time 9/8 \stemNeutral r8 <gf' bf ef gf>-_[ <gf bf ef gf>-_ <gf bf ef gf>-_] <gf bf ef gf>-_[ <af c f af>-_ <gf bf ef gf>4.-_] \\
\staff "2" \stemUp r8 \stemNeutral <gf bf ef>-_[( <gf bf ef>-_ <gf bf ef>-_] <gf bf ef>-_[ <af c f>-_ <gf bf ef>4.-_]) \\
\staff "2" \stemDown <c c,>2._\markup "viiø7" \chords "Cø7" s4. | %22

\staff "1" \time 9/8 \stemUp r8. \times 3/2 { <gf' gf'>8[( <af af'> <ef' ef'> <df df'> <bf bf'>]) } \\
\staff "1" s8. \times 3/2 { <bf' df>4. } <gf' bf>4. \\
\staff "2" \stemUp r8. \stemDown \times 3/2 { gf8[ af ef' df bf] } \\
\staff "2" <df, df,>2._\markup "IV6/4" \chords "G♭/D♭" s4. \\
\staff "2" s8. \stemUp \times 3/2 { <bf df>4. } <gf' bf>4. | %23

\staff "1" \time 9/8 \stemNeutral r8 <bf' gf' bf>-_[ <bf gf' bf>-_ <bf gf' bf>-_] <bf gf' bf>-_[ <c af' c>-_ <bf gf' bf>-_] <df bf' df>-_[ <ef bf' ef>-_] \\
\staff "2" \clef "treble" \stemUp r8 <bf df gf>-_[( <bf df gf>-_ <bf df gf>-_] <bf df gf>-_[ <c ef af>-_ <bf df gf>-_] <df gf bf>-_[ <ef gf bf>-_]) \\
\staff "2" \stemDown <ef, ef,>2._\markup "ii7" \chords "E♭m7" s4. | %24
```

第 19–24 小节把持续音抬起来：A♭（19）–A（20）–B♭（21）–C（22）–D♭（23）–E♭（24），每小节一级。上面的和弦依次是 A♭7、A–C–E♭–G♭（A°7）、G♭/B♭（IV6）、C–E♭–G♭–B♭（viiø7）、G♭/D♭（IV6/4）、E♭m7。低音在走，和弦几乎不动；进行由低音的级进承担，而不是由根音关系承担。第 20 小节的 A°7 值得单独说：它与第 21 小节的 G♭ 三和弦共享 G♭，并解决到后者，按 OMT 的共同音减七判据，它修饰的是 IV[^omt-ct]；Shi 把它记作 vii°7/vi，即视作 B♭ 小调的导七。两种标记的音集相同，分歧在解决方向，而谱面上到达的是 G♭/B♭，不是 B♭ 小调。

```lyl.play
[title "m. 25-26"]

\staff "1" \time 9/8 \key df \major \tempo 4=92 \stemNeutral \ottava #1 <af'' df af'>2.-_\arpeggio <af df af'>4.-_\arpeggio \\
\staff "2" <f af df f>2.-_\arpeggio_\markup "I6" \chords "D♭/F" <ff af bf df ff>4.-_\arpeggio_\markup "i" \chords "D♭m6" | %25

\staff "1" \time 9/8 <af'' df af'>2.-_\arpeggio \ottava #0 <af, ef' af>4.-_\arpeggio \\
\staff "2" <ef gf af df ef>2.-_\arpeggio_\markup "ii" \chords "E♭m7" <af, ef' gf c>4.-_\arpeggio_\markup "V7" \chords "A♭7" | %26
```

第 25–26 小节收束 A 段。第 25 小节是 I6（D♭/F），第三拍的和弦里出现 F♭（写作 E）：D♭–F♭–A♭ 是主三和弦的小调形态，再加上 B♭，即 ♭6。这是全曲第一次把主和弦改成小调，也是后面升号区的伏笔[^omt-mixture]。第 26 小节先是一组下属和弦（E♭–G♭–D♭），第三拍落到 A♭–C–E♭–G♭，即根音位置的 A♭7，上方停在 A♭。这是全曲第二次在根音位置给出属七（第一次在第 19 小节，未曾解决），也是第一次让它真正解决。

```lyl.play
[title "m. 26-27"]

\staff "1" \time 9/8 \key df \major \tempo 4=92 <af'' df af'>2.-_\arpeggio \ottava #0 <af, ef' af>4.-_\arpeggio \\
\staff "2" <ef gf af df ef>2.-_\arpeggio_\markup "ii" \chords "E♭m7" <af, ef' gf c>4.-_\arpeggio_\markup "V7" \chords "A♭7" | %26

\staff "1" \time 9/8 \tempo "Un poco mosso" \stemUp \pp <f af>2.(_\markup "I (IAC)" \chords "D♭" <af cf>4_\markup "I7" \chords "D♭7" df8) \\
\staff "2" \clef "bass" \stemNeutral df,,16[( af' df f \staff "1" af df] \staff "2" f,,16[( c' f \staff "1" af c f] \staff "2" af,,16[( ff' af \staff "1" cf ff af] \staff "2" \\
\staff "2" df,,4. f af | %27
```

第 26 小节的属七解决到第 27 小节：低音 D♭，上方 F–A♭。低音与根音都是主音，按 OMT 的终止判据属于完全终止；但旋律落在 F（三音）而不是 D♭，因此应记作不完全终止（IAC）。London 依 Caplin 的分类称之为 PAC，差别只在是否要求旋律落主音。这个主和弦同时是 B 段的开始，终止点与段落起点重叠，即所谓省略（elision）。

## 五、中段：同一个动机，另一个音区（27–36）

B 段的主题从第 27 小节开始，起手仍是 F–A♭，与开篇是同一对音；变化的是伴奏与音区：左手改成三拍一组的琶音，主题落回中音区。London 把 27–50 划为三个八小节的乐段，下面的讨论依这个划分。

```lyl.play
[title "m. 27-28"]

\staff "1" \time 9/8 \key df \major \tempo "Un poco mosso" 4=92 \stemUp \pp <f af>2.(_\markup "I (IAC)" \chords "D♭" <af cf>4_\markup "I7" \chords "D♭7" df8) \\
\staff "2" \clef "bass" \stemNeutral df,,16[( af' df f \staff "1" af df] \staff "2" f,,16[( c' f \staff "1" af c f] \staff "2" af,,16[( ff' af \staff "1" cf ff af] \staff "2" \\
\staff "2" df,,4. f af | %27

\staff "1" \time 9/8 <f af>2.( <af cf>4_\markup "I7" \chords "D♭7" af8) \\
\staff "2" df,,16[( af' df f \staff "1" af df] \staff "2" f,,16[( c' f \staff "1" af c f] \staff "2" af,,16[( ff' af \staff "1" cf af' ff] \staff "2" \\
\staff "2" df,,4. f af | %28
```

第 27–28 小节的和弦是 D♭–F–A♭–C♭，即 D♭7，与第 13 小节是同一个和弦，只是换成琶音伴奏。中段开头复用了 A 段中段的那一步，这个安排很说明问题：德彪西没有为新的段落另造和声，而是把 A 段里那个“不稳定的主音”抽出来，当作新段落的起点。

```lyl.play
[title "m. 29-30"]

\staff "1" \time 9/8 \key df \major \tempo 4=92 <f df'>4(\<_\markup "I" \chords "D♭" <af ef'>8 <df f>4. <f, df'>4 <df' f>8) \\
\staff "2" \clef "bass" df,,16[( af' df f af df] f[ af f df af f] af[ f df af df af]) | %29

\staff "1" \time 9/8 <ef' g>8\!(_\markup "V/V" \chords "E♭" <df f> <bf df> <bf df>4.) r \\
\staff "1" s4. \stemUp \staff "2" g'8[( \staff "1" \stemDown f df df8. bf] \\
\staff "2" ef,,16[( bf' ef g bf ef] g[ ef bf g ef bf] \stemDown ef,[bf' ef g ef bf]) | %30
```

第 29 小节旋律从 F–A♭ 换到 D♭–E♭–F 的级进上行；第 30 小节的和弦是 E♭–G–B♭（E♭ 大三）、D♭ 大三、B♭ 小调。G♮ 不在降 D 大调音阶内（这一段另一个调外音是第 27 小节的 C♭），E♭ 大三在降 D 里是 II，方向指向 V/V。

```lyl.play
[title "m. 31-32"]

\staff "1" \time 9/8 \key df \major \tempo 4=92 bf'2.(\p c4 f8) \\
\staff "1" \stemDown s2. s4 af'16 f \\
\staff "2" \clef "bass" \stemNeutral af,16[(_\markup "V9" \chords "A♭9" ef' gf bf \staff "1" c gf'] \staff "2" gf,,16[( df' gf bf \staff "1" df gf] \staff "2" f,,16[(\< c' f af\! c8] \\
\staff "2" af,4. gf f | %31

\staff "1" \time 9/8 bf'2.(\p c4 f8) \\
\staff "1" \stemDown s2. s4 af'16 f \\
\staff "2" af,16[(_\markup "V9" \chords "A♭9" ef' gf bf \staff "1" c gf'] \staff "2" gf,,16[( df' gf bf \staff "1" df gf] \staff "2" f,,16[(\< c' f af\! c8] \\
\staff "2" af,4. gf f | %32
```

第 31–32 小节旋律是 B♭–C–F，低音却在下行：A♭–G♭–F。Stone 把第 31 小节记为 A♭9，谱面确实给出 A♭–C–E♭–G♭–B♭，可以确认。旋律向上、低音向下，两句反向拉开，是这个乐段最有效果的地方。

```lyl.play
[title "m. 33-34"]

\staff "1" \time 9/8 \key df \major \tempo 4=92 gf''4.(~ gf8.[ f8. d8. ef8.] \\
\staff "1" s4. gf''16[ gf, bf f' gf, bf] d[ gf, bf ef gf, bf] \\
\staff "2" \clef "bass" ef,,16[( bf' ef gf bf ef]_\markup "E♭ pedal" \chords "E♭m" s2. \\
\staff "2" ef,,4. gf''8.[ f8. d8. ef8.] | %33

\staff "1" \time 9/8 bf''2. af4.) \\
\staff "2" \clef "treble" \stemNeutral d16[( gf bf_\markup "aug" \chords "B♭+" \staff "1" bf gf' bf] \staff "2" ef,,16[( gf bf \staff "1" bf gf' bf] \staff "2" c,,16[( e af_\markup "aug" \chords "A♭+" \staff "1" c e af] \staff "2" \\
\staff "2" d4. ef af, | %34
```

第 33 小节左手是 E♭ 的持续与琶音，旋律从 F♯（=G♭，♭3）经 F 下行到 D，再上行回 E♭；D 是 E♭ 的导音，把旋律送回主音。第 34 小节低音 D–E♭–A♭，上方两组和弦都是增三和弦：B♭–D–F♯ 与 A♭–C–E。增三和弦没有调内归属，也不解决，只能当色彩听。这类地方正是文献里所说的“不解决的 dissonance”，它不靠准备与解决成立，靠的是对称与音色。

```lyl.play
[title "m. 35-36"]

\staff "1" \time 9/8 \key df \major \tempo 4=92 <f' af>2.( <af cf>4_\markup "I7" \chords "D♭7" df8) \\
\staff "1" s2. s4. \\
\staff "2" \clef "bass" df,16[( af' df f \staff "1" af df] \staff "2" af,16[( c f \staff "1" af c f] \staff "2" cf,16[( ff af_\markup "♭III6" \chords "E/G♯" \staff "1" cf ff af] \staff "2" \\
\staff "2" df,4. f af | %35

\staff "1" \time 9/8 <f' af>2.( <af cf>4_\markup "I7" \chords "D♭7" af8) \\
\staff "2" df,16[( af' df f \staff "1" af df] \staff "2" af,16[( c f af \staff "1" c f] \staff "2" cf,16[( ff af_\markup "♭III6" \chords "E/G♯" \staff "1" cf af' ff] \staff "2" \\
\staff "2" df,4. f af | %36
```

第 35–36 小节是第 27–28 小节的原样重复，只改最后一拍：琶音的第三组变成 B–E–A♭，即 E–G♯–B，一个第一转位的 E 大三和弦，低音仍停在 A♭。这个和弦是全曲的枢纽：它同时是降 D 大调的 ♭III（F♭ 大三的等音写法），又是升 c 小调的三级。下一小节调号换成四个升号，靠的正是这个 A♭/G♯ 的共同音。

## 六、升号区：同一个音集的两种读法（37–42）

```lyl.play
[title "m. 37-42"]

\staff "1" \key cs \minor \time 9/8 \ottava #1 \tempo "En animant" 4=92 \key cs \minor cs''4(_\markup "i7" \chords "C♯m7" gs8) e'4( cs8) gs'4( e8) \\
\staff "1" cs''8.[ cs,16 gs' e] e'8.[ e,16 cs' gs] gs'8.[ gs,16 e' b] \\
\staff "2" \clef "treble" \key cs \minor \stemUp cs16[ e gs b8.] e,16[ gs b cs8.] gs16[ b cs e8.] \\
\staff "2" \clef "bass" b4. cs e | %37

\staff "1" \key cs \minor \time 9/8 \ottava #1 gs'''4.(_\markup "iv" \chords "F♯m" fs2.) \\
\staff "2" \stemNeutral gs'16[( a cs \staff "1" gs' cs a] \staff "2" fs,16[( a cs \staff "1" fs cs' a] \staff "2" fs,16[( a cs \staff "1" fs cs' a] \staff "2" \\
\staff "2" gs'4. fs es | %38

\staff "1" \key cs \minor \time 9/8 \ottava #1 fs''2.( a4 cs8) \\
\staff "2" fs16[( a cs \staff "1" fs cs' a] \staff "2" fs,16[( a cs \staff "1" fs cs' a] \staff "2" e,16[( a cs e \staff "1" cs' cs,] \staff "2" \\
\staff "2" e4. ds cs | %39

\staff "1" \key cs \minor \time 9/8 \ottava #0 fs'2.( a4 cs8) \\
\staff "2" b16[( ds fs_\markup "V/E" \chords "B" \staff "1" fs cs' a] \staff "2" a,16[( cs e_\markup "IV/E" \chords "A" \staff "1" fs cs' a] \staff "2" gs,16[( cs e_\markup "i6/4" \chords "C♯m/G♯" a \staff "1" e' a] \staff "2" \\
\staff "2" b4. a gs | %40

\staff "1" \key cs \minor \time 9/8 \ottava #1 \f <cs'' e>8[(_\markup "∥6" <b ds> <a cs>] \times 3/2 { <gs b>8[ <fs a>~] } <fs a> <e gs> <ds fs>) \ottava #0 \\
\staff "2" fs,16[( cs' e fs a cs] e[ fs e cs a fs] e[( fs e cs a fs]) \\
\staff "2" fs,2.~ fs4. | %41

\staff "1" \key cs \minor \time 9/8 <cs' e>8[( <b ds> <a cs>] <gs b>[ <fs a> <e gs>~] <e gs>[ <ds fs> <cs e>]) \\
\staff "1" s2.\> a4.\! \\
\staff "2" \clef "bass" fs,,16[( cs' e fs a cs] e[ cs a fs e cs]) fs,[( cs' fs, cs' fs, cs']) | %42
```

第 37 小节调号改为四个升号，速度标记 En animant。和弦是 C♯–E–G♯–B，即 C♯m7；低音 B–C♯–E 上行。第 38–39 小节转入 F♯ 小调（F♯–A–C♯），第 38 小节第三拍出现 E♯（写作 F♮），第 39 小节低音下行 E–D♯–C♯。第 40 小节低音 B–A–G♯，上方依次是 B 大三（B–D♯–F♯）、A 大三、G♯ 上的 C♯–E。第 41–42 小节是两小节一次的平行六度下行，两次都从 C♯–E 出发、回到 C♯–E：C♯–E、B–D♯、A–C♯、F♯–A、E–G♯、D♯–F♯，正是升 c 小调音阶的六度叠置，低音固定在 F♯。

这一段怎么读，取决于看哪一层。按和弦与收束，它是升 c 小调：第 37 小节 i7，第 41–42 小节收在 i。按音集与第 40 小节的 B 大三和弦，它又可以读作 E 大调（B 大三即 E 的 V），Stone 与马承华都取后者。两种说法并不矛盾：E 大调与升 c 小调共用同一个四升音集，区别只在主音放在 E 还是 C♯。谱面自己写的是升 c 小调——调号，加上第 37 小节与第 41–42 小节的收束，都支持它；B 大三和弦没有上行解决到 E，而是下行经过 A 与 G♯，最后落在 C♯m。

更值得注意的仍是等音关系：升 c 小调就是降 d 小调。第 25 小节那个 F♭ 不是孤立的色彩音，它就是这个小调主音的三音；四升区把同一个音集换个写法，让它以远关系调的面目出现。所以中段并没有离开降 D，它离开的是降 D 大调。

## 七、属持续与延迟的回归（43–50）

```lyl.play
[title "m. 43-46"]

\staff "1" \key df \major \time 9/8 \tempo "Calmato" 4=92 \key df \major <df ef>2.( <ef gf>4 <ef gf bf>8) \\
\staff "1" gf4(\pp af8 bf4 df8 c4.) \\
\staff "2" \clef "bass" \key df \major af,16[( ef' af,_\markup "V pedal" \chords "A♭" ef' af, ef'] af,[ ef' af, ef' af, ef'] af,[ ef' af, ef' af, ef'] | %43

\staff "1" \key df \major \time 9/8 <df ef>2.( <ef gf>4 <ef gf bf>8)~ \\
\staff "1" gf4( af8 bf4 df8 c4.) \\
\staff "2" af,16[ ef' af, ef' af, ef'] af,[ ef' af, ef' af, ef'] af,[ ef' af, ef' af, ef']) | %44

\staff "1" \key df \major \time 9/8 <df gf bf>8(_\markup "IV" \chords "G♭" <af' c f>_\markup "iii6" \chords "Fm/A♭" <gf bf ef> <gf bf>4. <gf af>) \\
\staff "1" s4. df8[ bf df] bf[ c ef] \\
\staff "2" af,16[( ef af ef' af, ef'] af[ ef af ef' af, ef] af[ ef af, ef' af, ef]) | %45

\staff "1" \key df \major \time 9/8 <df gf bf>8(_\markup "IV" \chords "G♭" <af' c f>_\markup "iii6" \chords "Fm/A♭" <gf bf ef> <gf bf>4. <gf af>) \\
\staff "1" s4. df8[ bf df] bf[ c ef] \\
\staff "2" af,16[( ef af ef' af, ef'] af[ ef af ef' af, ef] af[ ef af ef af ef]) | %46
```

第 43 小节回到五个降号，速度 Calmato，左手从第一拍起就是 A♭ 的重复音型，一直持续到第 46 小节。这是 OMT 所说的“停在属上”：低音不动，上方和弦在 IV、iii、ii 之间移动（第 45–46 小节依次是 G♭–B♭–D♭、A♭–C–F、E♭–G♭–B♭）[^omt-standing]。属持续不解决，它把解决往后推——这首曲子需要的正是这种推迟。

```lyl.play
[title "m. 47-50"]

\staff "1" \key df \major \tempo 4=92 \time 9/8 ef'2.( gf4 bf8)_\markup "ii6" \chords "E♭m" \\
\staff "1" \stemDown ef'16[ ef,( gf bf gf ef)] r ef[( gf bf gf ef)] s4. \\
\staff "2" \clef "treble" \stemUp df2. \stemNeutral c16[( ef gf bf \staff "1" c ef] \staff "2" \\
\staff "2" \clef "bass" gf4( af8 bf4 df8 c4.) | %47

\staff "1" \key df \major \time 9/8 ef'2.( gf4 bf8)_\markup "ii6" \chords "E♭m" \\
\staff "1" \stemDown ef'16[ ef,( gf bf gf ef)] r ef[( gf bf gf ef)] s4. \\
\staff "2" \stemUp df2. \stemNeutral c16[( ef gf bf \staff "1" c ef] \staff "2" \\
\staff "2" gf4( af8 bf4 df8 c4.) | %48

\staff "1" \ottava #1 \key df \major \time 9/8 ef''2.(~_\markup "ii7" \chords "E♭m7" ef4.~ \\
\staff "2" gf'16[( bf df \staff "1" ef gf bf] \staff "2" gf,16[( bf df \staff "1" ef gf c) \staff "2" gf,16[( bf df \staff "1" ef gf bf) \staff "2" \\
\staff "2" gf'2.~ gf4. | %49

\staff "1" \ottava #1 \key df \major \time 9/8 ef''4. df ef) \ottava #0 \\
\staff "2" gf'16[( a df_\markup "dim7" \chords "F♯°7" \staff "1" ef gf a] \staff "2" gf,16[( a df \staff "1" ef gf cf) \staff "2" gf,16[( a df \staff "1" ef gf a) \staff "2" \\
\staff "2" gf'2.~ gf4. | %50
```

第 47–48 小节是第 43–44 小节的变化重复，和弦仍是 E♭m（ii6），旋律 E♭–G♭–B♭，低音 G♭–A♭–B♭–D♭。第 49–50 小节换成 F♯ 持续低音上的琶音：第 49 小节是 E♭m7（E♭–G♭–B♭–D♭），第 50 小节是 F♯–A–C♯–E♭，一个减七和弦。

这个减七与第 20 小节的 A°7 是同一个音集，只是拼写不同：那里写作 A–C–E♭–G♭，这里写作 F♯–A–C♯–E♭。同一个和弦先在第 20 小节把 A 段推向 IV，又在第 50 小节把听众送回主调；两次都靠它对称的音集在调内找不到归属。第 50 小节的琶音里还混进一个 B（即 C♭），第 51 小节回归之前出现，可以读作对 B 段开头那个 C♭ 的回应。

## 八、再现：被压缩的返回（51–65）

```lyl.play
[title "m. 51-54"]

\staff "1" \key df \major \time 9/8 \tempo "a Tempo 1º" 4=92 \stemNeutral r4.\ppp \ottava #1 <f'' af>( f~ \\
\staff "2" \stemUp f16[( af c f af c]_\markup "I6" \chords "D♭/F" \staff "1" af'4. \staff "2" r \\
\staff "2" f2.__ f4.__ | %51

\staff "1" \ottava #1 \key df \major \time 9/8 f''8[ <c ef> <df f>] <c ef>2.)~ \\
\staff "2" f16[( a c ef f a]_\markup "V7/vi" \chords "F7" r4. r \\
\staff "2" f2.__ f4.__ | %52

\staff "1" \ottava #1 \key df \major \time 9/8 \stemUp <c'' ef>8[( <bf df> <c ef>] \times 3/2 { <bf df>8[ <df f>~] } \times 3/2 { <df f>8[ <bf df>~] } \\
\staff "1" s4. bf''2.~ \\
\staff "2" f16[( af bf df f af]_\markup "iii7" \chords "Fm7" r4. r \\
\staff "2" f2.__ f4.__ | %53

\staff "1" \ottava #1 \key df \major \time 9/8 <bf'' df>8[ <af c> <bf df>] <af c>2.) \\
\staff "1" bf''8 s1 \\
\staff "2" ef16[( gf af c ef gf]_\markup "ii" \chords "E♭m" r4. r \\
\staff "2" ef2.__ ef4.__ | %54
```

第 51 小节标 a Tempo 1º，主题回到开篇的样子，但立刻显出差别：左手停在 F 上四小节（第 51–54 小节），上方依次是 F–A♭–C（I6）、F–A–C–E♭、F–A♭–C–E♭、E♭m（ii）。与第 9–11 小节相比，这一段少了几小节，主音也更少露面：第 9 小节还有一次 D♭ 低音，这里一次都没有。第 52 小节的 A♮ 是这一段唯一的调外音，它把 I6 变成 F7，方向指向 vi；但第 54 小节落在 ii，并没有去 vi。

```lyl.play
[title "m. 55-58"]

\staff "1" \ottava #0 \key df \major \tempo 4=92 \time 9/8 r8 <gf'' bf>[( <af c> bf] ef[ bf af] bf[ af~ \\
\staff "1" s4. gf'' f~ \\
\staff "2" df16[( ef gf bf df ef]_\markup "I" \chords "D♭ omit3" r4. <c, ef f af c>\arpeggio \\
\staff "2" df2.( c4.) | %55

\staff "1" \key df \major \time 9/8 af''8[ <ef gf> <f af>] <ef gf>4. <f a,>)~ \\
\staff "1" f'8 s1 \\
\staff "2" \clef "bass" c,16[( gf' bf c ef gf]_\markup "°7" \chords "C°7" bf4. <c, ef> \\
\staff "2" c,2.( f4.) | %56

\staff "1" \key df \major \time 9/8 f'8[( <df f> <ef gf>] f[ bf f] ef[ f ef~] \\
\staff "1" s4. df' df \\
\staff "2" af16[( bf df f af bf] r4. <gf, bf df ef>\arpeggio_\markup "ii6/5" \chords "E♭m7/G♭" \\
\staff "2" af2.( gf4.) | %57

\staff "1" \key df \major \time 9/8 ef'8[ <bf df> <c ef>] <bf df>4. <af c> \\
\staff "2" f,16[( af bf_\markup "iii" \chords "Fm" \clef "treble" df f af] \clef "bass" r4. <gf, c> \\
\staff "2" f,2. \times 3/2 { ef8[ af,] } | %58
```

第 55–58 小节是一句模进，低音 D♭–C–G♭–F 下行。第 55 小节的低音虽然是 D♭，上方却没有 F：D♭–E♭–G♭–B♭，主三和弦仍不完整。第 56 小节是 C–E♭–F♯–A，又一个减七，与第 20、50 小节同集。第 57 小节是 G♭ 低音上的 E♭m7（ii6/5），第 58 小节落到 F 小调（iii）。四小节里主和弦只露了半张脸，而且是在低音上露的，三音缺席。

```lyl.play
[title "m. 59-62"]

\staff "1" \key df \major \tempo 4=92 \time 9/8 r8 <f, af>4 \stemNeutral <f'' af>4. <df f>)~ \\
\staff "2" \stemNeutral <df, af'>8[_\markup "I" \chords "D♭" \staff "1" <f' af> \staff "2" \clef "treble" <f' af>]~ <f af>2. \\
\staff "2" \clef "bass" s4. cf'2._> | %59

\staff "1" \key df \major \time 9/8 \stemUp <df' f>8[( ef f] ef2.)~ \\
\staff "1" r8 <gf' bf>4~ <gf bf>2. \\
\staff "2" \clef "bass" \stemUp r8 <df, gf bf df>4~_\markup "IVmaj7" \chords "G♭maj7" <df gf bf df>2. \\
\staff "2" <gf, df'>2. s4. | %60

\staff "1" \key df \major \time 9/8 ef'8[( <df df,> <ef ef,>] <af f af,>4._\markup "I7" \chords "D♭7/A♭" <f df f,>)~ \\
\staff "1" r8 af'4 s2. \\
\staff "2" r8 <f, af>4 <df' f>4. df \\
\staff "2" af,2. s4. \\
\staff "2" s4. cf2. | %61

\staff "1" \key df \major \time 9/8 f'8[( ef f] ef4. df) \\
\staff "1" r8 <f bf>4~_\markup "vi7" \chords "B♭m7" <f bf>2. \\
\staff "2" r8 ef4~ ef4. df \\
\staff "2" bf,2. s4. \\
\staff "2" s8 <f, bf>4~ <f bf>2. | %62
```

第 59 小节把第 9 小节的姿态原样搬回来：低音 D♭，上方 F–A♭。这是再现段里主三和弦第一次完整地以根音位置出现，距离全曲开头已经五十八个小节。第 60 小节是 IVmaj7，第 61 小节是 D♭7/A♭（加进 C♭），第 62 小节是 B♭m7。第 9–14 小节的六小节在这里被压成四小节（59–62），与 26 : 24 : 22 的整体递减一致。

```lyl.play
[title "m. 63-66"]

\staff "1" \key df \major \tempo 4=92 \time 9/8 r8 df( ef <f bf>4. <f df af>) \\
\staff "1" s8 af4( df4.) s \\
\staff "2" \clef "bass" f,,2.~_\markup "I6" \chords "D♭/F" f4. | %63

\staff "1" \key df \major \time 9/8 r8 gf'( af <bf df>4. <bf gf df>) \\
\staff "1" s8 <df bf>4( gf4.) s \\
\staff "2" ef,,4._\markup "ii7" \chords "E♭m7" ef'4.( ef') | %64

\staff "1" \key df \major \time 9/8 r8 bf'( c <c f>4. <af gf c,>)_\markup "V" \chords "A♭" \\
\staff "1" s8 <gf' c,>4( af4.) s \\
\staff "2" \times 3/2 { af,8( ef' } \stemNeutral \clef "treble" af''4. \clef "bass" af,,) \\
\staff "2" af,2. s4. | %65

\staff "1" \key df \major \time 9/8 r4\ppp s8 r4 s8 r4 s8 \\
\staff "2" \stemNeutral df,,16[( af' df f_\markup "I" \chords "D♭" \staff "1" af df] \staff "2" f,,16[( c' f \staff "1" af c f] \staff "2" df,,16[( af' df f \staff "1" af df] \staff "2" \\
\staff "2" df,,4. f df | %66
```

第 63–65 小节是终止准备：低音 F–E♭–A♭，和弦 I6–ii7–V；三小节里旋律各以级进起头（D♭–E♭–F、G♭–A♭–B♭、B♭–C–F）。第 65 小节是 A♭ 上的属功能和弦（A♭–C–F–G♭，缺五音，带十三音），第 66 小节解决到主和弦——但解决处没有旋律：右手休止，只有左手的琶音。全曲的结构终止落在第 65–66 小节，它是一个没有旋律的终止。

## 九、尾声（66–72）

```lyl.play
[title "m. 66"]

\staff "1" \key df \major \tempo 4=92 \time 9/8 r4\ppp s8 r4 s8 r4 s8 \\
\staff "2" \clef "bass" \stemNeutral df,,16[( af' df f_\markup "I" \chords "D♭" \staff "1" af df] \staff "2" f,,16[( c' f \staff "1" af c f] \staff "2" df,,16[( af' df f \staff "1" af df] \staff "2" \\
\staff "2" df,,4. f df | %66
```

尾声的伴奏就是第 27 小节左手的那一组音，原样搬来：D♭–A♭–D♭–F–A♭–C♯，三拍一组，两小节一次。第 66 小节只有琶音，右手不弹。

```lyl.play
[title "m. 67-72"]

\staff "1" \key df \major \tempo 4=92 \time 9/8 r4 s8 cf'4.( df) \\
\staff "1" s4 s8 af'4. ff \\
\staff "2" \clef "bass" f,,16[( c' f_\markup "i6" \chords "D♭m/F" \staff "1" af c f] \staff "2" \stemUp af,,16[( ff' af cf ff gf af4.] \\
\staff "2" f,,4. af2. | %67

\staff "1" \key df \major \time 9/8 r4 s8 r4 s8 r4 s8 \\
\staff "2" \stemNeutral df,16[( af' df f_\markup "I" \chords "D♭" \staff "1" af df] \staff "2" f,,16[( c' f \staff "1" af c f] \staff "2" df,,16[( af' df f \staff "1" af df] \staff "2" \\
\staff "2" df,4. f df | %68

\staff "1" \ottava #1 \key df \major \time 9/8 r4 s8 cf''4.( df) \\
\staff "1" s4 s8 af''2. \\
\staff "2" f,16[( c' f_\markup "i6" \chords "D♭m/F" \staff "1" af c f] \staff "2" \clef "treble" \stemUp af,,16[( cf ff af cf ff~ ff4.] \\
\staff "2" f,4. af2. | %69

\staff "1" \ottava #1 \key df \major \time 9/8 cf''4.( df ff) \\
\staff "1" af''2. s4. \\
\staff "2" af16[( cf ff af_\markup "i6/4" \chords "D♭m/A♭" cf ff~ ff4.] \clef "bass" af,,, \\
\staff "2" af2. s4. | %70

\staff "1" \key df \major \time 9/8 <f'' af>2.~ <f af>4. \ottava #0 \\
\staff "2" df,,16[( af' df f af df]_\markup "I" \chords "D♭" f8[ af df] \clef "treble" f[ af df]) \\
\staff "2" df,,2. s4. | %71

\staff "1" \key df \major \time 9/8 <af'' df f af>2.\arpeggio r4. \\
\staff "2" <df af' df f>2.\arpeggio_\markup "I" \chords "D♭" r4. | %72
```

第 67 小节的低音是 F，和弦 F–A♭–C♭–D♭，即降 d 小调的 i6；Stone 记作 i⁶，与谱面相符。第 68 小节又是琶音，第 69 小节把 i6 提高一个八度，第 70 小节低音换到 A♭，成为 i6/4。第 71 小节低音 D♭，上方 F–A♭，主和弦以根音位置回来；第 72 小节才是全曲第一个完整、持续、以根音位置收尾的主三和弦：D♭–F–A♭。

尾声七个小节里主和弦出现七次，三次是降 d 小调（第 67、69、70 小节），四次是降 D 大调（第 66、68、71、72 小节）。大调只在最后两小节确立，而且不再离开。全曲一直在推迟的那个主音，到最后才被完整给出；在此之前，它每次都只给一半——要么没有根音，要么没有三音，要么三音被降低。

这也是全曲“两个调号”的答案。第 25 小节的 F♭、第 37 小节的四升号、第 67 小节的 i6，是同一件事的三个阶段：主音先在和声上被染成小调，再在调号上被写成另一个调，最后在尾声中作为小调的转位反复出现。大调的确认不是理所当然的终点，而是一个迟到的选择。

## 十、演奏与版本

标注谱的力度已依参考谱补入：第 1、15、27 小节 pp，第 31–32 小节 p，第 41 小节 f，第 43 小节 pp，第 51、66 小节 ppp；渐强渐弱见第 13–14、29–30、31–32 小节。参考谱里的文字指示（第 2 小节 con sordina、第 19 小节 peu à peu, cresc. et animé、第 24 小节 diminuendo molto）在 .lyl 中无法表达，从略。

开篇不宜给出主音的重量。第 1 小节没有根音，第一拍如果弹得像和弦根音，后面第 9 小节的那次落地就没有效果。第 26 小节的终止也不宜弹成“回家”：它解决到三音，而且立即进入中段，把它做成收束会打断省略的效果。

第 41 小节是全曲唯一一次 f，位置在升号区，不在再现；第 51 小节标 ppp，比开篇的 pp 还轻。这个安排违反直觉：全曲的情感高点在“离调”的地方，而不在主题回来的时候，谱面自己把这一点写明了。琴趣乐屋的演奏分析也把第 41 小节记为强奏，并主张此前用 ppp（按谱面，第 27 小节为 pp）。

踏板方面，第 19–24 小节的低音每小节一级（A♭–A–B♭–C–D♭–E♭），踏板必须随低音换；否则级进被糊成一片，这一段的结构就听不出来。第 15–18 小节的平行和弦可以一小节一换，让固定音 F♯ 留下来，这正是那段音乐的本意。第 43–46 小节的属持续则相反：低音不动，踏板可以长一些，让 A♭ 连续响着。

## 十一、文献对照

| 来源 | 主要说法 | 与谱面核对 |
|---|---|---|
| London | 三段 26 : 24 : 22；27–50 为三个八小节乐段；26/27 省略；25–27 为终止 | 比例、乐段划分、省略均与谱面相合；终止按 OMT 为 IAC（旋律落三音） |
| Stone | 27 小节起 I–III–♭III；31 小节 A♭9；37 小节转 E 大调；43–46 属持续；67 小节 i⁶；71 小节 B♭m | 除 37 与 71 外均可核对；37 小节谱面为 C♯m7，71 小节低音 D♭、上方 F–A♭ |
| Shi | 逐小节罗马数字；14 小节 VI4/3；20 小节 CT°7/vi；36 小节 ♭III；37 小节升 c 小调；26 小节 IAC | 14、36、37、26 均相符；20 小节的解决是 G♭/B♭，故 CT°7/IV 更贴谱 |
| 马承华 | 四、五度叠置；高音区和弦；不解决的 dissonance；第二段转 E 大调；25、41 小节的力度 | 高音区与 E 大调之说与谱面相合；叠置的概括适合 15–18 与 43–50，不宜推及全曲 |
| 琴趣乐屋 | 四分结构 A–B–A′–Coda；41 小节 f；踏板建议 | 段落划分与 London 不同，差别在是否把 43–50 视为独立部分；力度与谱面层次相合 |
| concepts.txt | 学生层面的曲式与和声概述 | 与上述分析框架一致，细节从略 |

## 附：小节表

| 小节 | 谱面事实 |
|---|---|
| 1 | F–A♭ 双音；D♭ 在第三拍进入内声，不在低音 |
| 2 | A–C–E♭–G♭，A°7 |
| 3 | B♭–D♭–F–A♭，vi7 |
| 4 | E♭–G♭–B♭–D♭，ii7 |
| 8 | 低音 E♭→A♭，上方 C，半终止 |
| 9 | 低音 D♭，F–A♭，全曲第一次根音位置主和弦 |
| 10 | G♭–B♭–D♭–F，IVmaj7 |
| 13 | A♭–D♭–F–C♭，D♭7 |
| 15–18 | 固定音 F♯，平行和弦；15、17 有 E♭ 八度持续 |
| 19–24 | 持续低音 A♭–A–B♭–C–D♭–E♭，每小节一级 |
| 20 | A–C–E♭–G♭，A°7 |
| 25 | I6；第三拍出现 F♭，主和弦转小调 |
| 26 | 第三拍 A♭–C–E♭–G♭，根音位置属七 |
| 27 | 低音 D♭，上方 F–A♭；旋律落三音 |
| 27–28 | D♭–F–A♭–C♭，D♭7 |
| 31 | A♭–C–E♭–G♭–B♭，A♭9；低音 A♭–G♭–F |
| 34 | B♭–D–F♯ 与 A♭–C–E，两个增三和弦 |
| 35–36 | 末拍 B–E–A♭，E 大三第一转位 |
| 37 | 四升号；C♯–E–G♯–B，C♯m7 |
| 40 | B 大三、A 大三，低音 B–A–G♯ |
| 41–42 | 升 c 小调音阶的平行六度，低音 F♯ 持续 |
| 43–46 | A♭ 持续；和弦 ii、IV、iii、ii |
| 50 | F♯–A–C♯–E♭，减七；琶音中出现 B（=C♭） |
| 51–54 | 低音 F 持续；I6、F7、Fm7、ii |
| 55 | 低音 D♭，上方 D♭–E♭–G♭–B♭，无 F |
| 56 | C–E♭–F♯–A，减七 |
| 59 | 低音 D♭，F–A♭；再现段第一次完整根音位置主和弦 |
| 63–65 | 低音 F–E♭–A♭；I6–ii7–V |
| 66 | 主和弦琶音，右手休止；琶音与 27 小节左手相同 |
| 67 | F–A♭–C♭–D♭，i6 |
| 70 | A♭ 低音，i6/4 |
| 71 | 低音 D♭，F–A♭ |
| 72 | D♭–F–A♭，全曲唯一完整收尾的主三和弦 |

## 参考资料

- Open Music Theory, 2nd ed. <https://viva.pressbooks.pub/openmusictheory/>。功能标记、终止分类、共同音减七、调式混合、属持续的说法依此书，分章链接见脚注。
- Thomas Stone, 对《月光》的逐段分析（网络文章，见 `design.local/claire-de-lune/thomasstone-analysis.html`）。
- Edward London, 以 Caplin 乐句理论分析《月光》的手稿（`london.txt`）。
- Shi, 逐小节罗马数字标注（`shi-analysis-clair-de-lune.pdf`）。
- 马承华,《德彪西〈月光〉的和声手法》, 2017（`cn-2017-ma-chenghua-northern-music.md`）。
- 琴趣乐屋, 演奏分析, 2024（`cn-2024-performance-analysis-qulewu.txt`）。
- 学生分析笔记（`concepts.txt`）。

除注明外，本文的小节事实均据 `.lyl` 标注谱逐小节核对；标注谱细节仍在修订，若与通行版本有出入，以通行版本为准。

[^omt]: Open Music Theory, 2nd ed. <https://viva.pressbooks.pub/openmusictheory/>。本文所用各章的分章链接见下。
[^omt-tsd]: "Introduction to Harmony, Cadences, and Phrase Endings"，<https://viva.pressbooks.pub/openmusictheory/chapter/intro-to-harmony/>。T/S/D 功能记号与终止的基本用法见该章。
[^omt-fragile]: "Fragile, Absent, and Emergent Tonics"，<https://viva.pressbooks.pub/openmusictheory/chapter/fragile-absent-and-emergent-tonics/>。主音缺席、延迟出现与只在段末确立的情形，该章给出分类与例证。
[^omt-tonicization]: "Tonicization"，<https://viva.pressbooks.pub/openmusictheory/chapter/tonicization/>。副属与副导和弦记在本地调内，vii°7/vi 即其一例。
[^omt-cadence]: 终止分类依 OMT 第一版 cadenceTypes 与第二版 "Cadential 6/4"，<https://viva.pressbooks.pub/openmusictheory/chapter/cadential-64/>。完全终止要求根音位置且旋律落主音，否则为不完全终止。
[^omt-ct]: "Common-Tone Chords"，<https://viva.pressbooks.pub/openmusictheory/chapter/common-tone-chords/>。共同音减七与所修饰和弦共享一音，并解决到该和弦。
[^omt-mixture]: "Modal Mixture"，<https://viva.pressbooks.pub/openmusictheory/chapter/modal-mixture/>。大调中降低三音与六音即转为同主音小调的色彩。
[^omt-standing]: 停在属上是 OMT 乐句模型中的常见延长手法，见 "Performing Harmonic Analysis Using the Phrase Model"，<https://viva.pressbooks.pub/openmusictheory/chapter/performing-harmonic-analysis-using-the-phrase-model/>。
