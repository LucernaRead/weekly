# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P5 · GIOVANI (B1) =================
CURPAGE[0] = 5
p = BSPage4()
p.band("GIOVANI　청년", "La Lucerna", "LIVELLO B1　Le ricerche dell'anno　올해의 검색어")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1560, tag="P5-main")
f.title("«Cosa vuol dire six seven?»", 37)
f.byline("Dalla redazione de La Lucerna　Livello: B1")
f.para("Che cosa hanno cercato gli italiani su Google nel 2026? La classifica «Un anno di ricerche» è uscita a dicembre e la domanda più cercata è «Cosa vuol dire six seven»: è l'espressione dei giovanissimi sui social, un tormentone senza un significato preciso, nato da una canzone e diventato un gioco tra amici. I grandi non capiscono, i ragazzi ridono: è sempre così.")
f.para("Attenzione, però: la classifica di Google non dice che cosa cerchiamo di più in assoluto, ma che cosa è cresciuto di più rispetto all'anno scorso. Tra gli sportivi, il nome più cercato è Jannik Sinner, e cinque dei primi dieci sono tennisti: il tennis è lo sport dei giovani italiani. Tra i cantanti, primo è Sal Da Vinci: l'effetto Sanremo si vede anche nelle ricerche.")
f.para("E i libri sotto l'albero? Nelle librerie, a metà dicembre, in testa alla classifica ci sono «La mia storia» di Valentino Rossi, «Vieni, torniamo a casa» di Fabio Volo e «La casa dei respiri» di Donato Carrisi. Un libro è ancora il regalo di Natale più facile: non serve la taglia giusta!")
f.para("E la musica? Venerdì 11 dicembre Primogenito e Santamarea hanno vinto tra i Giovani di Sanremo e a febbraio saliranno sul palco dell'Ariston con i Big. Per due giovani artisti, il regalo di Natale è arrivato in anticipo: il palco più famoso d'Italia.")
f.para("E in televisione? Sabato 19 dicembre, nella finale di «Ballando con le Stelle» su Rai 1, hanno vinto Noemi Bocchi e Giovanni Pernice, con il 52% dei voti contro il 48% di Aurora Ramazzotti e Nikita Perotti. E Alex Fontana, vincitore di X Factor il 3 dicembre, prepara il suo primo disco: per i giovani cantanti italiani, dicembre è il mese dei sogni che si realizzano.", 23.5)
f.para("La lezione per chi studia l'italiano? Le parole nuove nascono sui social e arrivano in televisione in poche settimane. «Six seven» oggi, domani chissà: la lingua dei giovani corre veloce, e il giornale corre con lei.", 23.5)
f.box("IL PIANO DELLA SETTIMANA", [
    ("1. Lunedì: lo slalom in notturna in Alta Badia", "serif", False, INK, 21, 1.36),
    ("2. Martedì: la finale di Supercoppa a San Siro", "serif", False, INK, 21, 1.36),
    ("3. Mercoledì: la 3Tre di Campiglio, in notturna", "serif", False, INK, 21, 1.36),
    ("4. Venerdì: Natale, tre film nuovi al cinema", "serif", False, INK, 21, 1.36),
    ("5. Sabato: Santo Stefano, pallavolo e basket", "serif", False, INK, 21, 1.36),
])
f.para("E a Natale, tra un pranzo e un film, i giovani italiani faranno quello che fanno sempre: messaggi, foto e video con gli amici. La domanda del 2027, forse, nascerà proprio durante queste feste.", 23.5)
f.gloss("il tormentone · la classifica · in assoluto · la taglia · in anticipo.")
f.end_report()

ix = COLX[3]
image(p, "concerto.jpg", ix + 81, 200, 260, 330)
cy3 = caption(p, ix + 81, 530, 260, "관객 앞 무대의 가수: 2월에는 조바니 두 명이 아리스톤 무대에 올라요.",
              "사진: Austin Neill — 위키미디어 공용, CC0")
facts = ["«Six seven»: la domanda più cercata del 2026.",
         "Sinner: lo sportivo più cercato; cinque tennisti su dieci.",
         "Sanremo Giovani: vincono Primogenito e Santamarea."]
sy3 = cy3 + 24
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 12 for t in facts) + 32
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "I GIOVANI IN NUMERI　숫자로", 24, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ey3 = sy3 + sh + 26
etvous = "E tu? Che cosa hai cercato di più quest'anno? 이탈리아어로 두 문장을 써 보세요."
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + 20
p.rect(ix, ey3, CW, eh, fill=BOX)
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "E TU?　당신은요?", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
print("P5 col3 ends", ey3 + eh)

ey = 1620
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "ESERCIZI　5면 연습", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "정답은 8면에 있어요 · 번호로 찾으세요", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P5-ex")
e.head("A　COMPRENSIONE", 25)
e.bridge("5면을 읽고 정답을 고르세요.")
e.ex("B1", "객관식", "A", "가장 많이 검색된 질문은 «Cosa vuol dire six seven»이에요.",
     "La domanda più cercata del 2026 è... A. «Cosa vuol dire six seven» · B. «Chi vince Sanremo» · C. «Quando è Natale»", size=20, gap=8)
e.ex("B1", "객관식", "C", "가장 많이 검색된 스포츠 선수는 야닉 시너예요.",
     "Lo sportivo più cercato è... A. Valentino Rossi · B. Fabio Volo · C. Jannik Sinner", size=20, gap=8)
e.ex("B1", "객관식", "A", "순위는 총량이 아니라 증가를 재요.",
     "La classifica di Google misura... A. la crescita delle ricerche · B. il totale delle ricerche · C. i libri venduti", size=20, gap=8)
e.ex("B1", "객관식", "A", "«La mia storia»는 발렌티노 로시의 책이에요.",
     "«La mia storia» è il libro di... A. Valentino Rossi · B. Donato Carrisi · C. Fabio Volo", size=20, gap=8)
e.ex("B1", "객관식", "B", "프리모제니토와 산타마레아가 조바니 부문에서 우승해요.",
     "Tra i Giovani di Sanremo vincono... A. Florinda e Petit · B. Primogenito e Santamarea · C. Lens e Nausica", size=20, gap=8)
e.keep_next(260)
e.head("B　LE PAROLE DEL TESTO", 25)
e.bridge("본문의 단어로 채우세요. 주의: 어떤 단어는 복수형이 돼요.")
e.para("tormentone · classifica · taglia · palco · ricerca · regalo", 20, "sans", True, OLIVE, 1.35, 6, split=False)
e.ex("B1", "문장을 완성하세요", "tormentone", "tormentone = 모두가 따라 하는 유행어",
     "«Six seven» è il ___ dei giovanissimi sui social.", instr="빈칸 채우기", size=20, gap=8)
e.ex("B1", "문장을 완성하세요", "classifica", "classifica = 1위부터 순서대로 적은 목록",
     "La ___ di Google è uscita a dicembre.", instr="빈칸 채우기", size=20, gap=8)
e.ex("B1", "문장을 완성하세요", "taglia", "책 선물에는 맞는 사이즈가 필요 없어요.",
     "Per regalare un libro non serve la ___ giusta.", instr="빈칸 채우기", size=20, gap=8)
e.ex("B1", "문장을 완성하세요", "palco", "palco = 가수가 노래하는 곳",
     "A febbraio i due Giovani saliranno sul ___ dell'Ariston.", instr="빈칸 채우기", size=20, gap=8)
e.ex("B1", "문장을 완성하세요", "ricerche", "ricerche = 구글에 묻는 질문들",
     "«Un anno di ___» è la classifica di Google.", instr="빈칸 채우기", size=20, gap=8)
e.ex("B1", "문장을 완성하세요", "regalo", "책은 쉬운 크리스마스 선물이에요.",
     "Un libro è ancora il ___ di Natale più facile.", instr="빈칸 채우기", size=20, gap=8)
e.keep_next(200)
e.head("C　IL FUTURO", 25)
e.bridge("단순미래(futuro semplice)로 채우세요.")
e.ex("B1", "문장을 완성하세요", "vedremo", "vedere의 단순미래, noi: vedremo",
     "Martedì 22 dicembre noi ___ (vedere) la finale a San Siro.", instr="빈칸 채우기", size=20, gap=8)
e.ex("B2", "문장을 완성하세요", "ci saranno", "esserci의 단순미래, 복수: ci saranno",
     "A Sanremo ___ (esserci) 25 Campioni.", instr="빈칸 채우기", size=20, gap=8)
e.ex("B1", "문장을 완성하세요", "canteranno", "cantare의 단순미래, loro: canteranno",
     "Primogenito e Santamarea ___ (cantare) all'Ariston.", instr="빈칸 채우기", size=20, gap=8)
e.ex("B2", "문장을 완성하세요", "durerà", "durare의 단순미래: durerà",
     "La finale ___ (durare) tutta la sera.", instr="빈칸 채우기", size=20, gap=8)
e.keep_next(430)
e.head("D　VERO O FALSO?", 25)
e.ex("B1", "참 거짓 판단", "Vero", "가장 많이 검색된 스포츠 선수 열 명 중 다섯 명이 테니스 선수예요.",
     "Cinque dei primi dieci sportivi cercati sono tennisti. Vero o falso?", instr="참 거짓 판단", size=20, gap=8)
e.ex("B1", "참 거짓 판단", "Falso", "«Six seven»에는 정확한 뜻이 없어요.",
     "«Six seven» ha un significato preciso e chiaro. Vero o falso?", instr="참 거짓 판단", size=20, gap=8)
e.ex("B2", "참 거짓 판단", "Falso", "순위는 총량이 아니라 증가를 재요.",
     "La classifica di Google dice che cosa cerchiamo di più in assoluto. Vero o falso?", instr="참 거짓 판단", size=20, gap=8)
e.end_report()
p.foot(5)
p.save(f"{OUT}/p5-giovani.svg")
print("P5 saved, exercises so far:", len(REG))

# ================= P6 · APPROFONDIMENTO (B2) =================
CURPAGE[0] = 6
p = BSPage4()
p.band("APPROFONDIMENTO　심층", "La Lucerna", "LIVELLO B2　La manovra a Natale　크리스마스의 예산안")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1520, tag="P6-main")
f.title("Perché il Parlamento lavora a Natale", 37)
f.byline("Dalla redazione de La Lucerna　Livello: B2　La legge di bilancio e i numeri")
f.para("Mentre l'Italia prepara il pranzo di Natale, a Roma il Parlamento lavora: la manovra, la legge di bilancio 2027, deve essere approvata entro il 31 dicembre. Se non arriva in tempo, scatta l'esercizio provvisorio: lo Stato può spendere solo un dodicesimo del bilancio ogni mese. Per questo deputati e senatori restano a Roma anche tra Natale e Capodanno.")
f.para("Il percorso è stato stretto: la commissione Bilancio della Camera ha chiuso i lavori all'alba di sabato 19 dicembre, il testo è arrivato in Aula domenica 20 e lunedì 21 la Camera ha votato la fiducia (216 sì, 134 no, 4 astenuti); martedì 22 il voto finale: 210 sì e 139 no. Ora il testo è al Senato per la seconda lettura: commissione fino al 27, Aula dal 28 e fiducia e voto finale martedì 29 dicembre, entro la scadenza del 31.")
f.para("I numeri di partenza li conosciamo: la manovra vale circa 26 miliardi di euro, con 157 articoli e circa 6.558 emendamenti presentati, di cui circa 700 «segnalati». Il secondo scaglione Irpef si allarga: l'aliquota del 33% arriva fino a 55.000 euro. Il Fondo sanitario sale a 146,3 miliardi, 3,4 miliardi in più rispetto al 2026. Ogni misura deve avere la sua copertura.")
f.para("E le famiglie? A pagina 2 abbiamo visto i numeri del Natale: spesa media di 181,60 euro a persona, prezzi tipici in salita del 4,1% secondo Federconsumatori, e più di un terzo di chi fa regali pronto a pagare a rate con il «compra ora, paga dopo». La manovra parla anche di loro: ma approvato dal governo non vuol dire già legge.")
f.para("Capodanno, giovedì 31 dicembre, è l'ultima scadenza: entro quel giorno la legge deve essere approvata e pubblicata. Il brindisi di mezzanotte, per il Parlamento, arriva solo dopo l'ultimo voto.")
f.para("Sul tavolo ci sono anche le pensioni, la sanità e gli aiuti alle famiglie: ogni capitolo ha i suoi emendamenti, le sue coperture e le sue trattative. Il maxi-emendamento del governo, che raccoglie le modifiche approvate in commissione, è il testo su cui la Camera pone, di solito, la questione di fiducia: un solo voto, prendere o lasciare.", 23.5)
f.para("Perché tanta fretta? Perché la legge di bilancio è la legge più importante dell'anno: decide tasse, pensioni, sanità e investimenti per dodici mesi. Se il Parlamento non la approva in tempo, l'esercizio provvisorio blocca le nuove spese e l'Italia comincia l'anno con le mani legate.", 23.5)
f.para("Per chi legge i numeri, la regola è semplice: una cifra senza fonte e senza data non è un'informazione, è una voce. La manovra vera si conosce solo alla fine dell'iter, quando il testo è pubblicato in Gazzetta Ufficiale.", 23.5)
f.bridge("해설 — 하원은 12월 22일에 210 대 139로 예산안을 통과시켰어요. 상원의 최종 표결은 12월 31일 마감 전인 12월 29일로 예정돼 있어요.")
f.gloss("l'esercizio provvisorio · la seduta notturna · la seconda lettura · la copertura · a rate.")
f.end_report()

bx = COLX[3]
p.rect(bx, 200, CW, 640, fill=BOX)
p.text(bx + 22, 240, "LA STRADA DELLA MANOVRA", 22, "sans", True, OLIVE)
steps = [
    ("19 DIC.", "Chiusura in commissione Bilancio."),
    ("20 DIC.", "Il testo arriva in Aula alla Camera."),
    ("22 DIC.", "La Camera approva: 210 sì, 139 no."),
    ("29 DIC.", "Fiducia e voto finale al Senato."),
    ("31 DIC.", "Scadenza: approvazione entro Capodanno."),
]
sy3 = 282
for w, t in steps:
    p.text(bx + 22, sy3 + 21, w, 20, "sans", True, OLIVE)
    sy3 = p.para(bx + 164, sy3 + 21, t, 21, "serif", False, INK, CW - 22 - 164, 1.4) + 16
by3 = 866
bb = ("Davanti a una cifra della manovra, fai tre domande: chi la pubblica? Quando? "
      "È una proposta del governo o una legge votata? Senza queste tre risposte, un numero dice poco.")
bh = 62 + len(wrap(bb, "serif", False, 21.5, CW - 44)) * 30.5 + 16
p.rect(bx, by3, CW, bh, fill=BOX)
yy3 = by3 + 16
p.text(bx + 22, yy3 + 26, "LEGGERE I NUMERI", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, bb, 21.5, "serif", False, INK, CW - 44, 1.42)
print("P6 col3 ends", by3 + bh)

gy = 1566
p.hline(MX, RIGHT, gy - 18, OLIVE, 2)
p.text(MX, gy + 10, "LA CLASSIFICA DOPO LE PARTITE DI DOMENICA 13 DICEMBRE　순위표", 26, "sans", True, OLIVE)
dpb = [("Lazio", 39), ("Inter", 34), ("Milan", 34), ("Roma", 33),
       ("Como", 32), ("Frosinone", 27), ("Juventus", 24)]
bx1, bw_, bhh = MX, 2 * CW + GUT, 322
p.rect(bx1, gy + 28, bw_, bhh, fill=BOX)
p.text(bx1 + 22, gy + 68, "PUNTI DOPO LE PARTITE DI DOMENICA 13 DICEMBRE　dati reali, dalla Serie A", 19, "sans", True, INK)
yy = gy + 96
for lab, v in dpb:
    p.text(bx1 + 22, yy + 24, lab, 20, "serif", True, INK)
    labw = text_w(lab, "serif", True, 20)
    p.rect(bx1 + 40 + labw, yy + 6, v * 15, 22, fill=OLIVE)
    p.text(bx1 + 58 + labw + v * 15, yy + 24, f"{v}", 20.5, "serif", False, INK)
    yy += 27
p.para(bx1 + 22, gy + bhh - 10, "Dopo le partite di domenica 13 dicembre; Juventus con una partita in meno.", 17.5, "sans", False, GREY, bw_ - 44, 1.3)
bx2 = COLX[2]
p.rect(bx2, gy + 28, bw_, bhh, fill=BOX)
p.text(bx2 + 22, gy + 68, "I NUMERI DEL NATALE", 21, "sans", True, INK)
p.para(bx2 + 22, gy + 118, "Spesa media: 181,60 euro a persona", 23, "serif", True, INK, bw_ - 44, 1.35)
p.para(bx2 + 22, gy + 158, "Prezzi tipici di Natale: +4,1% in un anno.", 23, "serif", True, INK, bw_ - 44, 1.35)
p.para(bx2 + 22, gy + 198, "Panettone 16,97 euro, pandoro 16,47 euro: dati Federconsumatori, dicembre 2026.", 19.5, "serif", False, INK, bw_ - 44, 1.4)
p.para(bx2 + 22, gy + bhh - 62, "PROPOSTA ≠ LEGGE: il testo definitivo si conosce solo alla fine dell'iter in Parlamento.", 17.5, "sans", False, GREY, bw_ - 44, 1.3)

ey = 1930
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "ESERCIZI　6면 연습", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "정답은 8면에 있어요 · 번호로 찾으세요", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P6-ex")
e.head("A　LEGGERE IL GRAFICO", 25)
e.bridge("순위표 그래프를 보고 정답을 고르세요.")
e.ex("B2", "객관식", "B", "순위표 맨 위는 승점 39점의 라치오예요.",
     "La prima in classifica è... A. la Roma · B. la Lazio · C. l'Inter", size=18, gap=2)
e.ex("B2", "객관식", "A", "로마는 승점 33점이에요.",
     "La Roma ha... A. 33 punti · B. 39 punti · C. 32 punti", size=18, gap=2)
e.ex("B2", "객관식", "C", "39 − 34 = 5",
     "La differenza tra Lazio (39) e Inter (34) è... A. 3 · B. 4 · C. 5", size=18, gap=2)
e.ex("B2", "객관식", "B", "34 + 34 = 68",
     "Inter (34) e Milan (34) insieme fanno... A. 66 punti · B. 68 punti · C. 70 punti", size=18, gap=2)
e.ex("B2", "객관식", "B", "코모는 승점 32점으로 5위예요.",
     "Il Como ha... A. 27 punti · B. 32 punti · C. 33 punti", size=18, gap=2)
e.ex("B2", "객관식", "A", "그래프의 승점은 실제 숫자예요.",
     "I punti del grafico sono... A. dati reali · B. dati inventati per l'esercizio · C. punti di ieri", size=18, gap=2)
e.head("B　COMPRENSIONE", 25)
e.ex("B2", "객관식", "B", "예산안은 12월 31일까지 승인되어야 해요.",
     "La manovra deve essere approvata entro... A. il 25 dicembre · B. il 31 dicembre · C. il 7 gennaio", size=18, gap=2)
e.ex("B2", "객관식", "A", "수정안은 약 6,558개예요.",
     "Gli emendamenti presentati sono circa... A. 6.558 · B. 700 · C. 157", size=18, gap=2)
e.ex("B2", "객관식", "A", "위원회는 12월 16일까지 마쳐요.",
     "La commissione Bilancio chiude entro... A. il 16 dicembre · B. il 18 dicembre · C. il 31 dicembre", size=18, gap=2)
e.ex("B2", "객관식", "B", "크리스마스 평균 지출은 181.60유로예요.",
     "La spesa media di Natale è... A. 16,97 euro · B. 181,60 euro · C. 26 miliardi", size=18, gap=2)
e.head("C　IL CONGIUNTIVO", 25)
e.ex("B2", "문장을 완성하세요", "cambi", "è probabile che + 접속법: cambi",
     "È probabile che il testo ___ (cambiare) ancora prima del voto.", instr="빈칸 채우기", size=18, gap=2)
e.ex("B2", "문장을 완성하세요", "voti", "è possibile che + 접속법: voti",
     "È possibile che la Camera ___ (votare) il testo prima di Natale.", instr="빈칸 채우기", size=18, gap=2)
e.ex("B2", "문장을 완성하세요", "trovi", "bisogna che + 접속법: trovi",
     "Bisogna che il governo ___ (trovare) le coperture.", instr="빈칸 채우기", size=18, gap=2)
e.ex("B2", "문장을 완성하세요", "decida", "è importante che + 접속법: decida",
     "È importante che il Parlamento ___ (decidere) entro il 31 dicembre.", instr="빈칸 채우기", size=18, gap=2)
e.head("D　LE PAROLE DELLA MANOVRA", 23)
e.bridge("본문의 단어로 채우세요: manovra · copertura · scaglione · esercizio provvisorio")
e.ex("B2", "문장을 완성하세요", "manovra", "La manovra는 예산법이에요.",
     "La ___ è la legge di bilancio 2027.", instr="빈칸 채우기", size=18, gap=2)
e.ex("B2", "문장을 완성하세요", "copertura", "모든 조치에는 재원이 있어야 해요.",
     "Ogni misura deve avere la sua ___.", instr="빈칸 채우기", size=18, gap=2)
e.ex("B2", "문장을 완성하세요", "scaglione", "두 번째 Irpef 구간이 넓어져요.",
     "Il secondo ___ Irpef arriva fino a 55.000 euro.", instr="빈칸 채우기", size=18, gap=2)
e.ex("B2", "문장을 완성하세요", "esercizio provvisorio", "12월 31일까지 법이 없으면 esercizio provvisorio가 시작돼요.",
     "Senza approvazione entro il 31 dicembre scatta l'___.", instr="빈칸 채우기", size=18, gap=2)
e.end_report()
p.foot(6)
p.save(f"{OUT}/p6-approfondimento.svg")
print("P6 saved, exercises so far:", len(REG))
