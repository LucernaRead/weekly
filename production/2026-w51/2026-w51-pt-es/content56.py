# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P5 · JOVENS (B1) =================
CURPAGE[0] = 5
p = BSPage4()
p.band("JOVENS", "A Lucerna", "NÍVEL B1 · A Fuvest e o Enem")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1560, tag="P5-main")
f.title("Fuvest: a redação foi sobre a mortalidade — e agora, a espera", 32)
f.byline("Da redação da Lucerna　Nível de leitura: B1")
f.para("No domingo, 6, a segunda fase da Fuvest começou com um tema filosófico: os candidatos escolheram entre uma dissertação sobre «O ser humano é mortal, mas suas criações, nem sempre» e uma narrativa, em primeira pessoa, que descrevesse a aparência de G.H., a personagem de «A paixão segundo G.H.», de Clarice Lispector — a autora não descreve a personagem no romance. No domingo, foram 10 questões discursivas de português e a redação, que valem 100 pontos. Hoje, segunda, 7, é o segundo dia: 12 questões das matérias específicas, que também valem 100 pontos. Os portões abrem às 12h e fecham às 13h; a prova dura 4 horas. São cerca de 31,7 mil convocados para 8.147 vagas na USP. A abstenção no primeiro dia foi de 6,5%. A primeira chamada sai em 26 de janeiro de 2027.")
f.para("E a Unesp também decide a semana: no domingo, 13, e na segunda, 14, é a segunda fase — 36 questões discursivas e a redação, nas mesmas 35 cidades da primeira fase. São 65.706 candidatos para 5.850 vagas — e Medicina foi ampliada de 90 para 105 vagas. O resultado da primeira fase e os locais da segunda fase saem nesta segunda, 7. O resultado final sai em 27 de janeiro de 2027.")
f.para("E o Enem tem uma segunda chance: na terça, 15, e na quarta, 16, é a reaplicação — só para quem teve o pedido aprovado pelo Inep. O pedido era para quem perdeu a prova por problema logístico ou por doença infectocontagiosa prevista no edital, como covid-19 e influenza. O prazo de pedido terminou em 20 de novembro e o resultado saiu em 27 de novembro. Cada candidato refaz só a prova do dia em que foi prejudicado: na terça, 15, são 45 questões de linguagens, 45 de ciências humanas e a redação, com tema diferente, em 5 horas e 30 minutos; na quarta, 16, são 90 questões — 45 de matemática e 45 de ciências da natureza — em 5 horas. As notas do Enem 2026 saem em 18 de janeiro de 2027.")
f.para("E o fim de semana foi de festival: o Primavera Sound São Paulo 2026, em Interlagos, reuniu Gorillaz, The Strokes, FKA twigs e Lily Allen no sábado, 5, e no domingo, 6. Ed Sheeran fez dois shows no Nubank Parque, com o dia 5 esgotado. E Djavan lotou o Pacaembu no sábado, 12, e no domingo, 13, celebrando 50 anos de carreira.")
f.box("O PLANO DA ESPERA", [
    ("1. Anote as datas: Fuvest, 1ª chamada em 26 de janeiro", "serif", False, INK, 21, 1.36),
    ("2. Unesp: resultado final em 27 de janeiro", "serif", False, INK, 21, 1.36),
    ("3. Enem: notas em 18 de janeiro de 2027", "serif", False, INK, 21, 1.36),
    ("4. Reaplicação: só quem teve o pedido aprovado", "serif", False, INK, 21, 1.36),
    ("5. Descanse: a prova acabou, a espera começou", "serif", False, INK, 21, 1.36),
])
f.gloss("vestibular — el examen para entrar en la universidad · redação — el texto disertativo · convocado — el candidato llamado a la siguiente fase · vaga — la plaza en la universidad · chamada — la lista de los aprobados.")
f.end_report()

# col 3: facts + e você + estudo.jpg (sequential)
ix = COLX[3]
facts = ["A Fuvest tem cerca de 31,7 mil convocados para a 2ª fase.",
         "A Unesp tem 65.706 candidatos para 5.850 vagas.",
         "O Enem tem reaplicação na terça, 15, e na quarta, 16."]
sy3 = 200
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 12 for t in facts) + 32
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "OS JOVENS EM NÚMEROS", 24, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ey3 = sy3 + sh + 26
etvous = "¿Y tú? ¿Hiciste la Fuvest el domingo — o fuiste al Primavera Sound? Escribe dos frases en portugués."
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + 20
p.rect(ix, ey3, CW, eh, fill="#f0eee5")
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "E VOCÊ?", 24, "sans", True, OLIVE)
yy3 += 52
p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42)
iy3 = ey3 + eh + 26
image(p, "estudo.jpg", ix, iy3, CW, 280)
caption(p, ix, iy3 + 280, CW,
        "Estudiantes en una biblioteca: el domingo 6 fue la segunda fase de la Fuvest — portugués y redacción.",
        "Foto: Gary Todd / Wikimedia Commons — CC0")
print("P5 col3 ends", iy3 + 280 + 110)

# ---- P5 exercises ----
ey = 1620
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "EXERCÍCIOS", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Las respuestas están en la página 8", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P5-ex")
e.head("A　COMPREENSÃO", 25)
e.bridge("Lee el texto de la página 5 y elige la respuesta correcta.")
e.ex("B1", "Opción múltiple", "A", "La segunda fase es el domingo 6 y el lunes 7.",
     "A segunda fase da Fuvest é... A. no domingo, 6, e na segunda, 7 · B. no sábado, 5 · C. em janeiro", size=20, gap=8)
e.ex("B1", "Opción múltiple", "B", "La redacción era sobre la mortalidad o sobre G.H., de Clarice Lispector.",
     "A redação da Fuvest foi sobre... A. o Natal · B. a mortalidade ou G.H., de Clarice Lispector · C. o futebol", size=20, gap=8)
e.ex("B1", "Opción múltiple", "A", "La Unesp tiene 65.706 candidatos para 5.850 plazas.",
     "A Unesp tem... A. 65.706 candidatos para 5.850 vagas · B. 31,7 mil candidatos · C. 80 vagas", size=20, gap=8)
e.ex("B1", "Opción múltiple", "A", "La repetición del Enem es el martes 15 y el miércoles 16.",
     "A reaplicação do Enem é... A. na terça, 15, e na quarta, 16 · B. só no sábado · C. em janeiro", size=20, gap=8)
e.ex("B1", "Opción múltiple", "B", "La repetición es solo para quien tuvo la solicitud aprobada por el Inep.",
     "A reaplicação do Enem é... A. para todo mundo · B. só para quem teve o pedido aprovado · C. só para quem faltou sem motivo", size=20, gap=8)
e.head("B　AS PALAVRAS DO TEXTO", 25)
e.bridge("Usa las palabras del cuadro.")
e.para("vestibular · redação · convocados · vagas · chamada · portões", 20, "sans", True, OLIVE, 1.35, 6)
e.ex("B1", "Completar la frase", "vestibular", "vestibular = el examen para entrar en la universidad",
     "A Fuvest é o ___ da USP.", instr="Completa", size=20, gap=8)
e.ex("B1", "Completar la frase", "redação", "redação = el texto disertativo",
     "No domingo, os candidatos fazem a ___.", instr="Completa", size=20, gap=8)
e.ex("B1", "Completar la frase", "convocados", "convocado = el candidato llamado a la siguiente fase",
     "São cerca de 31,7 mil ___ para a segunda fase.", instr="Completa", size=20, gap=8)
e.ex("B1", "Completar la frase", "vagas", "vaga = la plaza en la universidad",
     "A Unesp tem 5.850 ___ para 65.706 candidatos.", instr="Completa", size=20, gap=8)
e.ex("B1", "Completar la frase", "chamada", "chamada = la lista de los aprobados",
     "A primeira ___ sai em 26 de janeiro de 2027.", instr="Completa", size=20, gap=8)
e.ex("B1", "Completar la frase", "portões", "portão = la entrada del lugar del examen",
     "Os ___ fecham às 13h.", instr="Completa", size=20, gap=8)
e.head("C　O FUTURO DO PRESENTE", 25)
e.bridge("Completa con el verbo en futuro (futuro del presente).")
e.ex("B1", "Completar la frase", "sairá", "sair en futuro: sairá",
     "A primeira chamada ___ (sair) em 26 de janeiro de 2027.", instr="Completa", size=20, gap=8)
e.ex("B1", "Completar la frase", "sairá", "sair en futuro: sairá",
     "O resultado da Unesp ___ (sair) em 27 de janeiro de 2027.", instr="Completa", size=20, gap=8)
e.ex("B2", "Completar la frase", "sairão", "sair en futuro (ellas): sairão",
     "As notas do Enem ___ (sair) em 18 de janeiro de 2027.", instr="Completa", size=20, gap=8)
e.ex("B2", "Completar la frase", "começará", "começar en futuro: começará",
     "A espera ___ (começar) agora — e vai até janeiro.", instr="Completa", size=20, gap=8)
e.head("D　VERDADEIRO OU FALSO?", 25)
e.ex("B1", "Verdadero o falso", "Verdadeiro", "Correcto: la segunda fase dura dos días.",
     "A segunda fase da Fuvest tem dois dias de prova. Verdadeiro ou falso?", instr="Responde", size=20, gap=8)
e.ex("B1", "Verdadero o falso", "Falso", "Incorrecto: la repetición es solo para quien tuvo la solicitud aprobada.",
     "A reaplicação do Enem é para todo mundo que faltou. Verdadeiro ou falso?", instr="Responde", size=20, gap=8)
e.ex("B2", "Verdadero o falso", "Falso", "Incorrecto: el Primavera Sound fue el sábado 5 y el domingo 6.",
     "O Primavera Sound foi só no sábado, 5. Verdadeiro ou falso?", instr="Responde", size=20, gap=8)
e.end_report()
p.foot(5)
p.save(f"{OUT}/p5-jovens.svg")
print("P5 saved, exercises so far:", len(REG))

# ================= P6 · APROFUNDAMENTO (B2) =================
CURPAGE[0] = 6
p = BSPage4()
p.band("APROFUNDAMENTO", "A Lucerna", "NÍVEL B2 · A covid volta a subir")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1520, tag="P6-main")
f.title("A covid volta a subir — e a vacina volta à conversa", 32)
f.byline("Da redação da Lucerna　Nível de leitura: B2")
f.para("O boletim InfoGripe da Fiocruz, de quinta, 3 de dezembro, traz um alerta: as internações por Síndrome Respiratória Aguda Grave (SRAG) causada por covid-19 estão crescendo em dez estados — Bahia, Mato Grosso, Mato Grosso do Sul, Goiás, Minas Gerais, São Paulo, Rio de Janeiro, Espírito Santo, Paraná e Santa Catarina — e no Distrito Federal. A alta está ligada à circulação da linhagem PJ.2.1, monitorada pela Organização Mundial da Saúde desde 19 de novembro, e à baixa adesão aos reforços de vacina entre os idosos.")
f.para("O número que mais chama a atenção é este: nas últimas quatro semanas, a covid-19 respondeu por 50,4% dos óbitos por SRAG com vírus identificado — mais da metade. Em 2026, o país já registrou 8.193 mortes por SRAG. Não é um número pequeno: é o sinal de que o vírus continua a circular e a matar, mesmo depois de anos de pandemia.")
f.para("E o Ministério da Saúde passou a enviar mensagens por WhatsApp para incentivar a vacinação. O recado é simples e tem data: antes das festas de fim de ano, quem é idoso deve tomar o reforço. Dezembro é o mês dos encontros — a ceia, a família, a viagem — e é também o mês em que o vírus encontra mais gente junta.")
f.para("E a lição desta página é a mesma da página 2: diante de um número, faça três perguntas — quem prevê, quando e se é previsão ou fato. O boletim da Fiocruz é um fato de quinta, 3 de dezembro. A linhagem PJ.2.1 é um fato monitorado desde 19 de novembro. E o reforço da vacina é uma decisão — a sua, antes do Natal.")
f.gloss("internação — quedarse en el hospital para recibir tratamiento · linhagem — una variante del virus · adesão — cuántas personas se vacunan · reforço — una nueva dosis de la vacuna · óbito — la muerte registrada.")
f.end_report()

# col 3: timeline + ler os números (sequential, measured)
bx = COLX[3]
p.rect(bx, 200, CW, 654, fill=BOX)
p.text(bx + 22, 240, "O CAMINHO ATÉ A ALTA", 22, "sans", True, OLIVE)
steps = [
    ("19 NOV.", "A OMS passa a monitorar a linhagem PJ.2.1."),
    ("3 DEZ.", "O boletim InfoGripe da Fiocruz traz o alerta."),
    ("10 ESTADOS", "A alta das internações graves por covid-19."),
    ("+ DF", "O Distrito Federal também registra alta."),
    ("50,4%", "A covid nas mortes por SRAG, em 4 semanas."),
    ("8.193", "As mortes por SRAG no Brasil em 2026."),
]
sy3 = 282
for w, t in steps:
    p.text(bx + 22, sy3 + 21, w, 20, "sans", True, OLIVE)
    sy3 = p.para(bx + 164, sy3 + 21, t, 21, "serif", False, INK, CW - 186, 1.4) + 16
by3 = 866
bb = ("Diante de um número, faça três perguntas: quem prevê? Quando? "
      "É previsão ou fato? Sem essas respostas, um número diz pouco.")
bh = 62 + len(wrap(bb, "serif", False, 21.5, CW - 44)) * 30.5 + 16
p.rect(bx, by3, CW, bh, fill="#f0eee5")
yy3 = by3 + 16
p.text(bx + 22, yy3 + 26, "LER OS NÚMEROS", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, bb, 21.5, "serif", False, INK, CW - 44, 1.42)
print("P6 col3 ends", by3 + bh)

# ---- charts: a covid nas mortes por SRAG + o que os números dizem ----
gy = 1566
p.hline(MX, RIGHT, gy - 18, OLIVE, 2)
p.text(MX, gy + 10, "A COVID NAS MORTES POR SRAG　(últimas quatro semanas, vírus identificado)", 26, "sans", True, OLIVE)
bw_ = 2 * CW + GUT
# left box: covid 50,4% vs outros vírus 49,6% (scale 7 px per ponto)
bx1 = MX
p.rect(bx1, gy + 28, bw_, 322, fill=BOX)
p.text(bx1 + 22, gy + 68, "DE CADA 100 MORTES POR SRAG", 21, "sans", True, INK)
sal = [("Covid-19", 50.4), ("Outros vírus", 49.6)]
yy = gy + 100
for lab, v in sal:
    p.text(bx1 + 22, yy + 24, lab, 20, "serif", True, INK)
    labw = text_w(lab, "serif", True, 20)
    p.rect(bx1 + 40 + labw, yy + 6, v * 7, 22, fill=OLIVE)
    p.text(bx1 + 58 + labw + v * 7, yy + 24, f"{v:.1f}%".replace(".", ","), 20.5, "serif", False, INK)
    yy += 44
p.para(bx1 + 22, gy + 248, "A covid-19 respondeu por 50,4% dos óbitos por SRAG com vírus identificado nas últimas quatro semanas — mais da metade.", 19.5, "serif", False, INK, bw_ - 44, 1.4)
p.para(bx1 + 22, gy + 322 - 12, "Fonte: boletim InfoGripe da Fiocruz, de 3 de dezembro de 2026.", 17.5, "sans", False, GREY, bw_ - 44, 1.3)
# right box: o que os números dizem
bx2 = COLX[2]
p.rect(bx2, gy + 28, bw_, 322, fill=BOX)
p.text(bx2 + 22, gy + 68, "O QUE OS NÚMEROS DIZEM", 21, "sans", True, INK)
doms = [
    "Dizem — a covid volta a subir em 10 estados e no DF.",
    "Dizem — 50,4% das mortes por SRAG com vírus identificado.",
    "Não dizem — quantos casos leves existem.",
    "Não dizem — o que vai acontecer no Natal.",
]
yy = gy + 100
for t in doms:
    p.text(bx2 + 22, yy + 24, t, 20, "serif", False, INK)
    yy += 40
p.para(bx2 + 22, gy + 322 - 34, "Fonte: boletim InfoGripe da Fiocruz — a alta é um fato de 3 de dezembro.", 17.5, "sans", False, GREY, bw_ - 44, 1.3)

# ---- P6 exercises ----
ey = 1930
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "EXERCÍCIOS", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Las respuestas están en la página 8", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P6-ex")
e.head("A　LER OS GRÁFICOS", 25)
e.bridge("Mira los dos cuadros de arriba y elige la respuesta correcta.")
e.ex("B2", "Opción múltiple", "B", "La covid respondió por el 50,4 % de las muertes por SRAG.",
     "A covid-19 respondeu por... A. 49,6% · B. 50,4% · C. 8,193%", size=17, gap=0)
e.ex("B2", "Opción múltiple", "B", "Los otros virus respondieron por el 49,6 %.",
     "Os outros vírus responderam por... A. 50,4% · B. 49,6% · C. 19,6%", size=17, gap=0)
e.ex("B2", "Opción múltiple", "A", "En 2026, el país registró 8.193 muertes por SRAG.",
     "Em 2026, o país registrou... A. 8.193 mortes por SRAG · B. 50,4 mortes · C. 10 mortes", size=17, gap=0)
e.ex("B2", "Opción múltiple", "B", "El aumento es en diez estados y en el Distrito Federal.",
     "A alta das internações é em... A. só São Paulo · B. dez estados e no DF · C. só no DF", size=17, gap=0)
e.ex("B2", "Opción múltiple", "B", "La OMS vigila el linaje PJ.2.1 desde el 19 de noviembre.",
     "A OMS monitora a linhagem PJ.2.1 desde... A. 3 de dezembro · B. 19 de novembro · C. 1º de janeiro", size=17, gap=0)
e.ex("B2", "Opción múltiple", "A", "El boletín InfoGripe es del 3 de diciembre de 2026.",
     "O boletim InfoGripe é de... A. 3 de dezembro de 2026 · B. 3 de novembro · C. 19 de novembro", size=17, gap=0)
e.head("B　COMPREENSÃO", 25)
e.ex("B2", "Opción múltiple", "A", "El aumento: PJ.2.1 + baja adhesión a los refuerzos.",
     "A alta está ligada a... A. à linhagem PJ.2.1 e à baixa adesão aos reforços · B. só ao frio · C. só ao Natal", size=17, gap=0)
e.ex("B2", "Opción múltiple", "A", "El Ministerio empezó a enviar mensajes por WhatsApp para incentivar la vacunación.",
     "O Ministério da Saúde passou a... A. enviar mensagens por WhatsApp · B. fechar as escolas · C. cancelar o Natal", size=17, gap=0)
e.ex("B2", "Opción múltiple", "A", "El refuerzo se recomienda antes de las fiestas de fin de año, para las personas mayores.",
     "O reforço da vacina é recomendado... A. antes das festas, para os idosos · B. só em janeiro · C. só para os jovens", size=17, gap=0)
e.ex("B2", "Opción múltiple", "A", "El 50,4 % es la parte de la covid en las muertes por SRAG con virus identificado.",
     "O número 50,4%, na página 6, mede... A. a parte da covid nas mortes por SRAG · B. a parte dos outros vírus · C. os casos leves", size=17, gap=0)
e.head("C　OS TEMPOS DO TEXTO", 25)
e.bridge("Completa con la forma correcta del verbo.")
e.ex("B2", "Completar la frase", "estão", "estar en presente (ellas): estão",
     "As internações ___ (estar) crescendo em dez estados.", instr="Completa", size=17, gap=0)
e.ex("B2", "Completar la frase", "respondeu", "responder en pasado (ella): respondeu",
     "A covid ___ (responder) por 50,4% dos óbitos.", instr="Completa", size=17, gap=0)
e.ex("B2", "Completar la frase", "registrou", "registrar en pasado (él): registrou",
     "O país ___ (registrar) 8.193 mortes por SRAG em 2026.", instr="Completa", size=17, gap=0)
e.ex("B2", "Completar la frase", "passou", "passar en pasado (él): passou",
     "O Ministério ___ (passar) a enviar mensagens por WhatsApp.", instr="Completa", size=17, gap=0)
e.head("D　AS PALAVRAS DA PROVA", 25)
e.bridge("Usa las palabras del cuadro: internação · linhagem · adesão · reforço")
e.ex("B2", "Completar la frase", "linhagem", "linhagem = una variante del virus",
     "A ___ PJ.2.1 é monitorada pela OMS desde 19 de novembro.", instr="Completa", size=17, gap=0)
e.ex("B2", "Completar la frase", "internações", "internações = estancia en el hospital para tratarse",
     "As ___ por covid-19 estão crescendo em dez estados.", instr="Completa", size=17, gap=0)
e.ex("B2", "Completar la frase", "adesão", "adesão = cuántas personas se vacunan",
     "A baixa ___ aos reforços preocupa os idosos.", instr="Completa", size=17, gap=0)
e.ex("B2", "Completar la frase", "reforço", "reforço = una nueva dosis de la vacuna",
     "Os idosos devem tomar o ___ antes das festas.", instr="Completa", size=17, gap=0)
e.end_report()
p.foot(6)
p.save(f"{OUT}/p6-aprofundamento.svg")
print("P6 saved, exercises so far:", len(REG))
