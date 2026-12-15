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
f.ex("B1", "cloze", "A", "Finale M-1 ed ekiden: domenica 20 dicembre",
     "M-1の決勝と高校駅伝は、12月20日（___）です。(A. 日　B. 土)", size=13.8, gap=0)
f.ex("B1", "cloze", "B", "Solstizio: martedì 22 dicembre",
     "冬至は、12月22日（___）です。(A. 月　B. 火)", size=13.8, gap=0)
f.ex("B1", "cloze", "A", "Quarti di Coppa dell’Imperatore: mercoledì 23 dicembre",
     "天皇杯の準々決勝は、12月23日（___）です。(A. 水　B. 木)", size=13.8, gap=0)
f.ex("B1", "cloze", "B", "Nazionali al via giovedì 24 dicembre",
     "全日本フィギュアは、12月24日（___）に開幕します。(A. 水　B. 木)", size=13.8, gap=0)
f.ex("B1", "cloze", "A", "Natale: venerdì 25 dicembre",
     "クリスマスは、12月25日（___）です。(A. 金　B. 土)", size=13.8, gap=0)
f.ex("B1", "cloze", "B", "Libero femminile: sabato 26 dicembre",
     "女子のフリーは、12月26日（___）です。(A. 金　B. 土)", size=13.8, gap=0)
f.ex("B1", "cloze", "A", "Libero maschile: domenica 27 dicembre",
     "男子のフリーは、12月27日（___）です。(A. 日　B. 月)", size=13.8, gap=0)
f.ex("B1", "cloze", "B", "Kōhaku: giovedì 31 dicembre",
     "紅白歌合戦は、12月31日（___）です。(A. 水　B. 木)", size=13.8, gap=0)
f.head("B　一般問題", 21, OLIVE, 5)
f.ex("A2", "scelta multipla", "A", "Iscritti M-1: 12.663",
     "M-1のエントリーは何組ですか。 A. 12,663組　B. 10組　C. 58組", size=13.8, gap=0)
f.ex("B1", "scelta multipla", "B", "「嵐」: 45.473 voti",
     "「嵐」は何票でしたか。 A. 17,076票　B. 45,473票　C. 11,606票", size=13.8, gap=0)
f.ex("B1", "scelta multipla", "B", "Kōhaku inizia alle 19:20",
     "紅白の放送は、何時からですか。 A. 18時30分　B. 19時20分　C. 21時", size=13.8, gap=0)
f.ex("A2", "scelta multipla", "A", "Cartolina di Capodanno: 85 yen",
     "年賀状は、1枚いくらですか。 A. 85円　B. 300円　C. 2160円", size=13.8, gap=0)
f.ex("B1", "scelta multipla", "B", "Bondoro: oltre 30 milioni venduti",
     "ボンドロシールは、何枚売れましたか。 A. 300万枚　B. 3,000万枚を超えました　C. 30万枚", size=13.8, gap=0)
f.ex("B1", "scelta multipla", "C", "Premio M-1: 10 milioni di yen",
     "M-1の優勝賞金は、いくらですか。 A. 100万円　B. 1億円　C. 1,000万円", size=13.8, gap=0)
f.ex("A2", "scelta multipla", "A", "167 rincari a dicembre",
     "12月の値上げは、何品目ですか。 A. 167品目　B. 217品目　C. 195品目", size=13.8, gap=0)
f.ex("B1", "scelta multipla", "B", "Rikuryu: soprannome della coppia di pattinaggio",
     "「りくりゅう」は、だれの愛称ですか。 A. 歌手の2人　B. フィギュアスケートのペアの2人　C. 漫才の2人", size=13.8, gap=0)
f.head("C　読んで答えましょう", 21, OLIVE, 5)
f.para("ユウは中学生です。年末は、楽しいことが多いです。火よう日（22日）には、ゆず湯に入ります。木よう日（24日）には、スーパームーンを見ます。金よう日（25日）には、クリスマスケーキを食べます。日よう日（27日）には、年賀状を出します。", 15, lh=1.3, split=False)
f.ex("A2", "scelta multipla", "C", "Martedì: bagno allo yuzu",
     "火よう日に何をする？ A. 映画を見る　B. 学校へ行く　C. ゆず湯に入る", size=13.8, gap=0)
f.ex("A2", "scelta multipla", "A", "Giovedì: la superluna",
     "木よう日に何をする？ A. スーパームーンを見る　B. M-1の決勝を見る　C. 買い物に行く", size=13.8, gap=0)
f.ex("A2", "scelta multipla", "B", "Venerdì: torta di Natale",
     "金よう日に何をする？ A. 紅白を見る　B. クリスマスケーキを食べる　C. 相撲を見る", size=13.8, gap=0)
f.ex("B1", "scelta multipla", "C", "Domenica: spedisci le cartoline",
     "日よう日に何をする？ A. 図書館で読む　B. 東京へ行く　C. 年賀状を出す", size=13.8, gap=0)
f.head("D　文を作りましょう", 21, OLIVE, 5)
f.ex("A2", "formare una frase", "私は火よう日にゆず湯に入ります。", "Soggetto + tempo + luogo + verbo",
     "私は / 火よう日に / ゆず湯に入ります → ___", instr="Forma una frase", size=13.8, gap=0)
f.ex("A2", "formare una frase", "M-1の決勝は12月20日です。", "Tema は + data + です",
     "M-1の決勝は / 12月20日です → ___", instr="Forma una frase", size=13.8, gap=0)
f.ex("B1", "formare una frase", "全日本フィギュアは12月24日に始まります。", "Soggetto + tempo + verbo",
     "全日本フィギュアは / 12月24日に / 始まります → ___", instr="Forma una frase", size=13.8, gap=0)
f.ex("B1", "formare una frase", "漫才は2人で笑わせる芸です。", "Tema は + nome + です",
     "漫才は / 2人で笑わせる芸です → ___", instr="Forma una frase", size=13.8, gap=0)
f.head("E　翻訳しましょう", 21, OLIVE, 5)
f.ex("A2", "traduzione", "Il kanji dell’anno è 「嵐」.", "Vedi pag. 1",
     "今年の漢字は「嵐」です。 → ___", instr="Traduci", size=13.8, gap=0)
f.ex("B1", "traduzione", "Il 22 dicembre è il solstizio d’inverno.", "Vedi pag. 2",
     "12月22日は冬至です。 → ___", instr="Traduci", size=13.8, gap=0)
f.ex("B1", "traduzione", "Gli adesivi Bondoro piacciono ai giovani.", "Vedi pag. 5",
     "ボンドロシールは、若者に人気です。 → ___", instr="Traduci", size=13.8, gap=0)
f.ex("B2", "traduzione", "A dicembre, 167 rincari.", "Vedi pag. 6",
     "12月の値上げは、167品目です。 → ___", instr="Traduci", size=13.8, gap=0)
f.head("F　今週のことば", 21, OLIVE, 5)
f.match_set("B2", "abbinamento",
            ["敗者復活", "冬至", "値上げ", "締め切り"],
            ["値段が上がること",
             "最後の期限",
             "一年で昼がいちばん短い日",
             "敗けた人がもう一度挑戦すること"],
            ["d", "c", "a", "b"],
            ["敗者復活 = i perdenti riprovano d", "冬至 = giorno più corto dell’anno c", "値上げ = aumenti di prezzo a", "締め切り = la scadenza finale b"],
            instr="Abbina parola e significato")
f.head("G　年賀状を出そう", 21, OLIVE, 5)
f.ex("B1", "cloze", "A", "Andare a spedire: 出しに行く",
     "— 年賀状を ___ に行きませんか。(A. 出し　B. 出して)", size=13.8, gap=0)
f.ex("B1", "cloze", "B", "Usa la radice in ます: 出しますか",
     "— いいですね。何日までに ___ ますか。(A. 出す　B. 出し)", size=13.8, gap=0)
f.ex("B1", "cloze", "B", "Se spedisci tardi, non arriva per Capodanno",
     "— 27日までです。遅いと、元日に ___ 。(A. 届きます　B. 届きません)", size=13.8, gap=0)
f.ex("B1", "cloze", "A", "Cartolina di Capodanno: 85 yen",
     "— はがきは、1枚 ___ 円です。(A. 85　B. 300)", size=13.8, gap=0)
f.ex("B1", "cloze", "A", "Prego",
     "— ありがとう。(A. どういたしまして　B. さようなら)", size=13.8, gap=0)
f.head("H　書いてみましょう", 21, OLIVE, 5)
MODELO = ("私の今年の漢字は、「笑」です。"
          "20日（日よう日）の夜、家族とM-1の決勝を見ました。"
          "22日（火よう日）には、ゆず湯に入りました。"
          "24日（木よう日）には、スーパームーンを見ました。"
          "25日（金よう日）には、クリスマスケーキを食べました。"
          "漢字一字で、一年を表すのは楽しいです。"
          "今年は、笑うことが多い一年でした。")
NCHARS = len(MODELO.replace(" ", ""))
f.bridge(mark_reader(f"Scrittura (nessuna risposta unica); testo modello ({NCHARS} caratteri) sotto."))
f.ex("B1", "scrittura", "(prova aperta — testo modello sotto)", f"Testo modello nella sezione H ({NCHARS} caratteri)",
     "『私の今年の漢字』について、150〜200字で書いてください。自分の今年の漢字を一字選んで、理由を書いてください。", instr="Scrittura", size=13.8, gap=0)
f.para("例： " + MODELO, 14.5, lh=1.3, split=False)
f.end_report()

ix8 = COLX[3]
image(p, "tokyo-tower-illumination.jpg", ix8, 710, CW, 290)
caption(p, ix8, 1000, CW,
        "東京タワーとイルミネーション。クリスマスも、街が光ります。",
        "写真：Syced — CC0（Wikimedia Commons、2024年）")

p.hline(MX, RIGHT, 1264, OLIVE, 2)
p.text(MX, 1302, seg_title("答え　Risposte — per pagina; cerca il numero"), 25, "sans", True, OLIVE)
p.text(RIGHT, 1302, mark_reader("Una breve nota in italiano per ogni domanda. ✓ = testo modello."), 19.5, "sans", False, GREY, anchor="end")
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
