# -*- coding: utf-8 -*-
# W50 ES core (VOL.7) — P8: 38 exercises + registry-generated answers. Dash style, as W49.
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P8 · EJERCICIOS Y RESPUESTAS =================
CURPAGE[0] = 8
p = BSPage4()
p.band("EJERCICIOS Y RESPUESTAS　練習と解答", "La Lucerna", "8ページ　La gran prueba de la semana + todas las respuestas")

f = Flow(p, [(COLX[i], CW) for i in range(4)], 180, 1252, tag="P8-ex")
f.head("A　COMPLETA LA CRÓNICA", 22, OLIVE, 5)
f.ex("B1", "空所補充", "A", "クリスマスの灯りが輝く",
     "El lunes, las luces de Navidad ___ en Madrid. (A. brillan · B. duermen)", size=15.5, gap=1)
f.ex("B1", "空所補充", "B", "正式集計は12月4～7日",
     "El escrutinio general ___ del 4 al 7 de diciembre. (A. termina · B. es)", size=15.5, gap=1)
f.ex("B1", "空所補充", "A", "国王杯2回戦は12月1日に始まる",
     "La segunda ronda de la Copa ___ el 1 de diciembre. (A. empieza · B. termina)", size=15.5, gap=1)
f.ex("B1", "空所補充", "B", "無原罪の御宿りは火曜日",
     "La Inmaculada es el ___. (A. domingo · B. martes)", size=15.5, gap=1)
f.ex("B1", "空所補充", "A", "チャンピオンズリーグは12月8日に戻ってくる",
     "La Champions ___ el martes 8. (A. vuelve · B. duerme)", size=15.5, gap=1)
f.ex("B1", "空所補充", "B", "憲法記念日は12月6日（日）",
     "El Día de la Constitución es el ___. (A. lunes · B. domingo)", size=15.5, gap=1)
f.ex("B1", "空所補充", "A", "待降節の3本目のろうそくは12月13日にともされる",
     "La tercera vela se ___. (A. enciende · B. apaga)", size=15.5, gap=1)
f.ex("B1", "空所補充", "A", "GTA VIは11月19日に発売",
     "GTA VI ___ el 19 de noviembre. (A. salió · B. durmió)", size=15.5, gap=1)
f.head("B　PREGUNTAS GENERALES", 22, OLIVE, 5)
f.ex("A2", "選択", "A", "新議会は12月23日に発足",
     "Las nuevas Cortes se constituyen el... A. 23 de diciembre · B. 6 de diciembre · C. 29 de noviembre", size=15.5, gap=1)
f.ex("A2", "選択", "B", "無原罪の御宿りは12月8日（火）",
     "La Inmaculada es el... A. viernes 4 · B. martes 8 · C. lunes 7", size=15.5, gap=1)
f.ex("A2", "選択", "A", "国王杯2回戦は12月1～3日",
     "La segunda ronda de la Copa es del... A. 1 al 3 de diciembre · B. 4 al 7 de diciembre · C. 8 al 9 de diciembre", size=15.5, gap=1)
f.ex("B1", "選択", "C", "バルサは土曜日18時30分にマラガとアウェーで対戦",
     "El Barça visita al Málaga el sábado a las... A. 14:00 · B. 21:00 · C. 18:30", size=15.5, gap=1)
f.ex("B1", "選択", "B", "エル・ゴルドの抽せんは火曜日、12月22日",
     "El Gordo se sortea el... A. domingo 13 · B. martes 22 · C. viernes 4", size=15.5, gap=1)
f.ex("B1", "選択", "C", "絶対多数は176議席",
     "La mayoría absoluta son... A. 350 escaños · B. 174 escaños · C. 176 escaños", size=15.5, gap=1)
f.ex("B2", "選択", "B", "18時までにすでに有権者の68.2%が投票",
     "A las 18:00 ya había votado el... A. 53,2% · B. 68,2% · C. 38,2%", size=15.5, gap=1)
f.ex("B1", "選択", "C", "新版辞書には99,990の見出し語",
     "El nuevo diccionario tiene... A. 2.870 artículos · B. 209.000 artículos · C. 99.990 artículos", size=15.5, gap=1)
f.head("C　LEE Y RESPONDE", 22, OLIVE, 5)
f.para("Lucía vive en Sevilla: el domingo 29 votó por la mañana y el martes 8 verá el Barça–Manchester City por la tele. Diego vive en Madrid: el lunes 7 hará puente, el viernes 11 verá el Elche–Sevilla y el domingo 13 encenderá la tercera vela. Los dos leen el resultado con su fecha.", 16.5, lh=1.3, split=False)
f.ex("A2", "選択", "A", "ルシアは日曜日の午前中に投票した",
     "¿Quién votó el domingo por la mañana? A. Lucía · B. Diego · C. los dos", size=15.5, gap=1)
f.ex("A2", "選択", "B", "月曜日、ディエゴは連休にする",
     "El lunes 7, Diego... A. vota · B. hace puente · C. duerme", size=15.5, gap=1)
f.ex("A2", "選択", "A", "二人は二人とも日付とともに結果を読む",
     "Los dos leen el resultado... A. con su fecha · B. sin fecha · C. en inglés", size=15.5, gap=1)
f.ex("A2", "選択", "B", "タイトルは二つの都市と一週間の連休をまとめる",
     "El mejor título es... A. «Una tormenta» · B. «Dos ciudades, un puente» · C. «El Clásico»", size=15.5, gap=1)
f.head("D　CONSTRUYE FRASES", 22, OLIVE, 5)
f.ex("A2", "文を作る", "El domingo votamos en España.", "時間が先、動詞が二番目",
     "el domingo / votamos / en España → ___", instr="文を作る", size=15.5, gap=1)
f.ex("A2", "文を作る", "El lunes hacemos puente en Madrid.", "時間が先",
     "el lunes / hacemos puente / en Madrid → ___", instr="文を作る", size=15.5, gap=1)
f.ex("B1", "文を作る", "El viernes empieza la jornada 16.", "主語 + 動詞 + 目的語",
     "el viernes / empieza / la jornada 16 → ___", instr="文を作る", size=15.5, gap=1)
f.ex("B1", "文を作る", "¿A qué hora empieza el escrutinio?", "疑問詞は文頭に",
     "¿ / a qué hora / empieza / el escrutinio / ? → ___", instr="文を作る", size=15.5, gap=1)
f.head("E　TRADUCE", 22, OLIVE, 5)
f.ex("A2", "翻訳", "火曜日は無原罪の御宿りの祝日です。", "原文と比べよう",
     "El martes es la Inmaculada. → ___", instr="翻訳", size=15.5, gap=1)
f.ex("A2", "翻訳", "月曜日、私たちはマドリードで連休にします。", "原文と比べよう",
     "El lunes hacemos puente en Madrid. → ___", instr="翻訳", size=15.5, gap=1)
f.ex("B1", "翻訳", "El escrutinio general es del 4 al 7 de diciembre.", "escrutinio general = 正式集計",
     "正式集計は12月4～7日に行われる。→ ___", instr="翻訳", size=15.5, gap=1)
f.ex("B2", "翻訳", "Cada escaño tiene que contar.", "tener que = ～しなければならない",
     "どの議席も数えられなければならない。→ ___", instr="翻訳", size=15.5, gap=1)
f.head("F　LAS PALABRAS DEL 29N", 22, OLIVE, 5)
f.match_set("B2", "語と意味を結ぶ",
            ["el escrutinio", "el escaño", "la mayoría", "el pacto"],
            ["un acuerdo entre partidos",
             "el recuento de los votos",
             "un asiento en el Congreso",
             "más de la mitad de los votos"],
            ["b", "c", "d", "a"],
            ["escrutinio = 集計 b", "escaño = 議席 c", "mayoría = 多数 d", "pacto = 合意 a"],
            instr="語と意味を結ぼう")
f.head("G　DIÁLOGO EN EL MERCADO", 22, OLIVE, 5)
f.ex("B1", "空所補充", "A", "un décimo = 宝くじ1枚",
     "— Buenos días, quiero un ___ de El Gordo. (A. décimo · B. derbi)", size=15.5, gap=1)
f.ex("B1", "空所補充", "A", "1枚20ユーロ",
     "— ¿Cuánto ___? (A. cuesta · B. canta)", size=15.5, gap=1)
f.ex("B1", "空所補充", "A", "抽せんは12月22日",
     "— El sorteo es el martes ___. (A. 22 · B. 13)", size=15.5, gap=1)
f.ex("B1", "空所補充", "A", "¿dónde está el mercado? 市場はどこですか",
     "— ¿Dónde está el ___ de Navidad? (A. mercado · B. derbi)", size=15.5, gap=1)
f.ex("B1", "空所補充", "A", "¿a qué hora cierra el mercado? 市場は何時に閉まりますか",
     "— ¿A qué hora ___ el mercado? (A. cierra · B. canta)", size=15.5, gap=1)
f.head("H　ESCRIBE TÚ", 22, OLIVE, 5)
f.bridge("作文問題（答えは一つではない）。模範文（99語）は下にある。")
f.ex("B1", "作文", "（自由記述、模範文は下）", "模範文はこのページのHの欄（99語）",
     "«Mi puente de diciembre» Escribe 80–100 palabras: tu lunes 7, tu martes 8 y tu domingo 13.", instr="作文", size=15.5, gap=1)
MODELO = ("Vivo en Madrid, y el lunes 7 hago puente: en mi comunidad es festivo. "
          "El martes 8 es la Inmaculada, fiesta en toda España, y por la noche veo el Barça–Manchester City. "
          "El viernes 11 empieza la jornada 16: el domingo 13, Real Madrid–Osasuna, a las 21:00. "
          "Y el escrutinio general, del 4 al 7 de diciembre: leeré el resultado con su fecha, provincia a provincia. "
          "El domingo 13 también enciendo la tercera vela de Adviento. "
          "El martes 22, El Gordo: he comprado un décimo por veinte euros y lo guardo en el bolsillo para la suerte. "
          "¡Qué semana!")
f.para("Texto modelo: " + MODELO, 16, lh=1.3, split=False)
f.end_report()
print("P8-ex flow ended y=", f.y)

# ---- P8 image: swan pen, in the free space of the last exercise column ----
iy8 = f.y + 24
ih8 = 130
image(p, "swan_pen.jpg", COLX[3], iy8, CW, ih8)
caption(p, COLX[3], iy8 + ih8, CW,
        "La pluma del escritor: escribe tú. El texto modelo tiene 99 palabras.",
        "Pluma de cisne — dominio público (Wikimedia Commons)")
print("P8 image bottom approx", iy8 + ih8 + 90)

# ================= RESPUESTAS =================
p.hline(MX, RIGHT, 1264, OLIVE, 2)
p.text(MX, 1302, "解答　全解答と解説 — ページごとに、番号で探す", 25, "sans", True, OLIVE)
p.text(RIGHT, 1302, "各問に一言の解説つき　✓は作文", 19.5, "sans", False, GREY, anchor="end")
by_page = {}
for e_ in REG:
    by_page.setdefault(e_["page"], []).append(e_)
af = Flow(p, [(COLX[i], CW) for i in range(4)], 1328, 2560, tag="P8-keys")
for pg in sorted(by_page):
    af.para(f"— {pg} ページ —", 14, "sans", True, OLIVE, lh=1.16, gap=2, split=False)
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
