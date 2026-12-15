# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P8　テストと答え =================
CURPAGE[0] = 8
p = BSPage4()
p.band("テストと答え　Test y respuestas", "Lucerna", "第8面　週の大きなテスト + 全ての答え")

f = Flow(p, [(COLX[i], CW) for i in range(4)], 180, 1252, tag="P8-ex")
f.head("A　週のクロニクル", 21, OLIVE, 5)
f.ex("B1", "cloze", "A", "Final del M-1 y ekiden escolar: domingo 20 de diciembre",
     "M-1の決勝と高校駅伝は、12月20日（___）です。(A. 日　B. 土)", size=13.8, gap=0)
f.ex("B1", "cloze", "B", "Solsticio: martes 22 de diciembre",
     "冬至は、12月22日（___）です。(A. 月　B. 火)", size=13.8, gap=0)
f.ex("B1", "cloze", "A", "Cuartos de la Copa del Emperador: miércoles 23 de diciembre",
     "天皇杯の準々決勝は、12月23日（___）です。(A. 水　B. 木)", size=13.8, gap=0)
f.ex("B1", "cloze", "B", "El nacional de patinaje abre el jueves 24 de diciembre",
     "全日本フィギュアは、12月24日（___）に開幕します。(A. 水　B. 木)", size=13.8, gap=0)
f.ex("B1", "cloze", "A", "Navidad: viernes 25 de diciembre",
     "クリスマスは、12月25日（___）です。(A. 金　B. 土)", size=13.8, gap=0)
f.ex("B1", "cloze", "B", "Libre femenino: sábado 26 de diciembre",
     "女子のフリーは、12月26日（___）です。(A. 金　B. 土)", size=13.8, gap=0)
f.ex("B1", "cloze", "A", "Libre masculino: domingo 27 de diciembre",
     "男子のフリーは、12月27日（___）です。(A. 日　B. 月)", size=13.8, gap=0)
f.ex("B1", "cloze", "B", "Kōhaku: jueves 31 de diciembre",
     "紅白歌合戦は、12月31日（___）です。(A. 水　B. 木)", size=13.8, gap=0)
f.head("B　一般問題", 21, OLIVE, 5)
f.ex("A2", "opción múltiple", "A", "12,663 dúos inscritos en el M-1",
     "M-1のエントリーは何組ですか。 A. 12,663組　B. 10組　C. 58組", size=13.8, gap=0)
f.ex("B1", "opción múltiple", "B", "「嵐」: 45,473 votos",
     "「嵐」は何票でしたか。 A. 17,076票　B. 45,473票　C. 11,606票", size=13.8, gap=0)
f.ex("B1", "opción múltiple", "B", "El Kōhaku empieza a las 19:20",
     "紅白の放送は、何時からですか。 A. 18時30分　B. 19時20分　C. 21時", size=13.8, gap=0)
f.ex("A2", "opción múltiple", "A", "Postal de Año Nuevo: 85 yenes",
     "年賀状は、1枚いくらですか。 A. 85円　B. 300円　C. 2160円", size=13.8, gap=0)
f.ex("B1", "opción múltiple", "B", "Más de 30 millones de pegatinas Bondoro vendidas",
     "ボンドロシールは、何枚売れましたか。 A. 300万枚　B. 3,000万枚を超えました　C. 30万枚", size=13.8, gap=0)
f.ex("B1", "opción múltiple", "C", "Premio del M-1: 10 millones de yenes",
     "M-1の優勝賞金は、いくらですか。 A. 100万円　B. 1億円　C. 1,000万円", size=13.8, gap=0)
f.ex("A2", "opción múltiple", "A", "En diciembre suben 167 artículos",
     "12月の値上げは、何品目ですか。 A. 167品目　B. 217品目　C. 195品目", size=13.8, gap=0)
f.ex("B1", "opción múltiple", "B", "«Rikuryū» es el apodo de la pareja de patinaje",
     "「りくりゅう」は、だれの愛称ですか。 A. 歌手の2人　B. フィギュアスケートのペアの2人　C. 漫才の2人", size=13.8, gap=0)
f.head("C　読んで答えましょう", 21, OLIVE, 5)
f.para("ユウは中学生です。年末は、楽しいことが多いです。火よう日（22日）には、ゆず湯に入ります。木よう日（24日）には、スーパームーンを見ます。金よう日（25日）には、クリスマスケーキを食べます。日よう日（27日）には、年賀状を出します。", 15, lh=1.3, split=False)
f.ex("A2", "opción múltiple", "C", "Martes: baño de yuzu",
     "火よう日に何をする？ A. 映画を見る　B. 学校へ行く　C. ゆず湯に入る", size=13.8, gap=0)
f.ex("A2", "opción múltiple", "A", "Jueves: ver la superluna",
     "木よう日に何をする？ A. スーパームーンを見る　B. M-1の決勝を見る　C. 買い物に行く", size=13.8, gap=0)
f.ex("A2", "opción múltiple", "B", "Viernes: pastel de Navidad",
     "金よう日に何をする？ A. 紅白を見る　B. クリスマスケーキを食べる　C. 相撲を見る", size=13.8, gap=0)
f.ex("B1", "opción múltiple", "C", "Domingo: enviar las tarjetas de Año Nuevo",
     "日よう日に何をする？ A. 図書館で読む　B. 東京へ行く　C. 年賀状を出す", size=13.8, gap=0)
f.head("D　文を作りましょう", 21, OLIVE, 5)
f.ex("A2", "construye una frase", "私は火よう日にゆず湯に入ります。", "sujeto + tiempo + objeto + verbo",
     "私は / 火よう日に / ゆず湯に入ります → ___", instr="construye una frase", size=13.8, gap=0)
f.ex("A2", "construye una frase", "M-1の決勝は12月20日です。", "sujeto + tiempo",
     "M-1の決勝は / 12月20日です → ___", instr="construye una frase", size=13.8, gap=0)
f.ex("B1", "construye una frase", "全日本フィギュアは12月24日に始まります。", "sujeto + tiempo + verbo",
     "全日本フィギュアは / 12月24日に / 始まります → ___", instr="construye una frase", size=13.8, gap=0)
f.ex("B1", "construye una frase", "漫才は2人で笑わせる芸です。", "sujeto + objeto",
     "漫才は / 2人で笑わせる芸です → ___", instr="construye una frase", size=13.8, gap=0)
f.head("E　翻訳しましょう", 21, OLIVE, 5)
f.ex("A2", "Traduce", "El kanji de este año es 「嵐」.", "Véase la página 1",
     "今年の漢字は「嵐」です。 → ___", instr="Traduce", size=13.8, gap=0)
f.ex("B1", "Traduce", "El 22 de diciembre es el solsticio de invierno.", "Véase la página 2",
     "12月22日は冬至です。 → ___", instr="Traduce", size=13.8, gap=0)
f.ex("B1", "Traduce", "Las pegatinas Bondoro son populares entre los jóvenes.", "Véase la página 5",
     "ボンドロシールは、若者に人気です。 → ___", instr="Traduce", size=13.8, gap=0)
f.ex("B2", "Traduce", "En diciembre, 167 artículos suben de precio.", "Véase la página 6",
     "12月の値上げは、167品目です。 → ___", instr="Traduce", size=13.8, gap=0)
f.head("F　今週のことば", 21, OLIVE, 5)
f.match_set("B2", "relacionar",
            ["敗者復活", "冬至", "値上げ", "締め切り"],
            ["値段が上がること",
             "最後の期限",
             "一年で昼がいちばん短い日",
             "敗けた人がもう一度挑戦すること"],
            ["d", "c", "a", "b"],
            ["敗者復活 = quien perdió vuelve a intentarlo d", "冬至 = el día más corto del año c", "値上げ = subida de precios a", "締め切り = fecha límite b"],
            instr="relacionar")
f.head("G　年賀状を出そう", 21, OLIVE, 5)
f.ex("B1", "cloze", "A", "Ir a enviar tarjetas: 「出しに行く」",
     "— 年賀状を ___ に行きませんか。(A. 出し　B. 出して)", size=13.8, gap=0)
f.ex("B1", "cloze", "B", "「何日までに出しますか」 usa la forma ます",
     "— いいですね。何日までに ___ ますか。(A. 出す　B. 出し)", size=13.8, gap=0)
f.ex("B1", "cloze", "B", "Si se envía tarde, no llega para Año Nuevo",
     "— 27日までです。遅いと、元日に ___ 。(A. 届きます　B. 届きません)", size=13.8, gap=0)
f.ex("B1", "cloze", "A", "Postal de Año Nuevo: 85 yenes",
     "— はがきは、1枚 ___ 円です。(A. 85　B. 300)", size=13.8, gap=0)
f.ex("B1", "cloze", "A", "De nada",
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
f.bridge(mark_reader(f"Redacción (sin respuesta única); texto modelo ({NCHARS} caracteres) abajo."))
f.ex("B1", "Redacción", "(pregunta abierta; texto modelo abajo)", f"Texto modelo en la sección H de esta página ({NCHARS} caracteres)",
     "『私の今年の漢字』について、150〜200字で書いてください。自分の今年の漢字を一字選んで、理由を書いてください。", instr="Redacción", size=13.8, gap=0)
f.para("例： " + MODELO, 14.5, lh=1.3, split=False)
f.end_report()

ix8 = COLX[3]
image(p, "tokyo-tower-illumination.jpg", ix8, 710, CW, 290)
caption(p, ix8, 1000, CW,
        "東京タワーとイルミネーション。クリスマスも、街が光ります。",
        "写真：Syced — CC0（Wikimedia Commons、2024年）")

p.hline(MX, RIGHT, 1264, OLIVE, 2)
p.text(MX, 1302, seg_title("答え　Respuestas, agrupadas por página; busca tu número"), 25, "sans", True, OLIVE)
p.text(RIGHT, 1302, mark_reader("Una nota breve en español por pregunta. ✓ = texto modelo."), 19.5, "sans", False, GREY, anchor="end")
by_page = {}
for e_ in REG:
    by_page.setdefault(e_["page"], []).append(e_)
af = Flow(p, [(COLX[i], CW) for i in range(4)], 1328, 2540, tag="P8-keys")
for pg in sorted(by_page):
    af.para(mark_reader(f"— Página {pg} —"), 13.3, "sans", True, OLIVE, lh=1.16, gap=2, split=False)
    for e_ in by_page[pg]:
        txt = f"{e_['n']}. {e_['key']} — {e_['note']}"
        if e_["type"] == "Redacción":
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
