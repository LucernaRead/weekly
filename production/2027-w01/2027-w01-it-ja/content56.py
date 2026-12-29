# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P5 · GIOVANI (B1) =================
CURPAGE[0] = 5
p = BSPage4()
p.band("GIOVANI　若者", "La Lucerna", "レベルB1　Esami di gennaio e Sanremo　1月の試験とサンレモ")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1560, tag="P5-main")
f.title("Gennaio degli studenti: esami, poi Sanremo", 37)
f.byline("La Lucerna編集部　レベル：B1")
f.para("Per gli studenti italiani gennaio è il mese degli esami. Giovedì 7 gennaio le scuole riaprono in quasi tutta Italia, e nelle università comincia la sessione invernale: alla Sapienza di Roma gli appelli vanno dal 7 gennaio al 13 febbraio, a Padova la prima sessione comincia il 18 gennaio, a Catania il 18 gennaio. Ogni ateneo ha il suo calendario.")
f.para("La strategia è semplice e difficile: dormire bene, studiare un po' ogni giorno, niente telefono sul tavolo. I buoni propositi di Capodanno — più sport, meno telefono — a gennaio diventano un piano vero, con date e orari.")
f.para("E la musica? Il Festival di Sanremo si avvicina: dal 16 al 20 febbraio, al Teatro Ariston, Stefano De Martino conduce per la prima volta, come conduttore e direttore artistico. I Campioni sono 25 e le canzoni sono ancora segrete: le ascolteremo solo a febbraio.")
f.para("Tra i Campioni ci sono Salmo, Ghali, Annalisa, Achille Lauro, Alfa, Tananai, Emma e The Kolors; tornano anche Jalisse e Paola & Chiara. E ci sono i due vincitori tra i Giovani, Primogenito e Santamarea, con «Una carezza a mano chiusa» e «Chiamami temporale».")
f.para("Gennaio, per i giovani, è quindi un mese doppio: la mattina i libri e gli esami, la sera le canzoni da aspettare. Prima il dovere, poi il Festival: è la regola non scritta degli studenti italiani.", 23.5)
f.box("IL PIANO DELLA SETTIMANA", [
    ("1. Lunedì e martedì: ultimi giorni di festa, saldi dal 5", "serif", False, INK, 21, 1.36),
    ("2. Mercoledì: Epifania, calza e Lotteria Italia la sera", "serif", False, INK, 21, 1.36),
    ("3. Giovedì: si torna a scuola, cominciano gli appelli", "serif", False, INK, 21, 1.36),
    ("4. Sabato e domenica: sci in Val di Fassa e Serie A", "serif", False, INK, 21, 1.36),
    ("5. A febbraio: Sanremo, cinque serate all'Ariston", "serif", False, INK, 21, 1.36),
])
f.para("E il vostro proposito per gennaio? Scrivetelo in italiano, in due frasi: a pagina 7 le lettere dei lettori aspettano le vostre parole vere.", 23.5)
f.para("Due titoli li conosciamo già: «Una carezza a mano chiusa» è una carezza che non arriva, «Chiamami temporale» è una tempesta improvvisa. I titoli delle canzoni italiane sono piccole poesie: a febbraio ascolteremo le parole intere.", 23.5)
f.para("Per chi studia italiano, Sanremo è una scuola gratuita: cinque serate di canzoni, interviste e parole nuove. Ma prima, a gennaio, ci sono gli esami: anche per noi.", 23.5)
f.para("Un dettaglio curioso: Stefano De Martino è anche il conduttore di «Affari Tuoi», il programma della Lotteria Italia di mercoledì 6 gennaio. In una settimana passa dai pacchi della Lotteria al conto alla rovescia di Sanremo: gennaio è il suo mese.", 23.5)
f.para("E perché i Campioni sono 25 e non 24? Perché tra i Giovani c'è stato un pareggio: Primogenito e Santamarea hanno vinto insieme, e il regolamento è stato cambiato per portarli tutti e due all'Ariston.", 23.5)
f.para("Per studiare bene: poco telefono, sonno regolare, ripassare a voce alta. Come le canzoni: le parole restano quando si cantano.", 23.5)
f.gloss("l'appello（試験回）· la sessione（試験期間）· l'ateneo（大学）· il direttore artistico（芸術監督）· il Campione（サンレモ出場者）。")
f.para("Intanto, mercoledì 6 gennaio, la calza è anche per gli studenti: dolci per studiare meglio, carbone di zucchero per ridere. Buon rientro a tutti!", 23.5)
f.end_report()

ix = COLX[3]
image(p, "mina1960.jpg", ix + 81, 200, 260, 330)
cy3 = caption(p, ix + 81, 530, 260, "1960年サンレモ・フェスティバルのMina：2027年はStefano De MartinoとともにCampioniが25人になります。",
              "写真：作者不詳 — Wikimedia Commons、パブリックドメイン")
facts = ["7 gennaio: scuole riaperte; alla Sapienza cominciano gli appelli.",
         "Sanremo, 16–20 febbraio: 25 Campioni, canzoni segrete.",
         "Stefano De Martino: prima volta come conduttore."]
sy3 = cy3 + 24
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 12 for t in facts) + 32
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "I GIOVANI IN NUMERI　若者", 24, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ey3 = sy3 + sh + 26
etvous = "E tu? Qual è il tuo piano per gennaio: esami, saldi o canzoni? イタリア語で2文を書きなさい。"
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + 20
p.rect(ix, ey3, CW, eh, fill=BOX)
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "E TU?　あなたは？", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
print("P5 col3 ends", ey3 + eh)

ey = 1620
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "ESERCIZI　練習", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "答えは8ページにあります · 番号で練習を探しなさい", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P5-ex")
e.head("A　COMPRENSIONE", 25)
e.bridge("5ページを読んで正しい答えを選びなさい。")
e.ex("B1", "選択問題", "A", "Sapienzaでは試験回は1月7日から2月13日まで",
     "Alla Sapienza di Roma gli appelli vanno... A. dal 7 gennaio al 13 febbraio · B. dal 16 al 20 febbraio · C. a giugno", size=20, gap=8)
e.ex("B1", "選択問題", "C", "Stefano De Martinoは初めてサンレモの司会",
     "Chi conduce Sanremo 2027? A. Carlo Conti · B. Marco Liorni · C. Stefano De Martino", size=20, gap=8)
e.ex("B1", "選択問題", "A", "サンレモの曲はまだ秘密",
     "Le canzoni di Sanremo 2027 sono... A. ancora segrete · B. già in radio · C. vecchie canzoni", size=20, gap=8)
e.ex("B1", "選択問題", "A", "学校は1月7日木曜日に再開",
     "Le scuole riaprono... A. giovedì 7 gennaio · B. mercoledì 6 gennaio · C. lunedì 11 gennaio", size=20, gap=8)
e.ex("B1", "選択問題", "B", "サンレモのCampioniは25人",
     "I Campioni di Sanremo 2027 sono... A. 24 · B. 25 · C. 19", size=20, gap=8)
e.keep_next(260)
e.head("B　LE PAROLE DEL TESTO", 25)
e.bridge("本文の語で完成させなさい。注意：複数形になる語もあります。")
e.para("appello · sessione · ateneo · titolo · canzone · proposito", 20, "sans", True, OLIVE, 1.35, 6, split=False)
e.ex("B1", "文を完成させなさい", "appelli", "Sapienzaでは試験回は1月7日に始まる",
     "Alla Sapienza gli ___ cominciano il 7 gennaio.", instr="空所補充", size=20, gap=8)
e.ex("B1", "文を完成させなさい", "sessione", "1月は冬の試験期間の月",
     "Nelle università comincia la ___ invernale degli esami.", instr="空所補充", size=20, gap=8)
e.ex("B1", "文を完成させなさい", "ateneo", "各大学に独自の日程がある",
     "Ogni ___ ha il suo calendario degli esami.", instr="空所補充", size=20, gap=8)
e.ex("B1", "文を完成させなさい", "titoli", "名前と曲名が分かっている",
     "Per ora conosciamo solo i nomi e i ___ delle canzoni.", instr="空所補充", size=20, gap=8)
e.ex("B1", "文を完成させなさい", "canzoni", "サンレモの曲は25曲で秘密",
     "Le ___ di Sanremo sono 25 e ancora segrete.", instr="空所補充", size=20, gap=8)
e.ex("B1", "文を完成させなさい", "proposito", "1月の良い抱負",
     "Qual è il tuo buon ___ per gennaio?", instr="空所補充", size=20, gap=8)
e.keep_next(200)
e.head("C　IL FUTURO", 25)
e.bridge("直説法未来（futuro semplice）で完成させなさい。")
e.ex("B1", "文を完成させなさい", "condurrà", "condurreの未来形：De Martino condurrà Sanremo",
     "Stefano De Martino ___ (condurre) il Festival a febbraio.", instr="空所補充", size=20, gap=8)
e.ex("B2", "文を完成させなさい", "ci saranno", "esserciの未来形、複数：ci saranno",
     "A Sanremo ___ (esserci) 25 Campioni.", instr="空所補充", size=20, gap=8)
e.ex("B1", "文を完成させなさい", "ascolteremo", "ascoltareの未来形、noi：ascolteremo",
     "A febbraio noi ___ (ascoltare) le canzoni nuove.", instr="空所補充", size=20, gap=8)
e.ex("B2", "文を完成させなさい", "durerà", "durareの未来形：il Festival durerà cinque giorni",
     "Il Festival ___ (durare) dal 16 al 20 febbraio.", instr="空所補充", size=20, gap=8)
e.keep_next(430)
e.head("D　VERO O FALSO?", 25)
e.ex("B1", "正誤問題", "Vero", "サンレモの曲は新しく秘密",
     "Le canzoni di Sanremo 2027 sono nuove e ancora segrete. Vero o falso?", instr="正誤問題", size=20, gap=8)
e.ex("B1", "正誤問題", "Falso", "De Martinoは初めてサンレモの司会",
     "Stefano De Martino ha già condotto molte volte Sanremo. Vero o falso?", instr="正誤問題", size=20, gap=8)
e.ex("B2", "正誤問題", "Falso", "各大学に独自の試験日程がある",
     "Tutte le università italiane hanno gli esami gli stessi giorni. Vero o falso?", instr="正誤問題", size=20, gap=8)
e.end_report()
p.foot(5)
p.save(f"{OUT}/p5-giovani.svg")
print("P5 saved, exercises so far:", len(REG))

# ================= P6 · APPROFONDIMENTO (B2) =================
CURPAGE[0] = 6
p = BSPage4()
p.band("APPROFONDIMENTO　深掘り", "La Lucerna", "レベルB2　La manovra 2027 e i conti di gennaio　2027年予算と1月の家計")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1520, tag="P6-main")
f.title("La manovra 2027: che cosa cambia a gennaio", 37)
f.byline("La Lucerna編集部　レベル：B2　予算法と数字")
f.para("La manovra, la legge di bilancio 2027, è stata approvata dalla Camera il 22 dicembre, con 210 voti favorevoli e 139 contrari; il voto finale del Senato era atteso entro la fine dell'anno. L'esito definitivo e la pubblicazione in Gazzetta Ufficiale sono TO-FILL: una legge esiste solo alla fine dell'iter, quando il testo è pubblicato ed entra in vigore.")
f.para("La misura più discussa riguarda l'IRPEF, l'imposta sul reddito: per il 2027 l'aliquota del 33% si estende ai redditi fino a 55.000 euro, invece di 50.000. Chi dichiara fino a 50.000 euro non cambia nulla; il risparmio massimo è di 500 euro all'anno, per chi arriva a 55.000. Le altre aliquote restano: 23% fino a 28.000 euro, 43% sopra i 55.000.")
f.para("Per i giovani, chi firma il primo contratto a tempo indeterminato prima dei trent'anni paga l'IRPEF solo sul 70% del reddito, entro 40.000 euro all'anno: un taglio del 30% dell'imponibile. Per le famiglie, il bonus mamme diventa strutturale: 100 euro al mese per le lavoratrici madri con due figli e reddito da lavoro fino a 40.000 euro; con tre o più figli, nessun limite di reddito.")
f.para("E per i nuovi nati? Dal 1 gennaio 2027 il Fondo Valore nuovi nati apre una posizione per ogni bambino: lo Stato versa 100 euro all'anno fino ai diciotto anni, e i familiari possono aggiungere versamenti volontari. Per gli autonomi, la soglia del regime forfettario sale da 85.000 a 100.000 euro; l'esenzione dall'IVA resta a 85.000 euro.")
f.para("Gennaio è quindi un mese di conti: i saldi dal 5 gennaio, la Lotteria il 6, e le nuove regole fiscali per tutto l'anno. Davanti a una cifra, la domanda giusta resta la stessa: chi la pubblica, quando, e per chi vale?", 23.5)
f.para("Attenzione alle parole: «imponibile» è la parte del reddito su cui si calcola l'imposta; «aliquota» è la percentuale; «scaglione» è la fascia di reddito. Tre parole tecniche, ma necessarie per leggere le notizie economiche.", 23.5)
f.para("Un esempio concreto: con un imponibile di 52.500 euro, la parte tra 50.000 e 52.500 paga il 33% invece del 43%: il risparmio è di 250 euro all'anno. Con 55.000 euro, il risparmio arriva al massimo: 500 euro.", 23.5)
f.bridge("解説 — 今のところ上院の最終投票とGazzetta UfficialeはTO-FILLです。今号は公表された施策と日付を書き、結果は書きません。")
f.para("La parola della settimana è imponibile: la base su cui si calcola l'imposta.", 23.5)
f.para("Per i genitori, il congedo parentale pagato all'80% passa da tre a quattro mesi per il primo figlio, cinque per il secondo, sei dal terzo.", 23.5)
f.para("Per le pensioni, nel 2027 arriva in via sperimentale la Quota 64: 64 anni e 39 anni di contributi entro il 31 dicembre 2026, 38 per le donne.", 23.5)
f.para("Come si legge una misura fiscale? Servono tre numeri: chi la riceve, quanto vale e da quando. Il bonus mamme, per esempio: lavoratrici madri con due o più figli, 100 euro al mese, in modo strutturale. Senza questi tre numeri, una notizia economica è solo uno slogan.", 23.5)
f.para("Gennaio è anche il mese della prima busta paga dell'anno: è lì che molti vedranno se le nuove regole cambiano qualcosa.", 23.5)
f.gloss("l'aliquota（税率）· lo scaglione（税率区分）· l'imponibile（課税所得）· il regime forfettario（一律課税制度）· entrare in vigore（施行される）。")
f.end_report()

bx = COLX[3]
p.rect(bx, 200, CW, 680, fill=BOX)
p.text(bx + 22, 240, "LE MISURE IN BREVE", 22, "sans", True, OLIVE)
steps = [
    ("IRPEF", "Aliquota 33% fino a 55.000 euro; risparmio massimo 500 euro."),
    ("UNDER 30", "Primo contratto stabile: IRPEF sul 70% del reddito."),
    ("MAMME", "Bonus strutturale di 100 euro al mese, con due o più figli."),
    ("NUOVI NATI", "Fondo Valore: 100 euro all'anno fino ai 18 anni."),
    ("AUTONOMI", "Regime forfettario fino a 100.000 euro."),
]
sy3 = 282
for w, t in steps:
    p.text(bx + 22, sy3 + 21, w, 20, "sans", True, OLIVE)
    sy3 = p.para(bx + 22, sy3 + 52, t, 21, "serif", False, INK, CW - 44, 1.4) + 16
by3 = 906
bb = ("Davanti a una cifra, fai tre domande: chi la pubblica? Quando? "
      "Per chi vale? Senza queste tre risposte, un numero dice poco.")
bh = 62 + len(wrap(bb, "serif", False, 21.5, CW - 44)) * 30.5 + 16
p.rect(bx, by3, CW, bh, fill=BOX)
yy3 = by3 + 16
p.text(bx + 22, yy3 + 26, "LEGGERE I NUMERI", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, bb, 21.5, "serif", False, INK, CW - 44, 1.42)
print("P6 col3 ends", by3 + bh)

gy = 1566
p.hline(MX, RIGHT, gy - 18, OLIVE, 2)
p.text(MX, gy + 10, "IL RISPARMIO IRPEF 2027, PER REDDITO IMPONIBILE", 26, "sans", True, OLIVE)
dpb = [("50.000 euro", 0, "0"), ("52.500 euro", 250, "250"),
       ("55.000 euro", 500, "500"), ("Bonus mamme / anno", 1200, "1.200")]
bx1, bw_, bhh = MX, 2 * CW + GUT, 322
p.rect(bx1, gy + 28, bw_, bhh, fill=BOX)
p.text(bx1 + 22, gy + 68, "年額ユーロ　MEFの規則からの計算：55.000まで33%", 19, "sans", True, INK)
yy = gy + 96
scales = [0.42, 0.42, 0.42, 0.42]
for (lab, v, vs), sc in zip(dpb, scales):
    p.text(bx1 + 22, yy + 24, lab, 20, "serif", True, INK)
    p.rect(bx1 + 262, yy + 6, max(v * sc, 2), 22, fill=OLIVE)
    p.text(bx1 + 280 + v * sc, yy + 24, vs, 20.5, "serif", False, INK)
    yy += 27
p.para(bx1 + 22, gy + bhh - 40, "単一の尺度：計算したIRPEFの節約額とbonus mamme（100ユーロ×12か月）。", 17.5, "sans", False, GREY, bw_ - 44, 1.3)
bx2 = COLX[2]
p.rect(bx2, gy + 28, bw_, bhh, fill=BOX)
p.text(bx2 + 22, gy + 68, "I NUMERI DI GENNAIO", 21, "sans", True, INK)
p.para(bx2 + 22, gy + 118, "500 euro: risparmio IRPEF massimo all'anno", 23, "serif", True, INK, bw_ - 44, 1.35)
p.para(bx2 + 22, gy + 158, "100 euro al mese: il bonus mamme strutturale.", 23, "serif", True, INK, bw_ - 44, 1.35)
p.para(bx2 + 22, gy + 198, "Soglia forfettario 100.000 euro; Fondo nuovi nati 100 euro all'anno (MEF, misure della manovra 2027).", 19.5, "serif", False, INK, bw_ - 44, 1.4)
p.para(bx2 + 22, gy + bhh - 62, "提案 ≠ 法律：最終テキストは議会での審議の終わりに初めて分かります。", 17.5, "sans", False, GREY, bw_ - 44, 1.3)

ey = 1930
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "ESERCIZI　練習", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "答えは8ページにあります · 番号で練習を探しなさい", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P6-ex")
e.head("A　LEGGERE IL GRAFICO", 25)
e.bridge("家計のグラフを見て正しい答えを選びなさい。")
e.ex("B2", "選択問題", "B", "55.000ユーロで節約額は500ユーロ",
     "Con un imponibile di 55.000 euro il risparmio è... A. 250 euro · B. 500 euro · C. 0 euro", size=18, gap=2)
e.ex("B2", "選択問題", "A", "500 − 250 = 250ユーロの差",
     "La differenza tra il risparmio a 55.000 e a 52.500 euro è... A. 250 euro · B. 500 euro · C. 750 euro", size=18, gap=2)
e.ex("B2", "選択問題", "C", "bonus mammeは年1.200ユーロ",
     "Il bonus mamme in un anno vale... A. 100 euro · B. 500 euro · C. 1.200 euro", size=18, gap=2)
e.ex("B2", "選択問題", "B", "500 + 1.200 = 1.700",
     "500 + 1.200 fa... A. 1.200 · B. 1.700 · C. 700", size=18, gap=2)
e.ex("B2", "選択問題", "B", "50.000ユーロで節約額はゼロ",
     "Con un imponibile di 50.000 euro il risparmio è... A. 500 euro · B. 0 euro · C. 250 euro", size=18, gap=2)
e.ex("B2", "選択問題", "A", "グラフはMEFの規則からの計算",
     "I dati del grafico sono... A. un calcolo dalla regola pubblica · B. dati inventati · C. un sondaggio", size=18, gap=2)
e.head("B　COMPRENSIONE", 25)
e.ex("B2", "選択問題", "B", "下院は12月22日に予算法案を可決",
     "La Camera ha approvato la manovra... A. il 31 dicembre · B. il 22 dicembre · C. il 6 gennaio", size=18, gap=2)
e.ex("B2", "選択問題", "A", "33%の税率は55.000ユーロまで拡大",
     "L'aliquota del 33% si estende fino a... A. 55.000 euro · B. 28.000 euro · C. 100.000 euro", size=18, gap=2)
e.ex("B2", "選択問題", "A", "30歳未満は所得の70%にIRPEFを払う",
     "Chi firma il primo contratto stabile prima dei 30 anni paga l'IRPEF sul... A. 70% del reddito · B. 30% del reddito · C. 100% del reddito", size=18, gap=2)
e.ex("B2", "選択問題", "B", "一律課税の上限は100.000ユーロに上がる",
     "La soglia del regime forfettario sale a... A. 85.000 euro · B. 100.000 euro · C. 55.000 euro", size=18, gap=2)
e.head("C　IL CONGIUNTIVO", 25)
e.ex("B2", "文を完成させなさい", "cambi", "è probabile che＋接続法：cambi",
     "Non è probabile che il testo ___ (cambiare) ancora in Senato.", instr="空所補充", size=18, gap=2)
e.ex("B2", "文を完成させなさい", "voti", "è possibile che＋接続法：voti",
     "È possibile che il Senato ___ (votare) entro fine anno.", instr="空所補充", size=18, gap=2)
e.ex("B2", "文を完成させなさい", "trovi", "bisogna che＋接続法：trovi",
     "Bisogna che il governo ___ (trovare) le coperture.", instr="空所補充", size=18, gap=2)
e.ex("B2", "文を完成させなさい", "decida", "è importante che＋接続法：decida",
     "È importante che il Parlamento ___ (decidere) entro il 31 dicembre.", instr="空所補充", size=18, gap=2)
e.head("D　LE PAROLE DELLA MANOVRA", 23)
e.bridge("空所補充：aliquota · imponibile · scaglione · manovra")
e.ex("B2", "文を完成させなさい", "manovra", "la manovraは予算法",
     "La ___ è la legge di bilancio 2027.", instr="空所補充", size=18, gap=2)
e.ex("B2", "文を完成させなさい", "aliquota", "l'aliquotaは税の割合",
     "L'___ è la percentuale dell'imposta, per esempio il 33%.", instr="空所補充", size=18, gap=2)
e.ex("B2", "文を完成させなさい", "imponibile", "l'imponibileは税の基礎",
     "L'___ è la parte del reddito su cui si calcola l'imposta.", instr="空所補充", size=18, gap=2)
e.ex("B2", "文を完成させなさい", "scaglione", "lo scaglioneは所得区分",
     "Lo ___ è la fascia di reddito, per esempio fino a 55.000 euro.", instr="空所補充", size=18, gap=2)
e.end_report()
p.foot(6)
p.save(f"{OUT}/p6-approfondimento.svg")
print("P6 saved, exercises so far:", len(REG))
