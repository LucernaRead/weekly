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
f.ex("B1", "cloze", "A", "Il kanji dell’anno è annunciato il 14 dicembre (lunedì)",
     "今年の漢字の発表は、12月14日（___）です。(A. 月　B. 火)", size=13.8, gap=0)
f.ex("B1", "cloze", "B", "Recuperi della 16ª giornata di J1: 16 dicembre (mercoledì)",
     "J1第16節の延期分は、12月16日（___）です。(A. 火　B. 水)", size=13.8, gap=0)
f.ex("B1", "cloze", "A", "Riunione della Banca del Giappone: giovedì 17 dicembre",
     "日銀の決定会合は、12月17日（___）に始まります。(A. 木　B. 金)", size=13.8, gap=0)
f.ex("B1", "cloze", "B", "Decisione della Banca del Giappone: venerdì 18 dicembre",
     "日銀の決定の結果は、12月18日（___）に分かります。(A. 木　B. 金)", size=13.8, gap=0)
f.ex("B1", "cloze", "A", "La 20ª giornata di J1 è il 19 dicembre (sabato)",
     "J1第20節は、12月19日（___）です。(A. 土　B. 日)", size=13.8, gap=0)
f.ex("B1", "cloze", "B", "Finale M-1 ed ekiden: domenica 20 dicembre",
     "M-1の決勝と高校駅伝は、12月20日（___）です。(A. 土　B. 日)", size=13.8, gap=0)
f.ex("B1", "cloze", "A", "Quarti di Coppa dell’Imperatore: 23 dicembre (mercoledì)",
     "天皇杯の準々決勝は、12月23日（___）です。(A. 水　B. 木)", size=13.8, gap=0)
f.ex("B1", "cloze", "B", "Campionati di pattinaggio: 24 dicembre (giovedì)",
     "全日本フィギュアは、12月24日（___）に開幕します。(A. 水　B. 木)", size=13.8, gap=0)
f.head("B　一般問題", 21, OLIVE, 5)
f.ex("A2", "scelta multipla", "A", "VIVANT: 5,8 miliardi di yen in 3 giorni",
     "『VIVANT』の公開3日間の興収はいくらですか。 A. 58億円　B. 19億円　C. 193.6億円", size=13.8, gap=0)
f.ex("B1", "scelta multipla", "B", "Il picco delle Geminidi è intorno alle 23:00",
     "ふたご座流星群の極大は、何時ごろですか。 A. 18時ごろ　B. 23時ごろ　C. 7時ごろ", size=13.8, gap=0)
f.ex("B1", "scelta multipla", "B", "Il Kōhaku inizia alle 19:20",
     "紅白の放送は、何時からですか。 A. 18時30分　B. 19時20分　C. 21時", size=13.8, gap=0)
f.ex("A2", "scelta multipla", "A", "Un biglietto del jackpot di fine anno costa 300 yen",
     "年末ジャンボは、1枚いくらですか。 A. 300円　B. 85円　C. 2160円", size=13.8, gap=0)
f.ex("B1", "scelta multipla", "B", "La Cina: quarto titolo consecutivo a squadre miste",
     "卓球の混合団体で、中国は何連覇ですか。 A. 2連覇　B. 4連覇　C. 3連覇", size=13.8, gap=0)
f.ex("B1", "scelta multipla", "C", "Il premio per il vincitore dell’M-1 è di 10 milioni di yen",
     "M-1の優勝賞金は、いくらですか。 A. 100万円　B. 1億円　C. 1000万円", size=13.8, gap=0)
f.ex("A2", "scelta multipla", "A", "Dopo il rialzo il tasso di riferimento è circa l’1,5%",
     "日銀の利上げ後の政策金利は、何％程度ですか。 A. 1.5％　B. 1.25％　C. 2.5％", size=13.8, gap=0)
f.ex("B1", "scelta multipla", "B", "Il film live action di Mashle: protagonista Mackenyu Maeda",
     "マッシュルの実写映画の主演は、だれですか。 A. 堺雅人　B. 前田真剣佑　C. 福田雄一", size=13.8, gap=0)
f.head("C　読んで答えましょう", 21, OLIVE, 5)
f.para("ユウは中学生です。12月のはじめの2週間は、楽しいことが多いです。月よう日（14日）には、家族とふたご座流星群を見ます。木よう日（17日）には、日銀のニュースを見ます。土よう日（19日）には、J1の試合を見ます。日よう日（20日）には、M-1の決勝を見ます。", 15, lh=1.3, split=False)
f.ex("A2", "scelta multipla", "C", "Guarda le Geminidi con la famiglia lunedì",
     "月よう日に何をする？ A. 映画を見る　B. 学校へ行く　C. 家族とふたご座流星群を見る", size=13.8, gap=0)
f.ex("A2", "scelta multipla", "A", "Segui le notizie della Banca del Giappone giovedì",
     "木よう日に何をする？ A. 日銀のニュースを見る　B. M-1の決勝を見る　C. 買い物に行く", size=13.8, gap=0)
f.ex("A2", "scelta multipla", "B", "Guarda una partita di J1 sabato",
     "土よう日に何をする？ A. 紅白を見る　B. J1の試合を見る　C. 相撲を見る", size=13.8, gap=0)
f.ex("B1", "scelta multipla", "C", "Guarda la finale dell’M-1 domenica",
     "日よう日に何をする？ A. 図書館で読む　B. 東京へ行く　C. M-1の決勝を見る", size=13.8, gap=0)
f.head("D　文を作りましょう", 21, OLIVE, 5)
f.ex("A2", "formare una frase", "私は月よう日にふたご座流星群を見ます。", "Soggetto + tempo + oggetto + verbo",
     "私は / 月よう日に / ふたご座流星群を見ます → ___", instr="Forma una frase", size=13.8, gap=0)
f.ex("A2", "formare una frase", "M-1の決勝は12月20日です。", "Soggetto + tempo",
     "M-1の決勝は / 12月20日です → ___", instr="Forma una frase", size=13.8, gap=0)
f.ex("B1", "formare una frase", "高校駅伝は12月20日に京都で行われます。", "Soggetto + tempo + luogo + verbo",
     "高校駅伝は / 12月20日に / 京都で行われます → ___", instr="Forma una frase", size=13.8, gap=0)
f.ex("B1", "formare una frase", "日銀は12月17日と18日に会合を開きます。", "Soggetto + tempo + oggetto + verbo",
     "日銀は / 12月17日と18日に / 会合を開きます → ___", instr="Forma una frase", size=13.8, gap=0)
f.head("E　翻訳しましょう", 21, OLIVE, 5)
f.ex("A2", "traduzione", "VIVANT ha incassato oltre 5,8 miliardi di yen in 3 giorni.", "Vedi pag. 1",
     "『VIVANT』は、公開3日で58億円を超えました。 → ___", instr="Traduci", size=13.8, gap=0)
f.ex("B1", "traduzione", "Il kanji dell’anno è annunciato il 14 dicembre.", "Vedi pag. 3",
     "今年の漢字は、12月14日に発表されます。 → ___", instr="Traduci", size=13.8, gap=0)
f.ex("B1", "traduzione", "L’ekiden delle superiori si corre a Kyoto il 20 dicembre.", "Vedi pag. 4",
     "高校駅伝は、12月20日に京都で行われます。 → ___", instr="Traduci", size=13.8, gap=0)
f.ex("B2", "traduzione", "La Banca del Giappone si riunisce il 17 e 18 dicembre.", "Vedi pag. 7",
     "日銀は、12月17日と18日に会合を開きます。 → ___", instr="Traduci", size=13.8, gap=0)
f.head("F　今週のことば", 21, OLIVE, 5)
f.match_set("B2", "abbinamento",
            ["流星群", "利上げ", "興行収入", "敗者復活"],
            ["金利を上げること",
             "映画のチケットの売り上げ",
             "たくさんの流星が流れること",
             "敗けた人がもう一度挑戦すること"],
            ["c", "a", "b", "d"],
            ["流星群 = tante meteore che attraversano il cielo c", "利上げ = alzare i tassi a", "興行収入 = gli incassi al botteghino b", "敗者復活 = la seconda possibilità per chi ha perso d"],
            instr="Abbina parola e significato")
f.head("G　流星群を見に行こう", 21, OLIVE, 5)
f.ex("B1", "cloze", "A", "Per andare a vedere le stelle cadenti si usa «見に行く»",
     "— 今夜、流星群を ___ に行きませんか。(A. 見　B. 見て)", size=13.8, gap=0)
f.ex("B1", "cloze", "B", "In «何時に始まりますか» si usa la forma in ます",
     "— いいですね。何時に ___ ますか。(A. 始まる　B. 始まり)", size=13.8, gap=0)
f.ex("B1", "cloze", "B", "La notte del 14 non c’è chiaro di luna",
     "— 23時ごろが、ピークです。月明かりは ___ 。(A. あります　B. ありません)", size=13.8, gap=0)
f.ex("B1", "cloze", "A", "In «空を見上げましょう» si usa la forma in ます",
     "— 暗い場所で、空を ___ ましょう。(A. 見上げ　B. 見上げて)", size=13.8, gap=0)
f.ex("B1", "cloze", "A", "Prego",
     "— 楽しみです。ありがとう。(A. どういたしまして　B. さようなら)", size=13.8, gap=0)
f.head("H　書いてみましょう", 21, OLIVE, 5)
MODELO = ("私の今年の漢字は、「星」です。"
          "14日（月よう日）の夜、家族とふたご座流星群を見ます。"
          "60個の流星が見えるかもしれません。"
          "17日（木よう日）には、日銀のニュースを見ます。"
          "19日（土よう日）には、J1の試合を見ます。"
          "20日（日よう日）には、M-1の決勝を見ます。"
          "漢字一字で、一年を表すのは楽しいです。"
          "今年は、楽しいことが多い一年でした。")
NCHARS = len(MODELO.replace(" ", ""))
f.bridge(f"Esercizio di scrittura (senza un’unica risposta giusta); il testo modello ({NCHARS} caratteri) è sotto.")
f.ex("B1", "scrittura", "(esercizio aperto — testo modello sotto)", f"Testo modello nella sezione H di questa pagina ({NCHARS} caratteri)",
     "『私の今年の漢字』について、150〜200字で書いてください。自分の今年の漢字を一字選んで、理由を書いてください。", instr="Scrittura", size=13.8, gap=0)
f.para("例： " + MODELO, 14.5, lh=1.3, split=False)
f.end_report()

# ---- tokyo tower image (col 3 slack below the exercises) ----
ix8 = COLX[3]
image(p, "tokyo-tower-illumination.jpg", ix8, 710, CW, 290)
caption(p, ix8, 1000, CW,
        "東京タワーとクリスマスのイルミネーション。12月は、街が光ります。",
        "写真：Syced — CC0（Wikimedia Commons、2024年）")

# ================= 答え =================
p.hline(MX, RIGHT, 1264, OLIVE, 2)
p.text(MX, 1302, "答え　Risposte — raggruppate per pagina; trova il tuo numero", 25, "sans", True, OLIVE)
p.text(RIGHT, 1302, "Una breve nota in italiano con ogni risposta　✓ = l’esercizio con testo modello", 19.5, "sans", False, GREY, anchor="end")
by_page = {}
for e_ in REG:
    by_page.setdefault(e_["page"], []).append(e_)
af = Flow(p, [(COLX[i], CW) for i in range(4)], 1328, 2540, tag="P8-keys")
for pg in sorted(by_page):
    af.para(f"— Pagina {pg} —", 13.3, "sans", True, OLIVE, lh=1.16, gap=2, split=False)
    for e_ in by_page[pg]:
        txt = f"{e_['n']}. {e_['key']} — {e_['note']}"
        if e_["type"] == "scrittura":
            txt = f"{e_['n']}. ✓ {e_['note']}"
        af.para(txt, 13.3, lh=1.16, gap=0.5, split=False)
af.end_report()
p.foot(8)
p.save(f"{OUT}/p8-tesuto.svg")
print("P8 saved, TOTAL exercises:", len(REG))
from collections import Counter
print("by level", dict(Counter(e["level"] for e in REG)))
print("by page", dict(sorted(Counter(e["page"] for e in REG).items())))
print("by type", dict(Counter(e["type"] for e in REG)))
print("model chars:", NCHARS)
