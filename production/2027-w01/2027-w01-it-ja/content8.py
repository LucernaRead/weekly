# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

CURPAGE[0] = 8
p = BSPage4()
p.band("VALUTAZIONE E RISPOSTE　テストと答え", "La Lucerna", "今週の大きなテスト＋全ての答え")

f = Flow(p, [(COLX[i], CW) for i in range(4)], 180, 1332, tag="P8-ex")
f.head("A　COMPLETA LA CRONACA", 22, OLIVE, 5)
f.ex("B1", "選択問題", "A", "公現祭は1月6日水曜日",
     "L'Epifania è mercoledì ___ gennaio. (A. 6 · B. 5)", size=15.5, gap=1)
f.ex("B1", "選択問題", "A", "Festa Nazionale della Befanaはウルバーニア",
     "La Festa Nazionale della Befana è a ___. (A. Urbania · B. Milano)", size=15.5, gap=1)
f.ex("B1", "選択問題", "A", "Lotteriaの1等は500万",
     "Il primo premio della Lotteria è di ___ milioni. (A. 5 · B. 50)", size=15.5, gap=1)
f.ex("B1", "選択問題", "A", "セールは1月5日に始まる",
     "I saldi cominciano il ___ gennaio. (A. 5 · B. 6)", size=15.5, gap=1)
f.ex("B1", "選択問題", "A", "学校再開は1月7日木曜日",
     "Si torna a scuola giovedì ___ gennaio. (A. 7 · B. 6)", size=15.5, gap=1)
f.ex("B1", "選択問題", "B", "サンレモ2027のCampioniは25人",
     "I Campioni di Sanremo 2027 sono ___. (A. 24 · B. 25)", size=15.5, gap=1)
f.ex("B1", "選択問題", "A", "Lotteriaの券は5ユーロ",
     "Un biglietto della Lotteria costa ___ euro. (A. 5 · B. 50)", size=15.5, gap=1)
f.ex("B1", "選択問題", "A", "«Cambiare l'acqua ai fiori»は1月5日公開",
     "«Cambiare l'acqua ai fiori» esce il ___ gennaio. (A. 5 · B. 13)", size=15.5, gap=1)
f.head("B　DOMANDE GENERALI", 22, OLIVE, 5)
f.ex("A2", "選択問題", "B", "公現祭は1月6日水曜日",
     "L'Epifania è... A. martedì 5 gennaio · B. mercoledì 6 gennaio · C. giovedì 7 gennaio", size=15.5, gap=1)
f.ex("A2", "選択問題", "A", "サンレモ2027は2月16日から20日まで",
     "Sanremo 2027 si tiene... A. dal 16 al 20 febbraio · B. dal 6 al 10 gennaio · C. dal 24 al 28 novembre", size=15.5, gap=1)
f.ex("A2", "選択問題", "A", "従前の価格は過去30日間の最安値",
     "Il prezzo «prima» ai saldi è... A. il più basso degli ultimi 30 giorni · B. il più alto · C. inventato", size=15.5, gap=1)
f.ex("B1", "選択問題", "B", "Juventus–Torinoは1月6日12.30",
     "Il derby Juventus–Torino è... A. il 5 gennaio · B. il 6 gennaio · C. il 10 gennaio", size=15.5, gap=1)
f.ex("B1", "選択問題", "B", "ヴァル・ディ・ファッサの滑降は1月9日土曜日",
     "La discesa libera femminile in Val di Fassa è... A. domenica 10 gennaio · B. sabato 9 gennaio · C. giovedì 7 gennaio", size=15.5, gap=1)
f.ex("B2", "選択問題", "B", "«Il governo propone»はまだ法律ではない",
     "«Il governo propone»... A. è già legge · B. non è ancora legge · C. è un errore", size=15.5, gap=1)
f.ex("B1", "選択問題", "B", "De Martinoは初めてサンレモの司会",
     "Stefano De Martino conduce Sanremo... A. da dieci anni · B. per la prima volta · C. mai", size=15.5, gap=1)
f.ex("B1", "選択問題", "A", "Inter–Juventusは1月10日日曜日",
     "Inter–Juventus si gioca... A. domenica 10 gennaio · B. sabato 9 gennaio · C. mercoledì 6 gennaio", size=15.5, gap=1)
f.head("C　LEGGI E RISPONDI", 22, OLIVE, 5)
f.para("Giulia vive a Urbania: martedì 5 gennaio va in piazza per la Festa della Befana e guarda la vecchina che scende dalla torre. Marco vive a Milano: mercoledì 6 gennaio guarda il Corteo dei Re Magi con i genitori. Giovedì 7 gennaio Giulia torna a scuola, Marco comincia a studiare per un esame all'università. Domenica 10 gennaio i due guardano Inter–Juventus in televisione.", 16.5, lh=1.3, split=False)
f.ex("A2", "選択問題", "B", "Giuliaは塔から降りるベファーナを見る",
     "Chi guarda la Befana che scende dalla torre? A. Marco · B. Giulia · C. i due", size=15.5, gap=1)
f.ex("A2", "選択問題", "A", "Marcoはミラノで東方三博士の行列を見る",
     "Marco, mercoledì 6 gennaio, guarda... A. il Corteo dei Re Magi · B. la regata a Venezia · C. un film", size=15.5, gap=1)
f.ex("A2", "選択問題", "A", "ベファーナは1月6日",
     "La Befana è mercoledì... A. 6 gennaio · B. 5 gennaio · C. 7 gennaio", size=15.5, gap=1)
f.ex("A2", "選択問題", "A", "最良の題は«Una settimana di Epifania»",
     "Il titolo migliore è... A. «Una settimana di Epifania» · B. «La manovra» · C. «Il meteo»", size=15.5, gap=1)
f.head("D　COSTRUISCI LE FRASI", 22, OLIVE, 5)
f.ex("A2", "並べ替えなさい", "Mercoledì è il 6 gennaio.", "曜日が先に来る",
     "mercoledì / è / il 6 gennaio → ___", instr="並べ替えなさい", size=15.5, gap=1)
f.ex("B1", "並べ替えなさい", "Il corteo è mercoledì.", "主語＋動詞＋曜日",
     "il corteo / è / mercoledì → ___", instr="並べ替えなさい", size=15.5, gap=1)
f.ex("B1", "並べ替えなさい", "A che ora è l'estrazione?", "質問は«a che ora»で始まる",
     "a che ora / è / l'estrazione / ? → ___", instr="並べ替えなさい", size=15.5, gap=1)
f.ex("B1", "並べ替えなさい", "I saldi cominciano martedì.", "主語＋動詞＋曜日",
     "i saldi / cominciano / martedì → ___", instr="並べ替えなさい", size=15.5, gap=1)
f.head("E　TROVA L'ERRORE", 22, OLIVE, 5)
f.ex("A2", "誤りを見つけなさい", "Mercoledì", "2027年1月6日は木曜日ではなく水曜日",
     "«L'Epifania è giovedì 6 gennaio.» L'errore è: ___", instr="直しなさい", size=15.5, gap=1)
f.ex("A2", "誤りを見つけなさい", "5 gennaio", "セールは6日ではなく1月5日に始まる",
     "«I saldi cominciano il 6 gennaio.» L'errore è: ___", instr="直しなさい", size=15.5, gap=1)
f.ex("B1", "誤りを見つけなさい", "7 gennaio", "学校再開は6日ではなく1月7日",
     "«Si torna a scuola il 6 gennaio.» L'errore è: ___", instr="直しなさい", size=15.5, gap=1)
f.ex("B2", "誤りを見つけなさい", "25", "サンレモのCampioniは24人ではなく25人",
     "«I Campioni di Sanremo sono 24.» L'errore è: ___", instr="直しなさい", size=15.5, gap=1)
f.head("F　LE PAROLE DELLA SETTIMANA", 22, OLIVE, 5)
f.match_set("B2", "語彙の組み合わせ",
            ["la calza", "il cartellino", "il derby", "l'imponibile"],
            ["同じ都市の2チームの試合",
             "ベファーナのお菓子入りの靴下",
             "税を計算する基礎",
             "価格の小さな札"],
            ["b", "d", "a", "c"],
            ["calza = ベファーナのお菓子 (b)", "cartellino = 価格の札 (d)",
             "derby = 同じ都市 (a)", "imponibile = 税の基礎 (c)"],
            instr="語を組み合わせなさい")
f.head("G　DIALOGO AI SALDI", 22, OLIVE, 5)
f.ex("B1", "選択問題", "A", "taglia = 服のサイズ",
     "— Scusi, avete la ___ M di questo cappotto? (A. taglia · B. calza)", size=15.5, gap=1)
f.ex("B1", "選択問題", "A", "sconto = 価格の値下げ",
     "— Che ___ c'è su questo capo? (A. sconto · B. derby)", size=15.5, gap=1)
f.ex("B1", "選択問題", "B", "quanto costa? = いくらですか？",
     "— Quanto ___ questo cappotto? (A. dorme · B. costa)", size=15.5, gap=1)
f.ex("B1", "選択問題", "A", "pagare con carta = カードで払う",
     "— Pago con ___. (A. carta · B. carbone)", size=15.5, gap=1)
f.ex("B1", "選択問題", "A", "セールは1月5日に始まる",
     "— I saldi cominciano il ___ gennaio. (A. 5 · B. 6)", size=15.5, gap=1)
f.head("H　SCRIVI TU", 22, OLIVE, 5)
MODELO = ("Mercoledì 6 gennaio è l'Epifania, la festa della Befana. "
          "La mattina trovo la calza con i dolci vicino alla finestra: cioccolato, caramelle e un pezzo di carbone di zucchero. "
          "Poi vado in centro con la mia famiglia per guardare il corteo dei Re Magi: ci sono costumi belli e tanta gente. "
          "Il pomeriggio andiamo al cinema a vedere un film nuovo. "
          "La sera guardiamo la Lotteria Italia in televisione, ma il nostro biglietto non vince. "
          "Giovedì si torna a scuola: le feste sono finite, ma gennaio è appena cominciato.")
NWORDS = len(MODELO.split())
f.bridge(f"作文のテーマ（正しい答えは1つではない）。モデル文（{NWORDS}語）は下にある。")
f.ex("B1", "作文", "（自由なテーマ、モデル文は下）", f"Hの枠のモデル文（{NWORDS}語）",
     "«La mia Epifania» Scrivi 80–100 parole: la calza, la piazza, la sera.", instr="書きなさい", size=15.5, gap=1)
f.para("モデル文：" + MODELO, 16, lh=1.3, split=False)
f.end_report()
print("P8 exercises flow ends col", f.ci, "y=", f.y)
if f.y + 10 + 170 + 70 <= 1332:
    image(p, "lettera.jpg", COLX[3], f.y + 10, CW, 170)
    caption(p, COLX[3], f.y + 180, CW, "手紙を書いて読むこと：作文は今週最後の練習です。",
            "写真：Johannes Vermeer — Wikimedia Commons、パブリックドメイン")
    print("P8 lettera image placed at y=", f.y + 10)
else:
    print("  !! P8 LETTERA NOSPACE: flow ends y=", f.y)

p.hline(MX, RIGHT, 1344, OLIVE, 2)
p.text(MX, 1382, "RISPOSTE　答え — ページごと、番号で探しなさい", 25, "sans", True, OLIVE)
p.text(RIGHT, 1382, "各答えに短い解説 · ✓ = 作文課題", 19.5, "sans", False, GREY, anchor="end")
by_page = {}
for e_ in REG:
    by_page.setdefault(e_["page"], []).append(e_)
af = Flow(p, [(COLX[i], CW) for i in range(4)], 1408, 2552, tag="P8-keys")
for pg in sorted(by_page):
    af.para(f"— {pg}ページ —", 14, "sans", True, OLIVE, lh=1.14, gap=2, split=False)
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
