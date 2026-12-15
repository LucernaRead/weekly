# -*- coding: utf-8 -*-
# W52 ES core (VOL.9) — P8: 38 exercises + registry-generated answers.
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

CURPAGE[0] = 8
p = BSPage4()
p.band("EJERCICIOS Y RESPUESTAS　練習と解答", "La Lucerna", "8ページ　La gran prueba de la semana + todas las respuestas")

f = Flow(p, [(COLX[i], CW) for i in range(4)], 180, 1252, tag="P8-ex")
f.head("A　COMPLETA LA CRÓNICA", 22, OLIVE, 5)
f.ex("B1", "空所補充（選択問題）", "A", "クリスマス宝くじは火曜に抽選",
     "El martes, El Gordo ___ en el Teatro Real. (A. se sortea · B. se duerme)", size=15.5, gap=1)
f.ex("B1", "空所補充（選択問題）", "B", "分かち合うことが私たちを生かしてくれる",
     "Compartir nos ___ la vida. (A. quita · B. da)", size=15.5, gap=1)
f.ex("B1", "空所補充（選択問題）", "A", "新国会は水曜に開会",
     "Las Cortes ___ el miércoles 23. (A. se constituyen · B. se duermen)", size=15.5, gap=1)
f.ex("B1", "空所補充（選択問題）", "A", "リーグはクリスマスに中断",
     "La Liga ___ en Navidad. (A. descansa · B. canta)", size=15.5, gap=1)
f.ex("B1", "空所補充（選択問題）", "A", "生鮮食品17品目は前年比で上昇",
     "La mesa de Navidad ___ un 8,6 %. (A. sube · B. baja)", size=15.5, gap=1)
f.ex("B1", "空所補充（選択問題）", "A", "56%が中古の贈り物を検討",
     "Mucha gente ___ regalos de segunda mano. (A. prepara · B. duerme)", size=15.5, gap=1)
f.ex("B1", "空所補充（選択問題）", "A", "クリスマス・イブは家で夕食",
     "El jueves ___ en casa con la familia. (A. cenamos · B. cantamos los números)", size=15.5, gap=1)
f.ex("B1", "空所補充（選択問題）", "B", "『ストレンジャー・シングス』は12月25日に戻ってくる",
     "«Stranger Things» ___ el 25 de diciembre. (A. duerme · B. vuelve)", size=15.5, gap=1)
f.head("B　PREGUNTAS GENERALES", 22, OLIVE, 5)
f.ex("A2", "選択問題", "A", "エル・ゴルドは12月22日（火）に抽選",
     "El Gordo se sortea el... A. martes 22 · B. lunes 21 · C. viernes 25", size=15.5, gap=1)
f.ex("A2", "選択問題", "B", "新国会は23日（水）10:00に開会",
     "Las Cortes se constituyen el... A. martes 22 · B. miércoles 23 · C. jueves 24", size=15.5, gap=1)
f.ex("A2", "選択問題", "C", "クリスマス・イブは24日（木）",
     "Nochebuena es el... A. martes 22 · B. miércoles 23 · C. jueves 24", size=15.5, gap=1)
f.ex("B1", "選択問題", "A", "サラマンカの年末ランは27日（日）",
     "La San Silvestre Salmantina es el... A. domingo 27 · B. jueves 31 · C. lunes 21", size=15.5, gap=1)
f.ex("B1", "選択問題", "C", "絶対過半数は176票",
     "La mayoría absoluta son... A. 350 votos · B. 174 votos · C. 176 votos", size=15.5, gap=1)
f.ex("B1", "選択問題", "A", "décimo 1枚は20ユーロ",
     "El décimo cuesta... A. 20 euros · B. 22 euros · C. 205 euros", size=15.5, gap=1)
f.ex("B2", "選択問題", "B", "1等賞は税引き後32万8千ユーロが手元に残る",
     "El Gordo deja en mano... A. 400.000 euros · B. 328.000 euros · C. 72.000 euros", size=15.5, gap=1)
f.ex("B1", "選択問題", "A", "56%が中古品を贈ることを検討",
     "Se plantea regalar de segunda mano el... A. 56 % · B. 24,6 % · C. 7,7 %", size=15.5, gap=1)
f.head("C　LEE Y RESPONDE", 22, OLIVE, 5)
f.para("Lucía vive en Bilbao: el lunes 21 irá a la feria de Santo Tomás y el jueves 24 cenará en casa. Diego vive en Madrid: el martes 22 escuchará El Gordo y el viernes 25 verá «Stranger Things». Los dos comparten un décimo con su familia.", 16.5, lh=1.3, split=False)
f.ex("A2", "選択問題", "A", "ルシアは月曜にサント・トマス市へ行く",
     "¿Quién va a Santo Tomás el lunes? A. Lucía · B. Diego · C. los dos", size=15.5, gap=1)
f.ex("A2", "選択問題", "B", "ディエゴは火曜に抽選を聞く",
     "El martes 22, Diego... A. cena en casa · B. escucha El Gordo · C. duerme", size=15.5, gap=1)
f.ex("A2", "選択問題", "A", "2人とも家族と宝くじを共同で買う",
     "Los dos comparten... A. un décimo · B. una entrada · C. un roscón", size=15.5, gap=1)
f.ex("A2", "選択問題", "B", "題名は2つの都市とひとつのクリスマスを要約",
     "El mejor título es... A. «Una tormenta» · B. «Dos ciudades, una Navidad» · C. «El Clásico»", size=15.5, gap=1)
f.head("D　CONSTRUYE FRASES", 22, OLIVE, 5)
f.ex("A2", "文を作りなさい", "El martes se sortea El Gordo.", "時が先、動詞は2番目",
     "el martes / se sortea / El Gordo → ___", instr="文を作りなさい", size=15.5, gap=1)
f.ex("A2", "文を作りなさい", "Compartir nos da la vida.", "主語＋動詞＋目的語",
     "compartir / nos da / la vida → ___", instr="文を作りなさい", size=15.5, gap=1)
f.ex("B1", "文を作りなさい", "El miércoles se constituyen las Cortes.", "時が先",
     "el miércoles / se constituyen / las Cortes → ___", instr="文を作りなさい", size=15.5, gap=1)
f.ex("B1", "文を作りなさい", "¿A qué hora empieza el sorteo?", "疑問詞は文頭",
     "¿ / a qué hora / empieza / el sorteo / ? → ___", instr="文を作りなさい", size=15.5, gap=1)
f.head("E　TRADUCE", 22, OLIVE, 5)
f.ex("A2", "翻訳", "分かち合うことが私たちを生かしてくれる。", "原文と照らし合わせなさい",
     "Compartir nos da la vida. → ___", instr="翻訳", size=15.5, gap=1)
f.ex("A2", "翻訳", "水曜日に新国会が開会する。", "原文と照らし合わせなさい",
     "El miércoles se constituyen las Cortes. → ___", instr="翻訳", size=15.5, gap=1)
f.ex("B1", "翻訳", "La mesa de Navidad sube un 8,6 %.", "mesa de Navidad＝クリスマスの食卓",
     "生鮮食品17品目は前年比8.6%上昇している。→ ___", instr="翻訳", size=15.5, gap=1)
f.ex("B2", "翻訳", "Sin la mayoría absoluta, hay que pactar.", "hay que＝〜しなければならない",
     "絶対過半数がなければ合意しなければならない。→ ___", instr="翻訳", size=15.5, gap=1)
f.head("F　PALABRAS CLAVE", 22, OLIVE, 5)
f.match_set("B2", "語彙の組み合わせ",
            ["compartir", "la corazonada", "la proclamación", "el parón"],
            ["la pausa de la Liga en Navidad",
             "repartir algo con otros",
             "un presentimiento, con el corazón dentro",
             "la declaración oficial de los electos"],
            ["b", "c", "d", "a"],
            ["compartir＝分かち合う b", "corazonada＝予感 c", "proclamación＝公式宣言 d", "parón＝中断期間 a"])
f.head("G　EN LA ADMINISTRACIÓN", 22, OLIVE, 5)
f.ex("B1", "空所補充（選択問題）", "A", "un décimo＝宝くじの10分の1券1枚",
     "— Buenos días, quiero un ___ de El Gordo. (A. décimo · B. derbi)", size=15.5, gap=1)
f.ex("B1", "空所補充（選択問題）", "A", "1枚20ユーロ",
     "— ¿Cuánto ___? (A. cuesta · B. canta)", size=15.5, gap=1)
f.ex("B1", "空所補充（選択問題）", "A", "抽選は12月22日",
     "— El sorteo es el martes ___. (A. 22 · B. 23)", size=15.5, gap=1)
f.ex("B1", "空所補充（選択問題）", "A", "¿dónde está el mercado? 市場はどこですか",
     "— ¿Dónde está el ___ de Navidad? (A. mercado · B. derbi)", size=15.5, gap=1)
f.ex("B1", "空所補充（選択問題）", "A", "¿a qué hora cierra la administración? 宝くじ売り場は何時に閉まりますか",
     "— ¿A qué hora ___ la administración? (A. cierra · B. canta)", size=15.5, gap=1)
f.head("H　ESCRIBE TÚ", 22, OLIVE, 5)
f.bridge("作文問題（正解は一つではない）。モデル文は下記。")
f.ex("B1", "作文", "（自由作文、モデル文は下記）", "モデル文はこのページのH欄",
     "«Mi Navidad en casa» o una carta a los Reyes. Escribe 80–100 palabras.", instr="作文", size=15.5, gap=1)
MODELO = ("Queridos Reyes: este año he estudiado mucho español y he compartido un décimo "
          "con mi hermana. El martes escucharé El Gordo con la familia y el jueves cenaré "
          "en casa, en Nochebuena. El viernes veré una película y el domingo correré una "
          "carrera pequeña con mis amigos. Me gustaría un libro de segunda mano, una "
          "bufanda roja y tiempo para leer en enero. También pido salud para mi familia "
          "y una mesa grande para compartir con toda mi familia en enero. ¡Gracias, queridos Reyes, y feliz Navidad para todos!")
f.para("Texto modelo: " + MODELO, 16, lh=1.3, split=False)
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
