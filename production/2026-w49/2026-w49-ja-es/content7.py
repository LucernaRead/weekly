# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P7　ことば (A2/B1/B2) =================
CURPAGE[0] = 7
p = BSPage4()
p.band("ことば　Lengua", "Lucerna", "言語フォーカス　三つのレベル、三つのテーマ　Tres niveles, tres temas")

# ---- A2 column ----
a = Flow(p, [(COLX[0], CW)], 200, 1560, tag="P7-a2")
a.head("A2　冬のボーナスのことば", 24)
a.para("冬のボーナスのことばを覚えましょう。『ボーナス』は、会社からもらう特別なお金です。『支給日』は、お金をもらう日です。『見頃』は、紅葉がいちばん美しい時です。", 21.5)
a.para("『イルミネーション』は、街の明かりの飾りです。12月になると、イルミネーションが始まります。", 21.5)
a.bridge("ボーナス el bonus　支給日 el día de cobro　見頃 la mejor época")
a.ex("A2", "opción múltiple", "B", "El bonus es un dinero especial de la empresa",
     "『ボーナス』の意味は？ A. 毎月の給料　B. 会社からもらう特別なお金　C. 税金", instr="opción múltiple", size=20.5, gap=10)
a.ex("A2", "completa", "特別な", "El bonus es un dinero especial de la empresa",
     "ボーナスは、会社からもらう ___ お金です。", instr="completa", size=20.5, gap=10)
a.ex("A2", "opción múltiple", "A", "Día de cobro = el día en que se cobra",
     "『支給日』とは？ A. お金をもらう日　B. お金を払う日　C. 休みの日", instr="opción múltiple", size=20.5, gap=10)
a.ex("A2", "completa", "10", "Bonus de funcionarios el 10 de diciembre",
     "公務員のボーナスは、12月 ___ 日に支給されます。", instr="completa", size=20.5, gap=10)
a.end_report()

# ---- B1 column ----
b = Flow(p, [(COLX[1], CW)], 200, 1560, tag="P7-b1")
b.head("B1　流行語のことば", 24)
b.para("流行語のことばを覚えましょう。『ノミネート』は、候補に選ばれることです。30語がノミネートされました。『ちいかわ』は、大ヒットした漫画の名前です。『モナキ』は、歌のグループの名前です。", 21.5)
b.para("『好きすぎて滅！』は、M!LKの楽曲の名前です。『ホビ垢』や『フレネミー』は、若者のことばです。トップテンは、12月1日に発表されました。大賞は「りくりゅう」です。", 21.5)
b.bridge("ノミネート nominado　ちいかわ Chiikawa　モナキ grupo vocal")
b.ex("B1", "opción múltiple", "C", "ノミネート = ser nominado",
     "『ノミネート』とは？ A. 優勝　B. 買う　C. 候補に選ばれること", instr="opción múltiple", size=20.5, gap=10)
b.ex("B1", "completa", "ちいかわ", "El manga de gran éxito se llama Chiikawa",
     "大ヒットした漫画の名前は「___」です。", instr="completa", size=20.5, gap=10)
b.ex("B1", "opción múltiple", "A", "MONA-KI es un grupo vocal",
     "『モナキ』とは？ A. 歌のグループ　B. 相撲の技　C. お酒の名前", instr="opción múltiple", size=20.5, gap=10)
b.ex("B1", "completa", "30", "Se nominaron 30 palabras",
     "ノミネートは ___ 語です。", instr="completa", size=20.5, gap=10)
b.end_report()

# ---- B2 column ----
c = Flow(p, [(COLX[2], CW)], 200, 1560, tag="P7-b2")
c.head("B2　秋春制のことば", 24)
c.para("秋春制のことばを練習しましょう。『秋春制』は、秋に始まって春に終わる制度です。『冬休み』は、冬の休みです。J1は、12月19日から冬休みです。", 21.5)
c.para("『勝ち点』は、勝った時にもらう点です。FC東京は、15節が終わった後に36点です。『最終節』は、シーズンの最後の試合です。12月6日は、最終節ではありません。", 21.5)
c.bridge("秋春制 el sistema otoño-primavera　勝ち点 los puntos　最終節 la última jornada")
c.ex("B2", "opción múltiple", "A", "Sistema otoño-primavera = temporada de otoño a primavera",
     "『秋春制』の意味は？ A. 秋に始まり春に終わる制度　B. 春に始まり秋に終わる制度　C. 夏だけの制度", instr="opción múltiple", size=20.5, gap=10)
c.ex("B2", "opción múltiple", "A", "Puntos = lo que se gana por vencer",
     "『勝ち点』とは？ A. 勝った時にもらう点　B. 負けた時にもらう点　C. 引き分けの点", instr="opción múltiple", size=20.5, gap=10)
c.ex("B2", "completa", "36", "Tras 15 jornadas: FC Tokio 36 puntos",
     "FC東京は、15節が終わった後に ___ 点です。", instr="completa", size=20.5, gap=10)
c.ex("B2", "completa", "6", "La temporada termina el 7 de junio de 2027",
     "J1のシーズンは、2027年 ___ 月7日に終わります。", instr="completa", size=20.5, gap=10)
c.end_report()

# ---- col 3: error clinic + frame + letters ----
bx = COLX[3]
errs = [
    ("「昨日、友達と映画を見ます」", "→ 『昨日』があるので過去形：『映画を見ました』。", "Con 「昨日」 se usa el pasado."),
    ("「12月に東京に行きますです」", "→ 『行きます』で終わります：『12月に東京に行きます』。", "Después de «ます» no se añade «です»."),
    ("「図書館に本を読みます」", "→ 読む場所は『で』：『図書館で本を読みます』。", "Para el lugar donde se lee se usa «で»."),
    ("「英語が話すことができます」", "→ 『英語を話すことができます』。", "El objeto de 「話す」 lleva 「を」."),
]
eh = 74 + sum(72 + len(wrap(r[0], "serif", True, 21.5, CW - 44)) * 29.24 + len(wrap(r[1], "serif", False, 20.5, CW - 44)) * 27.88 + len(wrap(r[2], "sans", False, 19.5, CW - 44)) * 26.52 for r in errs)
p.rect(bx, 200, CW, eh, fill=BOX)
yy3 = 216
p.text(bx + 22, yy3 + 26, "まちがい診療所　Clínica de errores", 23, "sans", True, OLIVE)
yy3 += 54
for wrong, right, cn in errs:
    yy3 = p.para(bx + 22, yy3 + 21, wrong, 21.5, "serif", True, OLIVE, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 21, right, 20.5, "serif", False, INK, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 20, cn, 19.5, "sans", False, GREY, CW - 44, 1.36) + 10
wy = 200 + eh + 12
wt = "『〜は、〜に発表されます』 — 流行語のトップテンは、12月1日に発表されます。M-1の決勝進出者は、12月3日に決まります。"
wcn = "Estructura: …… se anuncia en ……. "
wh = 62 + len(wrap(wt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap(wcn, "sans", False, 20, CW - 44)) * 29 + 28
p.rect(bx, wy, CW, wh, fill=BOX)
yy3 = wy + 16
p.text(bx + 22, yy3 + 26, "今週のフレーム　Estructura de la semana", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, wt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, wcn, 20, "sans", False, GREY, CW - 44, 1.42)
ly = wy + wh + 12
lt = "「こんにちは。私は中学生です。私の12月の楽しみは、歌とスポーツです。2日には、FNS歌謡祭を見ます。6日には、家族と大阪の紅葉を見に行きます。」— 読者の手紙の例"
ld = "※この手紙は編集部の例です。本当の読者の手紙と第8版の作文の優秀作（VOL.5の『私の11月の3連休』）は、締め切りまでに届きませんでした。VOL.7に載せます。"
lcn = "Carta de ejemplo de la redacción, no es una carta real. Hasta el cierre no llegaron cartas reales ni los mejores ensayos; ambos aparecerán en el VOL.7."
lh = 62 + len(wrap(lt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap(ld, "serif", False, 20.5, CW - 44)) * 29 + 12 + len(wrap(lcn, "sans", False, 20, CW - 44)) * 29 + 26 + 16
p.rect(bx, ly, CW, lh, fill=BOX)
yy3 = ly + 16
p.text(bx + 22, yy3 + 26, "読者の手紙　Rincón de lectores", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, lt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
yy3 = p.para(bx + 22, yy3 + 20, ld, 20.5, "serif", False, GREY, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, lcn, 20, "sans", False, GREY, CW - 44, 1.42)
col3_end = ly + lh
print("P7 col3 ends", col3_end)

# ---- sumo image (spans cols 0-2, in the slack below the language columns) ----
image(p, "sumo-kuniyoshi.jpg", MX, 1180, COLX[2] + CW - MX, 220)
caption(p, MX, 1400, COLX[2] + CW - MX,
        "歌川国芳の浮世絵。相撲の力士です。江戸時代の絵です。",
        "Utagawa Kuniyoshi — dominio público (Wikimedia Commons)")

# ---- phrases of the week (verbatim from this issue) ----
fy = max(1712, col3_end + 44)
p.hline(MX, RIGHT, fy - 14, OLIVE, 2)
p.text(MX, fy + 24, "今週のフレーズ　Frases de la semana (textuales de este número)", 27, "sans", True, OLIVE)
quotes = [
    ("「1日（火よう日）は、流行語の発表の日です。」", "El martes 1 de diciembre es el día del anuncio de las palabras de moda.", "pág. 1"),
    ("「大の里は、13勝2敗で優勝しました。」", "Ōnosato se llevó el título con 13–2.", "pág. 1"),
    ("「冬のボーナスは、12月に支給されます。」", "El bonus de invierno se paga en diciembre.", "pág. 2"),
    ("「FNS歌謡祭は、2日（水よう日）です。」", "El FNS Kayōsai es el miércoles 2 de diciembre.", "pág. 3"),
    ("「M-1の準決勝は、3日（木よう日）です。」", "La semifinal del M-1 es el jueves 3 de diciembre.", "pág. 5"),
    ("「Jリーグは、秋春制になりました。」", "La J. League cambió al sistema otoño-primavera.", "pág. 6"),
    ("「紅葉の見頃は、大阪へ移っています。」", "La mejor época de las hojas avanza hacia Osaka.", "pág. 1"),
    ("「12月は、イルミネーションの季節です。」", "Diciembre es la temporada de las luces.", "pág. 3"),
]
colw = (RIGHT - MX - GUT) // 2
for i, (q, cn, pg) in enumerate(quotes):
    cx = MX + (i // 4) * (colw + GUT)
    cyq = fy + 66 + (i % 4) * 124
    yyq = p.para(cx, cyq + 21, q, 21.5, "serif", False, INK, colw, 1.38)
    p.para(cx, yyq + 20, cn + " (" + pg + ")", 19.5, "sans", False, GREY, colw, 1.35)

# ---- next week ----
py = fy + 66 + 4 * 124 + 18
p.rect(MX, py, RIGHT - MX, 160, fill=CLOTH)
p.text(MX + 28, py + 44, "来週　La próxima semana (VOL.7)", 24, "sans", True, ONCLOTH)
p.para(MX + 28, py + 84, "京都の紅葉の見頃（12月14日ごろ）と天皇杯16強（12月9日）の結果をお知らせします。読者の手紙と第8版の作文の優秀作も載せます。お楽しみに！", 21, "serif", False, ONCLOTH, RIGHT - MX - 56, 1.36)
print("P7 teaser ends", py + 160)
p.foot(7)
p.save(f"{OUT}/p7-kotoba.svg")
print("P7 saved, exercises so far:", len(REG))
