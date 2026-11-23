# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P8　テストと答え =================
CURPAGE[0] = 8
p = BSPage4()
p.band("テストと答え　Ejercicios y respuestas", "Lucerna", "第8面　週の大きなテスト + 全ての答え")

f = Flow(p, [(COLX[i], CW) for i in range(4)], 180, 1252, tag="P8-ex")
f.head("A　週のクロニクル", 21, OLIVE, 5)
f.ex("B1", "cloze", "A", "Hojas de otoño en Tokio desde el 30 de noviembre (lun)",
     "紅葉の見頃は、東京では11月30日（___）です。(A. 月　B. 日)", size=13.8, gap=0)
f.ex("B1", "cloze", "A", "Palabras de moda el 1 de diciembre (mar)",
     "流行語の発表は、12月1日（___）です。(A. 火　B. 水)", size=13.8, gap=0)
f.ex("B1", "cloze", "A", "FNS Kayōsai el 2 de diciembre (mié)",
     "FNS歌謡祭は、12月2日（___）です。(A. 水　B. 木)", size=13.8, gap=0)
f.ex("B1", "cloze", "A", "Semifinal del M-1 el 3 de diciembre (jue)",
     "M-1の準決勝は、12月3日（___）です。(A. 木　B. 金)", size=13.8, gap=0)
f.ex("B1", "cloze", "A", "J1, jornada 18: 5 de diciembre (sáb)",
     "J1の第18節の5日は、12月5日（___）です。(A. 土　B. 日)", size=13.8, gap=0)
f.ex("B1", "cloze", "A", "Hojas de otoño en Osaka alrededor del 6 de diciembre (dom)",
     "大阪の紅葉は、12月6日（___）ごろです。(A. 日　B. 月)", size=13.8, gap=0)
f.ex("B1", "cloze", "A", "La final del sumo es el 22 de noviembre (domingo)",
     "相撲の千秋楽は、11月22日（___）です。(A. 日　B. 月)", size=13.8, gap=0)
f.ex("B1", "cloze", "A", "Ginkgo en Tokio desde alrededor del 29 de noviembre (dom)",
     "東京のイチョウは、11月29日（___）ごろ見頃です。(A. 日　B. 土)", size=13.8, gap=0)
f.head("B　一般問題", 21, OLIVE, 5)
f.ex("A2", "opción múltiple", "A", "Ōnosato: 13–2, título",
     "大の里は何勝何敗で優勝しましたか。 A. 13勝2敗　B. 9勝6敗　C. 11勝4敗", size=13.8, gap=0)
f.ex("B1", "opción múltiple", "A", "Anuncio en el Tōkyō Kaikan",
     "流行語の発表はどこですか。 A. 東京會舘　B. 福岡国際センター　C. NEW PIER HALL", size=13.8, gap=0)
f.ex("B1", "opción múltiple", "A", "Bonus de funcionarios el 10 de diciembre",
     "公務員のボーナスの支給日はいつですか。 A. 12月10日　B. 12月3日　C. 12月1日", size=13.8, gap=0)
f.ex("B1", "opción múltiple", "A", "FNS Kayōsai, 1.ª noche: 2 de diciembre",
     "FNS歌謡祭の第1夜はいつですか。 A. 12月2日　B. 12月9日　C. 12月31日", size=13.8, gap=0)
f.ex("B1", "opción múltiple", "A", "30 grupos en la semifinal del M-1",
     "M-1の準決勝に進んだのは何組ですか。 A. 30組　B. 9組　C. 42組", size=13.8, gap=0)
f.ex("B2", "opción múltiple", "A", "La temporada de la J1 termina el 7 de junio de 2027",
     "J1のシーズンはいつ終わりますか。 A. 2027年6月7日　B. 2026年12月6日　C. 2027年1月1日", size=13.8, gap=0)
f.ex("B2", "opción múltiple", "A", "Final de la Copa del Emperador el 1 de enero de 2027",
     "天皇杯の決勝はいつですか。 A. 2027年1月1日　B. 2026年12月27日　C. 2026年12月9日", size=13.8, gap=0)
f.ex("A2", "opción múltiple", "A", "7 debuts en el Kōhaku",
     "紅白の初出場は何組ですか。 A. 7組　B. 41組　C. 36組", size=13.8, gap=0)
f.head("C　読んで答えましょう", 21, OLIVE, 5)
f.para("ユウは中学生です。今週は、楽しいことが多い1週間です。火よう日には、流行語の発表を見ます。水よう日には、FNS歌謡祭を見ます。木よう日には、M-1の準決勝を見ます。日よう日には、家族と大阪の紅葉を見に行きます。", 15, lh=1.3, split=False)
f.ex("A2", "opción múltiple", "A", "Martes: ver el anuncio de las palabras de moda",
     "火よう日に何をする？ A. 流行語の発表を見る　B. 学校へ行く　C. 映画を見る", size=13.8, gap=0)
f.ex("A2", "opción múltiple", "A", "Miércoles: ver el FNS Kayōsai",
     "水よう日に何をする？ A. FNS歌謡祭を見る　B. M-1の準決勝を見る　C. 買い物に行く", size=13.8, gap=0)
f.ex("A2", "opción múltiple", "A", "Jueves: ver la semifinal del M-1",
     "木よう日に何をする？ A. M-1の準決勝を見る　B. 紅白を見る　C. 相撲を見る", size=13.8, gap=0)
f.ex("B1", "opción múltiple", "A", "Domingo: ir a Osaka en familia a ver las hojas",
     "日よう日に何をする？ A. 家族と大阪の紅葉を見に行く　B. 東京へ行く　C. 図書館で読む", size=13.8, gap=0)
f.head("D　文を作りましょう", 21, OLIVE, 5)
f.ex("A2", "construye una frase", "私は火よう日に流行語の発表を見ます。", "Sujeto + tiempo + objeto + verbo",
     "私は / 火よう日に / 流行語の発表を見ます → ___", instr="construye una frase", size=13.8, gap=0)
f.ex("A2", "construye una frase", "FNS歌謡祭は12月2日です。", "sujeto + tiempo",
     "FNS歌謡祭は / 12月2日です → ___", instr="construye una frase", size=13.8, gap=0)
f.ex("B1", "construye una frase", "M-1の準決勝は12月3日です。", "sujeto + tiempo",
     "M-1の準決勝は / 12月3日です → ___", instr="construye una frase", size=13.8, gap=0)
f.ex("B1", "construye una frase", "大阪の紅葉は12月6日ごろです。", "sujeto + tiempo",
     "大阪の紅葉は / 12月6日ごろです → ___", instr="construye una frase", size=13.8, gap=0)
f.head("E　翻訳しましょう", 21, OLIVE, 5)
f.ex("A2", "Traduce", "El bonus de los funcionarios se paga el 10 de diciembre.", "Ver página 2",
     "公務員のボーナスは、12月10日に支給されます。 → ___", instr="Traduce", size=13.8, gap=0)
f.ex("B1", "Traduce", "El FNS Kayōsai se emite la noche del 2 de diciembre.", "Ver página 3",
     "FNS歌謡祭は、12月2日の夜に放送されます。 → ___", instr="Traduce", size=13.8, gap=0)
f.ex("B1", "Traduce", "Nominaciones: 5 de noviembre.", "Compara con la pág. 1",
     "流行語のノミネートは、11月5日に発表されました。 → ___", instr="Traduce", size=13.8, gap=0)
f.ex("B2", "Traduce", "La temporada de la J1 termina el 7 de junio de 2027.", "Ver página 6",
     "J1のシーズンは、2027年6月7日に終わります。→ ___", instr="Traduce", size=13.8, gap=0)
f.head("F　今週のことば", 21, OLIVE, 5)
f.match_set("B2", "relacionar",
            ["連覇", "秋春制", "見頃", "支給日"],
            ["秋に始まり春に終わる制度",
             "お金をもらう日",
             "2回続けて優勝すること",
             "紅葉がいちばん美しい時"],
            ["c", "a", "d", "b"],
            ["連覇 = dos títulos seguidos c", "秋春制 = el sistema otoño-primavera a", "見頃 = la mejor época d", "支給日 = el día en que se cobra b"],
            instr="relacionar")
f.head("G　歌謡祭で", 21, OLIVE, 5)
f.ex("B1", "cloze", "A", "El FNS Kayōsai es el miércoles",
     "— FNS歌謡祭ですね。— はい、2日（___）です。(A. 水　B. 木)", size=13.8, gap=0)
f.ex("B1", "cloze", "A", "Querer escuchar a M!LK",
     "— だれの歌を聞きたいですか。— M!LKの歌を ___ たいです。(A. 聞き　B. 聞か)", size=13.8, gap=0)
f.ex("B1", "cloze", "A", "Luces en el parque Hibiya hasta el 20 de diciembre (ver pág. 3)",
     "— イルミネーションはいつまでですか。— 日比谷公園は12月 ___ 日までです。(A. 20　B. 25)", size=13.8, gap=0)
f.ex("B1", "cloze", "A", "Las luces de la Torre de Tokio son preciosas",
     "— おすすめはありますか。— 東京タワーのイルミネーションが ___ です。(A. きれい　B. きれいな)", size=13.8, gap=0)
f.ex("B1", "cloze", "A", "De nada",
     "— ありがとう。— ___ 。(A. どういたしまして　B. さようなら)", size=13.8, gap=0)
f.head("H　書いてみましょう", 21, OLIVE, 5)
MODELO = ("私の12月の楽しみは、歌とスポーツです。"
          "1日（火よう日）は、流行語の発表を見ます。"
          "2日（水よう日）は、FNS歌謡祭を見ます。"
          "3日（木よう日）は、M-1の準決勝を見ます。"
          "5日（土よう日）は、J1の試合を見ます。"
          "6日（日よう日）は、家族と紅葉を見に行きます。"
          "大阪の紅葉は、6日ごろ見頃です。"
          "12月は、楽しいことが多い月です。")
NCHARS = len(MODELO.replace(" ", ""))
f.bridge(f"Redacción (sin una única respuesta correcta); el texto modelo ({NCHARS} caracteres) está abajo.")
f.ex("B1", "Redacción", "(tarea abierta — texto modelo abajo)", f"Texto modelo en la sección H de esta página ({NCHARS} caracteres)",
     "『私の12月の楽しみ』について、150〜200字で書いてください。流行語、FNS歌謡祭、M-1、J1、紅葉の中から一つ選んでください。", instr="Redacción", size=13.8, gap=0)
f.para("例： " + MODELO, 14.5, lh=1.3, split=False)
f.end_report()

# ---- arashiyama image (col 3 slack below the exercises) ----
ix8 = COLX[3]
image(p, "arashiyama7553.jpg", ix8, 710, CW, 290)
caption(p, ix8, 1000, CW,
        "京都・嵐山の赤いカエデの葉。見頃は17日ごろからです。",
        "Foto: lumoplank — CC0 (Wikimedia Commons)")

# ================= 答え =================
p.hline(MX, RIGHT, 1264, OLIVE, 2)
p.text(MX, 1302, "答え　Respuestas: agrupadas por página; solo busca tu número", 25, "sans", True, OLIVE)
p.text(RIGHT, 1302, "Una breve nota en español con cada respuesta　✓ = el ejercicio con texto modelo", 19.5, "sans", False, GREY, anchor="end")
by_page = {}
for e_ in REG:
    by_page.setdefault(e_["page"], []).append(e_)
af = Flow(p, [(COLX[i], CW) for i in range(4)], 1328, 2540, tag="P8-keys")
for pg in sorted(by_page):
    af.para(f"— Página {pg} —", 13.3, "sans", True, OLIVE, lh=1.16, gap=2, split=False)
    for e_ in by_page[pg]:
        txt = f"{e_['n']}. {e_['key']} — {e_['note']}"
        if e_["type"] == "Redacción":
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
