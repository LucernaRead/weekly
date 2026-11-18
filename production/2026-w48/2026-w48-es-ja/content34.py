# -*- coding: utf-8 -*-
# W48 ES core (VOL.5) — P3 Advent & Christmas / P4 Champions J5 + LaLiga J14. Fresh text, structure mirrors W47.
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P3 · CULTURA (A2→B1) =================
CURPAGE[0] = 3
p = BSPage4()
p.band("CULTURA　文化", "La Lucerna", "A2 → B1　Adviento y Navidad　待降節とクリスマス")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1560, tag="P3-main")
f.title("Se enciende el Adviento: cuatro velas hacia la Navidad", 32)
f.byline("De la redacción de La Lucerna　Nivel de lectura: A2 → B1")
f.para("El domingo 29 de noviembre empieza el Adviento: cuatro domingos de espera antes de la Navidad.")
f.para("La corona de Adviento es un círculo de ramas verdes con cuatro velas: tres moradas y una rosada. Cada domingo se enciende una vela más. La primera, morada, es la vela de la esperanza; la rosada, la tercera, se enciende el domingo 13 de diciembre, el domingo de Gaudete, «alégrense».")
f.para("Y las calles ya brillan: en Madrid, las luces de Navidad se encendieron el sábado 21 de noviembre en la plaza de Cibeles, y se apagan el 6 de enero, el día de Reyes. Los mercados de Navidad abren sus puestos de dulces y regalos.")
f.para("Y en casa, otra fecha: el árbol se pone, en muchas casas, el 8 de diciembre, el día de la Inmaculada. Pero otros lo ponen ya, con el Adviento: el 29 de noviembre es la otra gran fecha para decorar la casa.")
f.gloss("la corona＝待降節の花輪 · la vela＝ろうそく · la esperanza＝希望 · el mercado navideño＝クリスマスマーケット · el árbol de Navidad＝クリスマスツリー。")
f.head("LO QUE QUEDA DE NOVIEMBRE", 24)
f.para("El otoño termina y llega la Navidad: las tardes cortas, las luces en la calle y, en la agenda, una fecha que ya mira toda España: el domingo 29 de noviembre, las elecciones generales (página 6).")
f.end_report()

# col 3: Advent calendar image + facts + ¿Y tú? (sequential)
ix = COLX[3]
image(p, "adviento_kepler.jpg", ix, 200, CW, 314)
cy3 = caption(p, ix, 514, CW, "«Im Lande des Christkinds» (En la tierra del Niño Jesús): un calendario de Adviento de 1903, con ventanitas que se abrían día a día hasta la Navidad.",
              "Imagen: Richard Ernst Kepler, 1903 — dominio público (Wikimedia Commons)")
facts = ["El Adviento empieza el domingo 29 de noviembre: se enciende la primera vela morada.",
         "La corona tiene cuatro velas: tres moradas y una rosada, la de Gaudete.",
         "En Madrid, las luces se encendieron el 21 de noviembre y se apagan el 6 de enero."]
sy3 = cy3 + 24
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 12 for t in facts) + 32
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "EL ADVIENTO, EN TRES DATOS", 23, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ey3 = sy3 + sh + 26
etvous = "¿Y tú? ¿En tu país hay una fiesta de luces en diciembre? ¿Cuándo pones el árbol de Navidad? Escribe dos frases en español."
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("あなたの国では12月に光のお祭りがある？クリスマスツリーはいつ飾る？二文書いて送ろう。", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(ix, ey3, CW, eh, fill="#f0eee5")
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "¿Y TÚ?　あなたは？", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(ix + 22, yy3 + 20, "あなたの国では12月に光のお祭りがある？クリスマスツリーはいつ飾る？二文書いて送ろう。", 20, "sans", False, GREY, CW - 44, 1.42)
print("P3 col3 ends", ey3 + eh)

# ---- P3 exercises ----
ey = 1620
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "EJERCICIOS　3ページの練習", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "答えは8ページ　レベル混合の問題もあります。番号で探してください", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P3-ex")
e.head("A　¿VERDADERO O FALSO?", 25)
e.bridge("3ページの記事を読んで、正しいか間違いか正誤しよう。")
e.ex("A2", "正誤正誤", "Verdadero", "待降節は11月29日（日）に始まる",
     "El Adviento empieza el domingo 29 de noviembre. ¿Verdadero o falso?", instr="正誤", size=20, gap=8)
e.ex("A2", "正誤正誤", "Falso", "花輪のろうそくは四本、五本ではない",
     "La corona de Adviento tiene cinco velas. ¿Verdadero o falso?", instr="正誤", size=20, gap=8)
e.ex("A2", "正誤正誤", "Verdadero", "最初のろうそくは紫色の希望のろうそくだ",
     "La primera vela es morada, la vela de la esperanza. ¿Verdadero o falso?", instr="正誤", size=20, gap=8)
e.ex("B1", "正誤正誤", "Falso", "マドリードのイルミネーションは1月6日に消え、12月25日ではない",
     "Las luces de Madrid se apagan el 25 de diciembre. ¿Verdadero o falso?", instr="正誤", size=20, gap=8)
e.ex("A2", "正誤正誤", "Verdadero", "多くの家庭では12月8日にツリーを飾る",
     "En muchas casas, el árbol se pone el 8 de diciembre. ¿Verdadero o falso?", instr="正誤", size=20, gap=8)
e.head("B　PALABRAS DEL TEXTO", 25)
e.bridge("枠の中の言葉で空所を補おう。")
e.para("corona · vela · esperanza · mercado · árbol", 20, "sans", True, OLIVE, 1.35, 6)
e.ex("A2", "文の完成", "corona", "corona＝待降節の花輪",
     "La ___ de Adviento tiene cuatro velas.", instr="空所補充", size=20, gap=8)
e.ex("A2", "文の完成", "vela", "vela＝ろうそく",
     "Cada domingo se enciende una ___.", instr="空所補充", size=20, gap=8)
e.ex("A2", "文の完成", "esperanza", "esperanza＝希望",
     "La primera vela es la de la ___.", instr="空所補充", size=20, gap=8)
e.ex("A2", "文の完成", "mercado", "mercado＝市場",
     "En el ___ de Navidad venden dulces.", instr="空所補充", size=20, gap=8)
e.ex("B1", "文の完成", "árbol", "árbol＝木",
     "El ___ se pone el 8 de diciembre.", instr="空所補充", size=20, gap=8)
e.head("C　COMPRENSIÓN", 25)
e.bridge("正しい答えを選ぼう。")
e.ex("A2", "選択問題", "B", "ピンクのろうそくは第三日曜日にともす",
     "¿Cuándo se enciende la vela rosada? A. el primer domingo · B. el tercer domingo · C. el segundo domingo", size=20, gap=8)
e.ex("A2", "選択問題", "B", "マドリードのイルミネーションはシベーレス広場で点灯した",
     "¿Dónde se encendieron las luces de Madrid? A. en el Retiro · B. en la plaza de Cibeles · C. en Sevilla", size=20, gap=8)
e.ex("B1", "選択問題", "C", "待降節には四つの日曜日がある",
     "El Adviento tiene... A. dos domingos · B. tres domingos · C. cuatro domingos", size=20, gap=8)
e.ex("B1", "選択問題", "B", "待降節は11月29日に始まる",
     "¿Qué se enciende el domingo 29? A. la segunda vela · B. la primera vela · C. el árbol", size=20, gap=8)
e.head("D　CONSTRUIR FRASES", 25)
e.bridge("言葉を並べて正しい文を作ろう。")
e.ex("A2", "文を作る", "El Adviento empieza el domingo 29 de noviembre.", "主語＋動詞＋時間",
     "el Adviento / empieza / el domingo 29 de noviembre → ___", instr="文を作る", size=20, gap=8)
e.ex("B1", "文を作る", "En Madrid brillan las luces de Navidad.", "場所が先、動詞は2番目",
     "en Madrid / brillan / las luces de Navidad → ___", instr="文を作る", size=20, gap=8)
e.ex("B1", "文を作る", "La corona tiene cuatro velas.", "主語＋動詞＋目的語",
     "la corona / tiene / cuatro velas → ___", instr="文を作る", size=20, gap=8)
e.ex("B1", "文の書き換え", "Todos preguntan cuándo se enciende la vela.", "間接疑問では疑問符を使わない。",
     "«¿Cuándo se enciende la vela?» (todos preguntan) → ___", instr="書きかえ", size=20, gap=8)
e.end_report()
p.foot(3)
p.save(f"{OUT}/p3-cultura.svg")
print("P3 saved, exercises so far:", len(REG))

# ================= P4 · DEPORTE (B1) =================
CURPAGE[0] = 4
p = BSPage4()
p.band("DEPORTE　スポーツ", "La Lucerna", "NIVEL B1　La Champions decide y la Liga no para　チャンピオンズリーグが決まる、リーガは止まらない")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1080, tag="P4-main")
f.title("La Champions decide y la Liga no para", 32)
f.byline("De la redacción deportiva de La Lucerna　Nivel de lectura: B1")
f.para("La jornada 5 de la Champions se juega el martes 24 y el miércoles 25 de noviembre. Cinco equipos españoles buscan su sitio: los ocho primeros pasan directos a octavos; del 9 al 24, a la repesca.")
f.para("El Real Madrid llega con 12 puntos y recibe al PSV el martes a las 21:00 en el Bernabéu. El Barça, con 9, viaja a Bakú: el miércoles, a las 18:45, juega contra el Sabah, un debutante. Y el Atlético, con 4, recibe al Viking el miércoles a las 21:00 en el Metropolitano.")
f.para("También juegan el Betis y el Villarreal: el Betis visita al Slovan de Bratislava el martes a las 21:00, y el Villarreal visita al Slavia de Praga el miércoles a las 18:45. En la jornada 4, el Barça ganó 3–0 al Aston Villa, el Madrid 3–2 al AEK y el Atlético perdió 0–2 con el Bayern.")
f.para("Y la Liga no para: la jornada 14 se juega del viernes 27 al lunes 30. El sábado, el Madrid recibe al Alavés a las 21:00; el domingo, el Barça visita al Deportivo a las 16:15 — el mismo día de las elecciones. Y en Cheste, el Gran Premio de motociclismo de la Comunitat Valenciana se corre el domingo a las 14:00.")
f.gloss("la repesca＝プレーオフ · el debutante＝新人 · la jornada＝節 · el Gran Premio＝グランプリ。")
f.end_report()

# col 3: champions box + ¿Y tú? (sequential)
bx = COLX[3]
p.rect(bx, 200, CW, 376, fill=BOX)
p.text(bx + 22, 240, "LA CHAMPIONS, JORNADA 5", 23, "sans", True, OLIVE)
p.para(bx + 22, 282, "Martes 24: Real Madrid–PSV, 21:00; Slovan–Betis, 21:00. Miércoles 25: Sabah–Barça, 18:45; Atlético–Viking, 21:00; Slavia–Villarreal, 18:45. Cinco equipos españoles, dos noches europeas.", 21.5, "serif", False, INK, CW - 44, 1.42)
ey3 = 602
etvous = "¿Y tú? El martes a las 21:00, ¿qué miras: el Madrid–PSV o el Betis en Bratislava? ¿Quién gana la Champions: el Madrid o el Barça? Escribe dos frases en español."
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("火曜21時、どの試合を見る？レアル・マドリー対PSV、それともベティスのアウェー戦？チャンピオンズリーグはどこが優勝する？レアル・マドリー、それともバルサ？スペイン語で二文書いて送ろう。", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(bx, ey3, CW, eh, fill="#f0eee5")
yy3 = ey3 + 16
p.text(bx + 22, yy3 + 26, "¿Y TÚ?　あなたは？", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, "火曜21時、どの試合を見る？レアル・マドリー対PSV、それともベティスのアウェー戦？チャンピオンズリーグはどこが優勝する？レアル・マドリー、それともバルサ？スペイン語で二文書いて送ろう。", 20, "sans", False, GREY, CW - 44, 1.42)
print("P4 col3 ends", ey3 + eh)

# ---- fixture table (full width) ----
ty = 1140
p.text(MX, ty, "LA JORNADA 14　LOS SEIS PARTIDOS DE LA SEMANA　第14節：注目の6試合", 26, "sans", True, OLIVE)
rows = [
    ("VIE 27 · 21:00", "Levante – Racing (abre la jornada 14, en el Ciutat de València)"),
    ("SÁB 28 · 18:30", "Elche – Atlético (el Atlético visita el Martínez Valero)"),
    ("SÁB 28 · 21:00", "Real Madrid – Alavés (en el Bernabéu)"),
    ("DOM 29 · 16:15", "Deportivo – Barcelona (el Barça visita Riazor, día de elecciones)"),
    ("DOM 29 · 21:00", "Real Sociedad – Sevilla (cierra el domingo)"),
    ("LUN 30 · 21:00", "Espanyol – Getafe (cierra la jornada 14)"),
]
yy = ty + 16
for i, (d, m) in enumerate(rows):
    p.rect(MX, yy, RIGHT - MX, 44, fill="#f4efe0" if i % 2 == 0 else "#efe8d2")
    p.text(MX + 18, yy + 29, d, 20.5, "sans", True, OLIVE)
    p.text(MX + 430, yy + 29, m, 21, "serif", False, INK)
    yy += 44
tnote = "Horarios en hora peninsular. La jornada 14 se juega del viernes 27 al lunes 30: estos son sus seis partidos clave; el resto de la jornada, en la web de LaLiga."
p.para(MX, yy + 26, tnote, 20.5, "serif", False, INK, RIGHT - MX, 1.42)

# ---- P4 exercises ----
ey = 1580
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "EJERCICIOS　4ページの練習", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "答えは8ページ　レベル混合の問題もあります。番号で探してください", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P4-ex")
e.head("A　COMPRENSIÓN", 25)
e.bridge("記事を読んで正しい答えを選ぼう。")
e.ex("B1", "選択問題", "A", "レアル・マドリーは勝ち点12でPSVを迎える",
     "El Real Madrid llega a la jornada 5 con... A. 12 puntos · B. 9 puntos · C. 4 puntos", size=20, gap=8)
e.ex("B1", "選択問題", "B", "チャンピオンズリーグ第5節、11月24〜25日",
     "La jornada 5 de la Champions es... A. el 20–21 · B. el 24–25 · C. el 29–30", size=20, gap=8)
e.ex("B1", "選択問題", "C", "バルサはサバフとアウェーで対戦、水曜18:45",
     "El Barça juega contra el Sabah el miércoles a las... A. 21:00 · B. 14:00 · C. 18:45", size=20, gap=8)
e.ex("B1", "選択問題", "B", "バルサはデポルティーボとアウェーで対戦、日曜16:15",
     "El Deportivo–Barça se juega el domingo a las... A. 14:00 · B. 16:15 · C. 21:00", size=20, gap=8)
e.ex("B1", "選択問題", "A", "オートバイのグランプリはチェステで、日曜14:00",
     "El Gran Premio de motociclismo es en... A. Cheste · B. Madrid · C. Sevilla", size=20, gap=8)
e.head("B　LAS PALABRAS", 25)
e.match_set("B1", "単語のペア",
            ["la jornada", "la repesca", "el debutante", "el Gran Premio"],
            ["un equipo que juega por primera vez",
             "una fecha del campeonato, con diez partidos",
             "la carrera grande de motos del domingo",
             "la ronda para los puestos 9 al 24"],
            ["b", "d", "a", "c"],
            ["jornada＝節 b", "repesca＝プレーオフ d", "debutante＝新人 a", "Gran Premio＝グランプリ c"],
            instr="語と意味を結ぶ")
e.head("C　COMPARATIVOS", 25)
e.bridge("比較級か -ísimo 形で補おう。")
e.ex("B1", "文の完成", "más importante", "más + importante（親善試合より大切）",
     "El Madrid–PSV es ___ que un amistoso. (importante)", instr="空所補充", size=20, gap=8)
e.ex("B1", "文の完成", "muchísimos", "muchísimos aficionados＝とても多くのファン",
     "El Bernabéu espera a ___ aficionados. (muchos)", instr="空所補充", size=20, gap=8)
e.ex("B1", "文の完成", "peor", "malo の比較級は peor",
     "Perder en Bakú sería la ___ (malo) noticia de la semana.", instr="空所補充", size=20, gap=8)
e.ex("B1", "文の完成", "mejor", "bueno の比較級は mejor",
     "Ganar la jornada sería la ___ (bueno) noticia del otoño.", instr="空所補充", size=20, gap=8)
e.head("D　EL PRETÉRITO INDEFINIDO", 25)
e.bridge("過去形（pretérito indefinido）に直そう。")
e.ex("B1", "文の書き換え", "El Barça ganó 3–0 al Aston Villa.", "ganar → ganó",
     "El Barça gana 3–0 al Aston Villa. → ___", instr="書きかえ", size=20, gap=8)
e.ex("B1", "文の書き換え", "El Madrid ganó 3–2 al AEK.", "ganar → ganó",
     "El Madrid gana 3–2 al AEK. → ___", instr="書きかえ", size=20, gap=8)
e.ex("B1", "文の書き換え", "El Atlético perdió 0–2 con el Bayern.", "perder → perdió",
     "El Atlético pierde 0–2 con el Bayern. → ___", instr="書きかえ", size=20, gap=8)
e.ex("B1", "文の書き換え", "La Liga volvió el viernes 20.", "volver → volvió",
     "La Liga vuelve el viernes 20. → ___", instr="書きかえ", size=20, gap=8)
e.ex("B1", "文の書き換え", "La jornada 13 cerró el lunes 23.", "cerrar → cerró",
     "La jornada 13 cierra el lunes 23. → ___", instr="書きかえ", size=20, gap=8)
e.end_report()
p.foot(4)
p.save(f"{OUT}/p4-deporte.svg")
print("P4 saved, exercises so far:", len(REG))
