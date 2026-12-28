# -*- coding: utf-8 -*-
# 2027-w01 ES-JA edition (VOL.11) — P8: 38 exercises + registry-generated answers.
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

CURPAGE[0] = 8
p = BSPage4()
p.band("EJERCICIOS Y RESPUESTAS　練習と解答", "La Lucerna", "8ページ　La gran prueba de la semana + todas las respuestas")

f = Flow(p, [(COLX[i], CW) for i in range(4)], 180, 1252, tag="P8-ex")
f.head("A　COMPLETA LA CRÓNICA", 22, OLIVE, 2)
f.ex("B1", "空所補充（選択問題）", "A", "火曜はパレード",
     "El martes 5, España ___ la cabalgata. (A. celebra · B. duerme)", size=14.5, gap=1)
f.ex("B1", "空所補充（選択問題）", "B", "水曜はロスコンを食べる",
     "El miércoles comemos ___. (A. uvas · B. roscón)", size=14.5, gap=1)
f.ex("B1", "空所補充（選択問題）", "A", "Alcoyが最古",
     "La cabalgata de Alcoy ___ la más antigua. (A. es · B. duerme)", size=14.5, gap=1)
f.ex("B1", "空所補充（選択問題）", "A", "Copaは火曜から木曜",
     "La Copa ___ del martes al jueves. (A. se juega · B. canta)", size=14.5, gap=1)
f.ex("B1", "空所補充（選択問題）", "A", "El Niñoは水曜に抽選",
     "El Niño ___ el miércoles a las 12:00. (A. se sortea · B. baja)", size=14.5, gap=1)
f.ex("B1", "空所補充（選択問題）", "A", "三王に手紙を書く",
     "Mucha gente ___ la carta a los Reyes. (A. escribe · B. duerme)", size=14.5, gap=1)
f.ex("B1", "空所補充（選択問題）", "A", "木曜はセールへ",
     "El jueves ___ a las rebajas con la lista. (A. vamos · B. cantamos números)", size=14.5, gap=1)
f.ex("B1", "空所補充（選択問題）", "B", "1月11日に新学期",
     "La vuelta al cole en Madrid ___ el lunes 11. (A. duerme · B. es)", size=14.5, gap=1)
f.head("B　PREGUNTAS GENERALES", 22, OLIVE, 2)
f.ex("A2", "選択問題", "A", "cabalgataは1月5日火曜",
     "La cabalgata central es el... A. martes 5 · B. lunes 4 · C. jueves 7", size=14.5, gap=1)
f.ex("A2", "選択問題", "B", "18:00出発",
     "La cabalgata sale a las... A. 12:00 · B. 18:00 · C. 21:00", size=14.5, gap=1)
f.ex("A2", "選択問題", "C", "三王祭は1月6日水曜",
     "El Día de Reyes es el... A. martes 5 · B. jueves 7 · C. miércoles 6", size=14.5, gap=1)
f.ex("B1", "選択問題", "A", "Alcoyは1885年から続く",
     "La cabalgata de Alcoy se celebra desde... A. 1885 · B. 1866 sin parar · C. 1924", size=14.5, gap=1)
f.ex("B1", "選択問題", "C", "El Niñoの1等は20万ユーロ",
     "El primer premio del Niño es de... A. 75.000 euros · B. 20 euros · C. 200.000 euros", size=14.5, gap=1)
f.ex("B1", "選択問題", "A", "El Niñoは1枚20ユーロ",
     "El décimo del Niño cuesta... A. 20 euros · B. 31 euros · C. 200 euros", size=14.5, gap=1)
f.ex("B2", "選択問題", "B", "元の価格は過去30日の最低価格",
     "El precio anterior es el más bajo de... A. 7 días · B. 30 días · C. 3 meses", size=14.5, gap=1)
f.ex("B1", "選択問題", "A", "Europa–Real Madridは水曜21:00",
     "El Europa–Real Madrid es el miércoles a las... A. 21:00 · B. 16:30 · C. 19:00", size=14.5, gap=1)
f.head("C　LEE Y RESPONDE", 22, OLIVE, 2)
f.para("Lucía vive en Alcoy: el martes 5 verá la cabalgata más antigua y el miércoles comerá roscón. Diego vive en Madrid: el martes verá las carrozas en la Castellana y el jueves irá a las rebajas con su lista. Los dos escribirán la carta a los Reyes.", 15.5, lh=1.3, split=False)
f.ex("A2", "選択問題", "A", "Lucíaは火曜にAlcoyのパレードを見る",
     "¿Quién ve la cabalgata más antigua? A. Lucía · B. Diego · C. los dos", size=14.5, gap=1)
f.ex("A2", "選択問題", "B", "Diegoは木曜にセールへ",
     "El jueves 7, Diego... A. come roscón en Alcoy · B. va a las rebajas · C. duerme", size=14.5, gap=1)
f.ex("A2", "選択問題", "A", "2人とも三王に手紙を書く",
     "Los dos escriben... A. la carta a los Reyes · B. la lista de la compra · C. un derbi", size=14.5, gap=1)
f.ex("A2", "選択問題", "B", "題名は2つの街と1つの三王祭",
     "El mejor título es... A. «Una tormenta» · B. «Dos ciudades, un Día de Reyes» · C. «El Clásico»", size=14.5, gap=1)
f.head("D　CONSTRUYE FRASES", 22, OLIVE, 2)
f.ex("A2", "文を作りなさい", "El martes sale la cabalgata.", "曜日が先、動詞は2番目",
     "el martes / sale / la cabalgata → ___", instr="文を作りなさい", size=14.5, gap=1)
f.ex("A2", "文を作りなさい", "Tres Reyes, tres carrozas.", "並列の句",
     "tres Reyes / tres carrozas → ___", instr="文を作りなさい", size=14.5, gap=1)
f.ex("B1", "文を作りなさい", "El jueves empiezan las rebajas.", "曜日が先",
     "el jueves / empiezan / las rebajas → ___", instr="文を作りなさい", size=14.5, gap=1)
f.ex("B1", "文を作りなさい", "¿A qué hora sale la cabalgata?", "疑問詞が文頭",
     "¿ / a qué hora / sale / la cabalgata / ? → ___", instr="文を作りなさい", size=14.5, gap=1)
f.head("E　TRADUCE", 22, OLIVE, 2)
f.ex("A2", "翻訳", "王はそれぞれ自分の山車から手を振ります。", "原文と照らし合わせる",
     "Cada Rey saluda desde su carroza. → ___", instr="翻訳", size=14.5, gap=1)
f.ex("A2", "翻訳", "三王の週は手紙から始まります。", "原文と照らし合わせる",
     "La semana de Reyes empieza con una carta. → ___", instr="翻訳", size=14.5, gap=1)
f.ex("B1", "翻訳", "El primer premio es de 200.000 euros.", "primer premio = 1等",
     "1等は200,000ユーロです。→ ___", instr="翻訳", size=14.5, gap=1)
f.ex("B2", "翻訳", "Leer enero es leer qué cifra es ley.", "cifra = 数字",
     "1月を読むとは、どの数字が法律か見分けること。→ ___", instr="翻訳", size=14.5, gap=1)
f.head("F　PALABRAS CLAVE", 22, OLIVE, 2)
f.match_set("B2", "語彙の組み合わせ",
            ["la carroza", "el roscón", "el décimo", "la rebaja"],
            ["el descuento de enero en las tiendas",
             "el vehículo decorado del desfile",
             "el bollo en forma de anillo de Reyes",
             "la décima parte de un billete de lotería"],
            ["b", "c", "d", "a"],
            ["carroza=山車 b", "roscón=ロスコン c", "décimo=宝くじ10分の1枚 d", "rebaja=値引き a"])
f.head("G　EN LA TIENDA", 22, OLIVE, 2)
f.ex("B1", "空所補充（選択問題）", "A", "roscón = ロスコン",
     "— Buenos días, quiero un ___ de nata. (A. roscón · B. derbi)", size=14.5, gap=1)
f.ex("B1", "空所補充（選択問題）", "A", "いくらですか",
     "— ¿Cuánto ___ el roscón mediano? (A. cuesta · B. canta)", size=14.5, gap=1)
f.ex("B1", "空所補充（選択問題）", "A", "パレードは1月5日",
     "— La cabalgata es el martes ___. (A. 5 · B. 6)", size=14.5, gap=1)
f.ex("B1", "空所補充（選択問題）", "A", "¿dónde está la plaza? 広場はどこですか",
     "— ¿Dónde está la ___ de Cibeles? (A. plaza · B. Liga)", size=14.5, gap=1)
f.ex("B1", "空所補充（選択問題）", "A", "何時に開きますか",
     "— ¿A qué hora ___ la tienda el jueves? (A. abre · B. corre)", size=14.5, gap=1)
f.head("H　ESCRIBE TÚ", 22, OLIVE, 2)
f.bridge("作文問題（正解は一つではない）。モデル文は下記。", size=18)
f.ex("B1", "作文", "（自由作文、モデル文は下記）", "モデル文はこのページのH欄",
     "«Mi carta a los Reyes» o una tarde de cabalgata. Escribe 80–100 palabras.", instr="作文", size=14.5, gap=1)
MODELO = ("Queridos Reyes Magos: este año he leído en español cada domingo y he "
          "aprendido muchas palabras nuevas. Me gustaría un libro de cuentos, una "
          "bufanda y tiempo para leer con mi familia. El martes voy a ver la cabalgata "
          "con mis amigos y voy a llevar una bolsa para los caramelos. El miércoles "
          "comeré roscón y buscaré la figurita con cuidado. Si encuentro el haba, "
          "pagaré el roscón del año que viene. ¡Gracias por venir cada enero con carrozas y caramelos para todos!")
f.para("Texto modelo: " + MODELO, 15, lh=1.3, split=False)
f.end_report()
print("P8-ex flow ended y=", f.y)

iy8 = f.y + 24
ih8 = 100
image(p, "swan_pen.jpg", COLX[3], iy8, CW, ih8)
caption(p, COLX[3], iy8 + ih8, CW,
        "La pluma del escritor: escribe tú tu carta a los Reyes.",
        "Pluma de cisne — dominio público (Wikimedia Commons)")
print("P8 image bottom approx", iy8 + ih8 + 90)

p.hline(MX, RIGHT, 1264, OLIVE, 2)
p.text(MX, 1302, "RESPUESTAS　解答 — ページ順に並べたので、番号を探してください", 25, "sans", True, OLIVE)
p.text(RIGHT, 1302, "各解答に日本語の解説を1文　✓ = モデル文", 19.5, "sans", False, GREY, anchor="end")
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
