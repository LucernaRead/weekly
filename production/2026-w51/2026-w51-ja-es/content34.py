# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P3　文化 (A2→B1) =================
CURPAGE[0] = 3
p = BSPage4()
p.band("文化　ぶんか", "Lucerna", "レベル A2→B1　今年の漢字と紅白　El kanji del año y el Kōhaku")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1500, tag="P3-feature")
f.title("今年の漢字と紅白", 37)
f.byline("Lucerna編集部　読むレベル：A2→B1")
f.para("今年の漢字は、12月14日に発表されました。場所は、京都の清水寺です。1995年から続く、年末の風物詩です。全国からの投票で、漢字一字が選ばれます。今年の漢字は「嵐」です。")
f.para("応募の締切は、12月9日（水よう日）の午後6時でした。はがきは、12月4日（金よう日）必着でした。自分の今年の漢字を、一字選んでみましょう。（7面・8面の作文）")
f.bridge("12月14日（月）、清水寺で「嵐」と発表されました。応募は21万8570票で、「嵐」は4万5473票でした。2位は「高」、3位は「雨」でした。理由は、グループ「嵐」の活動終了と、豪雨や台風の被害です。")
f.para("京都の紅葉は、12月14日ごろ見頃です。日本気象株式会社の11月4日の予報です。高台寺と東寺のライトアップは、12月13日（日よう日）まででした。12月14日は、赤穂浪士の討ち入りの日とされる日です。京都では、法住寺の義士会法要と山科の毘沙門堂で山科義士まつりが行われます。")
f.para("紅白歌合戦は、12月31日（木よう日）に放送されます。19時20分から23時45分までです。出場歌手は、紅組21組・白組21組の計42組と特別企画です。12月8日には、ピンク・レディーの出場も発表されました。26年ぶりの出場です。初めて出るのは、7組です。司会は、芦田愛菜さん、堺雅人さん、二宮和也さん、鈴木奈穂子アナウンサーです。")
f.para("特別企画では、B'zの稲葉浩志さんがソロで初めて出て、「タッチ」を歌います。初出場は、=LOVE、CUTIE STREET、Ayumu Imazu、Aぇ! group、EBiDAN、マカロニえんぴつ、モナキの7組です。")
f.bridge("曲目は12月18日に発表されました。ピンク・レディーは「ピンク・レディー50周年メドレー」、Mrs. GREEN APPLEとAdoはスペシャルメドレーを歌います。石川さゆりさんは「天城越え」です。")
f.para("『映画ちいかわ 人魚の島のひみつ』は、公開136日間で観客動員1326万人、興収193.6億円を突破しました。（12月7日の発表、オリコンニュース）歴代興収ランキング12位です。入場者特典の再配布で、動員を伸ばしています。200億円を目指します。")
f.gloss("風物詩 una tradición de la estación　投票 un voto　討ち入り el asalto, el ataque　初出場 una primera aparición　特典 un regalo extra.")
f.head("歌とことば", 25)
f.para("モナキは、流行語のノミネートにも入っていました。歌と流行語は、今年の同じ話題です。紅白で、モナキの歌を聞いてみましょう。")
f.gloss("ノミネート nominado.")
f.end_report()

# col 3: kiyomizu image + calendar + あなた
ix = COLX[3]
image(p, "kiyomizu-red-house.jpg", ix, 200, CW, 290)
cy3 = caption(p, ix, 490, CW, "清水寺の朝の風景。今年の漢字の発表は、12月14日です。",
              "写真：HAGAT hOMSZE — CC0（Wikimedia Commons）")
cal = ["14日（月）今年の漢字の発表・流星群の極大",
       "17日（木）日銀の決定会合が始まる",
       "18日（金）日銀の決定の結果が分かる",
       "19日（土）J1第20節・10試合",
       "20日（日）M-1決勝・高校駅伝",
       "23日（水）天皇杯準々決勝（来週）"]
sy3 = cy3 + 24
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in cal) + 32
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "今週の文化カレンダー", 24, "sans", True, OLIVE)
yy3 += 52
for t in cal:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ey3 = sy3 + sh + 26
etvous = "あなたは？今年の漢字を、一字選ぶとしたら、どの字ですか。日本語で2文、書いて送ってください。"
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("¿Y tú? Si pudieras elegir un kanji para tu año, ¿cuál sería? Escríbelo en dos frases en japonés y envíalo.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(ix, ey3, CW, eh, fill=BOX)
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "あなたは？　Ahora tú", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(ix + 22, yy3 + 20, "¿Y tú? Si pudieras elegir un kanji para tu año, ¿cuál sería? Escríbelo en dos frases en japonés y envíalo.", 20, "sans", False, GREY, CW - 44, 1.42)
print("P3 col3 ends", ey3 + eh)

# ---- P3 exercises ----
ey = 1580
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "練習　Ejercicios página 3", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Respuestas en la página 8　Los niveles están mezclados — busca tu número", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P3-ex")
e.head("A　理解", 25)
e.bridge("第3版の文章を読んで、正しい答えを選んでください。")
e.ex("A2", "opción múltiple", "B", "El kanji del año se anuncia el 14 de diciembre",
     "今年の漢字はいつ発表されますか。 A. 12月9日　B. 12月14日　C. 12月31日", size=19, gap=6)
e.ex("A2", "opción múltiple", "C", "El kanji del año se anuncia en el Kiyomizu-dera de Kioto",
     "今年の漢字は、どこで発表されますか。 A. 東京會舘　B. 高台寺　C. 清水寺", size=19, gap=6)
e.ex("B1", "opción múltiple", "A", "42 actuaciones en el Kōhaku: 21 rojas y 21 blancas",
     "紅白には、紅組と白組で合わせて何組出ますか。 A. 42組　B. 41組　C. 36組", size=19, gap=6)
e.ex("B1", "opción múltiple", "B", "El Kōhaku se emite el 31 de diciembre",
     "紅白の放送はいつですか。 A. 12月20日　B. 12月31日　C. 12月14日", size=19, gap=6)
e.ex("A2", "opción múltiple", "C", "La película de Chiikawa recaudó 19.360 millones de yenes",
     "ちいかわの映画の興収はいくらですか。 A. 58億円　B. 55.2億円　C. 193.6億円", size=19, gap=6)
e.head("B　ことば", 25)
e.bridge("言葉や数字を入れてください。")
e.ex("A2", "completa", "1995", "El kanji del año empezó en 1995",
     "今年の漢字は、___ 年から続いています。", instr="completa", size=19, gap=6)
e.ex("A2", "completa", "14", "Las hojas de Kioto llegan a su mejor momento el 14",
     "京都の紅葉は、12月 ___ 日ごろ見頃です。", instr="completa", size=19, gap=6)
e.ex("B1", "completa", "7", "7 actuaciones debutan en el Kōhaku",
     "紅白に初めて出るのは、___ 組です。", instr="completa", size=19, gap=6)
e.ex("B1", "completa", "タッチ", "Hiroshi Inaba canta «Touch»",
     "稲葉浩志さんは、「___」を歌います。", instr="completa", size=19, gap=6)
e.ex("A2", "completa", "1326", "13,26 millones vieron la película de Chiikawa",
     "ちいかわの映画の観客動員は ___ 万人です。", instr="completa", size=19, gap=6)
e.head("C　文を作りましょう", 25)
e.bridge("言葉を並べて、正しい文を作ってください。")
e.ex("B1", "construye una frase", "今年の漢字は12月14日です。", "Sujeto + tiempo",
     "今年の漢字は / 12月14日です → ___", instr="construye una frase", size=19, gap=6)
e.ex("A2", "construye una frase", "紅白は12月31日に放送されます。", "Sujeto + tiempo + verbo",
     "紅白は / 12月31日に / 放送されます → ___", instr="construye una frase", size=19, gap=6)
e.ex("B1", "construye una frase", "清水寺で今年の漢字が発表されます。", "Lugar + sujeto + verbo",
     "清水寺で / 今年の漢字が / 発表されます → ___", instr="construye una frase", size=19, gap=6)
e.ex("B1", "construye una frase", "モナキは紅白に初めて出ます。", "Sujeto + lugar + adverbio + verbo",
     "モナキは / 紅白に / 初めて出ます → ___", instr="construye una frase", size=19, gap=6)
e.head("D　ペアにしましょう", 25)
e.match_set("B1", "relacionar",
            ["今年の漢字", "紅白歌合戦", "風物詩", "初出場"],
            ["季節の行事",
             "大みそかの歌の番組",
             "一年を表す漢字一字",
             "初めて出ること"],
            ["c", "b", "a", "d"],
            ["今年の漢字 = el kanji que representa el año c", "紅白歌合戦 = el programa de canciones de Nochevieja b", "風物詩 = una tradición de la estación a", "初出場 = una primera aparición d"],
            instr="relacionar")
e.end_report()
p.foot(3)
p.save(f"{OUT}/p3-bunka.svg")
print("P3 saved, exercises so far:", len(REG))

# ================= P4　スポーツ (B1) =================
CURPAGE[0] = 4
p = BSPage4()
p.band("スポーツ　体育", "Lucerna", "レベル B1　高校駅伝とJ1　La ekiden escolar y la J1")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1440, tag="P4-feature")
f.title("高校駅伝、20日に京都で", 37)
f.byline("Lucerna編集部　読むレベル：B1")
f.para("高校駅伝は、12月20日に京都で行われました。男子は第77回、女子は第38回でした。たけびしスタジアム京都を発着点にしました。47都道府県の代表と地区代表の計58校が出ました。")
f.para("女子は、10時20分にスタートしました。5区間、21.0975kmでした。男子は、12時30分にスタートしました。7区間、42.195kmでした。タスキをつないで、走りました。")
f.para("男子は、前回10位の佐久長聖（長野）が注目校でした。29年連続出場で、2年ぶりの王座奪還を狙いました。")
f.bridge("女子は長野東が1時間5分57秒の大会記録で3連覇、男子は埼玉栄が2時間1分27秒で39年ぶりの優勝でした。佐久長聖は3秒差で2位でした。")
f.para("J1は、12月16日（水よう日）19時に第16節の延期分2試合があります。鹿島アントラーズ対FC町田ゼルビア、ガンバ大阪対柏レイソルです。12月19日（土よう日）には、第20節の10試合があります。ヴィッセル神戸対横浜F・マリノス、川崎フロンターレ対柏レイソル、V・ファーレン長崎対浦和レッズ、鹿島対東京ヴェルディなどが注目カードです。")
f.para("卓球の混合団体ワールドカップは、11月29日から12月6日まで、中国・成都で開かれました。決勝で、日本は中国に1-8で敗れ、2年連続の準優勝です。中国は、第1回大会から4連覇です。")
f.para("日本の唯一のゲームは、男子シングルスの張本智和選手が王楚欽選手から第3ゲーム（11-6）を奪ったものです。女子シングルスで張本美和選手が孫穎莎選手と対戦する中、兄の智和選手が妹に「一生負けない、絶対負けない！」と声をかけました。混合団体は、2028年ロサンゼルス五輪の新種目です。")
f.gloss("発着点 la salida y la meta　区間 una etapa, un tramo　タスキ la banda del relevo　王座奪還 recuperar el título　延期分 un partido aplazado.")
f.box("高校駅伝の数字", [
    ("58 — 出場は58校です", "serif", False, INK, 20, 1.35),
    ("21.0975 — 女子は21.0975kmです", "serif", False, INK, 20, 1.35),
    ("42.195 — 男子は42.195kmです", "serif", False, INK, 20, 1.35),
    ("77 — 男子は第77回です", "serif", False, INK, 20, 1.35),
    ("38 — 女子は第38回です", "serif", False, INK, 20, 1.35),
])
f.end_report()

# col 3: table tennis results + words + note
ix = COLX[3]
ys = ["1-8 — 決勝で日本は中国に1-8で敗れました",
      "2 — 日本は2年連続の準優勝です",
      "4 — 中国は4連覇です",
      "11-6 — 張本智和が第3ゲームを11-6で取りました"]
sy3 = 200
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in ys) + 32
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "卓球の結果", 24, "sans", True, OLIVE)
yy3 += 52
for t in ys:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ws = ["タスキ — リレーのバトン",
      "区間 — 駅伝の走る区切り",
      "延期 — 予定を後にする事"]
wy3 = sy3 + sh + 26
wh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in ws) + 32
p.rect(ix, wy3, CW, wh, fill=BOX)
yy3 = wy3 + 16
p.text(ix + 22, yy3 + 26, "駅伝のことば", 24, "sans", True, OLIVE)
yy3 += 52
for t in ws:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ot = "20日（日）は、駅伝の昼とM-1の夜でした。スポーツとお笑いの1日でした。"
oy = wy3 + wh + 26
oh = 62 + len(wrap(ot, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("※卓球の結果は、ITTF混合団体ワールドカップ2026（12月6日）の報道です。", "serif", False, 19.5, CW - 44)) * 27 + 20 + 8
p.rect(ix, oy, CW, oh, fill=BOX)
yy3 = oy + 16
p.text(ix + 22, yy3 + 26, "見どころ", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, ot, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(ix + 22, yy3 + 20, "※卓球の結果は、ITTF混合団体ワールドカップ2026（12月6日）の報道です。", 19.5, "serif", False, GREY, CW - 44, 1.38)
print("P4 col3 ends", oy + oh)

# ---- closing strip (full width) ----
ty = 1490
p.text(MX, ty + 26, "20日（日）は、駅伝とM-1 — 昼は京都、夜は漫才", 26, "sans", True, OLIVE)
p.hline(MX, RIGHT, ty + 40, OLIVE, 2)
p.para(MX, ty + 78, "12月20日（日よう日）は、スポーツとお笑いの日でした。午前10時20分に女子の駅伝、午後0時30分に男子の駅伝が京都でスタートしました。夜は、18時30分からM-1の決勝でした。（5面）", 20.5, "serif", False, INK, RIGHT - MX, 1.42)
p.para(MX, ty + 138, "J1第20節は、12月19日（土よう日）に10試合です。16日（水よう日）の延期分2試合と合わせて、今週は12試合があります。", 20.5, "serif", False, INK, RIGHT - MX, 1.42)
p.para(MX, ty + 198, "卓球の混合団体は、2028年ロサンゼルス五輪の新種目です。日本の銀メダルは、2年連続です。", 20.5, "serif", False, INK, RIGHT - MX, 1.42)

# ---- P4 exercises ----
ey = 1840
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "練習　Ejercicios página 4", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Respuestas en la página 8　Los niveles están mezclados — busca tu número", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P4-ex")
e.head("A　理解", 25)
e.bridge("第4版の文章を読んで、正しい答えを選んでください。")
e.ex("B1", "opción múltiple", "C", "La ekiden escolar es el 20 de diciembre",
     "高校駅伝は、いつですか。 A. 12月14日　B. 12月19日　C. 12月20日", size=19, gap=6)
e.ex("B1", "opción múltiple", "A", "La ekiden escolar se celebra en Kioto",
     "高校駅伝は、どこで行われますか。 A. 京都　B. 東京　C. 大阪", size=19, gap=6)
e.ex("B1", "opción múltiple", "B", "La ekiden femenina sale a las 10:20",
     "女子の駅伝は、何時にスタートしますか。 A. 12時30分　B. 10時20分　C. 18時30分", size=19, gap=6)
e.ex("B1", "opción múltiple", "C", "Japón perdió la final de tenis de mesa por 1-8 ante China",
     "卓球の決勝で、日本は中国に何対何で敗れましたか。 A. 8-1　B. 3-0　C. 1-8", size=19, gap=6)
e.ex("B1", "opción múltiple", "A", "La jornada 20 tiene 10 partidos",
     "J1第20節は、何試合ですか。 A. 10試合　B. 2試合　C. 8試合", size=19, gap=6)
e.head("B　数字", 25)
e.bridge("第4版の数字を入れてください。")
e.ex("B1", "completa", "58", "58 institutos corren la ekiden escolar",
     "高校駅伝には ___ 校が出ます。", instr="completa", size=19, gap=6)
e.ex("B1", "completa", "21.0975", "La ekiden femenina es de 21,0975 km",
     "女子の駅伝は ___ kmです。", instr="completa", size=19, gap=6)
e.ex("B1", "completa", "42.195", "La ekiden masculina es de 42,195 km",
     "男子の駅伝は ___ kmです。", instr="completa", size=19, gap=6)
e.ex("B1", "completa", "29", "29.ª participación seguida de Saku Chōsei",
     "佐久長聖は ___ 年連続出場です。", instr="completa", size=19, gap=6)
e.ex("B1", "completa", "16", "Los partidos aplazados de la J1 son el 16 de diciembre",
     "J1の延期分は、12月 ___ 日です。", instr="completa", size=19, gap=6)
e.head("C　ことばと記録", 25)
e.bridge("第4版の記事から答えてください。")
e.ex("B1", "opción múltiple", "B", "El tasuki es la banda del relevo",
     "「タスキ」とは何ですか。 A. 駅伝の走る区切り　B. リレーのバトン　C. 優勝のトロフィー", size=19, gap=6)
e.ex("B1", "opción múltiple", "C", "Saku Chōsei quiere recuperar el título después de dos años",
     "佐久長聖は、何を狙いますか。 A. 初優勝　B. 3連覇　C. 2年ぶりの王座奪還", size=19, gap=6)
e.ex("B1", "opción múltiple", "A", "Equipo mixto: novedad en Los Ángeles 2028",
     "混合団体は、いつの五輪の新種目ですか。 A. 2028年ロサンゼルス五輪　B. 2026年ミラノ五輪　C. 2032年ブリスベン五輪", size=19, gap=6)
e.ex("B1", "opción múltiple", "B", "El destacado de la jornada 20: Kobe contra Yokohama FM",
     "J1第20節の注目カードは、どれですか。 A. 鹿島対柏　B. 神戸対横浜FM　C. 東京V対京都", size=19, gap=6)
e.head("D　正しい・正しくない", 25)
e.bridge("文が正しければ○、正しくなければ×を書いてください。")
e.ex("B1", "verdadero o falso", "×", "La ekiden escolar es el 20 de diciembre, no el 19",
     "高校駅伝は、12月19日に行われます。", instr="verdadero o falso", size=19, gap=6)
e.ex("B1", "verdadero o falso", "○", "La ekiden femenina tiene 5 etapas",
     "女子の駅伝は、5区間です。", instr="verdadero o falso", size=19, gap=6)
e.ex("B1", "verdadero o falso", "○", "Cuarto título seguido de China en el equipo mixto",
     "中国は、混合団体で4連覇です。", instr="verdadero o falso", size=19, gap=6)
e.ex("B1", "verdadero o falso", "×", "Japón perdió la final de tenis de mesa ante China",
     "卓球の決勝で、日本は中国に勝ちました。", instr="verdadero o falso", size=19, gap=6)
e.end_report()
p.foot(4)
p.save(f"{OUT}/p4-supotsu.svg")
print("P4 saved, exercises so far:", len(REG))
