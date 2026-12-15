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
f.ex("B1", "選択問題", "A", "スーペルコッパ決勝は12月22日火曜日だ。",
     "La finale di Supercoppa è martedì ___ dicembre. (A. 22 · B. 21)", size=15.5, gap=1)
f.ex("B1", "選択問題", "A", "決勝はミラノのサン・シーロで行われる。",
     "La finale si gioca a ___. (A. San Siro · B. Roma)", size=15.5, gap=1)
f.ex("B1", "選択問題", "A", "ラツィオは15節を終えて勝ち点39だ。",
     "La Lazio ha ___ punti dopo 15 giornate. (A. 39 · B. 34)", size=15.5, gap=1)
f.ex("B1", "選択問題", "A", "ラツィオ対ローマは2–1で終わる。",
     "Lazio–Roma finisce ___. (A. 2–1 · B. 0–0)", size=15.5, gap=1)
f.ex("B1", "選択問題", "A", "クリスマスは12月25日金曜日だ。",
     "Natale è venerdì ___ dicembre. (A. 25 · B. 26)", size=15.5, gap=1)
f.ex("B1", "選択問題", "B", "2027年サンレモのカンピオーニは25人だ。",
     "I Campioni di Sanremo 2027 sono ___. (A. 24 · B. 25)", size=15.5, gap=1)
f.ex("B1", "選択問題", "A", "予算法案の修正案は約6,558件だ。",
     "Gli emendamenti alla manovra sono circa ___. (A. 6.558 · B. 660)", size=15.5, gap=1)
f.ex("B1", "選択問題", "A", "新しい映画3本は12月25日に公開される。",
     "Tre film nuovi escono il ___ dicembre. (A. 25 · B. 16)", size=15.5, gap=1)
f.head("B　DOMANDE GENERALI", 22, OLIVE, 5)
f.ex("A2", "選択問題", "B", "聖ステファノの日は12月26日土曜日だ。",
     "Santo Stefano è... A. venerdì 25 dicembre · B. sabato 26 dicembre · C. domenica 27 dicembre", size=15.5, gap=1)
f.ex("A2", "選択問題", "A", "サンレモ2027は2月16日から20日まで行われる。",
     "Sanremo 2027 si tiene... A. dal 16 al 20 febbraio · B. dal 6 al 10 dicembre · C. dal 24 al 28 novembre", size=15.5, gap=1)
f.ex("A2", "選択問題", "A", "パネットーネが欠かせないのは42.0%だ。",
     "Il panettone è irrinunciabile per... A. il 42,0% · B. il 38,8% · C. il 53%", size=15.5, gap=1)
f.ex("B1", "選択問題", "B", "アルタ・バディアの回転は12月21日月曜日だ。",
     "Lo slalom in notturna in Alta Badia è... A. martedì 22 dicembre · B. lunedì 21 dicembre · C. mercoledì 23 dicembre", size=15.5, gap=1)
f.ex("B1", "選択問題", "B", "予算法案は12月31日までに承認されなければならない。",
     "La manovra deve essere approvata entro... A. il 16 dicembre · B. il 31 dicembre · C. il 7 gennaio", size=15.5, gap=1)
f.ex("B2", "選択問題", "B", "「Il governo propone」はまだ法律ではない。",
     "«Il governo propone»... A. è già legge · B. non è ancora legge · C. è un errore", size=15.5, gap=1)
f.ex("B1", "選択問題", "B", "一番検索されたスポーツ選手はヤニック・シナーだ。",
     "Lo sportivo più cercato del 2026 è... A. Valentino Rossi · B. Jannik Sinner · C. Alex Vinatzer", size=15.5, gap=1)
f.ex("B1", "選択問題", "A", "セリエAは1月2日土曜日に再開する。",
     "La Serie A riprende... A. sabato 2 gennaio · B. sabato 26 dicembre · C. giovedì 7 gennaio", size=15.5, gap=1)
f.head("C　LEGGI E RISPONDI", 22, OLIVE, 5)
f.para("Giulia vive a Roma: martedì 22 dicembre guarda la finale di Supercoppa in televisione con suo fratello, tifoso della Lazio. Marco vive a Milano: martedì sera va a San Siro con sua madre. Venerdì 25 dicembre Giulia va al cinema a vedere «Salute!», Marco prepara il pandoro. Sabato 26 dicembre Giulia guarda la pallavolo, Marco va a trovare i nonni con gli avanzi del pranzo.", 16.5, lh=1.3, split=False)
f.ex("A2", "選択問題", "B", "ジューリアはテレビで決勝を見る。",
     "Chi guarda la finale in televisione? A. Marco · B. Giulia · C. i due", size=15.5, gap=1)
f.ex("A2", "選択問題", "A", "マルコは火曜日の夜サン・シーロへ行く。",
     "Marco, martedì sera, va... A. a San Siro · B. al cinema · C. a scuola", size=15.5, gap=1)
f.ex("A2", "選択問題", "A", "聖ステファノの日は12月26日土曜日だ。",
     "Santo Stefano è sabato... A. 26 dicembre · B. 25 dicembre · C. 27 dicembre", size=15.5, gap=1)
f.ex("A2", "選択問題", "A", "一番良い題名は「Una settimana di Natale」だ。",
     "Il titolo migliore è... A. «Una settimana di Natale» · B. «La manovra» · C. «Il meteo»", size=15.5, gap=1)
f.head("D　COSTRUISCI LE FRASI", 22, OLIVE, 5)
f.ex("A2", "文を作りなさい", "Martedì è il 22 dicembre.", "曜日が最初に来る。",
     "martedì / è / il 22 dicembre → ___", instr="文を作りなさい", size=15.5, gap=1)
f.ex("B1", "文を作りなさい", "La finale è martedì.", "主語 + 動詞 + 曜日",
     "la finale / è / martedì → ___", instr="文を作りなさい", size=15.5, gap=1)
f.ex("B1", "文を作りなさい", "A che ora è la finale?", "質問は「a che ora」で始まる。",
     "a che ora / è / la finale / ? → ___", instr="文を作りなさい", size=15.5, gap=1)
f.ex("B1", "文を作りなさい", "Il mercatino chiude a Bolzano.", "主語 + 動詞 + 場所",
     "il mercatino / chiude / a Bolzano → ___", instr="文を作りなさい", size=15.5, gap=1)
f.head("E　TROVA L'ERRORE", 22, OLIVE, 5)
f.ex("A2", "誤りを見つけなさい", "Martedì", "2026年12月22日は月曜日ではなく火曜日だ。",
     "«La finale è lunedì 22 dicembre.» L'errore è: ___", instr="直しなさい", size=15.5, gap=1)
f.ex("A2", "誤りを見つけなさい", "La manovra", "«manovra»は女性形：la manovra。",
     "«Il manovra è legge.» L'errore è: ___", instr="直しなさい", size=15.5, gap=1)
f.ex("B1", "誤りを見つけなさい", "Venerdì", "クリスマスは土曜日ではなく12月25日金曜日だ。",
     "«Natale è sabato 25 dicembre.» L'errore è: ___", instr="直しなさい", size=15.5, gap=1)
f.ex("B2", "誤りを見つけなさい", "39 punti", "ラツィオの勝ち点は34ではなく39だ。",
     "«La Lazio ha 34 punti.» L'errore è: ___", instr="直しなさい", size=15.5, gap=1)
f.head("F　LE PAROLE DELLA SETTIMANA", 22, OLIVE, 5)
f.match_set("B2", "語彙の組み合わせ",
            ["la finale secca", "la capolista", "gli avanzi", "il solstizio"],
            ["一年で一番短い日",
             "1試合でトロフィーが決まる",
             "クリスマスの昼食のあとに残る食べ物",
             "順位表の1位、先頭のチーム"],
            ["b", "d", "c", "a"],
            ["finale secca = 1試合だけ (b)", "capolista = 順位表の1位 (d)",
             "avanzi = 残る食べ物 (c)", "solstizio = 一番短い日 (a)"],
            instr="単語と意味を合わせなさい")
f.head("G　DIALOGO ALLO STADIO", 22, OLIVE, 5)
f.ex("B1", "選択問題", "A", "biglietti = スタジアムの席",
     "— Cerco due ___ per Inter–Lazio. (A. biglietti · B. panettoni)", size=15.5, gap=1)
f.ex("B1", "選択問題", "A", "alle 21 = 試合の時刻",
     "— La partita comincia ___. (A. alle 21 · B. a tre euro)", size=15.5, gap=1)
f.ex("B1", "選択問題", "B", "quanto costa? = 値段",
     "— Quanto ___ il biglietto? (A. dorme · B. costa)", size=15.5, gap=1)
f.ex("B1", "選択問題", "A", "pagare con carta = カードで払う",
     "— Pago con ___. (A. carta · B. cosplay)", size=15.5, gap=1)
f.ex("B1", "選択問題", "A", "決勝は12月22日、サン・シーロだ。",
     "— La finale è il ___ dicembre. (A. 22 · B. 25)", size=15.5, gap=1)
f.head("H　SCRIVI TU", 22, OLIVE, 5)
MODELO = ("Martedì 22 dicembre vado a San Siro con mia madre a vedere la finale di Supercoppa. "
          "Alle 21 la partita comincia: Inter e Lazio, una sola sera, un solo trofeo. "
          "Mia madre tifa Lazio, perché è prima in classifica e non ha mai perso. "
          "Io dico che l'Inter è più forte nelle finali: ha già vinto campionato e Coppa. "
          "Alla fine, chi vince alza la coppa sotto le luci di Milano. "
          "Il biglietto costa poco, e la sera è fredda ma bellissima. "
          "Una finale, due squadre, una sola notte: la Supercoppa è tornata a casa.")
NWORDS = len(MODELO.split())
f.bridge(f"作文のテーマ（正しい答えは1つではない）。モデル文（{NWORDS}語）は下にある。")
f.ex("B1", "作文", "(自由なテーマ、モデル文は下)", f"Hの枠のモデル文（{NWORDS}語）",
     "«Una sera a San Siro» Scrivi 80–100 parole: la finale, le due squadre, il tuo pronostico.", instr="作文", size=15.5, gap=1)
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
