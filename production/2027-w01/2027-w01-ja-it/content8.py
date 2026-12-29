# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P8　テストと答え =================
CURPAGE[0] = 8
p = BSPage4()
p.band("テストと答え　Esercizi e risposte", "Lucerna", "第8面　週の大きなテスト + 全ての答え")

f = Flow(p, [(COLX[i], CW) for i in range(4)], 180, 1252, tag="P8-ex")
f.head("A　週のクロニクル", 21, OLIVE, 5)
f.ex("B1", "Testo con spazi", "A", "Primo giorno di lavoro il 4 gen. (lun.)",
     "仕事始めは、1月4日（___）です。(A. 月　B. 火)", size=13.8, gap=0)
f.ex("B1", "Testo con spazi", "B", "Primo mercato il 5 gen. (mar.)",
     "東京都の市場の初市は、1月5日（___）です。(A. 月　B. 火)", size=13.8, gap=0)
f.ex("B1", "Testo con spazi", "A", "Parata dei pompieri di solito il 6 gen. (mer.)",
     "消防の出初式は、1月6日（___）が多いです。(A. 水　B. 木)", size=13.8, gap=0)
f.ex("B1", "Testo con spazi", "B", "Nanakusa il 7 gen. (gio.)",
     "七草は、1月7日（___）です。(A. 水　B. 木)", size=13.8, gap=0)
f.ex("B1", "Testo con spazi", "A", "Harukō: l’8 gen. (ven.) nessuna partita",
     "春高バレーは、1月8日（___）に試合がありません。(A. 金　B. 土)", size=13.8, gap=0)
f.ex("B1", "Testo con spazi", "B", "Yoi-Ebisu il 9 gen. (sab.)",
     "宵戎は、1月9日（___）です。(A. 金　B. 土)", size=13.8, gap=0)
f.ex("B1", "Testo con spazi", "A", "Hon-Ebisu il 10 gen. (dom.)",
     "本戎は、1月10日（___）です。(A. 日　B. 月)", size=13.8, gap=0)
f.ex("B1", "Testo con spazi", "B", "Giorno della maggiore età l’11 gen. (lun.)",
     "成人の日は、1月11日（___）です。(A. 日　B. 月)", size=13.8, gap=0)
f.head("B　一般問題", 21, OLIVE, 5)
f.ex("A2", "Scelta multipla", "A", "Primo giorno di lavoro il 4 gen.",
     "仕事始めはいつですか。 A. 1月4日　B. 1月7日　C. 1月11日", size=13.8, gap=0)
f.ex("B1", "Scelta multipla", "B", "Cerimonia del Daihakkai dalle 8:40",
     "大発会の式典は何時からですか。 A. 8時　B. 8時40分　C. 9時30分", size=13.8, gap=0)
f.ex("B1", "Scelta multipla", "B", "Zuppa Nanakusa la mattina del 7 gen.",
     "七草がゆはいつ食べますか。 A. 1月5日の夜　B. 1月7日の朝　C. 1月11日の朝", size=13.8, gap=0)
f.ex("A2", "Scelta multipla", "A", "Giorno della maggiore età l’11 gen.",
     "成人の日はいつですか。 A. 1月11日　B. 1月10日　C. 1月9日", size=13.8, gap=0)
f.ex("B1", "Scelta multipla", "B", "Harukō: 104 squadre",
     "春高バレーは何チームですか。 A. 51チーム　B. 104チーム　C. 48チーム", size=13.8, gap=0)
f.ex("B1", "Scelta multipla", "C", "Hanazono: 51 squadre",
     "花園は何チームですか。 A. 104チーム　B. 48チーム　C. 51チーム", size=13.8, gap=0)
f.ex("A2", "Scelta multipla", "A", "Esame comune il 16/17 gen.",
     "共通テストはいつですか。 A. 1月16日と17日　B. 1月10日と11日　C. 1月23日と24日", size=13.8, gap=0)
f.ex("B1", "Scelta multipla", "B", "Maggiore età a 18 anni",
     "成年年齢は何歳ですか。 A. 二十歳　B. 18歳　C. 16歳", size=13.8, gap=0)
f.head("C　読んで答えましょう", 21, OLIVE, 5)
f.para("ユウは高校3年生です。月よう日（4日）には、学校で勉強します。木よう日（7日）には、七草がゆを食べます。土よう日（9日）には、春高バレーの準決勝を見ます。日よう日（10日）には、決勝を見ます。", 15, lh=1.3, split=False)
f.ex("A2", "Scelta multipla", "C", "Lunedì: studiare a scuola",
     "月よう日に何をする？ A. 七草がゆを食べる　B. 決勝を見る　C. 学校で勉強する", size=13.8, gap=0)
f.ex("A2", "Scelta multipla", "A", "Giovedì: mangiare la zuppa Nanakusa",
     "木よう日に何をする？ A. 七草がゆを食べる　B. 学校で勉強する　C. 決勝を見る", size=13.8, gap=0)
f.ex("A2", "Scelta multipla", "B", "Sabato: guardare la semifinale Harukō",
     "土よう日に何をする？ A. 七草がゆを食べる　B. 春高バレーの準決勝を見る　C. 仕事を始める", size=13.8, gap=0)
f.ex("B1", "Scelta multipla", "C", "Domenica: guardare la finale",
     "日よう日に何をする？ A. 学校で勉強する　B. 七草がゆを食べる　C. 決勝を見る", size=13.8, gap=0)
f.head("D　文を作りましょう", 21, OLIVE, 5)
f.ex("A2", "Costruzione di frasi", "私は月よう日に仕事を始めます。", "Soggetto + tempo + oggetto + verbo",
     "私は / 月よう日に / 仕事を始めます → ___", instr="Costruzione di frasi", size=13.8, gap=0)
f.ex("A2", "Costruzione di frasi", "成人の日は1月11日です。", "Soggetto + tempo",
     "成人の日は / 1月11日です → ___", instr="Costruzione di frasi", size=13.8, gap=0)
f.ex("B1", "Costruzione di frasi", "七草がゆは1月7日の朝に食べます。", "Soggetto + tempo + verbo",
     "七草がゆは / 1月7日の朝に / 食べます → ___", instr="Costruzione di frasi", size=13.8, gap=0)
f.ex("B1", "Costruzione di frasi", "はたちは二十歳の読み方です。", "Soggetto + predicato",
     "はたちは / 二十歳の読み方です → ___", instr="Costruzione di frasi", size=13.8, gap=0)
f.head("E　翻訳しましょう", 21, OLIVE, 5)
f.ex("A2", "Traduzione", "Lunedì 4 gennaio: primo giorno di lavoro.", "v. pagina 1",
     "1月4日（月よう日）は、仕事始めです。 → ___", instr="Traduzione", size=13.8, gap=0)
f.ex("B1", "Traduzione", "Al mattino zuppa Nanakusa per un anno in salute.", "v. pagina 2",
     "七草がゆを朝に食べて、一年の健康を願います。 → ___", instr="Traduzione", size=13.8, gap=0)
f.ex("B1", "Traduzione", "Giorno della maggiore età: 11 gennaio (lun., festivo).", "v. pagina 3",
     "成人の日は、1月11日（月よう日・祝日）です。 → ___", instr="Traduzione", size=13.8, gap=0)
f.ex("B2", "Traduzione", "Adulti a 18, festeggiati a 20.", "v. pagina 6",
     "十八歳で大人、二十歳で祝う。 → ___", instr="Traduzione", size=13.8, gap=0)
f.head("F　今週のことば", 21, OLIVE, 5)
f.match_set("B2", "Abbinare",
            ["仕事始め", "七草がゆ", "はたち", "成年年齢"],
            ["二十歳の読み方",
             "大人として認められる年齢",
             "新年に初めて仕事をする日",
             "1月7日に食べるおかゆ"],
            ["c", "d", "a", "b"],
            ["仕事始め = primo giorno di lavoro c", "七草がゆ = zuppa del 7 gen. d", "はたち = lettura di «venti» a", "成年年齢 = età della maggiore età b"],
            instr="Formare le coppie")
f.head("G　七草がゆを食べよう", 21, OLIVE, 5)
f.ex("B1", "Testo con spazi", "A", "Invito alla zuppa Nanakusa con 「食べ」",
     "— 七草がゆを ___ ませんか。(A. 食べ　B. 食べて)", size=13.8, gap=0)
f.ex("B1", "Testo con spazi", "B", "«何日に食べますか» con la forma masu",
     "— いいですね。何日に ___ ますか。(A. 食べる　B. 食べ)", size=13.8, gap=0)
f.ex("B1", "Testo con spazi", "B", "La zuppa Nanakusa è delicata",
     "— 7日の朝です。七草がゆは、とても ___ 。(A. 辛いです　B. やさしいです)", size=13.8, gap=0)
f.ex("B1", "Testo con spazi", "A", "Primo giorno di lavoro il 4 gen.",
     "— 仕事始めは、1月 ___ 日です。(A. 4　B. 11)", size=13.8, gap=0)
f.ex("B1", "Testo con spazi", "A", "Prego, di niente",
     "— ありがとう。(A. どういたしまして　B. さようなら)", size=13.8, gap=0)
f.head("H　書いてみましょう", 21, OLIVE, 5)
MODELO = ("私の今年の漢字は、「始」です。"
          "1月4日（月よう日）は、仕事始めの日でした。"
          "朝、新しい計画をノートに書きました。"
          "7日（木よう日）には、七草がゆを食べました。"
          "週末には、二十歳のつどいの写真を見ました。"
          "漢字一字で、一年を表すのは楽しいです。"
          "今年は、新しいことを始める一年にしたいです。毎週、日本語で日記を書きます。")
NCHARS = len(MODELO.replace(" ", ""))
f.bridge(mark_reader(f"Tema scritto (nessuna unica soluzione giusta); modello ({NCHARS} caratteri) sotto."))
f.ex("B1", "Scrittura", "(compito aperto, modello sotto)", f"Modello nella sezione H ({NCHARS} caratteri)",
     "『私の今年の漢字』について、150〜200字で書いてください。自分の今年の漢字を一字選んで、理由を書いてください。", instr="Scrittura", size=13.8, gap=0)
f.para("例： " + MODELO, 14.5, lh=1.3, split=False)
f.end_report()

ix8 = COLX[3]
image(p, "microphone-blue.jpg", ix8, 710, CW, 290)
caption(p, ix8, 1000, CW,
        "マイク。二十歳のつどいでは、挨拶があります。（3面）",
        "写真：Kelly Sikkema — CC0（Wikimedia Commons）")

p.hline(MX, RIGHT, 1264, OLIVE, 2)
p.text(MX, 1302, seg_title("答え　Risposte — in ordine di pagina; cerca il numero"), 25, "sans", True, OLIVE)
p.text(RIGHT, 1302, mark_reader("Ogni esercizio con una breve spiegazione　✓ = esercizio modello"), 19.5, "sans", False, GREY, anchor="end")
by_page = {}
for e_ in REG:
    by_page.setdefault(e_["page"], []).append(e_)
af = Flow(p, [(COLX[i], CW) for i in range(4)], 1328, 2540, tag="P8-keys")
for pg in sorted(by_page):
    af.para(mark_reader(f"— Pagina {pg} —"), 13.3, "sans", True, OLIVE, lh=1.16, gap=2, split=False)
    for e_ in by_page[pg]:
        txt = f"{e_['n']}. {e_['key']} — {e_['note']}"
        if e_["type"] == "Scrittura":
            txt = f"{e_['n']}. ✓ {e_['note']}"
        af.para(seg_key(txt, e_["type"]), 13.3, lh=1.16, gap=0.5, split=False)
af.end_report()
p.foot(8)
p.save(f"{OUT}/p8-tesuto.svg")
print("P8 saved, TOTAL exercises:", len(REG))
from collections import Counter
print("by level", dict(Counter(e["level"] for e in REG)))
print("by page", dict(sorted(Counter(e["page"] for e in REG).items())))
print("by type", dict(Counter(e["type"] for e in REG)))
print("model chars:", NCHARS)
