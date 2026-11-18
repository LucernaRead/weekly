# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.expanduser("~/workspace/weekly-git/production/2026-w48/2026-w48-it-ja/svg")
os.makedirs(OUT, exist_ok=True)

# ================= P8 · VALUTAZIONE E RISPOSTE =================
CURPAGE[0] = 8
p = BSPage4()
p.band("VALUTAZIONE E RISPOSTE　演習と答え", "La Lucerna", "8ページ　La grande prova della settimana + tutte le risposte")

f = Flow(p, [(COLX[i], CW) for i in range(4)], 180, 1332, tag="P8-ex")
f.head("A　COMPLETA LA CRONACA", 22, OLIVE, 5)
f.ex("B1", "穴埋め選択", "A", "イタリアがフランスに 3–1 で勝利",
     "L'Italia batte 3–1 la ___ a San Siro. (A. Francia · B. Belgio)", size=15.5, gap=1)
f.ex("B1", "穴埋め選択", "B", "ベルギーがイタリアに 4–1 で勝利",
     "Il Belgio vince ___ contro l'Italia. (A. 3–1 · B. 4–1)", size=15.5, gap=1)
f.ex("B1", "穴埋め選択", "A", "フランスは勝ち点 13 でグループ首位",
     "La Francia chiude il girone con ___ punti. (A. 13 · B. 10)", size=15.5, gap=1)
f.ex("B1", "穴埋め選択", "B", "BookCity がミラノで開幕",
     "BookCity apre lunedì 23 novembre a ___. (A. Torino · B. Milano)", size=15.5, gap=1)
f.ex("B1", "穴埋め選択", "B", "トリノ映画祭は11月24日に開幕",
     "Il Torino Film Festival apre martedì ___ novembre. (A. 23 · B. 24)", size=15.5, gap=1)
f.ex("B1", "穴埋め選択", "A", "修正案の締め切りは 11 月 17 日",
     "Il termine per gli emendamenti è il ___ novembre. (A. 17 · B. 23)", size=15.5, gap=1)
f.ex("B1", "穴埋め選択", "A", "待降節は 11 月 29 日から",
     "L'Avvento comincia domenica ___ novembre. (A. 29 · B. 25)", size=15.5, gap=1)
f.ex("B1", "穴埋め選択", "A", "ブラックフライデーは金曜日、11 月 27 日",
     "Il Black Friday è venerdì ___ novembre. (A. 27 · B. 30)", size=15.5, gap=1)
f.head("B　DOMANDE GENERALI", 22, OLIVE, 5)
f.ex("A2", "選択問題", "B", "イタリアは勝ち点 10 でグループ 3 位",
     "L'Italia ha chiuso il girone con... A. 13 punti · B. 10 punti · C. 12 punti", size=15.5, gap=1)
f.ex("A2", "選択問題", "B", "ピオ・エスポジートがフランス戦で 2 得点",
     "Pio Esposito segna contro la Francia... A. un gol · B. due gol · C. tre gol", size=15.5, gap=1)
f.ex("A2", "選択問題", "A", "ブックシティは第15回",
     "BookCity è alla sua... A. 15ª edizione · B. 44ª edizione · C. 32ª edizione", size=15.5, gap=1)
f.ex("B1", "選択問題", "C", "反暴力相談電話は 1522 番",
     "Il numero contro la violenza è... A. 112 · B. 97 · C. 1522", size=15.5, gap=1)
f.ex("B1", "選択問題", "B", "ボルツァーノの市には木の小屋が 112 軒",
     "Il mercatino di Bolzano ha... A. 97 casette · B. 112 casette · C. 443 casette", size=15.5, gap=1)
f.ex("B1", "選択問題", "A", "法案は 12 月 31 日までに可決されなければならない",
     "La manovra deve essere approvata entro... A. il 31 dicembre · B. il 17 novembre · C. il 23 novembre", size=15.5, gap=1)
f.ex("B2", "選択問題", "B", "政府の提案はまだ法律ではない",
     "«Il governo propone»... A. è già legge · B. non è ancora legge · C. è un errore", size=15.5, gap=1)
f.ex("B1", "選択問題", "B", "最初の赤いベンチはトリノにあった",
     "La prima panchina rossa nasce... A. a Roma · B. a Torino · C. a Milano", size=15.5, gap=1)
f.head("C　LEGGI E RISPONDI", 22, OLIVE, 5)
f.para("Sara vive a Milano: lunedì 23 novembre va all'apertura di BookCity e ascolta Colson Whitehead. Marco vive a Torino: martedì 24 novembre va all'apertura del Torino Film Festival e vede il film di Roland Joffé. Venerdì 27 novembre, Sara compra un libro in sconto e Marco compra un biglietto per il cinema: è il Black Friday, ma la cultura non va in sconto.", 16.5, lh=1.3, split=False)
f.ex("A2", "選択問題", "B", "サラは BookCity の開幕へ行く",
     "Chi va all'apertura di BookCity? A. Marco · B. Sara · C. i due", size=15.5, gap=1)
f.ex("A2", "選択問題", "A", "マルコは火曜日にトリノ映画祭へ行く",
     "Marco, martedì, va... A. al Torino Film Festival · B. a BookCity · C. al mercatino", size=15.5, gap=1)
f.ex("A2", "選択問題", "B", "値引きの本はサラが買った",
     "Il libro in sconto è comprato da... A. Marco · B. Sara · C. nessuno", size=15.5, gap=1)
f.ex("A2", "選択問題", "A", "見出しは 2 つの都市と 2 つの開幕をまとめる",
     "Il titolo migliore è... A. «Due città, due aperture» · B. «La manovra» · C. «Il meteo»", size=15.5, gap=1)
f.head("D　COSTRUISCI LE FRASI", 22, OLIVE, 5)
f.ex("A2", "文を作りなさい", "Lunedì è il 23 novembre.", "時間のことばが先",
     "lunedì / è / il 23 novembre → ___", instr="文を作りなさい", size=15.5, gap=1)
f.ex("B1", "文を作りなさい", "BookCity apre a Milano il 23 novembre.", "主語 + 動詞 + 場所 + 日付",
     "BookCity / apre / a Milano / il 23 novembre → ___", instr="文を作りなさい", size=15.5, gap=1)
f.ex("B1", "文を作りなさい", "A che ora apre il festival?", "疑問句は文頭に",
     "a che ora / apre / il festival / ? → ___", instr="文を作りなさい", size=15.5, gap=1)
f.ex("B1", "文を作りなさい", "Il libro si legge a Milano.", "主語 + 動詞 + 場所",
     "il libro / si legge / a Milano → ___", instr="文を作りなさい", size=15.5, gap=1)
f.head("E　TRADUCI", 22, OLIVE, 5)
f.ex("A2", "翻訳", "11 月 25 日には 1522 番が必要。", "原文と比べなさい",
     "Per il 25 novembre serve il numero 1522. → ___", instr="日本語に訳しなさい", size=15.5, gap=1)
f.ex("B1", "翻訳", "月曜日、ミラノで BookCity が開幕。", "原文と比べなさい",
     "Lunedì apre BookCity a Milano. → ___", instr="日本語に訳しなさい", size=15.5, gap=1)
f.ex("B1", "翻訳", "金曜日はブラックフライデー。", "原文と比べなさい",
     "Venerdì è il Black Friday. → ___", instr="日本語に訳しなさい", size=15.5, gap=1)
f.ex("B2", "翻訳", "条文はまだ変わる可能性があります。", "原文と比べなさい",
     "Il testo può ancora cambiare. → ___", instr="日本語に訳しなさい", size=15.5, gap=1)
f.head("F　LE PAROLE DELLA SETTIMANA", 22, OLIVE, 5)
f.match_set("B2", "語彙の組み合わせ",
            ["la rimonta", "il girone", "la panchina rossa", "l'Avvento"],
            ["il tempo delle quattro domeniche prima di Natale",
             "il recupero di una squadra che va sotto",
             "il simbolo delle donne uccise",
             "il gruppo di squadre in un torneo"],
            ["b", "d", "c", "a"],
            ["rimonta = 逆転、b", "girone = グループ、d", "panchina rossa = 赤いベンチ、c", "Avvento = 待降節、a"],
            instr="単語と意味を合わせなさい")
f.head("G　DIALOGO A BOOKCITY", 22, OLIVE, 5)
f.ex("B1", "穴埋め選択", "B", "libro = 本",
     "— Cerco un ___ di Ariosto. (A. biglietto · B. libro)", size=15.5, gap=1)
f.ex("B1", "穴埋め選択", "A", "poema = 長詩",
     "— L'Orlando furioso è un ___. (A. poema · B. film)", size=15.5, gap=1)
f.ex("B1", "穴埋め選択", "B", "quanto costa? = いくらですか",
     "— Quanto ___ questo libro? (A. dorme · B. costa)", size=15.5, gap=1)
f.ex("B1", "穴埋め選択", "A", "pagare con carta = カードで払う",
     "— Pago con ___. (A. carta · B. cosplay)", size=15.5, gap=1)
f.ex("B1", "穴埋め選択", "B", "BookCity は 11 月 29 日まで続く",
     "— BookCity dura fino al ___. (A. 6 dicembre · B. 29 novembre)", size=15.5, gap=1)
f.head("H　SCRIVI TU", 22, OLIVE, 5)
MODELO = ("Lunedì 23 novembre vado a BookCity, a Milano: è il primo giorno della festa dei libri e ascolto Colson Whitehead al Teatro Dal Verme. "
          "Martedì guardo un film a Torino, al festival del cinema: 120 titoli, e io ne scelgo uno solo. "
          "Mercoledì leggo in piazza, con un libro nuovo. Venerdì compro un libro in sconto: è il Black Friday, ma la lettura non va in sconto. "
          "Domenica 29 novembre torno a casa, accendo la prima candela dell'Avvento e finisco il libro: una settimana di libri, cinema e calcio, come nel giornale.")
NWORDS = len(MODELO.split())
f.bridge(f"作文問題（唯一の答えなし）；お手本（{NWORDS} 語）下記参照。")
f.ex("B1", "作文", "（自由課題、模範文は下）", f"お手本は本版 H 区（{NWORDS} 語）",
     "«La tua settimana di libri» Scrivi 80–100 parole: un libro, un film, un mercatino.", instr="書く", size=15.5, gap=1)
f.para("Testo modello: " + MODELO, 16, lh=1.3, split=False)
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
p.text(RIGHT, 1382, "各解答に日本語の一行解説付き　✓ = 模範文の課題", 19.5, "sans", False, GREY, anchor="end")
by_page = {}
for e_ in REG:
    by_page.setdefault(e_["page"], []).append(e_)
af = Flow(p, [(COLX[i], CW) for i in range(4)], 1408, 2552, tag="P8-keys")
for pg in sorted(by_page):
    af.para(f"— PAGINA {pg} —", 14, "sans", True, OLIVE, lh=1.14, gap=2, split=False)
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
