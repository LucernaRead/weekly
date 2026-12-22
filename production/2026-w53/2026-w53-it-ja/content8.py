# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

CURPAGE[0] = 8
p = BSPage4()
p.band("VALUTAZIONE E RISPOSTE　演習と答え", "La Lucerna", "8ページ　La grande prova della settimana + tutte le risposte")

f = Flow(p, [(COLX[i], CW) for i in range(4)], 180, 1332, tag="P8-ex")
f.head("A　COMPLETA LA CRONACA", 22, OLIVE, 5)
f.ex("B1", "選択問題", "A", "広場の大晦日は12月31日木曜日",
     "Il Capodanno in piazza è giovedì ___ dicembre. (A. 31 · B. 30)", size=15.5, gap=1)
f.ex("B1", "選択問題", "A", "Raiはパレルモから放送",
     "La Rai trasmette da ___. (A. Palermo · B. Alghero)", size=15.5, gap=1)
f.ex("B1", "選択問題", "A", "ミラノの定員は20.000人",
     "A Milano i posti in piazza sono ___. (A. 20.000 · B. 2.000)", size=15.5, gap=1)
f.ex("B1", "選択問題", "A", "ボルミオ滑降は12月28日",
     "La discesa libera di Bormio è il ___ dicembre. (A. 28 · B. 29)", size=15.5, gap=1)
f.ex("B1", "選択問題", "A", "元日は1月1日金曜日",
     "Capodanno è venerdì ___ gennaio. (A. 1 · B. 6)", size=15.5, gap=1)
f.ex("B1", "選択問題", "B", "2027年カンピオーニは25人",
     "I Campioni di Sanremo 2027 sono ___. (A. 24 · B. 25)", size=15.5, gap=1)
f.ex("B1", "選択問題", "A", "伝統的cenoneは57,78ユーロ",
     "Il cenone classico costa ___ euro. (A. 57,78 · B. 33,27)", size=15.5, gap=1)
f.ex("B1", "選択問題", "A", "新作3本は1月1日公開",
     "Tre film nuovi escono il ___ gennaio. (A. 1 · B. 31)", size=15.5, gap=1)
f.head("B　DOMANDE GENERALI", 22, OLIVE, 5)
f.ex("A2", "選択問題", "B", "公現祭は1月6日水曜日",
     "L'Epifania è... A. venerdì 1 gennaio · B. mercoledì 6 gennaio · C. sabato 2 gennaio", size=15.5, gap=1)
f.ex("A2", "選択問題", "A", "サンレモ2027は2月16–20日",
     "Sanremo 2027 si tiene... A. dal 16 al 20 febbraio · B. dal 6 al 10 dicembre · C. dal 24 al 28 novembre", size=15.5, gap=1)
f.ex("A2", "選択問題", "A", "全休暇の旅行者の91%が国内",
     "Di chi parte per tutte le feste, resta in Italia... A. il 91% · B. il 33,5% · C. il 27,3%", size=15.5, gap=1)
f.ex("B1", "選択問題", "B", "カップ準々決勝は12月29・30日",
     "I quarti di Coppa Italia di pallavolo sono... A. il 2 e 3 gennaio · B. il 29 e 30 dicembre · C. il 6 e 7 febbraio", size=15.5, gap=1)
f.ex("B1", "選択問題", "B", "予算法は12月31日までに承認",
     "La manovra deve essere approvata entro... A. il 28 dicembre · B. il 31 dicembre · C. il 6 gennaio", size=15.5, gap=1)
f.ex("B2", "選択問題", "B", "「政府が提案」はまだ法律でない",
     "«Il governo propone»... A. è già legge · B. non è ancora legge · C. è un errore", size=15.5, gap=1)
f.ex("B1", "選択問題", "B", "フェニーチェ1月1日は11時15分",
     "Il concerto della Fenice del 1 gennaio è... A. alle 16 · B. alle 11.15 · C. alle 20", size=15.5, gap=1)
f.ex("B1", "選択問題", "A", "セリエAは1月2日土曜日に再開",
     "La Serie A riprende... A. sabato 2 gennaio · B. giovedì 31 dicembre · C. mercoledì 6 gennaio", size=15.5, gap=1)
f.head("C　LEGGI E RISPONDI", 22, OLIVE, 5)
f.para("Giulia vive a Palermo: giovedì 31 dicembre va in piazza Ruggero Settimo per lo spettacolo Rai con sua sorella. Marco vive a Milano: giovedì sera resta a casa per il cenone con i genitori, lenticchie e cotechino. Venerdì 1 gennaio Giulia guarda il concerto della Fenice in televisione, Marco va al cinema a vedere «Angry Birds 3». Sabato 2 gennaio Giulia guarda Cagliari–Genoa, Marco prepara la calza per la Befana.", 16.5, lh=1.3, split=False)
f.ex("A2", "選択問題", "B", "Giuliaはパレルモの広場へ",
     "Chi va in piazza la notte di Capodanno? A. Marco · B. Giulia · C. i due", size=15.5, gap=1)
f.ex("A2", "選択問題", "A", "Marcoは木曜夜cenoneで家にいる",
     "Marco, giovedì sera, resta... A. a casa per il cenone · B. in piazza a Palermo · C. al cinema", size=15.5, gap=1)
f.ex("A2", "選択問題", "A", "ベファーナは1月6日",
     "La Befana è mercoledì... A. 6 gennaio · B. 1 gennaio · C. 2 gennaio", size=15.5, gap=1)
f.ex("A2", "選択問題", "A", "最良の題は「Una settimana di Capodanno」",
     "Il titolo migliore è... A. «Una settimana di Capodanno» · B. «La manovra» · C. «Il meteo»", size=15.5, gap=1)
f.head("D　COSTRUISCI LE FRASI", 22, OLIVE, 5)
f.ex("A2", "文を作りなさい", "Giovedì è il 31 dicembre.", "曜日が先に来る",
     "giovedì / è / il 31 dicembre → ___", instr="文を作りなさい", size=15.5, gap=1)
f.ex("B1", "文を作りなさい", "Il concerto è giovedì.", "主語＋動詞＋曜日",
     "il concerto / è / giovedì → ___", instr="文を作りなさい", size=15.5, gap=1)
f.ex("B1", "文を作りなさい", "A che ora è il brindisi?", "質問は「a che ora」で始まる",
     "a che ora / è / il brindisi / ? → ___", instr="文を作りなさい", size=15.5, gap=1)
f.ex("B1", "文を作りなさい", "La Serie A riprende sabato.", "主語＋動詞＋曜日",
     "la Serie A / riprende / sabato → ___", instr="文を作りなさい", size=15.5, gap=1)
f.head("E　TROVA L'ERRORE", 22, OLIVE, 5)
f.ex("A2", "誤りを見つけなさい", "Giovedì", "2026年12月31日は木曜日",
     "«Capodanno è venerdì 31 dicembre.» L'errore è: ___", instr="直しなさい", size=15.5, gap=1)
f.ex("A2", "誤りを見つけなさい", "La manovra", "manovraは女性名詞：la manovra",
     "«Il manovra è legge.» L'errore è: ___", instr="直しなさい", size=15.5, gap=1)
f.ex("B1", "誤りを見つけなさい", "2 gennaio", "セリエA再開は1月2日",
     "«La Serie A riprende il 31 dicembre.» L'errore è: ___", instr="直しなさい", size=15.5, gap=1)
f.ex("B2", "誤りを見つけなさい", "25", "カンピオーニは25人、24人でない",
     "«I Campioni di Sanremo sono 24.» L'errore è: ___", instr="直しなさい", size=15.5, gap=1)
f.head("F　LE PAROLE DELLA SETTIMANA", 22, OLIVE, 5)
f.match_set("B2", "語彙の組み合わせ",
            ["il brindisi", "il cenone", "il ponte", "l'esercizio provvisorio"],
            ["休暇2日、家で6日間",
             "真夜中にグラスを上げる",
             "国は月ごとに12分の1を使う",
             "12月31日の大きな夕食"],
            ["b", "d", "a", "c"],
            ["brindisi＝真夜中のグラス (b)", "cenone＝12月31日の夕食 (d)",
             "ponte＝祝日の間の休暇 (a)", "esercizio provvisorio＝12分の1 (c)"],
            instr="意味を合わせなさい")
f.head("G　DIALOGO IN PIAZZA", 22, OLIVE, 5)
f.ex("B1", "選択問題", "A", "prenotazione＝予約した席",
     "— Per Milano serve la ___ gratuita. (A. prenotazione · B. lenticchia)", size=15.5, gap=1)
f.ex("B1", "選択問題", "A", "a mezzanotte＝乾杯の時刻",
     "— Il brindisi è ___. (A. a mezzanotte · B. a tre euro)", size=15.5, gap=1)
f.ex("B1", "選択問題", "B", "quanto costa?＝値段を聞く",
     "— Quanto ___ il cenone classico? (A. dorme · B. costa)", size=15.5, gap=1)
f.ex("B1", "選択問題", "A", "pagare con carta＝カードで払う",
     "— Pago con ___. (A. carta · B. cosplay)", size=15.5, gap=1)
f.ex("B1", "選択問題", "A", "広場の祭りは12月31日",
     "— La festa in piazza è il ___ dicembre. (A. 31 · B. 25)", size=15.5, gap=1)
f.head("H　SCRIVI TU", 22, OLIVE, 5)
MODELO = ("Giovedì 31 dicembre festeggio il Capodanno in piazza con i miei amici. "
          "La sera comincia con il cenone a casa di mia sorella: lenticchie, cotechino e un dolce. "
          "Alle undici andiamo in piazza per il concerto: c'è tanta gente e la musica è bellissima. "
          "A mezzanotte facciamo il conto alla rovescia e brindiamo con lo spumante: «Buon anno!» "
          "Il mio proposito per il 2027 è semplice: leggere un libro in italiano ogni mese. "
          "Il primo gennaio dormo fino a tardi e guardo il concerto della Fenice in televisione.")
NWORDS = len(MODELO.split())
f.bridge(f"作文のテーマ（正しい答えは1つではない）。モデル文（{NWORDS}語）は下にある。")
f.ex("B1", "作文", "(自由なテーマ、モデル文は下)", f"Hの枠のモデル文（{NWORDS}語）",
     "«La mia notte di Capodanno» Scrivi 80–100 parole: la cena, la piazza, il tuo proposito.", instr="作文", size=15.5, gap=1)
f.para("モデル文： " + MODELO, 16, lh=1.3, split=False)
f.end_report()
print("P8 exercises flow ends col", f.ci, "y=", f.y)
if f.y + 10 + 170 + 70 <= 1332:
    image(p, "lettera.jpg", COLX[3], f.y + 10, CW, 170)
    caption(p, COLX[3], f.y + 180, CW, "手紙を書いて読むこと：作文は今週最後の練習だ。",
            "写真：Johannes Vermeer — Wikimedia Commons、パブリックドメイン")
    print("P8 lettera image placed at y=", f.y + 10)
else:
    print("  !! P8 LETTERA NOSPACE: flow ends y=", f.y)

p.hline(MX, RIGHT, 1344, OLIVE, 2)
p.text(MX, 1382, "RISPOSTE　解答 — ページ別に整理：番号で探しなさい", 25, "sans", True, OLIVE)
p.text(RIGHT, 1382, "各答えに短い解説 · ✓ = 作文のテーマ", 19.5, "sans", False, GREY, anchor="end")
by_page = {}
for e_ in REG:
    by_page.setdefault(e_["page"], []).append(e_)
af = Flow(p, [(COLX[i], CW) for i in range(4)], 1408, 2552, tag="P8-keys")
for pg in sorted(by_page):
    af.para(f"— {pg} ページ —", 14, "sans", True, OLIVE, lh=1.14, gap=2, split=False)
    for e_ in by_page[pg]:
        txt = f"{e_['n']}. {e_['key']} — {e_['note']}"
        if e_["type"] == "作文":
            txt = f"{e_['n']}. ✓ {e_['note']}"
        af.para(txt, 13, lh=1.14, gap=0.5, split=False)
af.end_report()
p.foot(8)
p.save(f"{OUT}/p8-valutazione.svg")
print("P8 saved, TOTAL exercises:", len(REG))
from collections import Counter
print("by level", dict(Counter(e["level"] for e in REG)))
print("by page", dict(sorted(Counter(e["page"] for e in REG).items())))
print("model words:", NWORDS)
