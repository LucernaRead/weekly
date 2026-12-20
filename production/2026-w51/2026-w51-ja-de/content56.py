# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P5　若者・エンタメ (B1) =================
CURPAGE[0] = 5
p = BSPage4()
p.band("若者・エンタメ　青年", "Lucerna", "レベル B1　M-1決勝と若者のことば　Das M-1-Finale und Jugendsprache")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1500, tag="P5-feature")
f.title("M-1、決勝は20日", 37)
f.byline("Lucerna編集部　読むレベル：B1")
f.para("M-1の決勝は、12月20日でした。18時30分から、ABCテレビ・テレビ朝日系で生放送でした。敗者復活戦は、同じ日の15時からでした。")
f.para("今年は、史上最多の1万2663組がエントリーしました。12月3日の準決勝を経て、決勝進出9組が決まりました。真空ジェシカ、ヤーレンズ、豪快キャプテン、しんみ、ダンビラムーチョ、ミキ、ジョックロック、空前メテオ、アインシュタインです。敗者復活戦からちゃんぴおんずが加わり、計10組で争いました。")
f.para("優勝賞金は、1000万円です。アインシュタイン、空前メテオ、しんみは、初めての決勝進出です。結成約4カ月のユニット「しんみ」の躍進も、話題です。")
f.bridge("12月20日の決勝で、豪快キャプテンが優勝しました。真空ジェシカに6対3で勝ちました。敗者復活のちゃんぴおんずは3位でした。")
f.para("実写映画『マッシュル』も、若者の話題です。主演は、前田真剣佑さん、監督は、福田雄一さんです。12月1日に、追加キャスト16名と集合ビジュアル・新映像が発表されました。公開は、2027年3月19日（金よう日）です。テレビアニメ第3期は、2027年1月9日から放送開始の予定です。")
f.para("ローソンの「詰めすぎ福袋」は、12月1日（火よう日）7時から発売されました。価格は、2160円（税込）です。公式Xの予告が、100万インプレッションを記録しました。")
f.gloss("エントリー die Anmeldung　敗者復活 die Hoffnungsrunde　躍進 der schnelle Aufstieg　追加キャスト weitere Darsteller　福袋 der Glücksbeutel.")
f.head("若者のことば", 25)
f.para("「ちいかわ（現象）」は、流行語大賞のトップテンにも入りました。映画の興収は、193.6億円です。歌と映画と漫才、今年の若者の話題は、記録づくめです。")
f.gloss("記録づくめ voller Rekorde.")
f.end_report()

# col 3: microphone image + words + numbers + あなた
ix = COLX[3]
image(p, "microphone-blue.jpg", ix, 200, CW, 290)
cy3 = caption(p, ix, 490, CW, "マイク。M-1の決勝は、12月20日でした。",
              "写真：Kelly Sikkema — CC0（Wikimedia Commons）")
words5 = ["M-1 — 日本いちばんの漫才の大会",
          "決勝 — 最後の試合・大会",
          "福袋 — お得な商品の詰め合わせ"]
sy3 = cy3 + 24
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in words5) + 32
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "若者のことば", 24, "sans", True, OLIVE)
yy3 += 52
for t in words5:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
nums5 = ["12,663 — M-1に参加した組の数",
         "10 — 決勝で争った組の数",
         "1000 — M-1の優勝賞金は1000万円です"]
ny3 = sy3 + sh + 26
nh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in nums5) + 32
p.rect(ix, ny3, CW, nh, fill=BOX)
yy3 = ny3 + 16
p.text(ix + 22, yy3 + 26, "M-1の数字", 24, "sans", True, OLIVE)
yy3 += 52
for t in nums5:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ey3 = ny3 + nh + 26
etvous = "あなたは？M-1の決勝で、どのコンビを応援しますか。日本語で2文、書いて、送ってください。"
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("Und du? Welchem Act drückst du im M-1-Finale die Daumen? Schreib zwei Sätze auf Japanisch und schick sie ein.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(ix, ey3, CW, eh, fill=BOX)
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "あなたは？　Jetzt du", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(ix + 22, yy3 + 20, "Und du? Welchem Act drückst du im M-1-Finale die Daumen? Schreib zwei Sätze auf Japanisch und schick sie ein.", 20, "sans", False, GREY, CW - 44, 1.42)
print("P5 col3 ends", ey3 + eh)

# ---- P5 exercises ----
ey = 1580
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "練習　Übungen Seite 5", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Antworten auf Seite 8　Die Stufen sind gemischt — nach der Nummer suchen", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P5-ex")
e.head("A　理解", 25)
e.bridge("第5版の文章を読んで、正しい答えを選んでください。")
e.ex("B1", "Auswahl", "C", "Das M-1-Finale ist am 20. Dezember",
     "M-1の決勝はいつですか。 A. 12月3日　B. 12月14日　C. 12月20日", size=19, gap=6)
e.ex("B1", "Auswahl", "A", "12.663 M-1-Anmeldungen — ein Rekord",
     "M-1に参加したのは何組ですか。 A. 12,663組　B. 31組　C. 9組", size=19, gap=6)
e.ex("B1", "Auswahl", "B", "10 Acts treten im Finale an",
     "決勝で争うのは何組ですか。 A. 9組　B. 10組　C. 31組", size=19, gap=6)
e.ex("B1", "Auswahl", "C", "Der Realfilm zu Mashle startet am 19. März 2027",
     "マッシュルの実写映画は、いつ公開されますか。 A. 2026年12月20日　B. 2027年1月9日　C. 2027年3月19日", size=19, gap=6)
e.ex("B1", "Auswahl", "A", "Lawsons Glücksbeutel kostet 2.160 Yen",
     "ローソンの福袋は、いくらですか。 A. 2160円　B. 300円　C. 1000万円", size=19, gap=6)
e.head("B　数字", 25)
e.bridge("第5版の数字を入れてください。")
e.ex("B1", "Ausfüllen", "3", "Das M-1-Halbfinale ist am 3. Dezember",
     "M-1の準決勝は12月 ___ 日です。", instr="Ausfüllen", size=19, gap=6)
e.ex("B1", "Ausfüllen", "18", "Das M-1-Finale beginnt am 20. Dezember um 18.30 Uhr",
     "M-1の決勝は、12月20日の ___ 時30分からです。", instr="Ausfüllen", size=19, gap=6)
e.ex("B1", "Ausfüllen", "15", "Die Hoffnungsrunde beginnt am 20. Dezember um 15 Uhr",
     "敗者復活戦は、12月20日の ___ 時に始まります。", instr="Ausfüllen", size=19, gap=6)
e.ex("B1", "Ausfüllen", "16", "16 weitere Darsteller für Mashle",
     "マッシュルの追加キャストは ___ 名です。", instr="Ausfüllen", size=19, gap=6)
e.ex("B1", "Ausfüllen", "100", "Lawsons Glücksbeutel-Ankündigung: 1 Million Aufrufe",
     "ローソンの福袋の予告は、___ 万インプレッションを記録しました。", instr="Ausfüllen", size=19, gap=6)
e.head("C　正しい・正しくない", 25)
e.bridge("正しければ○、正しくなければ×を書いてください。")
e.ex("B1", "Richtig/Falsch", "○", "Das M-1-Finale ist am 20. Dezember",
     "M-1の決勝は、12月20日です。", instr="Richtig/Falsch", size=19, gap=6)
e.ex("B1", "Richtig/Falsch", "×", "Das M-1-Finale ist am 20., nicht am 3. Dezember",
     "M-1の決勝は、12月3日です。", instr="Richtig/Falsch", size=19, gap=6)
e.ex("B1", "Richtig/Falsch", "○", "Shinmi gibt es seit etwa 4 Monaten",
     "しんみは、結成約4カ月です。", instr="Richtig/Falsch", size=19, gap=6)
e.ex("B1", "Richtig/Falsch", "×", "Der Realfilm zu Mashle startet 2027",
     "マッシュルの実写映画は、2026年に公開されます。", instr="Richtig/Falsch", size=19, gap=6)
e.head("D　文を完成しましょう", 25)
e.bridge("第5版の文を完成してください。")
e.ex("B1", "Ausfüllen", "1000", "Der M-1-Preis: 10 Millionen Yen",
     "M-1の優勝賞金は ___ 万円です。", instr="Ausfüllen", size=19, gap=6)
e.ex("B1", "Ausfüllen", "初めて", "Einstein erreicht zum ersten Mal das Finale",
     "アインシュタインは、決勝に ___ 進出します。", instr="Ausfüllen", size=19, gap=6)
e.ex("B1", "Ausfüllen", "前田真剣佑", "In Mashle spielt Mackenyu Maeda die Hauptrolle",
     "マッシュルの主演は、___ さんです。", instr="Ausfüllen", size=19, gap=6)
e.ex("B1", "Ausfüllen", "1", "Lawsons Glücksbeutel kam am 1. Dezember in den Verkauf",
     "ローソンの福袋は、12月 ___ 日に発売されました。", instr="Ausfüllen", size=19, gap=6)
e.end_report()
p.foot(5)
p.save(f"{OUT}/p5-wakamono.svg")
print("P5 saved, exercises so far:", len(REG))

# ================= P6　深読み (B2) =================
CURPAGE[0] = 6
p = BSPage4()
p.band("深読み　ふかよみ", "Lucerna", "レベル B2　日銀と映画の記録　Die Bank of Japan und Filmrekorde")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1400, tag="P6-feature")
f.title("日銀、利上げへ", 37)
f.byline("Lucerna編集部　読むレベル：B2")
f.para("日本銀行は、12月17日（木よう日）・18日（金よう日）に金融政策決定会合を開きました。政策金利を、現在の1.25％程度から1.5％程度へ引き上げる方針を、政府に伝えました。（共同通信、12月6日の報道）")
f.para("実現すれば、1995年以来、約31年ぶりの水準です。今年3回目の利上げは、37年ぶりのハイペースです。背景は、原油高・円安による物価の上振れリスクです。")
f.para("植田和男総裁は、11月30日の名古屋講演で、物価の上振れリスクに「依然として警戒を怠れない」と発言していました。利上げは、家計・住宅ローン・円相場に直結します。")
f.bridge("12月18日、日銀は政策金利を1.25％程度から1.5％程度へ引き上げることを決めました。賛成7、反対2でした。新しい金利は12月21日から適用されます。今年3回目の利上げで、1995年以来の水準です。")
f.para("2026年は、映画の記録の年でもあります。『VIVANT』は、公開3日で58億円、2025年の『鬼滅の刃』の55.2億円を上回りました。『映画ちいかわ 人魚の島のひみつ』は、7月24日に公開され、公開136日間で累計193.6億円です。公開から約5カ月たっても、週末動員ランキング4位に入ります。")
f.para("年末年始の繁忙期が近づいています。公開2週目に入る今週は、繁忙期への助走です。『VIVANT』の記録更新の続報が出続ける見込みです。")
f.para("年末のお金の話は、確定したことと、まだ決まっていないことを分けて読みましょう。電気・ガス値引きと年末調整の減税は、12月から実際に動きます。一律給付は「なし」と決まりました。新しい支援金の法案は、まだ審議中です。（2面）")
f.gloss("政策金利 der Leitzins　引き上げる anheben　上振れリスク die Gefahr, dass die Preise zu stark steigen　直結する direkt zusammenhängen　ハイペース das schnelle Tempo.")
f.end_report()

# col 3: facts + words
ix = COLX[3]
facts6 = ["1.5 — 利上げ後の政策金利は1.5％程度です",
          "31 — 31年ぶりの水準です",
          "3 — 今年3回目の利上げです",
          "37 — 37年ぶりのハイペースです"]
sy3 = 200
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in facts6) + 32
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "今週の数字", 24, "sans", True, OLIVE)
yy3 += 52
for t in facts6:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
words6 = ["政策金利 — 中央銀行が決める金利",
          "利上げ — 金利を上げること",
          "物価 — ものやサービスの値段"]
wy3 = sy3 + sh + 26
wh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in words6) + 32
p.rect(ix, wy3, CW, wh, fill=BOX)
yy3 = wy3 + 16
p.text(ix + 22, yy3 + 26, "日銀のことば", 24, "sans", True, OLIVE)
yy3 += 52
for t in words6:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
print("P6 col3 ends", wy3 + wh)

# ---- real-data chart (full width): 3-day box office ----
chy = 1440
p.text(MX, chy + 26, "グラフを読もう　Das Diagramm lesen", 26, "sans", True, OLIVE)
p.text(RIGHT, chy + 26, "公開3日間の興収　Dreitägige Kinoeinnahmen", 21, "sans", True, OLIVE, anchor="end")
p.hline(MX, RIGHT, chy + 40, OLIVE, 2)
p.text(MX, chy + 78, "公開3日間の興収は、何億円ですか", 22, "serif", True, INK)
chart = [("『VIVANT』", 58), ("『鬼滅の刃』無限城編", 55.2)]
byy = chy + 100
for name, val in chart:
    p.text(MX, byy + 26, name, 22, "serif", False, INK)
    p.rect(MX + 250, byy, val * 22, 28, fill=OLIVE)
    p.text(MX + 250 + val * 22 + 16, byy + 26, f"{val}億円", 22, "sans", True, INK)
    byy += 44
p.para(MX, byy + 22, "このグラフは、公開3日間の興収です。『VIVANT』は、『鬼滅の刃』の記録を2.8億円上回りました。ちいかわの193.6億円は、公開136日間の累計で、比べる数字がちがいます。", 19.5, "serif", False, GREY, RIGHT - MX, 1.4)

# ---- P6 exercises ----
ey = 1900
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "練習　Übungen Seite 6", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Antworten auf Seite 8　Die Stufen sind gemischt — nach der Nummer suchen", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P6-ex")
e.head("A　理解", 25)
e.bridge("第6版の文章を読んで、正しい答えを選んでください。")
e.ex("B2", "Auswahl", "B", "Die Bank of Japan tagt am 17. und 18. Dezember",
     "日銀の決定会合は、いつですか。 A. 12月14日・15日　B. 12月17日・18日　C. 12月23日・24日", size=19, gap=6)
e.ex("B2", "Auswahl", "C", "Der Leitzins nach der Erhöhung: ca. 1,5 %",
     "利上げ後の政策金利は、何％程度ですか。 A. 1.25％　B. 2.5％　C. 1.5％", size=19, gap=6)
e.ex("B2", "Auswahl", "A", "Der erste solche Stand seit etwa 31 Jahren",
     "1995年以来、約何年ぶりの水準ですか。 A. 約31年ぶり　B. 約37年ぶり　C. 約5年ぶり", size=19, gap=6)
e.ex("B2", "Auswahl", "B", "Die dritte Zinserhöhung in diesem Jahr",
     "今年の利上げは、何回目ですか。 A. 1回目　B. 3回目　C. 2回目", size=19, gap=6)
e.ex("B2", "Auswahl", "C", "Teureres Öl und ein schwacher Yen treiben die Preise",
     "利上げの背景は、何ですか。 A. 円高と原油安　B. 景気の悪化　C. 原油高と円安による物価の上振れリスク", size=19, gap=6)
e.head("B　グラフ", 25)
e.bridge("公開3日間の興収のグラフを見て答えてください。")
e.ex("B2", "Ausfüllen", "58", "VIVANT spielte in 3 Tagen 5,8 Milliarden Yen ein",
     "『VIVANT』の公開3日間の興収は ___ 億円です。", instr="Ausfüllen", size=19, gap=6)
e.ex("B2", "Ausfüllen", "55.2", "Demon Slayer spielte in 3 Tagen 5,52 Milliarden Yen ein",
     "『鬼滅の刃』の公開3日間の興収は ___ 億円です。", instr="Ausfüllen", size=19, gap=6)
e.ex("B2", "Ausfüllen", "2.8", "VIVANT lag 280 Millionen Yen vor Demon Slayer",
     "『VIVANT』は、『鬼滅の刃』を ___ 億円上回りました。", instr="Ausfüllen", size=19, gap=6)
e.ex("B2", "Ausfüllen", "193.6", "Der Chiikawa-Film insgesamt: 19,36 Milliarden Yen",
     "ちいかわの映画の累計興収は ___ 億円です。", instr="Ausfüllen", size=19, gap=6)
e.ex("B2", "Ausfüllen", "136", "Der Chiikawa-Film läuft seit 136 Tagen",
     "ちいかわの映画は、公開 ___ 日間です。", instr="Ausfüllen", size=19, gap=6)
e.ex("B2", "Ausfüllen", "4", "Chiikawa ist weiter 4. in der Wochenend-Zuschauerliste",
     "ちいかわの映画は、週末動員ランキング ___ 位に入ります。", instr="Ausfüllen", size=19, gap=6)
e.head("C　数字と事実", 25)
e.bridge("第6版の数字を入れてください。")
e.ex("B2", "Ausfüllen", "6", "Der Zinserhöhungsplan wurde am 6. Dezember gemeldet",
     "利上げの方針は、12月 ___ 日に報道されました。", instr="Ausfüllen", size=19, gap=6)
e.ex("B2", "Ausfüllen", "30", "Gouverneur Uedas Rede in Nagoya war am 30. November",
     "植田総裁の名古屋講演は、11月 ___ 日でした。", instr="Ausfüllen", size=19, gap=6)
e.ex("B2", "Ausfüllen", "1.25", "Der aktuelle Leitzins: ca. 1,25 %",
     "現在の政策金利は、___ ％程度です。", instr="Ausfüllen", size=19, gap=6)
e.ex("B2", "Ausfüllen", "7", "Der Chiikawa-Film startete am 24. Juli",
     "ちいかわの映画は、___ 月24日に公開されました。", instr="Ausfüllen", size=19, gap=6)
e.head("D　正しい・正しくない", 25)
e.bridge("正しければ○、正しくなければ×を書いてください。")
e.ex("B2", "Richtig/Falsch", "×", "Die Zinserhöhung ist unentschieden — nur der Plan steht",
     "日銀の利上げは、もう決まっています。", instr="Richtig/Falsch", size=19, gap=6)
e.ex("B2", "Richtig/Falsch", "○", "Eine Zinserhöhung trifft direkt die Wohnungsbaukredite",
     "利上げは、住宅ローンに直結します。", instr="Richtig/Falsch", size=19, gap=6)
e.ex("B2", "Richtig/Falsch", "○", "VIVANT brach den Rekord von Demon Slayer",
     "『VIVANT』は、『鬼滅の刃』の記録を上回りました。", instr="Richtig/Falsch", size=19, gap=6)
e.end_report()
p.foot(6)
p.save(f"{OUT}/p6-fukayomi.svg")
print("P6 saved, exercises so far:", len(REG))
