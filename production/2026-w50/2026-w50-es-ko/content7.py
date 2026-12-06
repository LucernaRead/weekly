# -*- coding: utf-8 -*-
# W50 ES x ko fanout (VOL.7) — P7 language focus. Fresh text; golden sentences verbatim from P1–P6.
# Readers' letters: no real letters received at close; Marta example continues
# with disclosure (W49 promise), collection continues; preview is VOL.8.
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P7 · LENGUA (A2/B1/B2) =================
CURPAGE[0] = 7
p = BSPage4()
p.band("LENGUA　언어", "La Lucerna", "언어 집중 탐구　Tres niveles, tres herramientas　세 단계, 세 가지 도구")

# ---- A2 column ----
a = Flow(p, [(COLX[0], CW)], 200, 1560, tag="P7-a2")
a.head("A2　EL PRETÉRITO PERFECTO", 24)
a.para("Para hablar del puente, el pretérito perfecto: «he + participio». «He votado el 29 de noviembre» — ya pasó, pero es esta semana. «He viajado a Madrid» y «he visto las luces».", 21.5)
a.para("El participio: votar → votado, viajar → viajado, ver → visto, encender → encendido. Y ojo: «he» nunca va con infinitivo: «he votar» está mal.", 21.5)
a.bridge("현재완료: he + 과거분사(he votado). he 뒤에는 원형을 쓰지 않아요.")
a.ex("A2", "문장 완성", "He votado", "he + votado(나는 이미 투표했어요)",
     "___ el 29 de noviembre. (votar)", instr="빈칸 채우기", size=20.5, gap=10)
a.ex("A2", "문장 완성", "has viajado", "has + viajado(너는 이미 여행했어요)",
     "¿Tú ___ en el puente? (viajar)", instr="빈칸 채우기", size=20.5, gap=10)
a.ex("A2", "문장 완성", "hemos visto", "hemos + visto(우리는 이미 봤어요)",
     "Nosotros ___ las luces de Madrid. (ver)", instr="빈칸 채우기", size=20.5, gap=10)
a.ex("A2", "객관식", "B", "ver의 과거분사는 불규칙해요: visto",
     "¿Cuál es el participio de «ver»? A. Verado · B. Visto · C. Vido", size=20.5, gap=10)
a.end_report()

# ---- B1 column ----
b = Flow(p, [(COLX[1], CW)], 200, 1560, tag="P7-b1")
b.head("B1　LA NAVIDAD, EN PALABRAS", 24)
b.para("Para hablar de la Navidad, cinco palabras: «el belén», la escena del Nacimiento; «el villancico», la canción de Navidad; «el alumbrado», las luces de la calle; «la caseta», el puesto del mercado; y «la pista de hielo», para patinar en Cibeles.", 21.5)
b.para("Y tres verbos: «encender las luces», «poner el belén» y «cantar un villancico». «El mercado abre hasta el 31» y «la pista abre el 13 de diciembre».", 21.5)
b.bridge("성탄 단어: belén 구유 · villancico 캐럴 · alumbrado 성탄 조명 · caseta 시장 부스 · pista de hielo 아이스링크.")
b.ex("B1", "문장 완성", "belén", "belén = 구유",
     "El ___ del Palacio Real abre el 4 de diciembre.", instr="빈칸 채우기", size=20.5, gap=10)
b.ex("B1", "문장 완성", "villancico", "villancico = 캐럴",
     "Los niños cantan un ___ en el mercado.", instr="빈칸 채우기", size=20.5, gap=10)
b.ex("B1", "문장 완성", "alumbrado", "alumbrado = 성탄 조명",
     "El ___ de Madrid tiene más de 14 millones de bombillas.", instr="빈칸 채우기", size=20.5, gap=10)
b.ex("B1", "객관식", "B", "caseta는 시장 부스예요",
     "Una «caseta» del mercado es... A. una canción · B. un puesto · C. una vela", size=20.5, gap=10)
b.end_report()

# ---- B2 column ----
c = Flow(p, [(COLX[2], CW)], 200, 1560, tag="P7-b2")
c.head("B2　LAS PALABRAS DEL AÑO", 24)
c.para("Cada diciembre, los diccionarios eligen su palabra del año. Cambridge ya eligió «human», «humano», el 18 de noviembre. Collins eligió «mogging» el 3 de noviembre y Dictionary.com, «maxxing» el 25 de octubre. Oxford anuncia la suya el 1 de diciembre, entre cuatro finalistas: «doomerism», «microdrama», «post-literate» y «slopaganda».", 21.5)
c.para("En español, la FundéuRAE elige la palabra del año en diciembre; en 2025 fue «arancel», anunciada el 17 de diciembre. La de 2026 aún no se conoce. Y el nuevo diccionario ya trae «turistificación», «basuraleza» e «influencer».", 21.5)
c.bridge("올해의 단어: human 인간 · mogging/maxxing 모두 인터넷 신조어. FundéuRAE 스페인 올해의 단어는 12월에 발표돼요, 날짜는 아직 정해지지 않았어요.")
c.ex("B2", "문장 완성", "human", "Cambridge 올해의 단어 human",
     "Cambridge eligió «___» como palabra de 2026.", instr="빈칸 채우기", size=20.5, gap=10)
c.ex("B2", "문장 완성", "mogging", "Collins 올해의 단어 mogging",
     "Collins eligió «___» el 3 de noviembre.", instr="빈칸 채우기", size=20.5, gap=10)
c.ex("B2", "문장 완성", "arancel", "FundéuRAE 2025 올해의 단어 arancel",
     "En 2025, la FundéuRAE eligió «___».", instr="빈칸 채우기", size=20.5, gap=10)
c.ex("B2", "객관식", "B", "Oxford는 12월 1일에 올해의 단어를 발표해요",
     "Oxford anuncia su palabra... A. el 25 de octubre · B. el 1 de diciembre · C. el 17 de diciembre", size=20.5, gap=10)
c.end_report()

# ---- col 3: manuscript image + errores + palabra + lectores ----
bx = COLX[3]
image(p, "book_hours.jpg", bx, 200, CW, 120)
cy3 = caption(p, bx, 320, CW, "Un libro de horas medieval: letras decoradas que abrían la oración.",
              "Manuscrito medieval — dominio público")
errs = [
    ("«He votar el 29.»", "→ «He votado el 29.»", "he 뒤에는 과거분사가 와요."),
    ("«La puente es larga.»", "→ «El puente es largo.»", "puente는 남성 명사예요."),
    ("«En diciembre 7 es festivo.»", "→ «El 7 de diciembre es festivo.»", "날짜: el 7 de diciembre."),
    ("«Cuando se sabrá el resultado.»", "→ «Cuando se sepa el resultado.»", "cuando + 미래 접속법."),
]
ey0 = cy3 + 24
_sim = 216 + 44
for _w, _r, _n in errs:
    _sim += 17 + len(wrap(_w, "serif", True, 21.5, CW - 44)) * 21.5 * 1.36 \
          + 17 + len(wrap(_r, "serif", False, 20.5, CW - 44)) * 20.5 * 1.36 \
          + 16 + len(wrap(_n, "sans", False, 19.5, CW - 44)) * 19.5 * 1.36 + 4
eh = _sim - 200 + 12
p.rect(bx, ey0, CW, eh, fill=BOX)
yy3 = ey0 + 16
p.text(bx + 22, yy3 + 26, "ERRORES TÍPICOS　흔한 실수", 23, "sans", True, OLIVE)
yy3 += 44
for wrong, right, cn in errs:
    yy3 = p.para(bx + 22, yy3 + 17, wrong, 21.5, "serif", True, OLIVE, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 17, right, 20.5, "serif", False, INK, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 16, cn, 19.5, "sans", False, GREY, CW - 44, 1.36) + 4
wy = ey0 + eh + 16
wt = "« el décimo » es la décima parte de un billete de lotería: cuesta 20 euros y con él se gana El Gordo, 400.000 euros."
wh = 62 + len(wrap(wt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("décimo = 복권(10분의 1장): 한 장에 20유로, El Gordo에 당첨되면 40만 유로예요.", "sans", False, 20, CW - 44)) * 29 + 42
p.rect(bx, wy, CW, wh, fill="#f0eee5")
yy3 = wy + 16
p.text(bx + 22, yy3 + 26, "LA PALABRA　이번 주 단어", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, wt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, "décimo = 복권(10분의 1장): 한 장에 20유로, El Gordo에 당첨되면 40만 유로예요.", 20, "sans", False, GREY, CW - 44, 1.42)
ly = wy + wh + 16
lt = "«¡Hola! Soy Marta, estudio español en Pekín. He comprado un décimo de El Gordo y he visto las luces de Madrid por internet. El domingo 13 veré la tercera vela. ¡Gracias por el periódico!» — Marta （ejemplo, escrito por la redacción）"
ld = "Nota de la redacción: sin cartas reales al cierre, publicamos este ejemplo; la promesa pasa al VOL.8. ¡Escríbenos!"
ldcn = "편집부 알림: 마감 때까지 실제 편지가 도착하지 않아서 이번 호에는 예시 편지를 실어요. 약속은 VOL.8로 이어져요. 편지를 보내 주세요!"
lh = 62 + len(wrap(lt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap(ld, "serif", False, 20, CW - 44)) * 29 + 10 + len(wrap(ldcn, "sans", False, 20, CW - 44)) * 29 + 42
p.rect(bx, ly, CW, lh, fill=BOX)
yy3 = ly + 16
p.text(bx + 22, yy3 + 26, "CARTAS DE LOS LECTORES", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, lt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
yy3 = p.para(bx + 22, yy3 + 20, ld, 20, "serif", False, GREY, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, ldcn, 20, "sans", False, GREY, CW - 44, 1.42)
print("P7 col3 ends", ly + lh)

# ---- frases de la semana (verbatim from this issue) ----
fy = ly + lh + 20
p.hline(MX, RIGHT, fy - 14, OLIVE, 2)
p.text(MX, fy + 24, "FRASES DE LA SEMANA　이번 주 명문장(이번 호 본문에서 그대로 가져왔어요)", 27, "sans", True, OLIVE)
quotes = [
    ("«El escrutinio general es del 4 al 7 de diciembre.»", "공식 개표는 12월 4–7일에 진행돼요.", "1쪽"),
    ("«Las nuevas Cortes se constituyen el 23 de diciembre.»", "새 의회는 12월 23일에 출범해요.", "1쪽"),
    ("«El martes 8 es festivo en toda España.»", "12월 8일 화요일은 전국 휴일이에요.", "2쪽"),
    ("«El mercado de la Plaza Mayor abre hasta el 31 de diciembre.»", "마요르 광장 성탄 시장은 12월 31일까지 열려요.", "2쪽"),
    ("«La tercera vela se enciende el domingo 13 de diciembre.»", "대림 시기 세 번째 초는 12월 13일 일요일에 밝혀요.", "3쪽"),
    ("«La jornada 16 se juega del viernes 11 al lunes 14 de diciembre.»", "라리가 제16라운드는 12월 11일 금요일부터 14일 월요일까지 열려요.", "4쪽"),
    ("«GTA VI salió el 19 de noviembre de 2026.»", "GTA VI는 2026년 11월 19일에 출시됐어요.", "5쪽"),
    ("«Leer un resultado es leer también su fecha.»", "결과를 읽으려면 날짜도 함께 읽어야 해요.", "6쪽"),
]
colw = (RIGHT - MX - GUT) // 2
for i, (q, cn, pg) in enumerate(quotes):
    cx = MX + (i // 4) * (colw + GUT)
    cyq = fy + 60 + (i % 4) * 108
    yyq = p.para(cx, cyq + 21, q, 21.5, "serif", False, INK, colw, 1.38)
    p.para(cx, yyq + 20, cn + " (" + pg + ")", 19.5, "sans", False, GREY, colw, 1.35)

# ---- próxima semana ----
py = fy + 60 + 3 * 108 + 95 + 20
p.rect(MX, py, RIGHT - MX, 96, fill=CLOTH)
p.text(MX + 28, py + 40, "LA PRÓXIMA SEMANA　다음 호 예고 (VOL.8)", 24, "sans", True, ONCLOTH)
p.para(MX + 28, py + 76, "El Gordo, la Navidad en las calles y tus cartas. Además: la Champions sigue y el año se cierra con cine. ¡Hasta el lunes!", 21, "serif", False, "#cac8ba", RIGHT - MX - 56, 1.36)
p.foot(7)
p.save(f"{OUT}/p7-lengua.svg")
print("P7 saved, exercises so far:", len(REG))
