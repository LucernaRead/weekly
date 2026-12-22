# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P5　若者・エンタメ (B1) =================
CURPAGE[0] = 5
p = BSPage4()
p.band("若者・エンタメ　Jovens", "Lucerna", "レベル B1　お年玉と若者の年末　Dinheiro de Ano Novo e o fim de ano dos jovens")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1500, tag="P5-feature")
f.title("お年玉、いくらもらう？", 37)
f.byline("Lucerna編集部　読むレベル：B1")
f.para("2027年は、未年です。お年玉は、正月に子どもがもらうお金です。ぽち袋に入れて渡します。干支の絵のぽち袋を選ぶ人もいます。")
f.para("相場の目安があります。インテージの調査では、小学校低学年は2,001円から3,000円、小学校高学年と中学生は4,001円から5,000円が一番多かったです。")
f.para("高校生と大学生は、9,001円から10,000円が一番多かったです。渡す人の予算は、平均24,039円でした。2026年お年玉調査の数字です。")
f.para("4,000円と9,000円は、避ける人が多いです。4は「死」、9は「苦」の音に近いからです。忌み数と言います。")
f.para("若者の年末は、音楽も忙しいです。12月30日はレコード大賞、31日は紅白です。初出場の7組には、若者のグループもいます。")
f.para("高校生の冬も、忙しいです。サッカー選手権は12月28日に開幕、花園のラグビーは51チームです。応援する生徒も、たくさんいます。")
f.para("福袋も、若者の話題です。キャラクターの福袋は、予約や抽選のものもあります。値段と中身を、よく見ましょう。")
f.para("お年玉の使い道は、人それぞれです。本を買う人、貯金する人、推しのグッズを買う人。計画を立てて使いましょう。")
f.gloss("相場 valores habituais　目安 referência　忌み数 números a evitar　貯金 poupar　使い道 uso.")
f.para("もらう側も、渡す側も、挨拶が大切です。「ありがとうございます」と言って、両手で受け取りましょう。")
f.para("年末は、若者も忙しいです。音楽、スポーツ、福袋。好きなものを楽しみながら、新しい年を迎えます。")
f.para("お年玉をもらったら、すぐに開けないのが礼儀です。家に帰ってから、家族と一緒に開けましょう。金額を友だちと比べるのは、やめましょう。")
f.para("福袋は、抽選で当たる店もあります。当たらなくても、初売りの買い物は楽しいです。予算を決めて、出かけましょう。")
f.head("若者のことば", 25)
f.para("「推し」は、大好きな人やもののことです。「ぽち袋」は、お年玉を入れる小さい袋です。ことばで、気持ちを表しましょう。")
f.gloss("推し pessoa ou coisa favorita.")
f.end_report()

ix = COLX[3]
words5 = ["お年玉 — 正月にもらうお金",
          "ぽち袋 — お年玉を入れる袋",
          "忌み数 — 避ける数字"]
sy3 = 200
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in words5) + 32
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "若者のことば", 24, "sans", True, OLIVE)
yy3 += 52
for t in words5:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
nums5 = ["24,039 — 渡す人の予算は平均24,039円",
         "5,000 — 中学生は4,001円から5,000円",
         "10,000 — 高校生は9,001円から10,000円"]
ny3 = sy3 + sh + 26
nh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in nums5) + 32
p.rect(ix, ny3, CW, nh, fill=BOX)
yy3 = ny3 + 16
p.text(ix + 22, yy3 + 26, "若者の数字", 24, "sans", True, OLIVE)
yy3 += 52
for t in nums5:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ry3 = ny3 + nh + 26
ry = ["未年 — 2027年の干支は未です",
      "7組 — 紅白の初出場は7組です",
      "51 — 花園は51チームです"]
rh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in ry) + 32
p.rect(ix, ry3, CW, rh, fill=BOX)
yy3 = ry3 + 16
p.text(ix + 22, yy3 + 26, "年末の話題", 24, "sans", True, OLIVE)
yy3 += 52
for t in ry:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ey3 = ry3 + rh + 26
etvous = "あなたは？お年玉をもらったら、何に使いますか。日本語で2文、書いて、送ってください。"
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("E tu? Se receberes dinheiro de Ano Novo, em que o gastas? Escreve duas frases em japonês e envia-as.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(ix, ey3, CW, eh, fill=BOX)
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, seg_title("あなたは？　Fala de ti"), 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(ix + 22, yy3 + 20, mark_reader("E tu? Se receberes dinheiro de Ano Novo, em que o gastas? Escreve duas frases em japonês e envia-as."), 20, "sans", False, GREY, CW - 44, 1.42)
print("P5 col3 ends", ey3 + eh)

ey = 1580
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, seg_title("練習　Exercícios da página 5"), 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, mark_reader("Respostas na página 8　Os níveis vêm misturados: procura pelo número"), 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P5-ex")
e.head("A　理解", 25)
e.bridge("第5版の文章を読んで、正しい答えを選んでください。")
e.ex("B1", "escolha múltipla", "C", "2027 é o ano da Cabra",
     "2027年の干支は何ですか。 A. 午年　B. 申年　C. 未年", size=19, gap=6)
e.ex("B1", "escolha múltipla", "A", "Primeiros anos: sobretudo 2.001 a 3.000 ienes",
     "小学校低学年のお年玉は、いくらが多いですか。 A. 2,001円から3,000円　B. 9,001円から10,000円　C. 100円", size=19, gap=6)
e.ex("B1", "escolha múltipla", "B", "Orçamento de quem dá: média de 24.039 ienes",
     "渡す人の予算は、平均いくらですか。 A. 5,000円　B. 24,039円　C. 100,000円", size=19, gap=6)
e.ex("B1", "escolha múltipla", "C", "Evitam-se 4.000 e 9.000",
     "避ける人が多い金額は、どれですか。 A. 3,000円　B. 5,000円　C. 4,000円と9,000円", size=19, gap=6)
e.ex("B1", "escolha múltipla", "A", "Pochibukuro é o envelope do dinheiro de Ano Novo",
     "「ぽち袋」とは何ですか。 A. お年玉を入れる袋　B. 福袋の名前　C. 駅伝の帯", size=19, gap=6)
e.head("B　数字", 25)
e.bridge("第5版の数字を入れてください。")
e.ex("B1", "completar", "2027", "2027 é o ano da Cabra",
     "___ 年は、未年です。", instr="completa", size=19, gap=6)
e.ex("B1", "completar", "24,039", "Orçamento médio: 24.039 ienes",
     "渡す人の予算は、平均 ___ 円でした。", instr="completa", size=19, gap=6)
e.ex("B1", "completar", "3,000", "Primeiros anos: 2.001 a 3.000 ienes",
     "小学校低学年は、2,001円から ___ 円が多いです。", instr="completa", size=19, gap=6)
e.ex("B1", "completar", "10,000", "Alunos do secundário: 9.001 a 10.000 ienes",
     "高校生は、9,001円から ___ 円が多いです。", instr="completa", size=19, gap=6)
e.ex("B1", "completar", "7", "7 grupos estreiam-se no Kōhaku",
     "紅白の初出場は ___ 組です。", instr="completa", size=19, gap=6)
e.head("C　正しい・正しくない", 25)
e.bridge("正しければ○、正しくなければ×を書いてください。")
e.ex("B1", "verdadeiro ou falso", "○", "O dinheiro entrega-se dentro do pochibukuro",
     "お年玉は、ぽち袋に入れて渡します。", instr="verdadeiro ou falso", size=19, gap=6)
e.ex("B1", "verdadeiro ou falso", "×", "2027 é o ano da Cabra, não do Cavalo",
     "2027年は、午年です。", instr="verdadeiro ou falso", size=19, gap=6)
e.ex("B1", "verdadeiro ou falso", "×", "Os números a evitar são o 4 e o 9",
     "忌み数は、3と5です。", instr="verdadeiro ou falso", size=19, gap=6)
e.ex("B1", "verdadeiro ou falso", "○", "O futebol escolar abre a 28 de dezembro",
     "サッカー選手権は、12月28日に開幕します。", instr="verdadeiro ou falso", size=19, gap=6)
e.head("D　文を完成しましょう", 25)
e.bridge("第5版の文を完成してください。")
e.ex("B1", "completar", "お年玉", "Dinheiro que as crianças recebem no Ano Novo: otoshidama",
     "正月に子どもがもらうお金を「___」と言います。", instr="completa", size=19, gap=6)
e.ex("B1", "completar", "未", "2027 é o ano da Cabra",
     "2027年は「___」年です。", instr="completa", size=19, gap=6)
e.ex("B1", "completar", "推し", "Pessoa ou coisa favorita: «oshi»",
     "大好きな人やものを「___」と言います。", instr="completa", size=19, gap=6)
e.ex("B1", "completar", "忌み数", "Números que se evitam: imikazu",
     "避ける数字を「___」と言います。", instr="completa", size=19, gap=6)
e.head("E　もう一度読もう", 25)
e.para("お年玉の予算は平均 24,039円、2027年は未年です。数字とことばを、もう一度読みましょう。", 20.5)
e.end_report()
p.foot(5)
p.save(f"{OUT}/p5-wakamono.svg")
print("P5 saved, exercises so far:", len(REG))

# ================= P6　深読み (B2) =================
CURPAGE[0] = 6
p = BSPage4()
p.band("深読み　ふかよみ", "Lucerna", "レベル B2　旅行の予測と寄附　Previsão de viagens e donativos")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1400, tag="P6-feature")
f.title("年末年始の旅行、人は減り費用は最高", 37)
f.byline("Lucerna編集部　読むレベル：B2")
f.para("JTBは12月3日に、年末年始の旅行の予測を発表しました。12月20日から1月5日まで、旅行者は延べ3,889万人、前の年より98.1％です。人は少し減ります。")
f.para("でも、お金は増えます。総旅行消費額は2兆13億円、前の年より101.9％です。国内旅行は3,808万人、平均の費用は45,000円で、2000年以降で一番高いです。")
f.para("海外旅行は81万人、平均の費用は355,000円です。こちらも、2000年以降で一番高いです。予測は、11月9日から11日のアンケートです。")
f.para("数字を読むときは、「予測」か「実績」かを見ましょう。この数字は、まだ起きていない旅行の予測です。実績ではありません。")
f.para("ふるさと納税も、年末の話題です。2026年分は、12月31日までに寄附と決済を終えた分が対象です。申込の日ではなく、決済が終わった日で決まります。")
f.para("ワンストップ特例の申請書は、1月10日必着です。2025年10月から、ポータルサイトのポイント付与は禁止されています。選ぶ理由が、変わりました。")
f.para("年中行事の数字もあります。博報堂の調査では、大掃除をした人は1998年の68.5％から、2026年は49.5％に減りました。首都圏と阪神圏、20歳から69歳の調査です。")
f.para("おせちを食べる人は61.7％、年越しそばは69.9％、初詣は64.7％でした。過去1年の実施割合です。支度は、少しずつ小さくなっています。")
f.para("旅行も、行事も、数字で見ると変化が分かります。比べる年と、調査の対象を、よく見ましょう。")
f.para("年末の手続きは、期限が多いです。ふるさと納税は12月31日、申請書は1月10日必着。カレンダーに書きましょう。")
f.para("9連休の並びも、旅行の理由です。12月28日に休める人は、長く旅行できます。帰省と旅行を、一緒にする人もいます。")
f.para("ふるさと納税の返礼品は、食べ物や品物です。ポイントで選ぶ方法は、2025年10月から使えません。")
f.gloss("予測 previsão　実績 resultado real　寄附 donativo　決済 pagamento　割合 proporção.")
f.end_report()

ix = COLX[3]
facts6 = ["3,889万 — 旅行者は延べ3,889万人です",
          "2兆13億 — 消費額は2兆13億円です",
          "45,000 — 国内の平均費用は45,000円です",
          "355,000 — 海外の平均費用は355,000円です"]
sy3 = 200
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in facts6) + 32
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "今週の数字", 24, "sans", True, OLIVE)
yy3 += 52
for t in facts6:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
words6 = ["予測 — 先の見込み",
          "実績 — 実際に起きた結果",
          "寄附 — お金を贈ること"]
wy3 = sy3 + sh + 26
wh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in words6) + 32
p.rect(ix, wy3, CW, wh, fill=BOX)
yy3 = wy3 + 16
p.text(ix + 22, yy3 + 26, "数字のことば", 24, "sans", True, OLIVE)
yy3 += 52
for t in words6:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
print("P6 col3 ends", wy3 + wh)

chy = 1440
p.text(MX, chy + 26, seg_title("グラフを読もう　Lê o gráfico"), 26, "sans", True, OLIVE)
p.text(RIGHT, chy + 26, seg_title("年中行事をした人の割合　Proporção de quem fez cada tradição de Ano Novo"), 21, "sans", True, OLIVE, anchor="end")
p.hline(MX, RIGHT, chy + 40, OLIVE, 2)
p.text(MX, chy + 78, "2026年、年中行事をした人は何％ですか", 22, "serif", True, INK)
chart = [("年越しそば", 69.9), ("初詣", 64.7), ("おせち", 61.7), ("大掃除", 49.5), ("正月飾り", 39.9)]
byy = chy + 100
for name, val in chart:
    p.text(MX, byy + 26, name, 22, "serif", False, INK)
    p.rect(MX + 180, byy, val * 14, 28, fill=OLIVE)
    p.text(MX + 180 + val * 14 + 16, byy + 26, f"{val}％", 22, "sans", True, INK)
    byy += 44
p.para(MX, byy + 22, "このグラフは、過去1年に年中行事をした人の割合です。年越しそばは 69.9％、大掃除は 49.5％でした。首都圏と阪神圏、20歳から69歳の調査です。（博報堂生活総合研究所、11月16日公開）", 19.5, "serif", False, GREY, RIGHT - MX, 1.4)

ey = 1900
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, seg_title("練習　Exercícios da página 6"), 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, mark_reader("Respostas na página 8　Os níveis vêm misturados: procura pelo número"), 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P6-ex")
e.head("A　理解", 25)
e.bridge("第6版の文章を読んで、正しい答えを選んでください。")
e.ex("B2", "escolha múltipla", "B", "Viajantes do fim de ano: 38,89 milhões (previsão)",
     "年末年始の旅行者は、延べ何万人ですか。 A. 3,808万人　B. 3,889万人　C. 81万人", size=19, gap=6)
e.ex("B2", "escolha múltipla", "C", "Viagens internas: custo médio de 45.000 ienes",
     "国内旅行の平均の費用はいくらですか。 A. 355,000円　B. 24,039円　C. 45,000円", size=19, gap=6)
e.ex("B2", "escolha múltipla", "A", "Os números da JTB são uma previsão, não resultados",
     "JTBの数字は、何ですか。 A. 予測　B. 実績　C. 投票", size=19, gap=6)
e.ex("B2", "escolha múltipla", "B", "Furusato: conta o dia em que o pagamento fica concluído",
     "ふるさと納税は、何の日で決まりますか。 A. 申込の日　B. 決済が終わった日　C. 1月10日", size=19, gap=6)
e.ex("B2", "escolha múltipla", "C", "Limpeza geral em 2026: 49,5%",
     "大掃除をした人は、2026年に何％ですか。 A. 68.5％　B. 69.9％　C. 49.5％", size=19, gap=6)
e.head("B　グラフ", 25)
e.bridge("年中行事のグラフを見て答えてください。")
e.ex("B2", "completar", "69.9", "Toshikoshi-soba: 69,9%",
     "年越しそばは ___ ％でした。", instr="completa", size=19, gap=6)
e.ex("B2", "completar", "64.7", "Hatsumōde: 64,7%",
     "初詣は ___ ％でした。", instr="completa", size=19, gap=6)
e.ex("B2", "completar", "61.7", "Osechi: 61,7%",
     "おせちを食べる人は ___ ％でした。", instr="completa", size=19, gap=6)
e.ex("B2", "completar", "49.5", "Limpeza geral: 49,5%",
     "大掃除をした人は ___ ％でした。", instr="completa", size=19, gap=6)
e.ex("B2", "completar", "39.9", "Decorações de Ano Novo: 39,9%",
     "正月飾りは ___ ％でした。", instr="completa", size=19, gap=6)
e.ex("B2", "completar", "68.5", "Limpeza geral em 1998: 68,5%",
     "大掃除は、1998年に ___ ％でした。", instr="completa", size=19, gap=6)
e.head("C　数字と事実", 25)
e.bridge("第6版の数字を入れてください。")
e.ex("B2", "completar", "3,808", "Viagens internas: 38,08 milhões",
     "国内旅行は ___ 万人です。", instr="completa", size=19, gap=6)
e.ex("B2", "completar", "81", "Viagens ao estrangeiro: 810 mil",
     "海外旅行は ___ 万人です。", instr="completa", size=19, gap=6)
e.ex("B2", "completar", "31", "Furusato até 31 de dezembro",
     "ふるさと納税は、12月 ___ 日までです。", instr="completa", size=19, gap=6)
e.ex("B2", "completar", "10", "O pedido tem de chegar até 10 de janeiro",
     "申請書は、1月 ___ 日必着です。", instr="completa", size=19, gap=6)
e.head("D　正しい・正しくない", 25)
e.bridge("正しければ○、正しくなければ×を書いてください。")
e.ex("B2", "verdadeiro ou falso", "○", "Menos viajantes, custos mais altos (previsão)",
     "旅行者は少し減り、お金は増える予測です。", instr="verdadeiro ou falso", size=19, gap=6)
e.ex("B2", "verdadeiro ou falso", "×", "Os números da JTB são uma previsão, não resultados",
     "JTBの数字は、実績です。", instr="verdadeiro ou falso", size=19, gap=6)
e.ex("B2", "verdadeiro ou falso", "×", "Menos gente faz a limpeza geral",
     "大掃除をした人は、増えました。", instr="verdadeiro ou falso", size=19, gap=6)
e.end_report()
p.foot(6)
p.save(f"{OUT}/p6-fukayomi.svg")
print("P6 saved, exercises so far:", len(REG))
