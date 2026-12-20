# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P5　若者・エンタメ (B1) =================
CURPAGE[0] = 5
p = BSPage4()
p.band("若者・エンタメ　青年", "Lucerna", "レベル B1　M-1決勝と若者のことば　A final do M-1 e a linguagem jovem")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1500, tag="P5-feature")
f.title("M-1、決勝は20日", 37)
f.byline("Lucerna編集部　読むレベル：B1")
f.para("M-1の決勝は、12月20日でした。18時30分から、ABCテレビ・テレビ朝日系で生放送でした。敗者復活戦は、同じ日の15時からでした。")
f.para("今年は、史上最多の1万2663組がエントリーしました。12月3日の準決勝を経て、決勝進出9組が決まりました。真空ジェシカ、ヤーレンズ、豪快キャプテン、しんみ、ダンビラムーチョ、ミキ、ジョックロック、空前メテオ、アインシュタインです。敗者復活戦からちゃんぴおんずが加わり、計10組で争いました。")
f.para("優勝賞金は、1000万円です。アインシュタイン、空前メテオ、しんみは、初めての決勝進出です。結成約4カ月のユニット「しんみ」の躍進も、話題です。")
f.bridge("12月20日の決勝で、豪快キャプテンが優勝しました。真空ジェシカに6対3で勝ちました。敗者復活のちゃんぴおんずは3位でした。")
f.para("実写映画『マッシュル』も、若者の話題です。主演は、前田真剣佑さん、監督は、福田雄一さんです。12月1日に、追加キャスト16名と集合ビジュアル・新映像が発表されました。公開は、2027年3月19日（金よう日）です。テレビアニメ第3期は、2027年1月9日から放送開始の予定です。")
f.para("ローソンの「詰めすぎ福袋」は、12月1日（火よう日）7時から発売されました。価格は、2160円（税込）です。公式Xの予告が、100万インプレッションを記録しました。")
f.gloss("エントリー inscrever-se, participar　敗者復活 a repescagem　躍進 um avanço rápido　追加キャスト novos atores no elenco　福袋 um saco da sorte.")
f.head("若者のことば", 25)
f.para("「ちいかわ（現象）」は、流行語大賞のトップテンにも入りました。映画の興収は、193.6億円です。歌と映画と漫才、今年の若者の話題は、記録づくめです。")
f.gloss("記録づくめ cheio de recordes.")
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
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("E tu? Por qual grupo vais torcer na final do M-1? Escreve duas frases em japonês e envia-as.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(ix, ey3, CW, eh, fill=BOX)
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "あなたは？　Agora és tu", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(ix + 22, yy3 + 20, "E tu? Por qual grupo vais torcer na final do M-1? Escreve duas frases em japonês e envia-as.", 20, "sans", False, GREY, CW - 44, 1.42)
print("P5 col3 ends", ey3 + eh)

# ---- P5 exercises ----
ey = 1580
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "練習　Exercícios da página 5", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Respostas na página 8　Os níveis estão misturados — procura o número", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P5-ex")
e.head("A　理解", 25)
e.bridge("第5版の文章を読んで、正しい答えを選んでください。")
e.ex("B1", "escolha múltipla", "C", "Final do M-1 em 20 de dezembro",
     "M-1の決勝はいつですか。 A. 12月3日　B. 12月14日　C. 12月20日", size=19, gap=6)
e.ex("B1", "escolha múltipla", "A", "M-1: 12.663 inscritos, recorde",
     "M-1に参加したのは何組ですか。 A. 12,663組　B. 31組　C. 9組", size=19, gap=6)
e.ex("B1", "escolha múltipla", "B", "10 grupos disputam a final",
     "決勝で争うのは何組ですか。 A. 9組　B. 10組　C. 31組", size=19, gap=6)
e.ex("B1", "escolha múltipla", "C", "O filme live-action de Mashle estreia a 19 de março de 2027",
     "マッシュルの実写映画は、いつ公開されますか。 A. 2026年12月20日　B. 2027年1月9日　C. 2027年3月19日", size=19, gap=6)
e.ex("B1", "escolha múltipla", "A", "O saco da sorte da Lawson custa 2.160 ienes",
     "ローソンの福袋は、いくらですか。 A. 2160円　B. 300円　C. 1000万円", size=19, gap=6)
e.head("B　数字", 25)
e.bridge("第5版の数字を入れてください。")
e.ex("B1", "completar", "3", "Semifinal do M-1 em 3 de dezembro",
     "M-1の準決勝は12月 ___ 日です。", instr="completar", size=19, gap=6)
e.ex("B1", "completar", "18", "A final do M-1 começa às 18h30 de 20 de dezembro",
     "M-1の決勝は、12月20日の ___ 時30分からです。", instr="completar", size=19, gap=6)
e.ex("B1", "completar", "15", "A repescagem começa a 20 de dezembro às 15 h",
     "敗者復活戦は、12月20日の ___ 時に始まります。", instr="completar", size=19, gap=6)
e.ex("B1", "completar", "16", "Mais 16 atores no elenco de Mashle",
     "マッシュルの追加キャストは ___ 名です。", instr="completar", size=19, gap=6)
e.ex("B1", "completar", "100", "O anúncio do saco da sorte teve 1 milhão de visualizações",
     "ローソンの福袋の予告は、___ 万インプレッションを記録しました。", instr="completar", size=19, gap=6)
e.head("C　正しい・正しくない", 25)
e.bridge("正しければ○、正しくなければ×を書いてください。")
e.ex("B1", "verdadeiro/falso", "○", "Final do M-1 em 20 de dezembro",
     "M-1の決勝は、12月20日です。", instr="verdadeiro/falso", size=19, gap=6)
e.ex("B1", "verdadeiro/falso", "×", "Final do M-1 em 20 de dezembro, não no dia 3",
     "M-1の決勝は、12月3日です。", instr="verdadeiro/falso", size=19, gap=6)
e.ex("B1", "verdadeiro/falso", "○", "Shinmi formou-se há cerca de 4 meses",
     "しんみは、結成約4カ月です。", instr="verdadeiro/falso", size=19, gap=6)
e.ex("B1", "verdadeiro/falso", "×", "O filme live-action de Mashle estreia em 2027",
     "マッシュルの実写映画は、2026年に公開されます。", instr="verdadeiro/falso", size=19, gap=6)
e.head("D　文を完成しましょう", 25)
e.bridge("第5版の文を完成してください。")
e.ex("B1", "completar", "1000", "O prêmio do M-1 é de 10 milhões de ienes",
     "M-1の優勝賞金は ___ 万円です。", instr="completar", size=19, gap=6)
e.ex("B1", "completar", "初めて", "Einstein chega à final pela primeira vez",
     "アインシュタインは、決勝に ___ 進出します。", instr="completar", size=19, gap=6)
e.ex("B1", "completar", "前田真剣佑", "Mashle é protagonizado por Mackenyu Maeda",
     "マッシュルの主演は、___ さんです。", instr="completar", size=19, gap=6)
e.ex("B1", "completar", "1", "O saco da sorte da Lawson está à venda desde 1 de dezembro",
     "ローソンの福袋は、12月 ___ 日に発売されました。", instr="completar", size=19, gap=6)
e.end_report()
p.foot(5)
p.save(f"{OUT}/p5-wakamono.svg")
print("P5 saved, exercises so far:", len(REG))

# ================= P6　深読み (B2) =================
CURPAGE[0] = 6
p = BSPage4()
p.band("深読み　ふかよみ", "Lucerna", "レベル B2　日銀と映画の記録　O Banco do Japão e recordes de cinema")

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
f.gloss("政策金利 a taxa de juros do banco central　引き上げる aumentar　上振れリスク o risco de os preços subirem demais　直結する estar diretamente ligado　ハイペース um ritmo acelerado.")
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
p.text(MX, chy + 26, "グラフを読もう　Ler o gráfico", 26, "sans", True, OLIVE)
p.text(RIGHT, chy + 26, "公開3日間の興収　Bilheteria de três dias", 21, "sans", True, OLIVE, anchor="end")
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
p.text(MX, ey + 28, "練習　Exercícios da página 6", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Respostas na página 8　Os níveis estão misturados — procura o número", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P6-ex")
e.head("A　理解", 25)
e.bridge("第6版の文章を読んで、正しい答えを選んでください。")
e.ex("B2", "escolha múltipla", "B", "O Banco do Japão reúne-se a 17 e 18 de dezembro",
     "日銀の決定会合は、いつですか。 A. 12月14日・15日　B. 12月17日・18日　C. 12月23日・24日", size=19, gap=6)
e.ex("B2", "escolha múltipla", "C", "Após o aumento, a taxa de juros fica em cerca de 1,5%",
     "利上げ後の政策金利は、何％程度ですか。 A. 1.25％　B. 2.5％　C. 1.5％", size=19, gap=6)
e.ex("B2", "escolha múltipla", "A", "O primeiro em cerca de 31 anos",
     "1995年以来、約何年ぶりの水準ですか。 A. 約31年ぶり　B. 約37年ぶり　C. 約5年ぶり", size=19, gap=6)
e.ex("B2", "escolha múltipla", "B", "É o terceiro aumento dos juros este ano",
     "今年の利上げは、何回目ですか。 A. 1回目　B. 3回目　C. 2回目", size=19, gap=6)
e.ex("B2", "escolha múltipla", "C", "O petróleo mais caro e o iene fraco pressionam os preços",
     "利上げの背景は、何ですか。 A. 円高と原油安　B. 景気の悪化　C. 原油高と円安による物価の上振れリスク", size=19, gap=6)
e.head("B　グラフ", 25)
e.bridge("公開3日間の興収のグラフを見て答えてください。")
e.ex("B2", "completar", "58", "O VIVANT faturou 5,8 bilhões de ienes em 3 dias",
     "『VIVANT』の公開3日間の興収は ___ 億円です。", instr="completar", size=19, gap=6)
e.ex("B2", "completar", "55.2", "O Demon Slayer faturou 5,52 bilhões de ienes em 3 dias",
     "『鬼滅の刃』の公開3日間の興収は ___ 億円です。", instr="completar", size=19, gap=6)
e.ex("B2", "completar", "2.8", "O VIVANT superou o Demon Slayer em 280 milhões",
     "『VIVANT』は、『鬼滅の刃』を ___ 億円上回りました。", instr="completar", size=19, gap=6)
e.ex("B2", "completar", "193.6", "O total do filme «Chiikawa» é de 19,36 bilhões de ienes",
     "ちいかわの映画の累計興収は ___ 億円です。", instr="completar", size=19, gap=6)
e.ex("B2", "completar", "136", "O filme «Chiikawa» está em cartaz há 136 dias",
     "ちいかわの映画は、公開 ___ 日間です。", instr="completar", size=19, gap=6)
e.ex("B2", "completar", "4", "«Chiikawa» continua em 4.º no ranking do fim de semana",
     "ちいかわの映画は、週末動員ランキング ___ 位に入ります。", instr="completar", size=19, gap=6)
e.head("C　数字と事実", 25)
e.bridge("第6版の数字を入れてください。")
e.ex("B2", "completar", "6", "O plano de aumento dos juros foi noticiado a 6 de dezembro",
     "利上げの方針は、12月 ___ 日に報道されました。", instr="completar", size=19, gap=6)
e.ex("B2", "completar", "30", "O discurso de Ueda em Nagoya foi a 30 de novembro",
     "植田総裁の名古屋講演は、11月 ___ 日でした。", instr="completar", size=19, gap=6)
e.ex("B2", "completar", "1.25", "A taxa de juros atual é de cerca de 1,25%",
     "現在の政策金利は、___ ％程度です。", instr="completar", size=19, gap=6)
e.ex("B2", "completar", "7", "O filme «Chiikawa» estreou a 24 de julho",
     "ちいかわの映画は、___ 月24日に公開されました。", instr="completar", size=19, gap=6)
e.head("D　正しい・正しくない", 25)
e.bridge("正しければ○、正しくなければ×を書いてください。")
e.ex("B2", "verdadeiro/falso", "×", "Aumento dos juros: só o plano foi comunicado",
     "日銀の利上げは、もう決まっています。", instr="verdadeiro/falso", size=19, gap=6)
e.ex("B2", "verdadeiro/falso", "○", "O aumento dos juros afeta diretamente o crédito à habitação",
     "利上げは、住宅ローンに直結します。", instr="verdadeiro/falso", size=19, gap=6)
e.ex("B2", "verdadeiro/falso", "○", "O VIVANT bateu o recorde do Demon Slayer",
     "『VIVANT』は、『鬼滅の刃』の記録を上回りました。", instr="verdadeiro/falso", size=19, gap=6)
e.end_report()
p.foot(6)
p.save(f"{OUT}/p6-fukayomi.svg")
print("P6 saved, exercises so far:", len(REG))
