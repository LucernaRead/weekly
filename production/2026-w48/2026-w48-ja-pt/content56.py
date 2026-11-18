# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P5　若者・エンタメ (B1) =================
CURPAGE[0] = 5
p = BSPage4()
p.band("若者・エンタメ　青年", "Lucerna", "レベル B1　流行語30と紅葉の写真　30 palavras do ano e folhas de outono")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1500, tag="P5-feature")
f.title("30語から、トップテンへ", 37)
f.byline("Lucerna編集部　読むレベル：B1")
f.para("「新語・流行語大賞」のノミネート30語が、5日（木よう日）に発表されました。トップテンと大賞は、12月1日（火よう日）午後2時に、東京會舘で発表されます。11月5日から30日まで、トップテンの予想キャンペーンもあります。")
f.para("『青切符』は、自転車の交通反則切符のことです。2026年4月から、自転車の運転者にも広がりました。『消費税1%』や『NISA貧乏』など、お金のことばもあります。")
f.para("『りくりゅう』は、フィギュアスケートのペアです。三浦璃来選手と木原龍一選手のことです。ミラノ・コルティナ冬季五輪で、日本のペアとして初めて金メダルを取りました。")
f.para("『ちいかわ（現象）』は、大ヒットした漫画の名前です。7月に映画も公開されました。『好きすぎて滅！』は、M!LKの楽曲の名前です。『AI暴走』や『フィジカルAI』など、AIのことばも多いです。")
f.gloss("予想キャンペーン campanha de previsões　交通反則切符 multa de trânsito　公開される estrear.")
f.head("紅葉の写真", 25)
f.para("嵐山の見頃は、11月26日ごろからです。ウェザーニューズの11月8日の時点では、全体の2割が色づき始めたところです。赤いカエデの写真を、SNSに上げる人も多いです。")
f.para("ことばと写真で、今年の秋を楽しみましょう。あなたの好きな今年のことばは、何ですか。")
f.gloss("上げる publicar.")
f.end_report()

# col 3: arashiyama image + words + numbers + あなた
ix = COLX[3]
image(p, "arashiyama7534.jpg", ix, 200, CW, 290)
cy3 = caption(p, ix, 490, CW, "京都・嵐山、渡月橋と紅葉の山。見頃は26日ごろからです。",
              "Foto: lumoplank — CC0 (Wikimedia Commons)")
words5 = ["青切符 — 自転車の交通反則切符",
          "りくりゅう — 三浦・木原のペア",
          "ちいかわ — 大ヒットした漫画の名前"]
sy3 = cy3 + 24
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in words5) + 32
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "流行語のことば", 24, "sans", True, OLIVE)
yy3 += 52
for t in words5:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
nums5 = ["30 — ノミネートは30語です",
         "5 — ノミネートの発表は11月5日です",
         "1 — トップテンの発表は12月1日です"]
ny3 = sy3 + sh + 26
nh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in nums5) + 32
p.rect(ix, ny3, CW, nh, fill=BOX)
yy3 = ny3 + 16
p.text(ix + 22, yy3 + 26, "流行語の数字", 24, "sans", True, OLIVE)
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
e.ex("B1", "escolha múltipla", "A", "30 nomeações anunciadas qui. 5 de novembro",
     "ノミネート30語が発表されたのはいつですか。 A. 11月5日　B. 11月19日　C. 12月1日", size=19, gap=6)
e.ex("B1", "escolha múltipla", "A", "Um ao-kippu é uma multa por infração de bicicleta",
     "『青切符』は、何ですか。 A. 自転車の交通反則切符　B. 電車の切符　C. 映画の切符", size=19, gap=6)
e.ex("B1", "escolha múltipla", "A", "rikuryuu é uma dupla de patinagem artística",
     "りくりゅうは、何ですか。 A. スケートのペア　B. 映画の名前　C. シールの名前", size=19, gap=6)
e.ex("B1", "escolha múltipla", "A", "Chiikawa é um manga de sucesso",
     "「ちいかわ」は、何ですか。 A. 大ヒットした漫画　B. 相撲の技　C. お酒の名前", size=19, gap=6)
e.ex("B1", "escolha múltipla", "C", "Top 10 e grande prémio: 1 de dez., 14 h",
     "トップテンと大賞はいつ発表されますか。 A. 11月5日　B. 11月19日　C. 12月1日", size=19, gap=6)
e.head("B　数字", 25)
e.bridge("第5版の数字を入れてください。")
e.ex("B1", "completar", "30", "Foram nomeadas 30 palavras",
     "ノミネートは ___ 語です。", instr="completar", size=19, gap=6)
e.ex("B1", "completar", "5", "As nomeações foram anunciadas a 5 de novembro",
     "ノミネートは11月 ___ 日に発表されました。", instr="completar", size=19, gap=6)
e.ex("B1", "completar", "1", "O top 10 será anunciado a 1 de dezembro",
     "トップテンは12月 ___ 日に発表されます。", instr="completar", size=19, gap=6)
e.ex("B1", "completar", "26", "Auge em Arashiyama a partir de 26 de nov. aprox.",
     "嵐山の見頃は11月 ___ 日ごろからです。", instr="completar", size=19, gap=6)
e.ex("B1", "completar", "2", "Até 8 de novembro: 20% de Arashiyama com cor",
     "嵐山は11月8日の時点で ___ 割が色づき始めました。", instr="completar", size=19, gap=6)
e.head("C　正しい・正しくない", 25)
e.bridge("正しければ○、正しくなければ×を書いてください。")
e.ex("B1", "verdadeiro/falso", "○", "Foram nomeadas 30 palavras",
     "ノミネートは30語です。", instr="verdadeiro/falso", size=19, gap=6)
e.ex("B1", "verdadeiro/falso", "×", "O top 10 ainda não saiu",
     "トップテンは、もう発表されました。", instr="verdadeiro/falso", size=19, gap=6)
e.ex("B1", "verdadeiro/falso", "×", "Um ao-kippu não é um bilhete de comboio",
     "『青切符』は、電車の切符です。", instr="verdadeiro/falso", size=19, gap=6)
e.ex("B1", "verdadeiro/falso", "○", "Auge em Arashiyama a partir do dia 26 aprox.",
     "嵐山の見頃は、26日ごろからです。", instr="verdadeiro/falso", size=19, gap=6)
e.head("D　文を完成しましょう", 25)
e.bridge("第5版の文を完成してください。")
e.ex("B1", "completar", "選ばれ", "30 palavras espelham a sociedade deste ano",
     "今年の世の中を映すことばが、30語 ___ ました。", instr="completar", size=19, gap=6)
e.ex("B1", "completar", "ペア", "rikuryuu é a dupla de Miura Riku e Kihara Ryuichi",
     "『りくりゅう』は、三浦璃来選手と木原龍一選手の ___ です。", instr="completar", size=19, gap=6)
e.ex("B1", "completar", "上げる", "Muitos publicam fotos de bordos vermelhos",
     "赤いカエデの写真を、SNSに ___ 人も多いです。", instr="completar", size=19, gap=6)
e.ex("B1", "completar", "発表", "O top 10 será anunciado a 1 de dezembro",
     "トップテンは、12月1日に ___ されます。", instr="completar", size=19, gap=6)
e.end_report()
p.foot(5)
p.save(f"{OUT}/p5-wakamono.svg")
print("P5 saved, exercises so far:", len(REG))

# ================= P6　深読み (B2) =================
CURPAGE[0] = 6
p = BSPage4()
p.band("深読み　ふかよみ", "Lucerna", "レベル B2　紅葉は東京へ　As folhas vão para Tóquio")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1440, tag="P6-feature")
f.title("見頃を追いかけて東京へ", 37)
f.byline("Lucerna編集部　読むレベル：B2")
f.para("紅葉の見頃は、東京から大阪へ、京都へ移っています。日本気象株式会社の11月4日の「第3回紅葉・黄葉見頃予想」では、東京のカエデは11月30日ごろ、大阪は12月6日ごろ、京都は12月14日ごろです。")
f.para("9月2日の「第1回」予想では、東京は11月29日ごろ、大阪は12月4日ごろでした。11月4日の予想は、東京が1日、大阪が2日、後ろに移りました。気温が高いため、見頃が遅くなっています。")
f.para("イチョウの黄葉は、カエデより早いです。11月4日の予想では、東京は11月29日、大阪は11月27日、京都は11月30日です。東京のイチョウは、11月29日の日よう日に見頃です。")
f.para("嵐山の今の様子は、11月8日の時点で、全体の2割が色づき始めたところです。ウェザーニューズの嵐山のページでは、見頃は11月26日ごろから、落葉はじめは12月12日ごろからと書かれています。")
f.para("予想は会社によってちがいます。日にちだけを見て、決めつけないようにしましょう。紅葉を見に行く人は、予報の日付と今の様子を、両方確かめましょう。")
f.gloss("黄葉 folhas amarelas　後ろに移る adiar　気温 a temperatura　確かめる confirmar.")
f.end_report()

# col 3: facts + words
ix = COLX[3]
facts6 = ["30 — 東京のカエデは11月30日ごろ",
          "6 — 大阪のカエデは12月6日ごろ",
          "29 — 東京のイチョウは11月29日",
          "27 — 大阪のイチョウは11月27日"]
sy3 = 200
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in facts6) + 32
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "今週の数字", 24, "sans", True, OLIVE)
yy3 += 52
for t in facts6:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
words6 = ["追いかける — 後を追って行くこと",
          "見頃 — いちばん美しい時",
          "黄葉 — 葉が黄色くなること"]
wy3 = sy3 + sh + 26
wh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in words6) + 32
p.rect(ix, wy3, CW, wh, fill=BOX)
yy3 = wy3 + 16
p.text(ix + 22, yy3 + 26, "紅葉のことば", 24, "sans", True, OLIVE)
yy3 += 52
for t in words6:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
print("P6 col3 ends", wy3 + wh)

# ---- real-data chart (full width): days from 23 Nov to the forecast peak ----
chy = 1440
p.text(MX, chy + 26, "グラフを読もう　Ler o gráfico", 26, "sans", True, OLIVE)
p.text(RIGHT, chy + 26, "日本気象株式会社・11月4日の予想　Previsão da Japan Meteorological Corporation, 4 de novembro", 21, "sans", True, OLIVE, anchor="end")
p.hline(MX, RIGHT, chy + 40, OLIVE, 2)
p.text(MX, chy + 78, "11月23日から、見頃まであと何日ですか", 22, "serif", True, INK)
chart = [("大阪のイチョウ", 4), ("東京のイチョウ", 6), ("東京のカエデ", 7), ("大阪のカエデ", 13), ("京都のカエデ", 21)]
byy = chy + 104
for name, val in chart:
    p.text(MX, byy + 26, name, 22, "serif", False, INK)
    p.rect(MX + 250, byy, val * 40, 30, fill=OLIVE)
    p.text(MX + 250 + val * 40 + 16, byy + 26, f"{val}日", 22, "sans", True, INK)
    byy += 50
p.para(MX, byy + 22, "このグラフは、日本気象株式会社の11月4日の予想から作りました。日にちは、11月23日から見頃の日までの日数です。", 19.5, "serif", False, GREY, RIGHT - MX, 1.4)

# ---- P6 exercises ----
ey = 1900
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "練習　Exercícios da página 6", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Respostas na página 8　Os níveis estão misturados — procura o número", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P6-ex")
e.head("A　理解", 25)
e.bridge("第6版の文章を読んで、正しい答えを選んでください。")
e.ex("B2", "escolha múltipla", "B", "3.ª previsão: bordos de Tóquio por volta de 30 de nov.",
     "東京のカエデの見頃はいつごろですか。 A. 11月29日ごろ　B. 11月30日ごろ　C. 12月14日ごろ", size=19, gap=6)
e.ex("B2", "escolha múltipla", "B", "Até 8 de novembro: 20% de Arashiyama com cor",
     "嵐山の今の様子は、11月8日の時点でどうですか。 A. 全体が真っ赤です　B. 2割が色づき始めました　C. もう落葉しています", size=19, gap=6)
e.ex("B2", "escolha múltipla", "B", "Folhas de Arashiyama caem ~12 dez.",
     "嵐山の落葉はじめはいつごろからですか。 A. 11月23日　B. 12月12日ごろ　C. 12月4日", size=19, gap=6)
e.ex("B2", "escolha múltipla", "A", "3.ª previsão: bordos de Osaka por volta de 6 de dez.",
     "大阪のカエデの見頃はいつごろですか。 A. 12月6日ごろ　B. 12月4日ごろ　C. 11月29日", size=19, gap=6)
e.ex("B2", "escolha múltipla", "A", "As previsões diferem: definições diferentes do auge",
     "予想が会社によってちがうのは、どうしてですか。 A. 見頃の決め方がちがうから　B. 嵐山が2つあるから　C. 測る機械が壊れたから", size=19, gap=6)
e.head("B　グラフ", 25)
e.bridge("日本気象株式会社の予想のグラフを見て答えてください。")
e.ex("B2", "completar", "4", "4 dias até ao auge dos ginkgos de Osaka",
     "大阪のイチョウの見頃まで、あと ___ 日です。", instr="completar", size=19, gap=6)
e.ex("B2", "completar", "6", "6 dias até ao auge dos ginkgos de Tóquio",
     "東京のイチョウの見頃まで、あと ___ 日です。", instr="completar", size=19, gap=6)
e.ex("B2", "completar", "7", "7 dias até ao auge dos bordos de Tóquio",
     "東京のカエデの見頃まで、あと ___ 日です。", instr="completar", size=19, gap=6)
e.ex("B2", "completar", "13", "13 dias até ao auge dos bordos de Osaka",
     "大阪のカエデの見頃まで、あと ___ 日です。", instr="completar", size=19, gap=6)
e.ex("B2", "completar", "21", "21 dias até ao auge dos bordos de Quioto",
     "京都のカエデの見頃まで、あと ___ 日です。", instr="completar", size=19, gap=6)
e.ex("B2", "completar", "8", "Bordos de Quioto: 8 dias depois dos de Osaka (21−13=8)",
     "京都のカエデは、大阪のカエデより ___ 日遅いです。", instr="completar", size=19, gap=6)
e.head("C　数字と事実", 25)
e.bridge("第6版の数字を入れてください。")
e.ex("B2", "completar", "30", "Bordos de Tóquio: auge por volta de 30 de nov.",
     "東京のカエデは11月 ___ 日ごろ見頃です。", instr="completar", size=19, gap=6)
e.ex("B2", "completar", "6", "Bordos de Osaka: auge por volta de 6 de dez.",
     "大阪のカエデは12月 ___ 日ごろ見頃です。", instr="completar", size=19, gap=6)
e.ex("B2", "completar", "29", "Ginkgo de Tóquio: auge a 29 de nov.",
     "東京のイチョウは11月 ___ 日です。", instr="completar", size=19, gap=6)
e.ex("B2", "completar", "4", "A 3.ª previsão foi a 4 de novembro",
     "第3回の予想は11月 ___ 日でした。", instr="completar", size=19, gap=6)
e.head("D　正しい・正しくない", 25)
e.bridge("正しければ○、正しくなければ×を書いてください。")
e.ex("B2", "verdadeiro/falso", "○", "As folhas vão de norte para sul",
     "紅葉の見頃は、ふつう北から南へ移ります。", instr="verdadeiro/falso", size=19, gap=6)
e.ex("B2", "verdadeiro/falso", "×", "Dados reais de 4 de nov., não dados de prática",
     "グラフの数字は、練習用データです。", instr="verdadeiro/falso", size=19, gap=6)
e.ex("B2", "verdadeiro/falso", "×", "As previsões diferem de empresa para empresa",
     "見頃の日にちは、どの会社も同じです。", instr="verdadeiro/falso", size=19, gap=6)
e.end_report()
p.foot(6)
p.save(f"{OUT}/p6-fukayomi.svg")
print("P6 saved, exercises so far:", len(REG))
