# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P1 · PRIMA PAGINA (A2) =================
CURPAGE[0] = 1
p = BSPage4()
p.text(MX, 92, "VOL. 10　DECIMA EDIZIONE", 17, "sans", True, OLIVE, spacing=1.7)
p.text(975, 92, "OGNI SETTIMANA IN ITALIANO　毎週イタリア語で", 17, "sans", False, GREY, anchor="middle", spacing=1.7)
p.text(RIGHT, 92, "SETTIMANA DAL 28 DICEMBRE 2026 AL 3 GENNAIO 2027", 17, "sans", False, GREY, anchor="end", spacing=1.7)
p.text(975, 262, "La Lucerna", 196, family="UnifrakturMaguntia", anchor="middle")
p.text(975, 330, "イタリア語週刊　VOL.10　CAPODANNO　CENONE　SERIE A", 36, "serif", True, OLIVE, anchor="middle", spacing=8.5)
p.text(975, 372, "IL GIORNALE SETTIMANALE PER IMPARARE — L'ITALIA VERA, IN ITALIANO, DALL'ITALIA", 16, "sans", False, GREY, anchor="middle")
p.hline(MX, RIGHT, 420, OLIVE, 2)
moth(p, 975, 420)
p.rect(MX, 470, RIGHT - MX, 118, fill=CLOTH)
p.text(MX + 30, 524, "GIOVEDÌ 31 DICEMBRE: CAPODANNO IN PIAZZA!", 46, "sans", True, ONCLOTH)
p.text(MX + 30, 568, "Concerti in piazza, brindisi a mezzanotte e il conto alla rovescia in tutta Italia.", 25, "serif", False, "#cac8ba")
p.text(RIGHT - 30, 524, "A mezzanotte", 27, "sans", True, GOOSE, anchor="end")
p.text(RIGHT - 30, 568, "In diretta su Rai 1 da Palermo", 18, "sans", False, GOOSE, anchor="end")

hy = 590
p.text(MX, hy + 26, "LA NOTIZIA　ニュース", 22, "sans", True, OLIVE)
hy = p.para(MX, hy + 92, "Capodanno in piazza: l'Italia conta alla rovescia", 44, "serif", True, INK, 1388, 1.2)
p.text(MX, hy + 28, "Dalla redazione de La Lucerna　Livello: A2", 20, "sans", False, GREY)
hy += 48
f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], hy, 1828, tag="P1-headline")
f.para("Giovedì 31 dicembre l'Italia festeggia il Capodanno in piazza. A Palermo la Rai trasmette in diretta «L'anno che verrà», con Marco Liorni. Lo spettacolo è in piazza Ruggero Settimo, davanti al Teatro Politeama.")
f.para("Ogni città ha il suo concerto: a Napoli, in piazza del Plebiscito, cantano Marco Mengoni e Angelina Mango; a Roma, al Circo Massimo, ci sono Fiorella Mannoia, Mannarino, Noemi e Gigi D'Agostino; a Genova canta Max Pezzali e a Sassari ci sono Zucchero e Salmo. A Bologna, in piazza Maggiore, a mezzanotte si brucia il Vecchione per dire addio al 2026.")
f.para("Attenzione, però: a Milano, in piazza del Duomo, l'ingresso è gratuito ma serve la prenotazione, e i posti sono 20.000. A Torino la festa è al chiuso, all'Inalpi Arena, con Emma e Ditonellapiaga: ingresso gratuito con prenotazione e cauzione di 5 euro. E in televisione c'è la sfida: Canale 5 trasmette da Alghero, in Sardegna.")
f.para("E venerdì 1 gennaio? È Capodanno, giorno di festa: pranzo in famiglia, il concerto della Fenice in televisione e, a Roma, il tradizionale tuffo nel Tevere a mezzogiorno. Buon anno da La Lucerna!")
f.bridge("解説 — il conto alla rovescia（カウントダウン）：10、9、8……真夜中まで。il cenone（チェノーネ）：12月31日の大きな夕食。")
f.head("CHI CANTA A PALERMO?", 25)
f.para("A Palermo il programma completo dello spettacolo Rai è TO-FILL: a metà dicembre la Rai non aveva ancora annunciato tutti i cantanti. Anche il pubblico nelle piazze e gli ascolti tv sono TO-FILL.", 23.5)
f.para("Per chi resta a casa, la sera comincia con il cenone: lenticchie e cotechino per la fortuna, poi il brindisi con lo spumante a mezzanotte. A pagina 2 i costi e i viaggi.", 23.5)
f.box("LA SETTIMANA IN CIFRE", [
    ("31 — dicembre, giovedì: Capodanno in piazza", "serif", False, INK, 20.5, 1.35),
    ("20.000 — i posti gratuiti con prenotazione a Milano", "serif", False, INK, 20.5, 1.35),
    ("1 — gennaio, venerdì: Capodanno, giorno di festa", "serif", False, INK, 20.5, 1.35),
    ("2 — gennaio: la Serie A riprende con la 17ª giornata", "serif", False, INK, 20.5, 1.35),
], tsize=17.5)
f.head("ADESSO TU　今度はあなた", 25)
f.ex("A2", "文を完成させなさい", "31", "大晦日は12月31日",
     "La festa in piazza è giovedì ___ dicembre.", size=20, gap=7)
f.ex("A2", "文を完成させなさい", "Palermo", "Raiはパレルモから放送",
     "La Rai trasmette in diretta da ___.", size=20, gap=7)
f.ex("A2", "文を完成させなさい", "Marco Liorni", "Marco LiorniがRai番組の司会",
     "Lo spettacolo «L'anno che verrà» è presentato da ___.", size=20, gap=7)
f.ex("A2", "文を完成させなさい", "prenotazione", "ミラノでは予約が必要",
     "A Milano l'ingresso è gratuito, ma serve la ___.", size=20, gap=7)
f.ex("A2", "文を完成させなさい", "20.000", "ミラノの定員は20.000人",
     "In piazza del Duomo i posti sono ___.", size=20, gap=7)
f.ex("B1", "文を完成させなさい", "Vecchione", "ボローニャでVecchioneを燃やす",
     "A Bologna a mezzanotte si brucia il ___.", size=20, gap=7)
f.end_report()

gx, gw = COLX[3], CW
gy = 588
p.rect(gx, gy, gw, 700, fill=BOX)
p.text(gx + 22, gy + 40, "LA SETTIMANA", 27, "sans", True, OLIVE)
p.text(gx + 22, gy + 76, "GIORNO PER GIORNO", 27, "sans", True, OLIVE)
p.text(gx + 22, gy + 106, "日ごとに何が起こるか", 19, "sans", False, GREY)
sett = [
    "LUN 28 — Sci: discesa libera a Bormio, sulla Stelvio, alle 11.30.",
    "MAR 29 — Sci: super-G a Bormio; pallavolo, Coppa Italia.",
    "MER 30 — Pallavolo: quarti di Coppa; a Orvieto comincia Umbria Jazz Winter.",
    "GIO 31 — San Silvestro: cenone, concerti in piazza, brindisi a mezzanotte.",
    "VEN 1 — Capodanno: concerto della Fenice e tre film nuovi al cinema.",
    "SAB 2 — Serie A: si ricomincia! Cagliari–Genoa alle 12.30.",
    "DOM 3 — Serie A: Bologna–Juventus alle 20.45 chiude la giornata.",
]
byy = gy + 148
for t in sett:
    byy = p.para(gx + 22, byy + 12, t, 19, "serif", False, INK, gw - 44, 1.36) + 2
byy = p.para(gx + 22, byy + 12, "日付と時刻は変わることがあります。", 18.5, "sans", False, GREY, gw - 44, 1.36) + 4
print("P1 settimana ends", byy)

sy = 1312
p.rect(gx, sy, gw, 340, fill=BOX)
p.text(gx + 22, sy + 40, "IN QUESTO NUMERO", 24, "sans", True, OLIVE)
som = [
    ("Pag. 2", "Il cenone e i viaggi", "A2"),
    ("Pag. 3", "Fenice, jazz e cinema", "A2→B1"),
    ("Pag. 4", "Sport: sci, Serie A, volley", "B1"),
    ("Pag. 5", "Giovani: Sanremo e desideri", "B1"),
    ("Pag. 6", "La manovra e i numeri", "B2"),
    ("Pag. 7", "Frasi della settimana", "A2→B2"),
    ("Pag. 8", "Esercizi e risposte", "tutti"),
]
yy = sy + 84
for pg, t, lv in som:
    p.text(gx + 22, yy, pg, 21, "sans", True, OLIVE)
    p.text(gx + 104, yy, t, 20, "serif", False, INK)
    p.text(gx + gw - 22, yy, lv, 18, "sans", True, OLIVE, anchor="end")
    yy += 40

my = 1652
p.text(gx, my + 24, "LA PAROLA DELLA SETTIMANA", 22, "sans", True, OLIVE)
p.hline(gx, gx + gw, my + 38, OLIVE, 2)
y2 = p.para(gx, my + 76, "« il brindisi » : a mezzanotte si alza il bicchiere e si dice «Buon anno!»", 21.5, "serif", False, INK, gw, 1.4)
p.para(gx, y2 + 28, "12月31日木曜日、広場でも家でも：乾杯はみんなのもの。", 19, "sans", False, GREY, gw, 1.35)

p.hline(MX, RIGHT, 1864, LINE, 1.2)
iy = 1874
ix, iw = span_x(0, 2)
image(p, "politeama.jpg", ix, iy, iw, 320)
caption(p, ix, iy + 320, iw,
        "パレルモのテアトロ・ポリテアーマの古い写真：12月31日木曜日、劇場前の広場でRaiの番組が行われる。",
        "写真：Giuseppe Damiani Almeyda — Wikimedia Commons、パブリックドメイン")
f2 = Flow(p, [(COLX[2], CW)], 1874, 2290, tag="P1-cenone")
f2.head("IL CENONE IN CIFRE", 25)
f2.para("Quanto costa la cena del 31 dicembre? Secondo Federconsumatori, il cenone classico costa 57,78 euro a persona. A pagina 2 la spesa, le lenticchie e i viaggi di 10 milioni di italiani.", 22.5)
f2.para("Il consiglio: prenotate presto, in piazza e a tavola!", 22.5)
f2.end_report()
bx = COLX[3]
p.rect(bx, 1874, CW, 430, fill=BOX)
p.text(bx + 22, 1914, "IN BREVE　要点", 24, "sans", True, OLIVE)
brefs = [
    ("SCI", "12月28日月曜日と29日火曜日、ワールドカップがボルミオに戻る。（4ページ）"),
    ("MANOVRA", "上院は12月31日までに法律を承認しなければならない。（6ページ）"),
    ("SANREMO", "歌手25人、新曲25曲：2月に音楽祭。（5ページ）"),
]
byy = 1944
for h, b in brefs:
    p.text(bx + 22, byy + 22, h, 20, "sans", True, OLIVE)
    byy = p.para(bx + 22, byy + 50, b, 20, "serif", False, INK, CW - 44, 1.30) + 8

qy = 2312
p.hline(MX, RIGHT, qy, OLIVE, 2)
p.text(MX, qy + 36, "QUIZ LAMPO　クイズ", 26, "sans", True, OLIVE)
p.text(RIGHT, qy + 36, "1ページを読んで正しい答えを選びなさい　答えは8ページ", 20, "sans", False, GREY, anchor="end")
qf = Flow(p, [(COLX[i], CW) for i in range(4)], qy + 54, 2540, tag="P1-quiz")
qf.ex("A2", "選択問題", "B", "広場の祭りは12月31日木曜日",
      "Il Capodanno in piazza è... A. mercoledì 30 dicembre · B. giovedì 31 dicembre · C. venerdì 1 gennaio", size=21)
qf.ex("A2", "選択問題", "A", "Raiはパレルモから放送",
      "La Rai trasmette da... A. Palermo · B. Alghero · C. Milano", size=21)
qf.ex("A2", "選択問題", "C", "元日は1月1日金曜日",
      "Il 1 gennaio quest'anno è... A. giovedì · B. sabato · C. venerdì", size=21)
qf.ex("A2", "選択問題", "A", "セリエAは1月2日に再開",
      "La Serie A riprende... A. il 2 gennaio · B. il 31 dicembre · C. il 6 gennaio", size=21)
qf.end_report()
p.foot(1)
p.save(f"{OUT}/p1-prima.svg")
print("P1 saved, exercises so far:", len(REG))

# ================= P2 · VITA (A2) =================
CURPAGE[0] = 2
p = BSPage4()
p.band("VITA　生活", "La Lucerna", "LIVELLO A2　Il cenone e i viaggi　チェノーネと旅行")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1540, tag="P2-feature")
f.title("Lenticchie per la fortuna, conti a tavola", 37)
f.byline("Dalla redazione de La Lucerna　Livello: A2")
f.para("Giovedì 31 dicembre, a cena, in Italia non mancano mai le lenticchie: sono piccole e rotonde come monete, e la tradizione dice che portano fortuna e soldi nel nuovo anno. Con le lenticchie si mangia il cotechino, e a mezzanotte si brinda con lo spumante.")
f.para("Ma quanto costa il cenone? Secondo l'Osservatorio Nazionale Federconsumatori, il menu classico costa in media 57,78 euro a persona, quasi come l'anno scorso; il menu economico costa 33,27 euro. E il 32,5% delle famiglie taglia almeno una portata: una cena più semplice, ma con le lenticchie di sempre.")
f.para("E i viaggi? Secondo Tecnè per Federalberghi, per tutte le feste, da Natale all'Epifania, partono 19 milioni di italiani e il 91% resta in Italia. Per il solo Capodanno partono in 10 milioni; chi viaggia solo per Capodanno sono 4,53 milioni, e 3,94 milioni restano in Italia. Spesa media: 679 euro a persona, per circa 4,5 notti.")
f.para("E i botti? In molte città i sindaci li vietano: a Treviso, per esempio, il divieto va dal 30 dicembre al 7 gennaio, con multe da 25 a 500 euro. Le ragioni sono gli animali, le persone fragili e l'aria pulita. In piazza, invece, ci sono la musica e le luci ufficiali: la festa è la stessa, senza pericoli.")
f.head("SALDI E BEFANA", 25)
f.para("Sabato 2 gennaio in Valle d'Aosta cominciano i saldi invernali; nella maggior parte delle regioni si comincia martedì 5 gennaio. E mercoledì 6 gennaio è l'Epifania, la festa della Befana: i bambini trovano dolci nella calza e la Lotteria Italia assegna il primo premio da 5 milioni di euro.", 23.5)
f.para("Attenzione: i saldi non cominciano lo stesso giorno in tutta Italia. Ogni regione decide la sua data: controllate sempre il calendario della vostra città.", 23.5)
f.bridge("解説 — la portata、一品：夕食の一部、たとえば前菜の次やメイン。i botti、爆竹：個人の爆竹と花火。")
f.box("LA FRASE PER RICORDARE", [
    ("«Lenticchie a Capodanno, soldi tutto l'anno»: è il proverbio della tavola italiana.", "serif", False, INK, 21.5, 1.4),
], tsize=21.5)
f.para("E i buoni propositi? A Capodanno tutti promettono: più sport, meno telefono, più libri in italiano. A pagina 5 leggiamo che cosa desiderano davvero i giovani italiani per il 2027.", 23.5)
f.para("Il consiglio della redazione? Per il cenone: una lista della spesa, le lenticchie in tavola e un brindisi semplice. La fortuna, forse, non viene dalle lenticchie: viene dal tempo con le persone che amiamo.", 23.5)
f.para("E che cosa si mangia, esattamente? Il menu classico del cenone ha antipasti, un primo, il cotechino con le lenticchie e il dolce, con lo spumante per il brindisi. Il menu economico ha le stesse lenticchie, ma piatti più semplici e meno portate.", 23.5)
f.para("E dove vanno? Tra chi parte solo per Capodanno e resta in Italia, il 33,5% sceglie la montagna e il 27,3% le città d'arte. In automobile parte il 64% dei viaggiatori, in treno solo il 3,7%. In media si resta fuori 4,5 notti: una piccola vacanza, non solo una notte.", 23.5)
f.para("E chi non parte? Molti restano a casa perché i soldi non bastano: secondo l'indagine, il 38,3% di chi non viaggia dice che è una questione di denaro. Per loro il cenone in famiglia e la musica in piazza sono la festa più bella.", 23.5)
f.gloss("le lenticchie レンズ豆 · il cotechino 豚ソーセージ · la portata 一品 · i botti 爆竹 · i saldi セール。")
f.end_report()

ix = COLX[3]
image(p, "spumante.jpg", ix, 200, CW, 270)
cy3 = caption(p, ix, 470, CW, "デザートとアスティ・スプマンテのグラス：12月31日の真夜中、新年に乾杯する。",
              "写真：作者不詳 — Wikimedia Commons、パブリックドメイン")
facts = ["57,78 euro: il cenone classico a persona (Federconsumatori).",
         "10 milioni: gli italiani in viaggio per Capodanno (Federalberghi).",
         "6 gennaio: l'Epifania, la festa della Befana."]
sy3 = cy3 + 24
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 12 for t in facts) + 32
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "LO SAPEVI?", 24, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ey3 = sy3 + sh + 26
etvous = "E tu? Dove festeggi il Capodanno? イタリア語で2文書いて編集部に送ってください。一番良い文はVOL.11（7ページ「読者の手紙」）に載ります。"
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + 20
p.rect(ix, ey3, CW, eh, fill=BOX)
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "E TU?　あなたは？", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
print("P2 col3 ends", ey3 + eh)

dy = 1566
p.hline(MX, RIGHT, dy - 12, OLIVE, 2)
p.text(MX, dy + 28, "I PONTI DEL 2027: LA PRIMA LEZIONE È IL CALENDARIO", 28, "sans", True, OLIVE)
p.text(RIGHT, dy + 28, "Dal 1 al 6 gennaio", 20, "sans", False, GREY, anchor="end")
p.para(MX, dy + 72, "Venerdì 1 gennaio è festa: con sabato 2 e domenica 3 sono tre giorni di riposo. E mercoledì 6 gennaio è l'Epifania: chi chiede due giorni di ferie, lunedì 4 e martedì 5, resta a casa sei giorni. In Italia questo si chiama «fare il ponte».", 22.5, "serif", False, INK, RIGHT - MX, 1.45)
p.para(MX, dy + 196, "Nel 2027 cinque feste cadono nel fine settimana, ma il 4 ottobre, San Francesco d'Assisi, è un lunedì: un nuovo ponte d'autunno. La prima lezione dell'anno, in Italia, è leggere il calendario!", 21, "serif", False, INK, RIGHT - MX, 1.45)

ey = dy + 282
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "ESERCIZI　2ページの練習", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "答えは8ページ · 番号で探しなさい", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P2-ex")
e.head("A　I NUMERI DEL CENONE", 25)
e.bridge("本文の数字で文を完成させなさい。")
e.ex("A2", "文を完成させなさい", "57,78", "伝統的cenoneは1人57,78ユーロ",
     "Il cenone classico costa ___ euro a persona.", instr="穴埋め", size=20, gap=8)
e.ex("A2", "文を完成させなさい", "33,27", "経済メニューは33,27ユーロ",
     "Il menu economico costa ___ euro a persona.", instr="穴埋め", size=20, gap=8)
e.ex("A2", "文を完成させなさい", "10", "大晦日に1000万人が旅行",
     "Per Capodanno partono ___ milioni di italiani.", instr="穴埋め", size=20, gap=8)
e.ex("A2", "文を完成させなさい", "91", "全休暇の旅行者の91%が国内",
     "Il ___% di chi parte per tutte le feste resta in Italia.", instr="穴埋め", size=20, gap=8)
e.ex("A2", "文を完成させなさい", "6", "公現祭は1月6日",
     "L'Epifania è mercoledì ___ gennaio.", instr="穴埋め", size=20, gap=8)
e.keep_next(200)
e.head("B　IL PRESENTE", 25)
e.bridge("動詞の現在形で完成させなさい。")
e.ex("A2", "文を完成させなさい", "mangiamo", "mangiare（食べる）：noi mangiamo",
     "A Capodanno noi ___ (mangiare) le lenticchie.", instr="穴埋め", size=20, gap=8)
e.ex("A2", "文を完成させなさい", "costa", "costare（かかる）：il cenone costa",
     "Il cenone classico ___ (costare) 57,78 euro.", instr="穴埋め", size=20, gap=8)
e.ex("A2", "文を完成させなさい", "partono", "partire（出発する）：partono",
     "Per Capodanno ___ (partire) 10 milioni di italiani.", instr="穴埋め", size=20, gap=8)
e.ex("A2", "文を完成させなさい", "brindiamo", "brindare（乾杯する）：brindiamo",
     "A mezzanotte noi ___ (brindare) con lo spumante.", instr="穴埋め", size=20, gap=8)
e.ex("A2", "文を完成させなさい", "cominciano", "cominciare（始まる）：cominciano",
     "In molte regioni i saldi ___ (cominciare) il 5 gennaio.", instr="穴埋め", size=20, gap=8)
e.keep_next(200)
e.head("C　COMPRENSIONE", 25)
e.bridge("2ページを読んで正しい答えを選びなさい。")
e.ex("A2", "選択問題", "B", "レンズ豆は幸運とお金をもたらす",
     "Le lenticchie a Capodanno portano... A. la pioggia · B. fortuna e soldi · C. il freddo", size=20, gap=8)
e.ex("A2", "選択問題", "A", "Trevisoでは12月30日–1月7日禁止",
     "A Treviso i botti sono vietati... A. dal 30 dicembre al 7 gennaio · B. solo il 25 dicembre · C. mai", size=20, gap=8)
e.ex("A2", "選択問題", "B", "Valle d'Aostaのセールは1月2日開始",
     "In Valle d'Aosta i saldi cominciano... A. il 5 gennaio · B. il 2 gennaio · C. il 6 gennaio", size=20, gap=8)
e.ex("B1", "選択問題", "A", "休暇2日で6日間家にいられる",
     "Chi chiede ferie il 4 e il 5 gennaio resta a casa... A. sei giorni · B. tre giorni · C. due giorni", size=20, gap=8)
e.keep_next(520)
e.head("D　LE PAROLE DEL CAPODANNO", 22)
e.match_set("A2", "語彙の組み合わせ",
            ["le lenticchie", "il cenone", "i botti", "il ponte"],
            ["12月31日の大きな夕食",
             "硬貨のように小さく丸い",
             "休暇2日、家で6日間",
             "多くの都市で禁止された爆竹"],
            ["b", "a", "d", "c"],
            ["lenticchie＝硬貨のよう (b)", "cenone＝12月31日の夕食 (a)",
             "botti＝禁止された爆竹 (d)", "ponte＝祝日の間の休暇 (c)"],
            instr="意味を合わせなさい")
e.end_report()
p.foot(2)
p.save(f"{OUT}/p2-vita.svg")
print("P2 saved, exercises so far:", len(REG))
