# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P7　ことば (A2/B1/B2) =================
CURPAGE[0] = 7
p = BSPage4()
p.band("ことば　Língua", "Lucerna", "言語フォーカス　三つのレベル、三つのテーマ　Três níveis, três temas")

# ---- A2 column ----
a = Flow(p, [(COLX[0], CW)], 200, 1560, tag="P7-a2")
a.head("A2　勤労感謝のことば", 24)
a.para("勤労感謝の日のことばを覚えましょう。『勤労感謝の日』は、働く人にありがとうと言う日です。『3連休』は、土・日・祝日の3日の休みです。『新嘗祭』は、秋の収穫を祝う祭りです。", 21.5)
a.para("『感謝祭』は、アメリカの11月の祝日です。『ブラックフライデー』は、感謝祭の次の日の大セールです。", 21.5)
a.bridge("勤労感謝 Dia de Ação de Graças pelo Trabalho　3連休 fim de semana prolongado　新嘗祭 Niinamesai")
a.ex("A2", "escolha múltipla", "B", "Dia para agradecer a quem trabalha",
     "『勤労感謝の日』の意味は？ A. 夏祭りの名前　B. 働く人にありがとうと言う日　C. 新しい年の名前", instr="escolha múltipla", size=20.5, gap=10)
a.ex("A2", "completar", "3", "O fim de semana prolongado dura três dias",
     "3連休は、___ 日の休みです。", instr="completar", size=20.5, gap=10)
a.ex("A2", "escolha múltipla", "C", "Niinamesai = a festa da colheita de outono",
     "『新嘗祭』とは？ A. 春の祭り　B. 海の祭り　C. 秋の収穫を祝う祭り", instr="escolha múltipla", size=20.5, gap=10)
a.ex("A2", "completar", "23", "Dia de Ação de Graças pelo Trabalho: 23 de novembro",
     "勤労感謝の日は11月 ___ 日です。", instr="completar", size=20.5, gap=10)
a.end_report()

# ---- B1 column ----
b = Flow(p, [(COLX[1], CW)], 200, 1560, tag="P7-b1")
b.head("B1　流行語のことば", 24)
b.para("流行語のことばを覚えましょう。『青切符』は、自転車の交通反則切符です。『りくりゅう』は、フィギュアスケートのペアです。『ちいかわ』は、大ヒットした漫画の名前です。", 21.5)
b.para("『好きすぎて滅！』は、M!LKの楽曲の名前です。『ノミネート』は、候補に選ばれることです。30語がノミネートされました。", 21.5)
b.bridge("青切符 multa de bicicleta　りくりゅう dupla de patinagem　ちいかわ Chiikawa")
b.bridge("ノミネート nomeação")
b.ex("B1", "escolha múltipla", "B", "rikuryuu é uma dupla de patinagem artística",
     "『りくりゅう』の意味は？ A. シールの名前　B. フィギュアスケートのペア　C. お酒の名前", instr="escolha múltipla", size=20.5, gap=10)
b.ex("B1", "completar", "ちいかわ", "O manga de sucesso chama-se Chiikawa",
     "大ヒットした漫画の名前は「___」です。", instr="completar", size=20.5, gap=10)
b.ex("B1", "escolha múltipla", "C", "ノミネート = ser nomeado",
     "ノミネートとは？ A. 優勝　B. 買う　C. 候補に選ばれること", instr="escolha múltipla", size=20.5, gap=10)
b.ex("B1", "completar", "30", "Foram nomeadas 30 palavras",
     "ノミネートは ___ 語です。", instr="completar", size=20.5, gap=10)
b.end_report()

# ---- B2 column ----
c = Flow(p, [(COLX[2], CW)], 200, 1560, tag="P7-b2")
c.head("B2　相撲の数字", 24)
c.para("数字の読み方を練習しましょう。『8勝1敗』は、8回勝って1回負けたことです。『勝ち越し』は、勝ちが負けより多いことです。熱海富士は、9日目に勝ち越しました。", 21.5)
c.para("『金星』は、前頭の力士が横綱に勝つことです。豊昇龍は、9日目までに5敗しました。『5敗』は、5回負けたことです。", 21.5)
c.bridge("〜勝〜敗 vitórias-derrotas　勝ち越し mais vitórias do que derrotas　金星 kinboshi")
c.ex("B2", "escolha múltipla", "B", "8–1 = 8 vitórias, 1 derrota",
     "『8勝1敗』の意味は？ A. 8回負けて1回勝つ　B. 8回勝って1回負ける　C. 8回引き分ける", instr="escolha múltipla", size=20.5, gap=10)
c.ex("B2", "escolha múltipla", "A", "金星 = um lutador de escalão inferior bate um yokozuna",
     "『金星』は、だれが横綱に勝つことですか。 A. 前頭の力士　B. 大関　C. 横綱", instr="escolha múltipla", size=20.5, gap=10)
c.ex("B2", "completar", "5", "Hōshōryū já tinha perdido cinco combates no dia 9",
     "豊昇龍は9日目までに ___ 敗しました。（4面）", instr="completar", size=20.5, gap=10)
c.ex("B2", "completar", "4", "Após o dia 9, quatro lutadores estão com 8–1",
     "9日目まで、___ 人が8勝1敗です。（4面）", instr="completar", size=20.5, gap=10)
c.end_report()

# ---- col 3: error clinic + frame + letters ----
bx = COLX[3]
errs = [
    ("「昨日、友達と買い物をします」", "→ 『昨日』があるので過去形：『買い物をしました』。", "Com 「昨日」 usa o passado."),
    ("「セールで服を3つ買いましたです」", "→ 『買いました』で終わります：『3つ買いました』。", "Depois de 「ました」 não se acrescenta 「です」."),
    ("「東京に紅葉を見ます」", "→ 見る場所は『で』：『東京で紅葉を見ます』。", "Para o lugar onde se vê algo usa-se 「で」."),
    ("「日本語が話すことができます」", "→ 『日本語を話すことができます』。", "O objeto de 「話す」 leva 「を」."),
]
eh = 74 + sum(72 + len(wrap(r[0], "serif", True, 21.5, CW - 44)) * 29.24 + len(wrap(r[1], "serif", False, 20.5, CW - 44)) * 27.88 + len(wrap(r[2], "sans", False, 19.5, CW - 44)) * 26.52 for r in errs)
p.rect(bx, 200, CW, eh, fill=BOX)
yy3 = 216
p.text(bx + 22, yy3 + 26, "まちがい診療所　Clínica de erros", 23, "sans", True, OLIVE)
yy3 += 54
for wrong, right, cn in errs:
    yy3 = p.para(bx + 22, yy3 + 21, wrong, 21.5, "serif", True, OLIVE, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 21, right, 20.5, "serif", False, INK, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 20, cn, 19.5, "sans", False, GREY, CW - 44, 1.36) + 10
wy = 200 + eh + 12
wt = "『〜に感謝します』 — 働く人に感謝します。仕事をしてくれる人に、ありがとう、と言う言い方です。"
wcn = "Estrutura: agradecer a alguém."
wh = 62 + len(wrap(wt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap(wcn, "sans", False, 20, CW - 44)) * 29 + 28
p.rect(bx, wy, CW, wh, fill=BOX)
yy3 = wy + 16
p.text(bx + 22, yy3 + 26, "今週のフレーム　Estrutura da semana", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, wt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, wcn, 20, "sans", False, GREY, CW - 44, 1.42)
ly = wy + wh + 12
lt = "「こんにちは。私は高校生です。私の11月の1週間は、秋の楽しみが多い1週間です。23日には、家族と紅葉を見に行きます。27日には、ブラックフライデーのセールを見に行きます。29日には、東京のイチョウを見ます。」— 読者の手紙の例"
ld_pt = "Carta de exemplo da redação, não uma carta real. Até ao fecho não chegaram cartas reais nem as melhores redações da página 8; ambas sairão no VOL.6."
lh = 62 + len(wrap(lt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap(ld_pt, "sans", False, 20, CW - 44)) * 29 + 26 + 16
p.rect(bx, ly, CW, lh, fill=BOX)
yy3 = ly + 16
p.text(bx + 22, yy3 + 26, "読者の手紙　Canto dos leitores", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, lt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
yy3 = p.para(bx + 22, yy3 + 20, ld_pt, 20, "sans", False, GREY, CW - 44, 1.42)
col3_end = ly + lh
print("P7 col3 ends", col3_end)

# ---- sumo image (spans cols 0-2, in the slack below the language columns) ----
image(p, "sumo-kuniyoshi.jpg", MX, 1180, COLX[2] + CW - MX, 220)
caption(p, MX, 1400, COLX[2] + CW - MX,
        "歌川国芳の浮世絵。相撲の力士です。江戸時代の絵です。",
        "Utagawa Kuniyoshi — domínio público (Wikimedia Commons)")

# ---- phrases of the week (verbatim from this issue) ----
fy = max(1712, col3_end + 44)
p.hline(MX, RIGHT, fy - 14, OLIVE, 2)
p.text(MX, fy + 24, "今週のフレーズ　Frases da semana (textuais, deste número)", 27, "sans", True, OLIVE)
quotes = [
    ("「23日（月よう日）は、勤労感謝の日です。」", "A segunda-feira, 23 de novembro, é o Dia de Ação de Graças pelo Trabalho.", "p. 1"),
    ("「27日（金よう日）は、ブラックフライデーです。」", "A sexta-feira, 27 de novembro, é a Black Friday.", "p. 1"),
    ("「勤労感謝の日は、働く人にありがとうと言う日です。」", "O Dia de Ação de Graças pelo Trabalho é um dia para agradecer a quem trabalha.", "p. 2"),
    ("「ブラックフライデーは、アメリカの感謝祭の次の日です。」", "A Black Friday é o dia a seguir ao Dia de Ação de Graças.", "p. 3"),
    ("「9日目まで、4人が8勝1敗です。」", "No dia 9, quatro lutadores estão com 8–1.", "p. 4"),
    ("「『青切符』は、自転車の交通反則切符のことです。」", "Um ao-kippu é uma multa por infração de bicicleta.", "p. 5"),
    ("「紅葉の見頃は、東京へ移っています。」", "O auge das folhas está a deslocar-se para Tóquio.", "p. 1"),
    ("「3連休は、21日（土よう日）から23日（月よう日）までです。」", "O fim de semana prolongado vai de sábado, 21, a segunda, 23 de novembro.", "p. 2"),
]
colw = (RIGHT - MX - GUT) // 2
for i, (q, cn, pg) in enumerate(quotes):
    cx = MX + (i // 4) * (colw + GUT)
    cyq = fy + 66 + (i % 4) * 132
    yyq = p.para(cx, cyq + 21, q, 21.5, "serif", False, INK, colw, 1.38)
    p.para(cx, yyq + 20, cn + " (" + pg + ")", 19.5, "sans", False, GREY, colw, 1.35)

# ---- next week ----
py = fy + 66 + 4 * 132 + 18
p.rect(MX, py, RIGHT - MX, 160, fill=CLOTH)
p.text(MX + 28, py + 44, "来週　Na próxima semana (VOL.6)", 24, "sans", True, ONCLOTH)
p.para(MX + 28, py + 84, "流行語のトップテンと大賞の結果をお知らせします。相撲の優勝の結果もお知らせします。紅葉の見頃は、大阪へ移ります。読者の手紙と第8版の作文の優秀作も載せます。お楽しみに！", 21, "serif", False, ONCLOTH, RIGHT - MX - 56, 1.36)
print("P7 teaser ends", py + 160)
p.foot(7)
p.save(f"{OUT}/p7-kotoba.svg")
print("P7 saved, exercises so far:", len(REG))
