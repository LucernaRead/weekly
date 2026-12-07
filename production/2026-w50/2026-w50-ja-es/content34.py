# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P3　文化 (A2→B1) =================
CURPAGE[0] = 3
p = BSPage4()
p.band("文化　ぶんか", "Lucerna", "レベル A2→B1　FNS歌謡祭と京都の紅葉　FNS Kayōsai y las hojas de Kioto")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1500, tag="P3-feature")
f.title("歌の祭典、12月9日", 37)
f.byline("Lucerna編集部　読むレベル：A2→B1")
f.para("FNS歌謡祭は、9日（水よう日）です。2026年は、第55回です。12月9日（水よう日）の18時30分から21時54分まで、生放送です。18時30分から19時は、関東ローカルです。")
f.para("司会は、相葉雅紀さんと井上清華さんです。第2夜には、Ado、Creepy Nuts、ポルノグラフィティ、スピッツ、LiSA、モナキ、SixTONES、King & Prince、Travis Japanなどが出ます。ポルノグラフィティは、10年ぶりの出演です。スピッツとLiSAは、2週連続です。")
f.para("第1夜は、12月2日（水よう日）に放送されました。出演者と歌は、桑田佳祐さんの『神々の襷』と『人誑し』、スピッツの『見知らぬ糸』、Mrs. GREEN APPLEの『GOOD DAY』と『本と彗星』、M!LKの『ザッツ！超常』、モナキの『ほんまやで☆なんでやねん☆しらんけど』などでした。")
f.para("紅白歌合戦の出演者は、11月13日に発表されました。42組が出ます。紅組20組、白組21組、特別企画1組です。初めて出るのは、7組です。曲目と曲順は、まだ発表されていません。")
f.para("京都の紅葉は、12月14日ごろ見頃です。日本気象株式会社の11月4日の予報です。下鴨神社は、12月上旬に見頃です。高台寺と東寺のライトアップは、12月13日（日よう日）までです。今年の漢字は、12月14日に発表されます。場所は、京都の清水寺です。")
f.gloss("生放送 la emisión en directo　司会 el presentador　出演者 los artistas　曲目 las canciones　見頃 el mejor momento.")
f.head("歌とことば", 25)
f.para("Adoの『モンストロ』や、Creepy Nutsの『のびしろ』が歌われます。モナキは、流行語のノミネートにも入っています。歌と流行語は、今年の同じ話題です。（5面）")
f.gloss("歌われる ser cantado.")
f.end_report()

# col 3: illumination image + calendar + あなた
ix = COLX[3]
image(p, "tokyo-tower-illumination.jpg", ix, 200, CW, 290)
cy3 = caption(p, ix, 490, CW, "東京タワーとクリスマスのイルミネーション。12月は、街が光ります。",
              "写真：Syced — CC0（Wikimedia Commons、2024年）")
cal = ["7日（月）刊期の初日・流行語の結果を受けた週",
       "9日（水）FNS歌謡祭 第2夜・天皇杯16強",
       "10日（木）ボーナス支給・GPファイナル開幕",
       "12日（土）GPファイナル最終日・J1第19節",
       "13日（日）KFC早割の締切・ライトアップ最終日",
       "14日（月）今年の漢字の発表（予告）"]
sy3 = cy3 + 24
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in cal) + 32
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "今週の文化カレンダー", 24, "sans", True, OLIVE)
yy3 += 52
for t in cal:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ey3 = sy3 + sh + 26
etvous = "あなたは？FNS歌謡祭で、だれの歌を聞きたいですか。日本語で2文、書いて送ってください。"
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("¿Y tú? ¿Qué canciones quieres escuchar en el FNS Kayōsai? Escribe dos frases en japonés y envíalas.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(ix, ey3, CW, eh, fill=BOX)
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "あなたは？　Ahora tú", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(ix + 22, yy3 + 20, "¿Y tú? ¿Qué canciones quieres escuchar en el FNS Kayōsai? Escribe dos frases en japonés y envíalas.", 20, "sans", False, GREY, CW - 44, 1.42)
print("P3 col3 ends", ey3 + eh)

# ---- P3 exercises ----
ey = 1580
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "練習　Ejercicios página 3", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Respuestas en la página 8　Los niveles están mezclados — busca tu número", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P3-ex")
e.head("A　理解", 25)
e.bridge("第3版の文章を読んで、正しい答えを選んでください。")
e.ex("A2", "opción múltiple", "A", "La 2.ª noche del FNS es el 9 de diciembre (miércoles)",
     "FNS歌謡祭の第2夜はいつですか。 A. 12月9日　B. 12月2日　C. 12月31日", size=19, gap=6)
e.ex("A2", "opción múltiple", "B", "Los presentadores del FNS son Masaki Aiba y Seika Inoue",
     "FNS歌謡祭の司会はだれですか。 A. 堺雅人と芦田愛菜　B. 相葉雅紀と井上清華　C. 櫻井翔と二宮和也", size=19, gap=6)
e.ex("B1", "opción múltiple", "C", "42 artistas actúan en el Kōhaku",
     "紅白には何組出ますか。 A. 36組　B. 41組　C. 42組", size=19, gap=6)
e.ex("B1", "opción múltiple", "A", "El Kōhaku se emite el 31 de diciembre",
     "紅白の放送はいつですか。 A. 12月31日　B. 12月2日　C. 12月9日", size=19, gap=6)
e.ex("A2", "opción múltiple", "B", "La iluminación del Kōdai-ji dura hasta el 13 de diciembre",
     "高台寺のライトアップはいつまでですか。 A. 12月6日　B. 12月13日　C. 12月20日", size=19, gap=6)
e.head("B　ことば", 25)
e.bridge("言葉や数字を入れてください。")
e.ex("A2", "completa", "55", "El FNS Kayōsai de 2026 es el 55.º",
     "FNS歌謡祭は、2026年で第 ___ 回です。", instr="completa", size=19, gap=6)
e.ex("A2", "completa", "10", "Porno Graffitti vuelve después de 10 años",
     "ポルノグラフィティは、___ 年ぶりの出演です。", instr="completa", size=19, gap=6)
e.ex("B1", "completa", "42", "42 artistas actúan en el Kōhaku",
     "紅白には ___ 組が出ます。", instr="completa", size=19, gap=6)
e.ex("B1", "completa", "13", "La iluminación del Kōdai-ji dura hasta el 13 de diciembre",
     "高台寺のライトアップは12月 ___ 日までです。", instr="completa", size=19, gap=6)
e.ex("A2", "completa", "司会", "Los presentadores son Masaki Aiba y Seika Inoue",
     "FNS歌謡祭の ___ は、相葉雅紀さんと井上清華さんです。", instr="completa", size=19, gap=6)
e.head("C　文を作りましょう", 25)
e.bridge("言葉を並べて、正しい文を作ってください。")
e.ex("B1", "construye una frase", "FNS歌謡祭は12月9日です。", "Sujeto + tiempo",
     "FNS歌謡祭は / 12月9日です → ___", instr="construye una frase", size=19, gap=6)
e.ex("A2", "construye una frase", "紅白は12月31日に放送されます。", "Sujeto + tiempo + verbo",
     "紅白は / 12月31日に / 放送されます → ___", instr="construye una frase", size=19, gap=6)
e.ex("B1", "construye una frase", "京都の紅葉を見に行きます。", "Objeto + verbo",
     "京都の紅葉を / 見に行きます → ___", instr="construye una frase", size=19, gap=6)
e.ex("B1", "construye una frase", "モナキは紅白に初めて出ます。", "Sujeto + adverbio + verbo",
     "モナキは / 紅白に / 初めて出ます → ___", instr="construye una frase", size=19, gap=6)
e.head("D　ペアにしましょう", 25)
e.match_set("B1", "relacionar",
            ["FNS歌謡祭", "紅白歌合戦", "イルミネーション", "生放送"],
            ["街の明かりの飾り",
             "12月9日の歌の祭典",
             "大みそかの歌の番組",
             "その場で放送すること"],
            ["b", "c", "a", "d"],
            ["FNS歌謡祭 = el festival de canto del 9 de diciembre b", "紅白歌合戦 = el programa de canto de Nochevieja c", "イルミネーション = la decoración luminosa de las calles a", "生放送 = la emisión en directo d"],
            instr="relacionar")
e.end_report()
p.foot(3)
p.save(f"{OUT}/p3-bunka.svg")
print("P3 saved, exercises so far:", len(REG))

# ================= P4　スポーツ (B1) =================
CURPAGE[0] = 4
p = BSPage4()
p.band("スポーツ　体育", "Lucerna", "レベル B1　GPファイナルとNHK杯　Final del GP y Copa NHK")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1440, tag="P4-feature")
f.title("GPファイナル、日本女子3人", 37)
f.byline("Lucerna編集部　読むレベル：B1")
f.para("GPファイナルは、10日（木よう日）に開幕します。12月10日（木よう日）から12日（土よう日）まで、中国の重慶で開かれます。GPシリーズの上位6人・6組だけが出ます。")
f.para("日本の女子は、3人が出ます。島田麻央は30点で1位、中井亜美は30点で2位、千葉百音は28点で3位です。シリーズの上位3人を、日本が占めました。")
f.para("男子は、三浦佳生だけです。28点で2位です。男子が1人だけなのは、2019年以来7年ぶりです。ペアは、長岡柚奈さんと森口澄士さんの組が、24点で6位です。初めての出場です。マリニンは、4連覇をねらいます。")
f.para("NHK杯は、11月27日から29日まで、東京で開かれました。男子は、マリニンが合計305.31点で優勝しました。ショートプログラムで114.81点、世界歴代最高を更新しました。女子は、シン・ジアが合計220.84点で優勝しました。千葉百音は214.57点で2位です。ペアの長岡・森口組は、195.69点で2位です。")
f.para("J1は、秋春制のシーズンです。12月は、シーズンの途中です。最終節ではありません。第19節は、12月12日（土よう日）と13日（日よう日）です。天皇杯の16強は、12月9日（水よう日）に8試合です。")
f.gloss("開幕する inaugurarse　表彰台 el podio　連覇 títulos seguidos　ショートプログラム el programa corto.")
f.box("GPファイナルの日本勢", [
    ("島田麻央 — 30点、1位", "serif", False, INK, 20, 1.35),
    ("中井亜美 — 30点、2位", "serif", False, INK, 20, 1.35),
    ("千葉百音 — 28点、3位", "serif", False, INK, 20, 1.35),
    ("三浦佳生 — 28点、2位", "serif", False, INK, 20, 1.35),
    ("長岡・森口組 — 24点、6位", "serif", False, INK, 20, 1.35),
])
f.para("前号（VOL.6）では、NHK杯の結果はまだ分かりませんでした。今号で、結果をお知らせします。")
f.gloss("前号 el número anterior　結果 los resultados.")
f.end_report()

# col 3: NHK Cup results + words + note
ix = COLX[3]
ys = ["マリニン — 305.31点で優勝",
      "シン・ジア — 220.84点で優勝",
      "千葉百音 — 214.57点で2位",
      "長岡・森口組 — 195.69点で2位"]
sy3 = 200
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in ys) + 32
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "NHK杯の結果", 24, "sans", True, OLIVE)
yy3 += 52
for t in ys:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ws = ["ショートプログラム — 前半の演技",
      "フリー — 後半の演技",
      "表彰台 — 1位から3位が立つ台"]
wy3 = sy3 + sh + 26
wh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in ws) + 32
p.rect(ix, wy3, CW, wh, fill=BOX)
yy3 = wy3 + 16
p.text(ix + 22, yy3 + 26, "フィギュアのことば", 24, "sans", True, OLIVE)
yy3 += 52
for t in ws:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ot = "合計点は、ショートプログラムとフリーの合計です。"
oy = wy3 + wh + 26
oh = 62 + len(wrap(ot, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("※NHK杯の結果は、AFPなどの報道（11月28日〜29日）です。", "serif", False, 19.5, CW - 44)) * 27 + 20 + 8
p.rect(ix, oy, CW, oh, fill=BOX)
yy3 = oy + 16
p.text(ix + 22, yy3 + 26, "点の読み方", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, ot, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(ix + 22, yy3 + 20, "※NHK杯の結果は、AFPなどの報道（11月28日〜29日）です。", 19.5, "serif", False, GREY, CW - 44, 1.38)
print("P4 col3 ends", oy + oh)

# ---- closing strip (full width) ----
ty = 1490
p.text(MX, ty + 26, "GPファイナルは10日（木）開幕 — 日本女子3人の表彰台なるか", 26, "sans", True, OLIVE)
p.hline(MX, RIGHT, ty + 40, OLIVE, 2)
p.para(MX, ty + 78, "12月10日（木よう日）から12日（土よう日）まで、中国の重慶で開かれます。12日（土よう日）の夜は、エキシビションです。13日（日よう日）は、競技もエキシビションもありません。", 20.5, "serif", False, INK, RIGHT - MX, 1.42)
p.para(MX, ty + 138, "J1第18節は、12月4日（金よう日）から6日（日よう日）までです。結果は、FC東京1-0川崎F、千葉3-2鹿島、浦和0-0名古屋、東京V1-0京都、C大阪1-1水戸、長崎2-2清水、広島0-1神戸、G大阪0-0横浜FM、柏1-0福岡、町田1-1岡山です。", 20.5, "serif", False, INK, RIGHT - MX, 1.42)
p.para(MX, ty + 198, "J1第19節は、12月12日（土よう日）に3試合、13日（日よう日）に7試合です。天皇杯の16強は、12月9日（水よう日）に8試合です。", 20.5, "serif", False, INK, RIGHT - MX, 1.42)

# ---- P4 exercises ----
ey = 1840
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "練習　Ejercicios página 4", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Respuestas en la página 8　Los niveles están mezclados — busca tu número", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P4-ex")
e.head("A　理解", 25)
e.bridge("第4版の文章を読んで、正しい答えを選んでください。")
e.ex("B1", "opción múltiple", "C", "La final del GP empieza el 10 de diciembre",
     "GPファイナルはいつからですか。 A. 12月13日　B. 12月9日　C. 12月10日", size=19, gap=6)
e.ex("B1", "opción múltiple", "A", "La final del GP es en Chongqing, China",
     "GPファイナルはどこですか。 A. 中国・重慶　B. 東京　C. 大阪", size=19, gap=6)
e.ex("B1", "opción múltiple", "B", "La mejor japonesa de la serie es Mao Shimada",
     "日本の女子で1位はだれですか。 A. 千葉百音　B. 島田麻央　C. 中井亜美", size=19, gap=6)
e.ex("B1", "opción múltiple", "C", "Malinin gana con 305,31 puntos",
     "マリニンは何点で優勝しましたか。 A. 214.57点　B. 219.02点　C. 305.31点", size=19, gap=6)
e.ex("B1", "opción múltiple", "A", "Mone Chiba es 2.ª",
     "NHK杯で、千葉百音は何位ですか。 A. 2位　B. 1位　C. 3位", size=19, gap=6)
e.head("B　数字", 25)
e.bridge("第4版の数字を入れてください。")
e.ex("B1", "completa", "30", "Puntos de Mao Shimada en la serie: 30",
     "島田麻央のシリーズポイントは ___ 点です。", instr="completa", size=19, gap=6)
e.ex("B1", "completa", "28", "Puntos de Mone Chiba en la serie: 28",
     "千葉百音のシリーズポイントは ___ 点です。", instr="completa", size=19, gap=6)
e.ex("B1", "completa", "305.31", "Total de Malinin: 305,31",
     "マリニンの合計点は ___ 点です。", instr="completa", size=19, gap=6)
e.ex("B1", "completa", "214.57", "Total de Mone Chiba: 214,57",
     "千葉百音の合計点は ___ 点です。", instr="completa", size=19, gap=6)
e.ex("B1", "completa", "195.69", "Total de Nagaoka/Moriguchi: 195,69",
     "長岡・森口組の合計点は ___ 点です。", instr="completa", size=19, gap=6)
e.head("C　ことばと記録", 25)
e.bridge("第4版の記事から答えてください。")
e.ex("B1", "opción múltiple", "B", "El podio = la plataforma de los tres primeros",
     "「表彰台」とは何ですか。 A. 練習の場所　B. 1位から3位が立つ台　C. 審判の席", size=19, gap=6)
e.ex("B1", "opción múltiple", "C", "Inauguración = el comienzo de la competición",
     "「開幕」とは何ですか。 A. 休みに入ること　B. 大会が終わること　C. 大会が始まること", size=19, gap=6)
e.ex("B1", "opción múltiple", "A", "Los octavos de la Copa del Emperador son el 9 de diciembre",
     "天皇杯の16強はいつですか。 A. 12月9日　B. 12月23日　C. 2027年1月1日", size=19, gap=6)
e.ex("B1", "opción múltiple", "B", "La jornada 19 tiene 10 partidos en total",
     "J1第19節は、12月に何試合ですか。 A. 8試合　B. 10試合　C. 6試合", size=19, gap=6)
e.head("D　正しい・正しくない", 25)
e.bridge("文が正しければ○、正しくなければ×を書いてください。")
e.ex("B1", "verdadero o falso", "×", "Ni competición ni gala el 13 dic.; gala la noche del 12 dic.",
     "GPファイナルは、12月13日に競技があります。", instr="verdadero o falso", size=19, gap=6)
e.ex("B1", "verdadero o falso", "○", "Las japonesas ocupan los tres primeros puestos de la serie",
     "日本の女子は、シリーズの上位3人を占めました。", instr="verdadero o falso", size=19, gap=6)
e.ex("B1", "verdadero o falso", "○", "Kao Miura: 28 puntos en la serie, 2.º",
     "三浦佳生は、シリーズポイント28点で2位です。", instr="verdadero o falso", size=19, gap=6)
e.ex("B1", "verdadero o falso", "×", "Diciembre es mitad de temporada, no la última jornada",
     "12月は、J1シーズンの最終節です。", instr="verdadero o falso", size=19, gap=6)
e.end_report()
p.foot(4)
p.save(f"{OUT}/p4-supotsu.svg")
print("P4 saved, exercises so far:", len(REG))
