# -*- coding: utf-8 -*-
# W48 ES core (VOL.5) — P8: 38 exercises + registry-generated answers. Dash style, as W47.
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P8 · EJERCICIOS Y RESPUESTAS =================
CURPAGE[0] = 8
p = BSPage4()
p.band("EJERCICIOS Y RESPUESTAS　練習と答え", "La Lucerna", "8ページ　La gran prueba de la semana + todas las respuestas")

f = Flow(p, [(COLX[i], CW) for i in range(4)], 180, 1252, tag="P8-ex")
f.head("A　COMPLETA LA CRÓNICA", 22, OLIVE, 5)
f.ex("B1", "穴埋め選択", "A", "las luces brillan＝明かりが輝く",
     "El lunes, las luces de Navidad ___ en Madrid. (A. brillan · B. duermen)", size=15.5, gap=1)
f.ex("B1", "穴埋め選択", "B", "termina la campaña＝選挙戦が終わる",
     "La campaña ___ el viernes 27. (A. empieza · B. termina)", size=15.5, gap=1)
f.ex("B1", "穴埋め選択", "A", "RTVEの討論、22時",
     "El debate de RTVE es a las ___. (A. 22:00 · B. 9:00)", size=15.5, gap=1)
f.ex("B1", "穴埋め選択", "B", "el voto por correo se envía hasta el miércoles 25",
     "El voto por correo se envía hasta el ___. (A. lunes 23 · B. miércoles 25)", size=15.5, gap=1)
f.ex("B1", "穴埋め選択", "A", "la Champions empieza＝チャンピオンズリーグが始まる",
     "La Champions ___ el martes 24. (A. empieza · B. termina)", size=15.5, gap=1)
f.ex("B1", "穴埋め選択", "B", "ブラックフライデーは金曜だ",
     "El Black Friday es el ___. (A. domingo · B. viernes)", size=15.5, gap=1)
f.ex("B1", "穴埋め選択", "A", "el Adviento es tiempo de espera＝待降節は待つ時間だ",
     "El Adviento es el tiempo de ___. (A. la espera · B. el verano)", size=15.5, gap=1)
f.ex("B1", "穴埋め選択", "A", "スペインが投票する29日（日）",
     "El domingo 29, España ___. (A. vota · B. duerme)", size=15.5, gap=1)
f.head("B　PREGUNTAS GENERALES", 22, OLIVE, 5)
f.ex("A2", "選択問題", "A", "選挙戦は11月27日（金）に終わる",
     "La campaña electoral termina el... A. viernes 27 · B. lunes 23 · C. domingo 29", size=15.5, gap=1)
f.ex("A2", "選択問題", "B", "待降節は11月29日（日）に始まる",
     "El Adviento empieza el... A. viernes 27 · B. domingo 29 · C. lunes 23", size=15.5, gap=1)
f.ex("A2", "選択問題", "A", "郵便投票は25日までに送らなければならない",
     "El voto por correo se envía hasta... A. miércoles 25 · B. viernes 27 · C. sábado 28", size=15.5, gap=1)
f.ex("B1", "選択問題", "C", "レアル・マドリー対PSV、火曜21:00",
     "El Real Madrid–PSV es el martes a las... A. 14:00 · B. 18:45 · C. 21:00", size=15.5, gap=1)
f.ex("B1", "選択問題", "B", "ブラックフライデー、11月27日（金）",
     "El Black Friday es el... A. domingo 29 · B. viernes 27 · C. lunes 23", size=15.5, gap=1)
f.ex("B1", "選択問題", "C", "過半数は176議席だ",
     "La mayoría absoluta son... A. 350 escaños · B. 174 escaños · C. 176 escaños", size=15.5, gap=1)
f.ex("B2", "選択問題", "B", "11月24〜28日は世論調査の発表なし",
     "No se publican encuestas del... A. 23 al 25 · B. 24 al 28 · C. 13 al 15", size=15.5, gap=1)
f.ex("B1", "選択問題", "C", "チャンピオンズリーグ第5節、11月24〜25日",
     "La jornada 5 de la Champions es el... A. 20–21 · B. 29–30 · C. 24–25", size=15.5, gap=1)
f.head("C　LEE Y RESPONDE", 22, OLIVE, 5)
f.para("Lucía vive en Sevilla: el domingo 29 vota por la mañana y por la tarde enciende la primera vela de Adviento. Diego vive en Madrid: el viernes 27 compra un libro en el Black Friday y el martes 24 ve el Real Madrid–PSV en el Bernabéu. Los dos leen los programas antes de votar el 29.", 16.5, lh=1.3, split=False)
f.ex("A2", "選択問題", "A", "ルシアは日曜の午前に投票する",
     "¿Quién vota el domingo por la mañana? A. Lucía · B. Diego · C. los dos", size=15.5, gap=1)
f.ex("A2", "選択問題", "B", "ディエゴは金曜に本を一冊買う",
     "El viernes 27, Diego... A. vota · B. compra un libro · C. duerme", size=15.5, gap=1)
f.ex("A2", "選択問題", "A", "2人とも綱領を読んでから投票する",
     "Antes de votar, los dos... A. leen los programas · B. ven «Infamia» · C. viajan a Praga", size=15.5, gap=1)
f.ex("A2", "選択問題", "B", "見出しは二つの都市と一つの日曜をまとめている",
     "El mejor título es... A. «Una tormenta» · B. «Dos ciudades, un domingo» · C. «El Clásico»", size=15.5, gap=1)
f.head("D　CONSTRUYE FRASES", 22, OLIVE, 5)
f.ex("A2", "文を作る", "El domingo votamos en España.", "時間が先、動詞は2番目",
     "el domingo / votamos / en España → ___", instr="文を作る", size=15.5, gap=1)
f.ex("A2", "文を作る", "El martes vemos la Champions.", "時間が先",
     "el martes / vemos / la Champions → ___", instr="文を作る", size=15.5, gap=1)
f.ex("B1", "文を作る", "El viernes compramos con cabeza.", "主語＋動詞＋様態",
     "el viernes / compramos / con cabeza → ___", instr="文を作る", size=15.5, gap=1)
f.ex("B1", "文を作る", "¿A qué hora empieza el escrutinio?", "疑問詞は文頭に",
     "¿ / a qué hora / empieza / el escrutinio / ? → ___", instr="文を作る", size=15.5, gap=1)
f.head("E　TRADUCE", 22, OLIVE, 5)
f.ex("A2", "翻訳", "日曜は投票日だ。", "原文と比べよう。",
     "El domingo es el día de votar. → ___", instr="翻訳", size=15.5, gap=1)
f.ex("A2", "翻訳", "金曜に本を一冊買う。", "原文と比べよう。",
     "El viernes compramos un libro. → ___", instr="翻訳", size=15.5, gap=1)
f.ex("B1", "翻訳", "El voto por correo se envía hasta el miércoles 25.", "enviar hasta el miércoles 25",
     "郵便投票は水曜25日までに送らなければならない。→ ___", instr="翻訳", size=15.5, gap=1)
f.ex("B2", "翻訳", "Cada escaño tiene que contar.", "tener que = 〜しなければならない",
     "どの議席も数えなければならない。→ ___", instr="翻訳", size=15.5, gap=1)
f.head("F　LAS PALABRAS DEL 29N", 22, OLIVE, 5)
f.match_set("B2", "単語のペア",
            ["el escrutinio", "el escaño", "la mayoría", "el pacto"],
            ["un acuerdo entre partidos",
             "el recuento de los votos",
             "un asiento en el Congreso",
             "más de la mitad de los votos"],
            ["b", "c", "d", "a"],
            ["escrutinio＝開票 b", "escaño＝議席 c", "mayoría＝過半数 d", "pacto＝合意 a"],
            instr="語と意味を結ぶ")
f.head("G　DIÁLOGO EN EL COLEGIO", 22, OLIVE, 5)
f.ex("B1", "穴埋め選択", "A", "vengo a votar＝投票しに来た",
     "— Buenos días, vengo a ___. (A. votar · B. cantar)", size=15.5, gap=1)
f.ex("B1", "穴埋め選択", "A", "documento de identidad＝身分証明書",
     "— ¿Tiene su documento de ___? (A. identidad · B. puente)", size=15.5, gap=1)
f.ex("B1", "穴埋め選択", "A", "¿dónde está la urna? 投票箱はどこ？",
     "— ¿Dónde está la ___? (A. urna · B. guitarra)", size=15.5, gap=1)
f.ex("B1", "穴埋め選択", "A", "la papeleta va en el sobre＝投票用紙は封筒に入れる",
     "— La papeleta va en el ___. (A. sobre · B. derbi)", size=15.5, gap=1)
f.ex("B1", "穴埋め選択", "A", "¿a qué hora cierra el colegio? 投票所は何時に閉まる？",
     "— ¿A qué hora ___ el colegio? (A. cierra · B. canta)", size=15.5, gap=1)
f.head("H　ESCRIBE TÚ", 22, OLIVE, 5)
f.bridge("作文問題。モデル文（99語）は下にある。")
f.ex("B1", "作文", "（自由な問題。模範文は下）", "モデル文はこのページのHの欄にある（99語）",
     "«¿Qué harías tú en la última semana de campaña?» Escribe 80–100 palabras: tu lunes 23, tu viernes 27 y tu voto del 29.", instr="作文", size=15.5, gap=1)
MODELO = ("Vivo en Madrid, y el domingo 29 voto por primera vez: envío el voto por correo hasta el miércoles 25. "
          "El lunes 23 veo el debate de los ocho portavoces en RTVE, a las 22:00. "
          "El martes 24, Champions: el Real Madrid recibe al PSV en el Bernabéu. "
          "El viernes 27 es el Black Friday: compro un libro, con cabeza, y comparo precios. "
          "El sábado 28, silencio: jornada de reflexión. "
          "El domingo 29, además de votar, enciendo la primera vela de Adviento, la morada de la esperanza. "
          "Yo leo los programas con calma y preparo mi voto. "
          "¡Qué semana!")
f.para("Texto modelo: " + MODELO, 16, lh=1.3, split=False)
f.end_report()
print("P8-ex flow ended y=", f.y)

# ---- P8 image: swan pen, in the free space of the last exercise column ----
iy8 = f.y + 24
ih8 = 240
image(p, "swan_pen.jpg", COLX[3], iy8, CW, ih8)
caption(p, COLX[3], iy8 + ih8, CW,
        "La pluma del escritor: esta página es para escribir. El texto modelo de arriba tiene 99 palabras: tu texto, entre 80 y 100.",
        "Pluma de cisne — dominio público (Wikimedia Commons)")
print("P8 image bottom approx", iy8 + ih8 + 90)

# ================= RESPUESTAS =================
p.hline(MX, RIGHT, 1264, OLIVE, 2)
p.text(MX, 1302, "RESPUESTAS　全解答と解説（1–8ページ）", 25, "sans", True, OLIVE)
p.text(RIGHT, 1302, "各問に日本語の解説つき　✓ は模範文のある問題", 19.5, "sans", False, GREY, anchor="end")
by_page = {}
for e_ in REG:
    by_page.setdefault(e_["page"], []).append(e_)
af = Flow(p, [(COLX[i], CW) for i in range(4)], 1328, 2560, tag="P8-keys")
for pg in sorted(by_page):
    af.para(f"— PÁGINA {pg} —", 14, "sans", True, OLIVE, lh=1.16, gap=2, split=False)
    for e_ in by_page[pg]:
        txt = f"{e_['n']}. {e_['key']} — {e_['note']}"
        if e_["type"] == "作文":
            txt = f"{e_['n']}. ✓ {e_['note']}"
        af.para(txt, 13.5, lh=1.16, gap=0.5, split=False)
af.end_report()
p.foot(8)
p.save(f"{OUT}/p8-ejercicios.svg")
print("P8 saved, TOTAL exercises:", len(REG))
from collections import Counter
print("by level", dict(Counter(e["level"] for e in REG)))
print("by page", dict(sorted(Counter(e["page"] for e in REG).items())))
print("MODELO words:", len(MODELO.split()))
