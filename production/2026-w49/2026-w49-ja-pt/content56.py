# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P5　若者・エンタメ (B1) =================
CURPAGE[0] = 5
p = BSPage4()
p.band("若者・エンタメ　青年", "Lucerna", "レベル B1　M-1準決勝と若者のことば　Semifinal do M-1 e linguagem jovem")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1500, tag="P5-feature")
f.title("M-1、準決勝は3日", 37)
f.byline("Lucerna編集部　読むレベル：B1")
f.para("M-1の準決勝は、3日（木よう日）です。2026年のM-1グランプリです。16時から、東京のNEW PIER HALLで開かれました。全国98館のイオンシネマでライブビューイングもありました。")
f.para("今年は、史上最多の12,663組が参加しました。準決勝には、31組が進みました。真空ジェシカ、ヤーレンズ、オズワルド、ミキ、ダブルヒガシ、豪快キャプテン、十九人、ちゃんぴおんずなどです。決勝は、12月20日（日よう日）です。")
f.para("準決勝の結果は、3日の夜に決まりました。決勝に進む9組は、真空ジェシカ、ヤーレンズ、豪快キャプテン、しんみ、ダンビラムーチョ、ミキ、ジョックロック、空前メテオ、アインシュタインです。残りの1組は、12月20日の敗者復活戦で決まります。")
f.bridge("しんみ、空前メテオ、アインシュタインは、初めての決勝です。")
f.para("若者のことばも、流行語のノミネートに入っています。『ちいかわ（現象）』は、大ヒットした漫画です。7月に映画も公開されました。『好きすぎて滅！』は、M!LKの楽曲です。モナキは、歌のグループです。紅白に初めて出ます。『ホビ垢』や『フレネミー』、『ドパガキ』も、若者のことばです。")
f.para("『ベストアーティスト2026』は、11月28日（土よう日）に放送されました。16時から17時と、19時から22時54分まで、日テレ系で生放送です。テーマは、「音楽の旅」です。総司会は、櫻井翔さんで、18年連続です。出演は42組です。12月2日のFNS歌謡祭と合わせて、年末は歌の番組が続きます。")
f.gloss("準決勝 a semifinal　敗者復活 a repescagem　ライブビューイング a transmissão ao vivo no cinema　総司会 o apresentador principal.")
f.head("紅葉の写真", 25)
f.para("嵐山の紅葉は、11月17日ごろから見頃です。赤いカエデの写真を、SNSに上げる人も多いです。ことばと写真で、今年の秋を楽しみましょう。")
f.gloss("上げる publicar.")
f.end_report()

# col 3: arashiyama image + words + numbers + あなた
ix = COLX[3]
image(p, "arashiyama7534.jpg", ix, 200, CW, 290)
cy3 = caption(p, ix, 490, CW, "京都・嵐山、渡月橋と紅葉の山。見頃は17日ごろからです。",
              "Foto: lumoplank — CC0 (Wikimedia Commons)")
words5 = ["M-1 — 日本いちばんの漫才の大会",
          "準決勝 — 決勝の前",
          "ちいかわ — 大ヒットした漫画の名前"]
sy3 = cy3 + 24
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in words5) + 32
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "若者のことば", 24, "sans", True, OLIVE)
yy3 += 52
for t in words5:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
nums5 = ["12,663 — M-1に参加した組の数",
         "31 — 準決勝に進んだ組の数",
         "42 — ベストアーティストの出演組数"]
ny3 = sy3 + sh + 26
nh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in nums5) + 32
p.rect(ix, ny3, CW, nh, fill=BOX)
yy3 = ny3 + 16
p.text(ix + 22, yy3 + 26, "M-1の数字", 24, "sans", True, OLIVE)
yy3 += 52
for t in nums5:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ey3 = ny3 + nh + 26
etvous = "あなたは？今年のことば30語の中で、いちばん好きなことばはどれですか。日本語で2文、書いて、送ってください。"
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("E tu? Qual das 30 palavras do ano gostas mais? Escreve duas frases em japonês e envia-nas.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(ix, ey3, CW, eh, fill=BOX)
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "あなたは？　Agora és tu", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(ix + 22, yy3 + 20, "E tu? Qual das 30 palavras do ano gostas mais? Escreve duas frases em japonês e envia-nas.", 20, "sans", False, GREY, CW - 44, 1.42)
print("P5 col3 ends", ey3 + eh)

# ---- P5 exercises ----
ey = 1580
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "練習　Exercícios da página 5", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Respostas na página 8　Os níveis estão misturados — procura o número", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P5-ex")
e.head("A　理解", 25)
e.bridge("第5版の文章を読んで、正しい答えを選んでください。")
e.ex("B1", "escolha múltipla", "A", "Semifinal do M-1 em 3 de dezembro (qui)",
     "M-1の準決勝はいつですか。 A. 12月3日　B. 12月20日　C. 11月28日", size=19, gap=6)
e.ex("B1", "escolha múltipla", "A", "M-1: 12.663 inscritos, recorde",
     "M-1に参加したのは何組ですか。 A. 12,663組　B. 30組　C. 42組", size=19, gap=6)
e.ex("B1", "escolha múltipla", "A", "31 grupos na semifinal",
     "準決勝に進んだのは何組ですか。 A. 31組　B. 9組　C. 98組", size=19, gap=6)
e.ex("B1", "escolha múltipla", "A", "Chiikawa é um manga de sucesso",
     "「ちいかわ」は、何ですか。 A. 大ヒットした漫画　B. 相撲の技　C. お酒の名前", size=19, gap=6)
e.ex("B1", "escolha múltipla", "A", "Best Artist é apresentado por Sakurai Shō",
     "ベストアーティストの総司会はだれですか。 A. 櫻井翔　B. 相葉雅紀　C. 堺雅人", size=19, gap=6)
e.head("B　数字", 25)
e.bridge("第5版の数字を入れてください。")
e.ex("B1", "completar", "3", "Semifinal do M-1 em 3 de dezembro",
     "M-1の準決勝は12月 ___ 日です。", instr="completar", size=19, gap=6)
e.ex("B1", "completar", "31", "31 grupos na semifinal",
     "準決勝に進んだのは ___ 組です。", instr="completar", size=19, gap=6)
e.ex("B1", "completar", "20", "Final do M-1 em 20 de dezembro",
     "M-1の決勝は12月 ___ 日です。", instr="completar", size=19, gap=6)
e.ex("B1", "completar", "28", "Best Artist vai ao ar em 28 de novembro",
     "ベストアーティストは11月 ___ 日に放送されました。", instr="completar", size=19, gap=6)
e.ex("B1", "completar", "42", "Best Artist: 42 apresentações",
     "ベストアーティストの出演は ___ 組です。", instr="completar", size=19, gap=6)
e.head("C　正しい・正しくない", 25)
e.bridge("正しければ○、正しくなければ×を書いてください。")
e.ex("B1", "verdadeiro/falso", "○", "Semifinal do M-1 em 3 de dezembro",
     "M-1の準決勝は、12月3日です。", instr="verdadeiro/falso", size=19, gap=6)
e.ex("B1", "verdadeiro/falso", "×", "Final do M-1 em 20 de dezembro, não no dia 3",
     "M-1の決勝は、12月3日です。", instr="verdadeiro/falso", size=19, gap=6)
e.ex("B1", "verdadeiro/falso", "○", "O filme de Chiikawa estreou em julho",
     "「ちいかわ」の映画は、7月に公開されました。", instr="verdadeiro/falso", size=19, gap=6)
e.ex("B1", "verdadeiro/falso", "×", "Best Artist: 42 apresentações",
     "ベストアーティストの出演は、30組です。", instr="verdadeiro/falso", size=19, gap=6)
e.head("D　文を完成しましょう", 25)
e.bridge("第5版の文を完成してください。")
e.ex("B1", "completar", "9", "Na final: 9 grupos + 1 da repescagem",
     "決勝に進むのは ___ 組と敗者復活の1組です。", instr="completar", size=19, gap=6)
e.ex("B1", "completar", "楽曲", "“Suki sugite metsu!” é uma música do M!LK",
     "『好きすぎて滅！』は、M!LKの ___ です。", instr="completar", size=19, gap=6)
e.ex("B1", "completar", "初めて", "MONA-KI estreia no Kōhaku",
     "モナキは、紅白に ___ 出ます。", instr="completar", size=19, gap=6)
e.ex("B1", "completar", "98", "Transmissão ao vivo em 98 cinemas AEON",
     "ライブビューイングは、全国 ___ 館のイオンシネマであります。", instr="completar", size=19, gap=6)
e.end_report()
p.foot(5)
p.save(f"{OUT}/p5-wakamono.svg")
print("P5 saved, exercises so far:", len(REG))

# ================= P6　深読み (B2) =================
CURPAGE[0] = 6
p = BSPage4()
p.band("深読み　ふかよみ", "Lucerna", "レベル B2　Jリーグ秋春制　A J. League e o sistema outono-primavera")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1440, tag="P6-feature")
f.title("Jリーグ、カレンダーの革命", 37)
f.byline("Lucerna編集部　読むレベル：B2")
f.para("Jリーグは、秋春制になりました。2026-27シーズンから、秋に始まって春に終わります。ヨーロッパのリーグと同じです。")
f.para("2023年12月に、Jリーグの理事会で決まりました。目的は、2つです。ヨーロッパの移籍市場や国際大会の日程と合わせることと、夏の暑さを避けることです。")
f.para("2026-27シーズンのJ1は、8月7日に始まりました。第20節の後、12月19日から冬休みです。2027年2月13日に、また始まります。2027年6月7日に終わります。12月は、シーズンの途中です。最終節ではありません。")
f.para("第18節は、12月4日（金よう日）から6日（日よう日）までです。4日は、FC東京対川崎Fです。5日は、JEF千葉対鹿島、東京ヴェルディ対京都、浦和対名古屋、セレッソ大阪対水戸、長崎対清水です。6日は、サンフレッチェ広島対ヴィッセル神戸、ガンバ大阪対横浜F・マリノス、柏対福岡、町田対岡山です。")
f.para("天皇杯も、日程が変わりました。第106回は、2026年8月19日に始まりました。16強は12月9日、8強は12月23日、準決勝は12月27日、決勝は2027年1月1日です。元日の決勝は、6年ぶりです。")
f.para("冬のボーナスも、12月の大きな話題です。民間のボーナスは、前の年より3.0%増えると予想されています。でも、物価も上がっています。大企業は年間5.2か月から5.4か月、全産業は年間4.5か月から4.7か月です。平均と中央値のちがいも、よく見ましょう。")
f.gloss("秋春制 o sistema outono-primavera　移籍市場 o mercado de transferências　冬休み a pausa de inverno　途中 no meio do caminho.")
f.end_report()

# col 3: facts + words
ix = COLX[3]
facts6 = ["2027 — シーズンは2027年6月7日に終わります",
          "19 — 第20節の後、12月19日から冬休みです",
          "13 — 2027年2月13日にまた始まります",
          "1 — 天皇杯の決勝は2027年1月1日です"]
sy3 = 200
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in facts6) + 32
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "今週の数字", 24, "sans", True, OLIVE)
yy3 += 52
for t in facts6:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
words6 = ["秋春制 — 秋に始まり春に終わる制度",
          "冬休み — 冬の休み",
          "元日 — 1月1日"]
wy3 = sy3 + sh + 26
wh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in words6) + 32
p.rect(ix, wy3, CW, wh, fill=BOX)
yy3 = wy3 + 16
p.text(ix + 22, yy3 + 26, "秋春制のことば", 24, "sans", True, OLIVE)
yy3 += 52
for t in words6:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
print("P6 col3 ends", wy3 + wh)

# ---- real-data chart (full width): J1 points after matchday 15 ----
chy = 1440
p.text(MX, chy + 26, "グラフを読もう　Ler o gráfico", 26, "sans", True, OLIVE)
p.text(RIGHT, chy + 26, "J1・15節が終わった後の勝ち点　Pontos depois de 15 rodadas da J1", 21, "sans", True, OLIVE, anchor="end")
p.hline(MX, RIGHT, chy + 40, OLIVE, 2)
p.text(MX, chy + 78, "15節が終わった後、勝ち点はいくつですか", 22, "serif", True, INK)
chart = [("FC東京", 36), ("サンフレッチェ広島", 31), ("柏レイソル", 31), ("町田ゼルビア", 30), ("ヴィッセル神戸", 27), ("鹿島アントラーズ", 24)]
byy = chy + 100
for name, val in chart:
    p.text(MX, byy + 26, name, 22, "serif", False, INK)
    p.rect(MX + 250, byy, val * 22, 28, fill=OLIVE)
    p.text(MX + 250 + val * 22 + 16, byy + 26, f"{val}点", 22, "sans", True, INK)
    byy += 44
p.para(MX, byy + 22, "このグラフは、J1の15節が終わった後の勝ち点です。12月4日から6日の第18節の結果は、入っていません。", 19.5, "serif", False, GREY, RIGHT - MX, 1.4)

# ---- P6 exercises ----
ey = 1900
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "練習　Exercícios da página 6", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Respostas na página 8　Os níveis estão misturados — procura o número", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P6-ex")
e.head("A　理解", 25)
e.bridge("第6版の文章を読んで、正しい答えを選んでください。")
e.ex("B2", "escolha múltipla", "A", "Sistema outono-primavera a partir de 2026-27",
     "Jリーグはいつから秋春制ですか。 A. 2026-27シーズン　B. 2023年　C. 2027年", size=19, gap=6)
e.ex("B2", "escolha múltipla", "A", "Fim da temporada em 7 de junho de 2027",
     "シーズンはいつ終わりますか。 A. 2027年6月7日　B. 2026年12月6日　C. 2027年1月1日", size=19, gap=6)
e.ex("B2", "escolha múltipla", "A", "A pausa de inverno começa em 19 de dezembro",
     "冬休みはいつからですか。 A. 12月19日　B. 12月6日　C. 2月13日", size=19, gap=6)
e.ex("B2", "escolha múltipla", "A", "Final da Copa do Imperador em 1 de janeiro de 2027",
     "天皇杯の決勝はいつですか。 A. 2027年1月1日　B. 2026年12月27日　C. 2026年12月9日", size=19, gap=6)
e.ex("B2", "escolha múltipla", "A", "Dezembro é meio de temporada, não o fim",
     "12月は、シーズンのどういう時ですか。 A. 途中です　B. 最終節です　C. 始まったばかりです", size=19, gap=6)
e.head("B　グラフ", 25)
e.bridge("J1の勝ち点のグラフを見て答えてください。")
e.ex("B2", "completar", "36", "Depois de 15 rodadas: FC Tóquio 36 pontos",
     "FC東京の勝ち点は ___ 点です。", instr="completar", size=19, gap=6)
e.ex("B2", "completar", "31", "Depois de 15 rodadas: Hiroshima 31 pontos",
     "サンフレッチェ広島の勝ち点は ___ 点です。", instr="completar", size=19, gap=6)
e.ex("B2", "completar", "30", "Depois de 15 rodadas: Machida Zelvia 30 pontos",
     "町田ゼルビアの勝ち点は ___ 点です。", instr="completar", size=19, gap=6)
e.ex("B2", "completar", "27", "Depois de 15 rodadas: Vissel Kobe 27 pontos",
     "ヴィッセル神戸の勝ち点は ___ 点です。", instr="completar", size=19, gap=6)
e.ex("B2", "completar", "24", "Depois de 15 rodadas: Kashima Antlers 24 pontos",
     "鹿島アントラーズの勝ち点は ___ 点です。", instr="completar", size=19, gap=6)
e.ex("B2", "completar", "5", "O Kashiwa está 5 pontos atrás do FC Tóquio (36–31=5)",
     "柏レイソルは、FC東京より ___ 点少ないです。", instr="completar", size=19, gap=6)
e.head("C　数字と事実", 25)
e.bridge("第6版の数字を入れてください。")
e.ex("B2", "completar", "7", "A J1 começa em 7 de agosto",
     "J1は8月 ___ 日に始まりました。", instr="completar", size=19, gap=6)
e.ex("B2", "completar", "19", "A pausa de inverno começa em 19 de dezembro",
     "冬休みは12月 ___ 日から始まります。", instr="completar", size=19, gap=6)
e.ex("B2", "completar", "13", "O campeonato recomeça em 13 de fevereiro de 2027",
     "J1は2027年2月 ___ 日にまた始まります。", instr="completar", size=19, gap=6)
e.ex("B2", "completar", "106", "A Copa do Imperador é a 106.ª edição",
     "天皇杯は第 ___ 回です。", instr="completar", size=19, gap=6)
e.head("D　正しい・正しくない", 25)
e.bridge("正しければ○、正しくなければ×を書いてください。")
e.ex("B2", "verdadeiro/falso", "×", "Não é a última rodada; termina a 7 de junho de 2027.",
     "12月6日は、最終節です。", instr="verdadeiro/falso", size=19, gap=6)
e.ex("B2", "verdadeiro/falso", "○", "Fim da temporada em 7 de junho de 2027",
     "シーズンは、2027年6月7日に終わります。", instr="verdadeiro/falso", size=19, gap=6)
e.ex("B2", "verdadeiro/falso", "○", "Final da Copa do Imperador no dia de Ano-Novo",
     "天皇杯の決勝は、元日です。", instr="verdadeiro/falso", size=19, gap=6)
e.end_report()
p.foot(6)
p.save(f"{OUT}/p6-fukayomi.svg")
print("P6 saved, exercises so far:", len(REG))
