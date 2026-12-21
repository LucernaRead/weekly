# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P7　ことば (A2/B1/B2) =================
CURPAGE[0] = 7
p = BSPage4()
p.band("ことば　Lingua", "Lucerna", "言語フォーカス　三つのレベル、三つのテーマ　Tre livelli, tre temi")

a = Flow(p, [(COLX[0], CW)], 200, 1560, tag="P7-a2")
a.head("A2　正月のことば", 24)
a.para("正月のことばを覚えましょう。『大みそか』は、一年の最後の日です。『初詣』は、新年に初めて神社や寺へ行くことです。『お年玉』は、正月に子どもがもらうお金です。", 21.5)
a.para("大みそかは12月31日、元日は1月1日です。初詣は、三が日に行きます。", 21.5)
a.bridge("大みそか il 31 dicembre　初詣 prima visita　お年玉 i soldi di Capodanno")
a.ex("A2", "scelta multipla", "A", "大みそか＝l’ultimo giorno dell’anno",
     "『大みそか』とは？ A. 一年の最後の日　B. 一年の最初の日　C. クリスマスの日", instr="scelta multipla", size=20.5, gap=6)
a.ex("A2", "completamento", "初詣", "la prima visita al santuario: hatsumōde",
     "新年に初めて神社へ行くことを「___」と言います。", instr="Completa", size=20.5, gap=6)
a.ex("A2", "scelta multipla", "A", "il 1º gennaio, Capodanno",
     "元日はいつですか。 A. 1月1日　B. 12月31日　C. 1月4日", instr="scelta multipla", size=20.5, gap=6)
a.ex("A2", "completamento", "お年玉", "i soldi ricevuti dai bambini: otoshidama",
     "正月に子どもがもらうお金を「___」と言います。", instr="Completa", size=20.5, gap=6)
a.end_report()

b = Flow(p, [(COLX[1], CW)], 200, 1560, tag="P7-b1")
b.head("B1　駅伝のことば", 24)
b.para("駅伝は、チームで走る競技です。『たすき』は、選手から選手へ渡す布の帯です。『区間』は、走る区切りです。『シード権』は、次の年の出場権です。", 21.5)
b.para("箱根駅伝は、1月2日と3日です。21チームが、たすきをつないで走ります。", 21.5)
b.ex("B1", "scelta multipla", "C", "たすき＝la fascia dell’ekiden",
     "『たすき』とは？ A. 走る区切り　B. 次の年の出場権　C. 選手へ渡す布の帯", instr="scelta multipla", size=20.5, gap=6)
b.ex("B1", "completamento", "区間", "una tappa di corsa: kukan",
     "駅伝の走る区切りを「___」と言います。", instr="Completa", size=20.5, gap=6)
b.ex("B1", "scelta multipla", "A", "シード権＝il diritto di tornare l’anno dopo",
     "『シード権』とは？ A. 次の年の出場権　B. 布の帯　C. 補欠の選手", instr="scelta multipla", size=20.5, gap=6)
b.ex("B1", "completamento", "駅伝", "una corsa a squadre: ekiden",
     "チームで走る競技を「___」と言います。", instr="Completa", size=20.5, gap=6)
b.end_report()

c = Flow(p, [(COLX[2], CW)], 200, 1560, tag="P7-b2")
c.head("B2　数字と寄附のことば", 24)
c.para("『予測』は、先の見込みです。『実績』は、実際に起きた結果です。『寄附』は、お金を贈ることです。", 21.5)
c.para("JTBの旅行の数字は、予測です。ふるさと納税は、12月31日までに寄附と決済を終えます。", 21.5)
c.bridge("予測 una previsione　実績 un risultato reale　寄附 una donazione")
c.ex("B2", "scelta multipla", "B", "予測＝una stima per il futuro",
     "『予測』とは？ A. 実際に起きた結果　B. 先の見込み　C. お金を贈ること", instr="scelta multipla", size=20.5, gap=6)
c.ex("B2", "completamento", "実績", "un risultato reale: jisseki",
     "実際に起きた結果を「___」と言います。", instr="Completa", size=20.5, gap=6)
c.ex("B2", "scelta multipla", "C", "寄附＝donare soldi",
     "『寄附』とは？ A. 先の見込み　B. 実際に起きた結果　C. お金を贈ること", instr="scelta multipla", size=20.5, gap=6)
c.ex("B2", "completamento", "31", "furusato nōzei fino al 31 dicembre",
     "ふるさと納税は、12月 ___ 日までです。", instr="Completa", size=20.5, gap=6)
c.end_report()

bx = COLX[3]
errs = [
    ("「申請書を1月10日まで出します」", "→ 期限は『までに』：『1月10日までに出します』。", "Per un limite si usa 「までに」。"),
    ("「元日は祝日だです」", "→ 『だ』はいりません：『祝日です』。", "「だ」 e 「です」 non vanno insieme."),
    ("「鐘の音が大きいです、きれいです」", "→ い形容詞は『て』形にします：『大きくて、きれいです』。", "Gli aggettivi in -i si collegano con la forma in 「て」。"),
    ("「寒いです、初詣に行きます」", "→ 理由は『ので』でつなぎます：『寒いので、温かい服で行きます』。", "Per la causa si collega con 「ので」。"),
]
eh = 74 + sum(72 + len(wrap(r[0], "serif", True, 21.5, CW - 44)) * 29.24 + len(wrap(r[1], "serif", False, 20.5, CW - 44)) * 27.88 + len(wrap(r[2], "sans", False, 19.5, CW - 44)) * 26.52 for r in errs)
p.rect(bx, 200, CW, eh, fill=BOX)
yy3 = 216
p.text(bx + 22, yy3 + 26, seg_title("まちがい診療所　Errori da evitare"), 23, "sans", True, OLIVE)
yy3 += 54
for wrong, right, cn in errs:
    yy3 = p.para(bx + 22, yy3 + 21, wrong, 21.5, "serif", True, OLIVE, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 21, right, 20.5, "serif", False, INK, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 20, mark_reader(cn), 19.5, "sans", False, GREY, CW - 44, 1.36) + 10
wy = 200 + eh + 12
wt = "『〜までに〜てください』 — 申請書は1月10日までに出してください。"
wcn = "Schema: per favore fai … entro …"
wh = 62 + len(wrap(wt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap(wcn, "sans", False, 20, CW - 44)) * 29 + 28
p.rect(bx, wy, CW, wh, fill=BOX)
yy3 = wy + 16
p.text(bx + 22, yy3 + 26, seg_title("今週のフレーム　Modello di frase"), 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, wt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, mark_reader(wcn), 20, "sans", False, GREY, CW - 44, 1.42)
ly = wy + wh + 12
lt = "「こんにちは。私は高校生です。私の今年の漢字は、「走」です。1月2日、家族と箱根駅伝を見ます。」— 読者の手紙の例"
ld = "※この手紙は編集部の例です。本当の読者の手紙と前号の作文の優秀作は、届きませんでした。VOL.11に載せます。テーマは、『私の今年の漢字』のままです。"
lcn = "Lettera di esempio della redazione, non è una lettera vera; la migliore scrittura del numero scorso non è arrivata, uscirà nel VOL.11. Tema invariato: «Il mio kanji dell’anno»."
lh = 62 + len(wrap(lt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap(ld, "serif", False, 20.5, CW - 44)) * 29 + 12 + len(wrap(lcn, "sans", False, 20, CW - 44)) * 29 + 26 + 16
p.rect(bx, ly, CW, lh, fill=BOX)
yy3 = ly + 16
p.text(bx + 22, yy3 + 26, seg_title("読者の手紙　Lettere dei lettori"), 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, lt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
yy3 = p.para(bx + 22, yy3 + 20, ld, 20.5, "serif", False, GREY, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, mark_reader(lcn), 20, "sans", False, GREY, CW - 44, 1.42)
col3_end = ly + lh
print("P7 col3 ends", col3_end)

kb_x, kb_w = MX, COLX[2] + CW - MX
kb_y, kb_h = 1180, 230
p.rect(kb_x, kb_y, kb_w, kb_h, fill=BOX)
p.text(kb_x + 22, kb_y + 42, "「未」は、ひつじの年", 26, "sans", True, OLIVE)
p.para(kb_x + 22, kb_y + 82, "2027年は、未年です。読み方は「ひつじ」です。お年玉のぽち袋に、ひつじの絵を選ぶ人もいます。自分の今年の漢字を、一字選んでみましょう。作文は 8面です。", 21.5, "serif", False, INK, kb_w - 44, 1.42)
print("P7 kanji box ends", kb_y + kb_h)

fy = max(1712, col3_end + 44)
p.hline(MX, RIGHT, fy - 14, OLIVE, 2)
p.text(MX, fy + 24, seg_title("今週のフレーズ　Frasi della settimana (parola per parola, da questo numero)"), 27, "sans", True, OLIVE)
quotes = [
    ("「箱根駅伝の往路は、1月2日に行われます。」", "L’andata dell’ekiden di Hakone si corre il 2 gennaio.", "pagina 1"),
    ("「大みそか、12月31日（木よう日）の夜は、紅白歌合戦です。」", "La sera del 31 dicembre c’è il Kōhaku.", "pagina 1"),
    ("「初日の出は、東京で1月1日の朝6時50分ごろです。」", "A Tokyo la prima alba è verso le 6.50 del 1º gennaio.", "pagina 2"),
    ("「鐘は108回撞きます。」", "La campana suona 108 volte.", "pagina 3"),
    ("「第103回箱根駅伝は、1月2日（土よう日）と3日（日よう日）に行われます。」", "Il 103º ekiden di Hakone si corre il 2 e 3 gennaio.", "pagina 4"),
    ("「2027年は、未年です。」", "Il 2027 è l’anno della Pecora.", "pagina 5"),
    ("「JTBは12月3日に、年末年始の旅行の予測を発表しました。」", "JTB ha pubblicato il 3 dicembre le previsioni di viaggio di fine anno.", "pagina 6"),
    ("「駅伝は、チームで走る競技です。」", "L’ekiden è una corsa a squadre.", "pagina 7"),
]
colw = (RIGHT - MX - GUT) // 2
for i, (q, cn, pg) in enumerate(quotes):
    cx = MX + (i // 4) * (colw + GUT)
    cyq = fy + 66 + (i % 4) * 118
    yyq = p.para(cx, cyq + 21, q, 21.5, "serif", False, INK, colw, 1.38)
    p.para(cx, yyq + 20, mark_reader(cn + " (" + pg + ")"), 19.5, "sans", False, GREY, colw, 1.35)

py = fy + 66 + 4 * 118 + 18
p.rect(MX, py, RIGHT - MX, 160, fill=CLOTH)
p.text(MX + 28, py + 44, seg_title("来週　La settimana prossima (VOL.11)"), 24, "sans", True, ONCLOTH)
p.para(MX + 28, py + 84, "仕事始め（1月4日）、花園の決勝（1月7日）、大学ラグビー決勝（1月10日）、高校サッカー決勝（1月11日）をお知らせします。読者の手紙と第8版の作文の優秀作も載せます。お楽しみに！", 21, "serif", False, ONCLOTH, RIGHT - MX - 56, 1.36)
print("P7 teaser ends", py + 160)
p.foot(7)
p.save(f"{OUT}/p7-kotoba.svg")
print("P7 saved, exercises so far:", len(REG))
