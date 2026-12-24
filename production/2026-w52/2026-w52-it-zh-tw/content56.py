# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P5 · GIOVANI (B1) =================
CURPAGE[0] = 5
p = BSPage4()
p.band("GIOVANI　青年", "La Lucerna", "LIVELLO B1　Le ricerche dell'anno　今年的搜尋")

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
cy3 = caption(p, ix + 81, 530, 260, "一位歌手在觀眾前的舞台上：2月，兩位青年組歌手將登上Ariston劇場舞台。",
              "圖片：Austin Neill — Wikimedia Commons，CC0")
facts = ["«Six seven»: la domanda più cercata del 2026.",
         "Sinner: lo sportivo più cercato; cinque tennisti su dieci.",
         "Sanremo Giovani: vincono Primogenito e Santamarea."]
sy3 = cy3 + 24
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 12 for t in facts) + 32
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "I GIOVANI IN NUMERI", 24, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ey3 = sy3 + sh + 26
etvous = "E tu? Che cosa hai cercato di più quest'anno? 用義大利語寫兩句。"
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + 20
p.rect(ix, ey3, CW, eh, fill=BOX)
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "E TU?　你呢？", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
print("P5 col3 ends", ey3 + eh)

ey = 1620
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "ESERCIZI　第5版練習", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "答案見第8版　按題號找答案", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P5-ex")
e.head("A　COMPRENSIONE", 25)
e.bridge("讀第5版，選出正確答案。")
e.ex("B1", "單選", "A", "搜尋成長最多的問題是「Cosa vuol dire six seven」。",
     "La domanda più cercata del 2026 è... A. «Cosa vuol dire six seven» · B. «Chi vince Sanremo» · C. «Quando è Natale»", size=20, gap=8)
e.ex("B1", "單選", "C", "搜尋成長最多的運動員是Jannik Sinner。",
     "Lo sportivo più cercato è... A. Valentino Rossi · B. Fabio Volo · C. Jannik Sinner", size=20, gap=8)
e.ex("B1", "單選", "A", "排行榜量的是成長，不是總量。",
     "La classifica di Google misura... A. la crescita delle ricerche · B. il totale delle ricerche · C. i libri venduti", size=20, gap=8)
e.ex("B1", "單選", "A", "《La mia storia》是Valentino Rossi的書。",
     "«La mia storia» è il libro di... A. Valentino Rossi · B. Donato Carrisi · C. Fabio Volo", size=20, gap=8)
e.ex("B1", "單選", "B", "青年組由Primogenito與Santamarea勝出。",
     "Tra i Giovani di Sanremo vincono... A. Florinda e Petit · B. Primogenito e Santamarea · C. Lens e Nausica", size=20, gap=8)
e.keep_next(260)
e.head("B　LE PAROLE DEL TESTO", 25)
e.bridge("用內文的詞填空。注意：有些詞要用複數形。")
e.para("tormentone · classifica · taglia · palco · ricerca · regalo", 20, "sans", True, OLIVE, 1.35, 6, split=False)
e.ex("B1", "完成句子", "tormentone", "tormentone = 人人掛在嘴邊的流行語",
     "«Six seven» è il ___ dei giovanissimi sui social.", instr="填空", size=20, gap=8)
e.ex("B1", "完成句子", "classifica", "classifica = 由第一名到最後一名的排行榜",
     "La ___ di Google è uscita a dicembre.", instr="填空", size=20, gap=8)
e.ex("B1", "完成句子", "taglia", "送書不需要合適的尺寸。",
     "Per regalare un libro non serve la ___ giusta.", instr="填空", size=20, gap=8)
e.ex("B1", "完成句子", "palco", "palco = 歌手演唱的舞台",
     "A febbraio i due Giovani saliranno sul ___ dell'Ariston.", instr="填空", size=20, gap=8)
e.ex("B1", "完成句子", "ricerche", "ricerche = 在Google上的搜尋",
     "«Un anno di ___» è la classifica di Google.", instr="填空", size=20, gap=8)
e.ex("B1", "完成句子", "regalo", "書仍是最輕鬆的聖誕禮物。",
     "Un libro è ancora il ___ di Natale più facile.", instr="填空", size=20, gap=8)
e.keep_next(200)
e.head("C　IL FUTURO", 25)
e.bridge("用簡單未來式填空。")
e.ex("B1", "完成句子", "vedremo", "vedere al futuro, noi: vedremo",
     "Martedì 22 dicembre noi ___ (vedere) la finale a San Siro.", instr="填空", size=20, gap=8)
e.ex("B2", "完成句子", "ci saranno", "esserci al futuro, plurale: ci saranno",
     "A Sanremo ___ (esserci) 25 Campioni.", instr="填空", size=20, gap=8)
e.ex("B1", "完成句子", "canteranno", "cantare al futuro, loro: canteranno",
     "Primogenito e Santamarea ___ (cantare) all'Ariston.", instr="填空", size=20, gap=8)
e.ex("B2", "完成句子", "durerà", "durare al futuro: durerà tutta la sera",
     "La finale ___ (durare) tutta la sera.", instr="填空", size=20, gap=8)
e.keep_next(430)
e.head("D　VERO O FALSO?", 25)
e.ex("B1", "判斷對錯", "Vero", "搜尋成長最多的十位運動員中，五位是網球選手。",
     "Cinque dei primi dieci sportivi cercati sono tennisti. Vero o falso?", instr="判斷對錯", size=20, gap=8)
e.ex("B1", "判斷對錯", "Falso", "「six seven」沒有確切意思。",
     "«Six seven» ha un significato preciso e chiaro. Vero o falso?", instr="判斷對錯", size=20, gap=8)
e.ex("B2", "判斷對錯", "Falso", "排行榜量的是成長，不是總量。",
     "La classifica di Google dice che cosa cerchiamo di più in assoluto. Vero o falso?", instr="判斷對錯", size=20, gap=8)
e.end_report()
p.foot(5)
p.save(f"{OUT}/p5-giovani.svg")
print("P5 saved, exercises so far:", len(REG))

# ================= P6 · APPROFONDIMENTO (B2) =================
CURPAGE[0] = 6
p = BSPage4()
p.band("APPROFONDIMENTO　深讀", "La Lucerna", "LIVELLO B2　La manovra a Natale　聖誕期間的預算法案")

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
f.bridge("講解 — 眾議院已於12月22日以210票對139票通過預算案；參議院最終表決安排在12月29日，在12月31日期限之前。")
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
p.text(MX, gy + 10, "LA CLASSIFICA DOPO LE PARTITE DI DOMENICA 13 DICEMBRE　積分榜", 26, "sans", True, OLIVE)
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
p.text(MX, ey + 28, "ESERCIZI　第6版練習", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "答案見第8版　按題號找答案", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P6-ex")
e.head("A　LEGGERE IL GRAFICO", 25)
e.bridge("看積分榜圖表，選出正確答案。")
e.ex("B2", "單選", "B", "積分榜第一是39分的拉齊奧。",
     "La prima in classifica è... A. la Roma · B. la Lazio · C. l'Inter", size=18, gap=2)
e.ex("B2", "單選", "A", "羅馬積分33分。",
     "La Roma ha... A. 33 punti · B. 39 punti · C. 32 punti", size=18, gap=2)
e.ex("B2", "單選", "C", "39 − 34 = 5",
     "La differenza tra Lazio (39) e Inter (34) è... A. 3 · B. 4 · C. 5", size=18, gap=2)
e.ex("B2", "單選", "B", "34 + 34 = 68",
     "Inter (34) e Milan (34) insieme fanno... A. 66 punti · B. 68 punti · C. 70 punti", size=18, gap=2)
e.ex("B2", "單選", "B", "Como積分32分，排名第五。",
     "Il Como ha... A. 27 punti · B. 32 punti · C. 33 punti", size=18, gap=2)
e.ex("B2", "單選", "A", "圖表中的積分是真實數據。",
     "I punti del grafico sono... A. dati reali · B. dati inventati per l'esercizio · C. punti di ieri", size=18, gap=2)
e.head("B　COMPRENSIONE", 25)
e.ex("B2", "單選", "B", "預算法案須最遲在12月31日獲通過。",
     "La manovra deve essere approvata entro... A. il 25 dicembre · B. il 31 dicembre · C. il 7 gennaio", size=18, gap=2)
e.ex("B2", "單選", "A", "修正案約有6,558件。",
     "Gli emendamenti presentati sono circa... A. 6.558 · B. 700 · C. 157", size=18, gap=2)
e.ex("B2", "單選", "A", "預算委員會須最遲在12月16日結束工作。",
     "La commissione Bilancio chiude entro... A. il 16 dicembre · B. il 18 dicembre · C. il 31 dicembre", size=18, gap=2)
e.ex("B2", "單選", "B", "聖誕平均花費是181.60歐元。",
     "La spesa media di Natale è... A. 16,97 euro · B. 181,60 euro · C. 26 miliardi", size=18, gap=2)
e.head("C　IL CONGIUNTIVO", 25)
e.ex("B2", "完成句子", "cambi", "è probabile che + 虛擬式：cambi",
     "È probabile che il testo ___ (cambiare) ancora prima del voto.", instr="填空", size=18, gap=2)
e.ex("B2", "完成句子", "voti", "è possibile che + 虛擬式：voti",
     "È possibile che la Camera ___ (votare) il testo prima di Natale.", instr="填空", size=18, gap=2)
e.ex("B2", "完成句子", "trovi", "bisogna che + 虛擬式：trovi",
     "Bisogna che il governo ___ (trovare) le coperture.", instr="填空", size=18, gap=2)
e.ex("B2", "完成句子", "decida", "è importante che + 虛擬式：decida",
     "È importante che il Parlamento ___ (decidere) entro il 31 dicembre.", instr="填空", size=18, gap=2)
e.head("D　LE PAROLE DELLA MANOVRA", 23)
e.bridge("用內文的詞填空：manovra · copertura · scaglione · esercizio provvisorio")
e.ex("B2", "完成句子", "manovra", "manovra是預算法案。",
     "La ___ è la legge di bilancio 2027.", instr="填空", size=18, gap=2)
e.ex("B2", "完成句子", "copertura", "每項措施都須有財源（copertura）。",
     "Ogni misura deve avere la sua ___.", instr="填空", size=18, gap=2)
e.ex("B2", "完成句子", "scaglione", "Irpef第二級距（scaglione）擴大了。",
     "Il secondo ___ Irpef arriva fino a 55.000 euro.", instr="填空", size=18, gap=2)
e.ex("B2", "完成句子", "esercizio provvisorio", "若12月31日止未通過法律，將啟動暫行預算（esercizio provvisorio）。",
     "Senza approvazione entro il 31 dicembre scatta l'___.", instr="填空", size=18, gap=2)
e.end_report()
p.foot(6)
p.save(f"{OUT}/p6-approfondimento.svg")
print("P6 saved, exercises so far:", len(REG))
