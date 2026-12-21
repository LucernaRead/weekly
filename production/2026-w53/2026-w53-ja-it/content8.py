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
f.ex("B1", "cloze", "A", "il calcio scolastico comincia lunedì 28 dicembre",
     "高校サッカーは、12月28日（___）に開幕します。(A. 月　B. 火)", size=13.8, gap=0)
f.ex("B1", "cloze", "B", "tappe di Hakone annunciate martedì 29 dicembre",
     "区間エントリーは、12月29日（___）です。(A. 月　B. 火)", size=13.8, gap=0)
f.ex("B1", "cloze", "A", "i Record Taishō mercoledì 30 dicembre",
     "レコード大賞は、12月30日（___）です。(A. 水　B. 木)", size=13.8, gap=0)
f.ex("B1", "cloze", "B", "il Kōhaku giovedì 31 dicembre",
     "紅白歌合戦は、12月31日（___）です。(A. 水　B. 木)", size=13.8, gap=0)
f.ex("B1", "cloze", "A", "Capodanno, venerdì 1º gennaio",
     "元日は、1月1日（___）です。(A. 金　B. 土)", size=13.8, gap=0)
f.ex("B1", "cloze", "B", "l’andata di Hakone sabato 2 gennaio",
     "箱根駅伝の往路は、1月2日（___）です。(A. 金　B. 土)", size=13.8, gap=0)
f.ex("B1", "cloze", "A", "il ritorno di Hakone domenica 3 gennaio",
     "箱根駅伝の復路は、1月3日（___）です。(A. 日　B. 月)", size=13.8, gap=0)
f.ex("B1", "cloze", "B", "ripresa del lavoro lunedì 4 gennaio",
     "仕事始めは、1月4日（___）が多いです。(A. 日　B. 月)", size=13.8, gap=0)
f.head("B　一般問題", 21, OLIVE, 5)
f.ex("A2", "scelta multipla", "A", "21 squadre a Hakone",
     "箱根駅伝は何チームですか。 A. 21チーム　B. 37チーム　C. 48チーム", size=13.8, gap=0)
f.ex("B1", "scelta multipla", "B", "le canzoni del Kōhaku annunciate il 18 dicembre",
     "紅白の曲目はいつ発表されましたか。 A. 12月10日　B. 12月18日　C. 12月29日", size=13.8, gap=0)
f.ex("B1", "scelta multipla", "B", "il Kōhaku comincia alle 19.20",
     "紅白の放送は、何時からですか。 A. 17時30分　B. 19時20分　C. 21時", size=13.8, gap=0)
f.ex("A2", "scelta multipla", "A", "la prima alba a Tokyo verso le 6.50",
     "東京の初日の出は何時ごろですか。 A. 6時50分　B. 8時　C. 9時15分", size=13.8, gap=0)
f.ex("B1", "scelta multipla", "B", "budget medio di chi dà: 24.039 yen",
     "お年玉の予算は、平均いくらですか。 A. 5,000円　B. 24,039円　C. 45,000円", size=13.8, gap=0)
f.ex("B1", "scelta multipla", "C", "37 squadre all’ekiden di Capodanno",
     "ニューイヤー駅伝は何チームですか。 A. 21チーム　B. 48チーム　C. 37チーム", size=13.8, gap=0)
f.ex("A2", "scelta multipla", "A", "la campana suona 108 volte",
     "除夜の鐘は、何回撞きますか。 A. 108回　B. 77回　C. 49回", size=13.8, gap=0)
f.ex("B1", "scelta multipla", "B", "2027, anno della Pecora",
     "2027年の干支は何ですか。 A. 午年　B. 未年　C. 申年", size=13.8, gap=0)
f.head("C　読んで答えましょう", 21, OLIVE, 5)
f.para("ユウは中学生です。正月は、楽しいことが多いです。木よう日（31日）には、年越しそばを食べます。金よう日（1日）には、初詣に行きます。土よう日（2日）には、箱根駅伝を見ます。日よう日（3日）には、福袋を買います。", 15, lh=1.3, split=False)
f.ex("A2", "scelta multipla", "C", "giovedì, i soba della vigilia",
     "木よう日に何をする？ A. 初詣に行く　B. 福袋を買う　C. 年越しそばを食べる", size=13.8, gap=0)
f.ex("A2", "scelta multipla", "A", "venerdì, l’hatsumōde",
     "金よう日に何をする？ A. 初詣に行く　B. 箱根駅伝を見る　C. 買い物に行く", size=13.8, gap=0)
f.ex("A2", "scelta multipla", "B", "sabato, l’ekiden di Hakone",
     "土よう日に何をする？ A. 年越しそばを食べる　B. 箱根駅伝を見る　C. 相撲を見る", size=13.8, gap=0)
f.ex("B1", "scelta multipla", "C", "domenica, comprare un fukubukuro",
     "日よう日に何をする？ A. 図書館で読む　B. 東京へ行く　C. 福袋を買う", size=13.8, gap=0)
f.head("D　文を作りましょう", 21, OLIVE, 5)
f.ex("A2", "formare una frase", "私は金よう日に初詣に行きます。", "soggetto + tempo + oggetto + verbo",
     "私は / 金よう日に / 初詣に行きます → ___", instr="Forma una frase", size=13.8, gap=0)
f.ex("A2", "formare una frase", "箱根駅伝の往路は1月2日です。", "soggetto + tempo",
     "箱根駅伝の往路は / 1月2日です → ___", instr="Forma una frase", size=13.8, gap=0)
f.ex("B1", "formare una frase", "紅白は12月31日に放送されます。", "soggetto + tempo + verbo",
     "紅白は / 12月31日に / 放送されます → ___", instr="Forma una frase", size=13.8, gap=0)
f.ex("B1", "formare una frase", "駅伝はチームで走る競技です。", "soggetto + oggetto",
     "駅伝は / チームで走る競技です → ___", instr="Forma una frase", size=13.8, gap=0)
f.head("E　翻訳しましょう", 21, OLIVE, 5)
f.ex("A2", "traduzione", "L’andata dell’ekiden di Hakone si corre il 2 gennaio.", "vedi pag. 1",
     "箱根駅伝の往路は、1月2日に行われます。 → ___", instr="Traduci", size=13.8, gap=0)
f.ex("B1", "traduzione", "A Tokyo la prima alba è verso le 6.50 del 1º gennaio.", "vedi pag. 2",
     "初日の出は、東京で1月1日の朝6時50分ごろです。 → ___", instr="Traduci", size=13.8, gap=0)
f.ex("B1", "traduzione", "Il 2027 è l’anno della Pecora.", "vedi pag. 5",
     "2027年は、未年です。 → ___", instr="Traduci", size=13.8, gap=0)
f.ex("B2", "traduzione", "JTB ha pubblicato il 3 dicembre le previsioni di viaggio di fine anno.", "vedi pag. 6",
     "JTBは12月3日に、年末年始の旅行の予測を発表しました。 → ___", instr="Traduci", size=13.8, gap=0)
f.head("F　今週のことば", 21, OLIVE, 5)
f.match_set("B2", "abbinamento",
            ["たすき", "初詣", "予測", "寄附"],
            ["先の見込み",
             "お金を贈ること",
             "新年に初めて神社や寺へ行くこと",
             "駅伝の布の帯"],
            ["d", "c", "a", "b"],
            ["たすき＝la fascia dell’ekiden d", "初詣＝la prima visita dell’anno c", "予測＝una previsione a", "寄附＝una donazione b"],
            instr="Abbina parola e significato")
f.head("G　初詣に行こう", 21, OLIVE, 5)
f.ex("B1", "cloze", "A", "per andare all’hatsumōde: 「行き」",
     "— 初詣に ___ ませんか。(A. 行き　B. 行って)", size=13.8, gap=0)
f.ex("B1", "cloze", "B", "「何日に行きますか」: forma in -masu",
     "— いいですね。何日に ___ ますか。(A. 行く　B. 行き)", size=13.8, gap=0)
f.ex("B1", "cloze", "B", "tardi ci sarà molta gente",
     "— 1日です。遅いと、とても ___ 。(A. 空きます　B. 混みます)", size=13.8, gap=0)
f.ex("B1", "cloze", "A", "prima alba verso le 6.50",
     "— 初日の出は、6時 ___ 分ごろです。(A. 50　B. 15)", size=13.8, gap=0)
f.ex("B1", "cloze", "A", "prego",
     "— ありがとう。(A. どういたしまして　B. さようなら)", size=13.8, gap=0)
f.head("H　書いてみましょう", 21, OLIVE, 5)
MODELO = ("私の今年の漢字は、「走」です。"
          "31日（木よう日）の夜、家族と紅白を見ました。"
          "1日（金よう日）には、初詣に行きました。"
          "2日（土よう日）には、箱根駅伝を見ました。"
          "選手がたすきをつなぐ姿に、感動しました。"
          "漢字一字で、一年を表すのは楽しいです。"
          "今年は、走ることが多い一年にしたいです。毎朝、少しずつ走ります。")
NCHARS = len(MODELO.replace(" ", ""))
f.bridge(mark_reader(f"Scrittura (nessuna risposta unica); testo modello ({NCHARS} caratteri) sotto."))
f.ex("B1", "scrittura", "(risposta libera, modello sotto)", f"testo modello nella sezione H ({NCHARS} caratteri)",
     "『私の今年の漢字』について、150〜200字で書いてください。自分の今年の漢字を一字選んで、理由を書いてください。", instr="Scrittura", size=13.8, gap=0)
f.para("例： " + MODELO, 14.5, lh=1.3, split=False)
f.end_report()

ix8 = COLX[3]
image(p, "tokyo-tower-illumination.jpg", ix8, 710, CW, 290)
caption(p, ix8, 1000, CW,
        "東京タワーとイルミネーション。正月の東京も、街が光ります。",
        "写真：Syced — CC0（Wikimedia Commons、2024年）")

p.hline(MX, RIGHT, 1264, OLIVE, 2)
p.text(MX, 1302, seg_title("答え　Risposte — in ordine di pagina, cerca il numero"), 25, "sans", True, OLIVE)
p.text(RIGHT, 1302, mark_reader("Una breve spiegazione per risposta　✓ = testo modello"), 19.5, "sans", False, GREY, anchor="end")
by_page = {}
for e_ in REG:
    by_page.setdefault(e_["page"], []).append(e_)
af = Flow(p, [(COLX[i], CW) for i in range(4)], 1328, 2540, tag="P8-keys")
for pg in sorted(by_page):
    af.para(mark_reader(f"— Pagina {pg} —"), 13.3, "sans", True, OLIVE, lh=1.16, gap=2, split=False)
    for e_ in by_page[pg]:
        txt = f"{e_['n']}. {e_['key']} — {e_['note']}"
        if e_["type"] == "scrittura":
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
