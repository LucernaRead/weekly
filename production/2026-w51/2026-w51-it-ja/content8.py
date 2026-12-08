# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P8 · VALUTAZIONE E RISPOSTE =================
CURPAGE[0] = 8
p = BSPage4()
p.band("VALUTAZIONE E RISPOSTE　演習と答え", "La Lucerna", "8ページ　La grande prova della settimana + tutte le risposte")

f = Flow(p, [(COLX[i], CW) for i in range(4)], 180, 1332, tag="P8-ex")
f.head("A　COMPLETA LA CRONACA", 22, OLIVE, 5)
f.ex("B1", '選択問題', "A", 'イタリアでのデューンズデイは12月16日水曜日だ。',
     "Il Dunesday in Italia è mercoledì ___ dicembre. (A. 16 · B. 18)", size=15.5, gap=1)
f.ex("B1", '選択問題', "A", '「デューン 第3部」はヴィルヌーヴ監督の作品だ。',
     "«Dune – Parte Tre» è di ___. (A. Villeneuve · B. Özpetek)", size=15.5, gap=1)
f.ex("B1", '選択問題', "A", 'ラツィオは14節を終えて36ポイントだ。',
     "La Lazio ha ___ punti dopo 14 giornate. (A. 36 · B. 33)", size=15.5, gap=1)
f.ex("B1", '選択問題', "A", 'ボローニャ–ローマは1–0で終わる。',
     "Bologna–Roma finisce ___. (A. 1–0 · B. 0–0)", size=15.5, gap=1)
f.ex("B1", '選択問題', "A", 'IMUの残額の納期限は12月16日だ。',
     "Il saldo IMU scade il ___ dicembre. (A. 16 · B. 18)", size=15.5, gap=1)
f.ex("B1", '選択問題', "B", '「Sarà Sanremo」は12月11日だ。',
     "«Sarà Sanremo» è l'___ dicembre. (A. 6 · B. 11)", size=15.5, gap=1)
f.ex("B1", '選択問題', "A", '予算法案の修正案は約6,558件だ。',
     "Gli emendamenti alla manovra sono circa ___. (A. 6.558 · B. 660)", size=15.5, gap=1)
f.ex("B1", '選択問題', "A", 'オズペテク監督の映画は12月17日に公開される。',
     "Il film di Özpetek esce il ___ dicembre. (A. 17 · B. 16)", size=15.5, gap=1)
f.head("B　DOMANDE GENERALI", 22, OLIVE, 5)
f.ex("A2", '選択問題', "B", 'アメリカでのデューンズデイは12月18日金曜日だ。',
     "Il Dunesday negli Stati Uniti è... A. mercoledì 16 dicembre · B. venerdì 18 dicembre · C. domenica 20 dicembre", size=15.5, gap=1)
f.ex("A2", '選択問題', "A", 'サンレモ2027は2月16日から20日まで開催される。',
     "Sanremo 2027 si tiene... A. dal 16 al 20 febbraio · B. dal 6 al 10 dicembre · C. dal 24 al 28 novembre", size=15.5, gap=1)
f.ex("A2", '選択問題', "A", 'モレッティ監督の映画は観客数で首位だ。',
     "Il film di Moretti è primo per... A. numero di spettatori · B. incassi · C. durata", size=15.5, gap=1)
f.ex("B1", '選択問題', "B", 'ドゥオーモの市場は1月6日に閉まる。',
     "Il Mercatino in Duomo chiude... A. il 20 dicembre · B. il 6 gennaio · C. il 25 dicembre", size=15.5, gap=1)
f.ex("B1", '選択問題', "B", '予算法案は12月30–31日までに承認されなければならない。',
     "La manovra deve essere approvata entro... A. il 16 dicembre · B. il 30–31 dicembre · C. il 23 novembre", size=15.5, gap=1)
f.ex("B2", '選択問題', "B", '「政府が提案する」はまだ法律ではない。',
     "«Il governo propone»... A. è già legge · B. non è ancora legge · C. è un errore", size=15.5, gap=1)
f.ex("B1", '選択問題', "B", 'フォンタナはジェイク・ラ・フリアのチームにいた。',
     "Alex Fontana era nella squadra di... A. Emma Marrone · B. Jake La Furia · C. Stefano De Martino", size=15.5, gap=1)
f.ex("B1", '選択問題', "A", 'クリスマス休戦は1月7日まで続く。',
     "La tregua di Natale dura fino a... A. giovedì 7 gennaio · B. domenica 20 dicembre · C. venerdì 25 dicembre", size=15.5, gap=1)
f.head("C　LEGGI E RISPONDI", 22, OLIVE, 5)
f.para("Giulia vive a Roma: mercoledì 16 dicembre va al cinema a vedere «Dune – Parte Tre» con suo fratello. Marco vive a Milano: giovedì 17 dicembre va a vedere il film di Özpetek con sua madre. Venerdì 18 dicembre Giulia compra i regali al mercatino, Marco prepara il panettone. Sabato 19 dicembre Giulia guarda la finale di «Ballando», Marco guarda Roma–Juventus.", 16.5, lh=1.3, split=False)
f.ex("A2", '選択問題', "B", 'ジュリアはデューンを見に行く。',
     "Chi va a vedere Dune? A. Marco · B. Giulia · C. i due", size=15.5, gap=1)
f.ex("A2", '選択問題', "A", 'マルコは12月17日木曜日、オズペテク監督作を見に行く。',
     "Marco, giovedì 17 dicembre, va... A. al cinema a vedere Özpetek · B. al mercatino · C. a scuola", size=15.5, gap=1)
f.ex("A2", '選択問題', "A", '「Ballando」の決勝は12月19日土曜日だ。',
     "La finale di «Ballando» è sabato... A. 19 dicembre · B. 17 dicembre · C. 16 dicembre", size=15.5, gap=1)
f.ex("A2", '選択問題', "A", '最も良いタイトルは「Una settimana al cinema」だ。',
     "Il titolo migliore è... A. «Una settimana al cinema» · B. «La manovra» · C. «Il meteo»", size=15.5, gap=1)
f.head("D　COSTRUISCI LE FRASI", 22, OLIVE, 5)
f.ex("A2", '文を作りなさい', "Mercoledì è il 16 dicembre.", '曜日が先に来る。',
     "mercoledì / è / il 16 dicembre → ___", instr='文を作りなさい', size=15.5, gap=1)
f.ex("B1", '文を作りなさい', "Il Dunesday è mercoledì.", '主語 + 動詞 + 曜日',
     "il Dunesday / è / mercoledì → ___", instr='文を作りなさい', size=15.5, gap=1)
f.ex("B1", '文を作りなさい', "A che ora è la finale?", '質問は「a che ora」で始まる。',
     "a che ora / è / la finale / ? → ___", instr='文を作りなさい', size=15.5, gap=1)
f.ex("B1", '文を作りなさい', "Il mercatino apre a Milano.", '主語 + 動詞 + 場所',
     "il mercatino / apre / a Milano → ___", instr='文を作りなさい', size=15.5, gap=1)
f.head("E　TROVA L'ERRORE", 22, OLIVE, 5)
f.ex("A2", '誤りを見つけなさい', "Mercoledì", '2026年12月16日は水曜日、火曜日ではない。',
     "«Il Dunesday è martedì 16 dicembre.» L'errore è: ___", instr='直しなさい', size=15.5, gap=1)
f.ex("A2", '誤りを見つけなさい', "La manovra", '「manovra」は女性名詞：la manovra。',
     "«Il manovra è legge.» L'errore è: ___", instr='直しなさい', size=15.5, gap=1)
f.ex("B1", '誤りを見つけなさい', "18 dicembre", 'ストライキは12月18日金曜日で、19日ではない。',
     "«Lo sciopero è venerdì 19 dicembre.» L'errore è: ___", instr='直しなさい', size=15.5, gap=1)
f.ex("B2", '誤りを見つけなさい', "36 punti", 'ラツィオは36ポイントで、33ポイントではない。',
     "«La Lazio ha 33 punti.» L'errore è: ___", instr='直しなさい', size=15.5, gap=1)
f.head("F　LE PAROLE DELLA SETTIMANA", 22, OLIVE, 5)
f.match_set("B2", '語彙の組み合わせ',
            ["il Dunesday", "la capolista", "la tredicesima", "l'Avvento"],
            ["il tempo delle quattro domeniche prima di Natale",
             "il giorno in cui escono Dune e Avengers insieme",
             "la mensilità in più che arriva a dicembre",
             "la prima in classifica, la squadra in vetta"],
            ["b", "d", "c", "a"],
            ['Dunesday = デューンとアベンジャーズが同日公開される日 (b)', 'capolista = 順位表の首位 (d)', 'tredicesima = 12月に支給される月給1か月分 (c)', 'Avvento = クリスマス前の4つの日曜日 (a)'],
            instr='単語と意味を合わせなさい')
f.head("G　DIALOGO AL CINEMA", 22, OLIVE, 5)
f.ex("B1", '選択問題', "A", 'biglietti = 映画館の席',
     "— Cerco due ___ per «Dune – Parte Tre». (A. biglietti · B. panettoni)", size=15.5, gap=1)
f.ex("B1", '選択問題', "A", 'due ore e mezza = 映画の上映時間',
     "— Il film dura ___. (A. due ore e mezza · B. tre euro)", size=15.5, gap=1)
f.ex("B1", '選択問題', "B", 'quanto costa? = 値段',
     "— Quanto ___ il biglietto? (A. dorme · B. costa)", size=15.5, gap=1)
f.ex("B1", '選択問題', "A", 'pagare con carta = カードで払う',
     "— Pago con ___. (A. carta · B. cosplay)", size=15.5, gap=1)
f.ex("B1", '選択問題', "A", '「デューン」はイタリアで12月16日に公開される。',
     "— «Dune» esce il ___ dicembre. (A. 16 · B. 18)", size=15.5, gap=1)
f.head("H　SCRIVI TU", 22, OLIVE, 5)
MODELO = ("Mercoledì 16 dicembre vado al cinema con mio fratello a vedere «Dune – Parte Tre». "
          "Alle 20.45 il film comincia: il deserto di Arrakis, la sabbia, le dune. "
          "Mio fratello, invece, vuole vedere «Avengers: Doomsday»: dice che i supereroi sono più divertenti. "
          "Io dico che Dune è più bello: la storia, le immagini, la musica. "
          "Alla fine vediamo Dune, e giovedì torniamo per il film di Özpetek. "
          "Il biglietto costa poco, e il popcorn è buono. "
          "Una sera al cinema, due film, un solo giorno: il Dunesday.")
NWORDS = len(MODELO.split())
f.bridge(f"作文テーマ（答えが一つだけあるわけではない）。モデル文（{NWORDS} 語）は下記参照。")
f.ex("B1", '作文', "(tema aperto, testo modello sotto)", f"Hの枠内のモデル文（{NWORDS} 語）",
     "«Una sera al cinema» Scrivi 80–100 parole: una sera al cinema, i film, il tuo pronostico.", instr='作文', size=15.5, gap=1)
f.para("モデル文： " + MODELO, 16, lh=1.3, split=False)
f.end_report()
print("P8 exercises flow ends col", f.ci, "y=", f.y)
# ---- Vermeer image under the exercises flow (measured slot, col 3) ----
if f.y + 10 + 170 + 70 <= 1332:
    image(p, "lettera.jpg", COLX[3], f.y + 10, CW, 170)
    caption(p, COLX[3], f.y + 180, CW, "Una donna scrive una lettera: la scrittura è l'ultimo esercizio della settimana.",
            "Foto: Johannes Vermeer — Wikimedia Commons, dominio pubblico")
    print("P8 lettera image placed at y=", f.y + 10)
else:
    print("  !! P8 LETTERA NOSPACE: flow ends y=", f.y)

# ================= RISPOSTE =================
p.hline(MX, RIGHT, 1344, OLIVE, 2)
p.text(MX, 1382, "RISPOSTE　解答 — ページ別に整理：番号で探しなさい", 25, "sans", True, OLIVE)
p.text(RIGHT, 1382, "すべての答えに短い解説付き · ✓ = 作文テーマ", 19.5, "sans", False, GREY, anchor="end")
by_page = {}
for e_ in REG:
    by_page.setdefault(e_["page"], []).append(e_)
af = Flow(p, [(COLX[i], CW) for i in range(4)], 1408, 2552, tag="P8-keys")
for pg in sorted(by_page):
    af.para(f"— {pg} ページ —", 14, "sans", True, OLIVE, lh=1.14, gap=2, split=False)
    for e_ in by_page[pg]:
        txt = f"{e_['n']}. {e_['key']} — {e_['note']}"
        if e_["type"] == "Scrittura":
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
