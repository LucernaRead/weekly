# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P3　文化 (A2→B1) =================
CURPAGE[0] = 3
p = BSPage4()
p.band("文化　ぶんか", "Lucerna", "レベル A2→B1　今年の漢字「嵐」と紅白　O kanji do ano e o Kōhaku")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1500, tag="P3-feature")
f.title("今年の漢字は「嵐」", 37)
f.byline("Lucerna編集部　読むレベル：A2→B1")
f.para("今年の漢字は、12月14日に発表されました。場所は、京都の清水寺です。森清範貫主が、大きな和紙に「嵐」と書きました。1995年から続く、年末の風物詩です。")
f.para("「嵐」は、45,473票で選ばれました。投票は全部で218,570票で、「嵐」は20.8％でした。2位は「高」で17,076票、3位は「雨」で11,606票でした。初めて選ばれた字です。")
f.para("理由は三つあります。人気グループ「嵐」の活動が終わりました。台風や豪雨もありました。値上げも、嵐のように来ました。一字に、今年の日本が見えます。")
f.para("紅白歌合戦は、12月31日（木よう日）に放送されます。19時20分から23時45分までです。紅組21組・白組21組が出ます。特別企画は3つあります。司会は、芦田愛菜さん、堺雅人さん、二宮和也さん、鈴木奈穂子アナウンサーです。")
f.bridge("曲目は12月18日に発表されました。石川さゆりさんは「天城越え」を歌います。")
f.para("初めて出るのは、7組です。=LOVE、CUTIE STREET、Ayumu Imazu、Aぇ! group、EBiDAN、マカロニえんぴつ、モナキです。特別企画では、稲葉浩志さんが「タッチ」、さだまさしさんが「北の国から」を歌います。ちいかわも出ます。")
f.para("12月25日（金よう日）には、新しい映画も公開されます。『SUKIYAKI 上を向いて歩こう』と『BYE BYE LOVE 探偵はBARにいる』です。平日のクリスマスに、映画館へ行く人もいます。")
f.para("4位から10位は、「漏」「旺」「災」「滅」「変」「金」「震」でした。「高」は、物価高や株価の高さの「高」です。「雨」は、豪雨の年の「雨」です。漢字一字に、一年のニュースが入っています。")
f.para("紅白のテーマは、「こえていこう、歌とともに。」です。今年は第77回です。家族で見る人も、一人で見る人もいます。歌の順番は、まだ発表されていません。")
f.gloss("風物詩 a cena típica da estação　投票 votação　豪雨 a chuva torrencial　値上げ subida de preços　司会 apresentadores.")
f.para("映画『SUKIYAKI 上を向いて歩こう』は、1963年にアメリカで1位になった歌の映画です。歌は、世界で知られています。年末に、昔の歌を聞く人もいます。")
f.para("紅白の歌の順番は、大みそかの前に発表されます。好きな歌手が何時に歌うか、家族で確認しましょう。")
f.head("歌とことば", 25)
f.para("モナキは、流行語の候補にも入っていました。歌と流行語は、今年の同じ話題です。大みそかの夜、家族と紅白を見ましょう。")
f.gloss("候補 candidato.")
f.end_report()

ix = COLX[3]
image(p, "kiyomizu-red-house.jpg", ix, 200, CW, 290)
cy3 = caption(p, ix, 490, CW, "清水寺。今年の漢字「嵐」は、12月14日に発表されました。",
              "写真：HAGAT hOMSZE — CC0（Wikimedia Commons）")
cal = ["21日（月）M-1決勝の翌日",
       "22日（火）冬至・ゆず湯",
       "23日（水）天皇杯準々決勝",
       "24日（木）フィギュア開幕・満月",
       "25日（金）クリスマス・映画公開",
       "27日（日）フィギュア最終日",
       "31日（木）紅白歌合戦"]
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
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("E tu? Se escolhesses um kanji para o teu ano, qual seria? Escreve duas frases em japonês e envia-as.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(ix, ey3, CW, eh, fill=BOX)
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, seg_title("あなたは？　Fala de ti"), 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(ix + 22, yy3 + 20, mark_reader("E tu? Se escolhesses um kanji para o teu ano, qual seria? Escreve duas frases em japonês e envia-as."), 20, "sans", False, GREY, CW - 44, 1.42)
print("P3 col3 ends", ey3 + eh)

ey = 1580
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, seg_title("練習　Exercícios da página 3"), 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, mark_reader("Respostas na página 8. Níveis misturados; procura pelo número."), 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P3-ex")
e.head("A　理解", 25)
e.bridge("第3版の文章を読んで、正しい答えを選んでください。")
e.ex("A2", "escolha múltipla", "B", "Kanji do ano anunciado a 14 de dezembro",
     "今年の漢字はいつ発表されましたか。 A. 12月9日　B. 12月14日　C. 12月31日", size=19, gap=6)
e.ex("A2", "escolha múltipla", "C", "Anunciado no Kiyomizu-dera, em Quioto",
     "今年の漢字は、どこで発表されましたか。 A. 東京會舘　B. 高台寺　C. 清水寺", size=19, gap=6)
e.ex("B1", "escolha múltipla", "A", "42 grupos no total: 21 vermelhos + 21 brancos; 2 especiais à parte",
     "紅白には、紅組と白組を合わせて何組出ますか。 A. 42組　B. 41組　C. 36組", size=19, gap=6)
e.ex("B1", "escolha múltipla", "B", "Kōhaku: 31 de dezembro",
     "紅白の放送はいつですか。 A. 12月20日　B. 12月31日　C. 12月14日", size=19, gap=6)
e.ex("A2", "escolha múltipla", "C", "「嵐」: 45.473 votos",
     "「嵐」は、何票で選ばれましたか。 A. 17,076票　B. 11,606票　C. 45,473票", size=19, gap=6)
e.head("B　ことば", 25)
e.bridge("言葉や数字を入れてください。")
e.ex("A2", "completar", "1995", "O kanji do ano existe desde 1995",
     "今年の漢字は、___ 年から続いています。", instr="completa", size=19, gap=6)
e.ex("A2", "completar", "20.8", "「嵐」: 20,8% de todos os votos",
     "「嵐」は、全部の投票の ___ ％でした。", instr="completa", size=19, gap=6)
e.ex("B1", "completar", "7", "7 estreias no Kōhaku",
     "紅白に初めて出るのは、___ 組です。", instr="completa", size=19, gap=6)
e.ex("B1", "completar", "タッチ", "Kōshi Inaba canta «Touch»",
     "稲葉浩志さんは、「___」を歌います。", instr="completa", size=19, gap=6)
e.ex("A2", "completar", "218,570", "218.570 votos no total",
     "投票は全部で ___ 票でした。", instr="completa", size=19, gap=6)
e.head("C　文を作りましょう", 25)
e.bridge("言葉を並べて、正しい文を作ってください。")
e.ex("B1", "construção de frase", "今年の漢字は「嵐」です。", "sujeito + objeto",
     "今年の漢字は / 「嵐」です → ___", instr="constrói uma frase", size=19, gap=6)
e.ex("A2", "construção de frase", "紅白は12月31日に放送されます。", "sujeito + tempo + verbo",
     "紅白は / 12月31日に / 放送されます → ___", instr="constrói uma frase", size=19, gap=6)
e.ex("B1", "construção de frase", "清水寺で「嵐」が発表されました。", "lugar + sujeito + verbo",
     "清水寺で / 「嵐」が / 発表されました → ___", instr="constrói uma frase", size=19, gap=6)
e.ex("B1", "construção de frase", "モナキは紅白に初めて出ます。", "sujeito + lugar + advérbio + verbo",
     "モナキは / 紅白に / 初めて出ます → ___", instr="constrói uma frase", size=19, gap=6)
e.head("D　ペアにしましょう", 25)
e.match_set("B1", "relacionar",
            ["今年の漢字", "紅白歌合戦", "風物詩", "豪雨"],
            ["季節の行事",
             "大みそかの歌の番組",
             "一年を表す漢字一字",
             "強い雨"],
            ["c", "b", "a", "d"],
            ["今年の漢字 = um kanji que representa o ano c", "紅白歌合戦 = programa musical da véspera de Ano Novo b", "風物詩 = cena típica da estação a", "豪雨 = chuva torrencial d"],
            instr="relacionar")
e.head("E　もう一度読もう", 25)
e.para("「嵐」は 45,473票、「高」は 17,076票、「雨」は 11,606票でした。紅白は 12月31日の 19時20分からです。初めて出るのは 7組です。数字を声に出して、もう一度読みましょう。", 20.5)
e.end_report()
p.foot(3)
p.save(f"{OUT}/p3-bunka.svg")
print("P3 saved, exercises so far:", len(REG))

# ================= P4　スポーツ (B1) =================
CURPAGE[0] = 4
p = BSPage4()
p.band("スポーツ　Desporto", "Lucerna", "レベル B1　フィギュアと駅伝と天皇杯　Patinagem, ekiden e Taça do Imperador")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1440, tag="P4-feature")
f.title("全日本フィギュア、24日に開幕", 37)
f.byline("Lucerna編集部　読むレベル：B1")
f.para("全日本フィギュアは、12月24日に始まります。第95回大会です。大阪府門真市の東和薬品RACTABドームで行われます。24日は、公式練習と開会式です。")
f.para("25日（金よう日）は、男女のショートプログラムです。26日（土よう日）は女子のフリー、27日（日よう日）は男子のフリーです。男女シングルスの優勝者は、2027年の世界選手権代表に優先して選ばれます。")
f.bridge("26日の女子は、中井亜美が230.29点で初めて優勝しました。27日の男子は、三浦佳生が294.39点で初めて優勝しました。")
f.para("20日（日よう日）には、全国高校駅伝が京都で行われました。男子は第77回、女子は第38回です。男女各58校が出ました。女子は5区間21.0975km、男子は7区間42.195kmです。")
f.bridge("女子は長野東が1時間5分57秒で3連覇、男子は埼玉栄が2時間1分27秒で優勝しました。")
f.para("23日（水よう日）には、サッカーの天皇杯準々決勝がありました。勝った4チームは、27日の準決勝に進みます。クリスマス・イブの前日の試合でした。")
f.bridge("結果は、町田1対4柏、広島0対1G大阪、清水0対2鹿島、横浜FC2対1横浜FMでした。")
f.para("大学ラグビーも、年末のスポーツです。19日と20日に準々決勝がありました。勝った4校は、1月2日（土よう日）に国立競技場で準決勝をします。")
f.para("フィギュアには、男子30人、女子30人、ペア2組、アイスダンス7組が出ます。来年の世界選手権と四大陸選手権の代表も、ここで決まります。")
f.para("高校駅伝の女子では、長野東が3連覇を果たし、20年続けて出ていました。たけびしスタジアム京都を出て、京都の街を走ります。NHKが生中継しました。")
f.para("大学ラグビーの準々決勝は、筑波大と帝京大、明治大と同志社大、京都産業大と東海大、天理大と早稲田大の試合でした。決勝は、1月10日（日よう日）です。")
f.para("雪のスポーツも始まっています。北海道の札幌では、12月12日に40cmの雪がありました。スキー場は、少しずつ開いています。")
f.para("箱根駅伝は、大学生の駅伝です。21チームが出ます。1月2日に東京から箱根へ、3日に箱根から東京へ走ります。")
f.gloss("開会式 a cerimónia de abertura　優勝 título de campeão　準々決勝 quartos de final　準決勝 semifinal　進む avançar.")
f.box("フィギュアの数字", [
    ("95 — 大会は第95回です", "serif", False, INK, 20, 1.35),
    ("24 — 開幕は12月24日です", "serif", False, INK, 20, 1.35),
    ("25 — ショートは12月25日です", "serif", False, INK, 20, 1.35),
    ("26 — 女子フリーは12月26日です", "serif", False, INK, 20, 1.35),
    ("27 — 男子フリーは12月27日です", "serif", False, INK, 20, 1.35),
])
f.end_report()

ix = COLX[3]
ys = ["58 — 駅伝は男女各58校です",
      "21.0975 — 女子は21.0975kmです",
      "42.195 — 男子は42.195kmです",
      "77 — 男子は第77回です"]
sy3 = 200
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in ys) + 32
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "駅伝の数字", 24, "sans", True, OLIVE)
yy3 += 52
for t in ys:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ws = ["タスキ — リレーのバトン",
      "区間 — 駅伝の走る区切り",
      "準決勝 — 決勝の前の試合"]
wy3 = sy3 + sh + 26
wh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in ws) + 32
p.rect(ix, wy3, CW, wh, fill=BOX)
yy3 = wy3 + 16
p.text(ix + 22, yy3 + 26, "スポーツのことば", 24, "sans", True, OLIVE)
yy3 += 52
for t in ws:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ot = "27日（日）は、男子フリーの日です。年賀状の締め切りも、同じ日です。"
oy = wy3 + wh + 26
oh = 62 + len(wrap(ot, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("※フィギュアの日程は、日本スケート連盟の発表です。", "serif", False, 19.5, CW - 44)) * 27 + 20 + 8
p.rect(ix, oy, CW, oh, fill=BOX)
yy3 = oy + 16
p.text(ix + 22, yy3 + 26, "見どころ", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, ot, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(ix + 22, yy3 + 20, "※フィギュアの日程は、日本スケート連盟の発表です。", 19.5, "serif", False, GREY, CW - 44, 1.38)
print("P4 col3 ends", oy + oh)

ty = 1490
p.text(MX, ty + 26, "20日は駅伝とM-1、24日からフィギュア", 26, "sans", True, OLIVE)
p.hline(MX, RIGHT, ty + 40, OLIVE, 2)
p.para(MX, ty + 78, "12月20日（日よう日）は、昼に高校駅伝、夜に M-1の決勝でした。スポーツとお笑いの1日でした。", 20.5, "serif", False, INK, RIGHT - MX, 1.42)
p.para(MX, ty + 138, "23日（水よう日）は天皇杯準々決勝、24日（木よう日）はフィギュアの開幕とスーパームーンです。", 20.5, "serif", False, INK, RIGHT - MX, 1.42)
p.para(MX, ty + 198, "箱根駅伝は、1月2日（土よう日）と3日（日よう日）です。区間エントリーは、12月29日（火よう日）です。", 20.5, "serif", False, INK, RIGHT - MX, 1.42)

ey = 1840
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, seg_title("練習　Exercícios da página 4"), 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, mark_reader("Respostas na página 8. Níveis misturados; procura pelo número."), 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P4-ex")
e.head("A　理解", 25)
e.bridge("第4版の文章を読んで、正しい答えを選んでください。")
e.ex("B1", "escolha múltipla", "C", "Nacional de patinagem a partir de 24 de dezembro",
     "全日本フィギュアはいつからですか。 A. 12月20日　B. 12月23日　C. 12月24日", size=19, gap=6)
e.ex("B1", "escolha múltipla", "A", "O nacional de patinagem é em Osaka",
     "全日本フィギュアは、どこで行われますか。 A. 大阪　B. 京都　C. 東京", size=19, gap=6)
e.ex("B1", "escolha múltipla", "B", "Programa livre feminino: 26 de dezembro",
     "女子のフリーはいつですか。 A. 12月25日　B. 12月26日　C. 12月27日", size=19, gap=6)
e.ex("B1", "escolha múltipla", "C", "Ekiden escolar: 58 escolas em cada categoria, masculina e feminina",
     "高校駅伝には、何校が出ましたか。 A. 10校　B. 47校　C. 男女各58校", size=19, gap=6)
e.ex("B1", "escolha múltipla", "A", "Quartos de final da Taça do Imperador: 23 de dezembro",
     "天皇杯の準々決勝はいつですか。 A. 12月23日　B. 12月24日　C. 12月27日", size=19, gap=6)
e.head("B　数字", 25)
e.bridge("第4版の数字を入れてください。")
e.ex("B1", "completar", "95", "95.ª edição do nacional de patinagem",
     "全日本フィギュアは、第 ___ 回大会です。", instr="completa", size=19, gap=6)
e.ex("B1", "completar", "58", "Ekiden escolar: 58 escolas em cada categoria, masculina e feminina",
     "高校駅伝には、男女各 ___ 校が出ました。", instr="completa", size=19, gap=6)
e.ex("B1", "completar", "21.0975", "Ekiden feminino: 21,0975 km",
     "女子の駅伝は ___ kmです。", instr="completa", size=19, gap=6)
e.ex("B1", "completar", "42.195", "Ekiden masculino: 42,195 km",
     "男子の駅伝は ___ kmです。", instr="completa", size=19, gap=6)
e.ex("B1", "completar", "2", "Meias-finais do râguebi universitário: 2 de janeiro",
     "大学ラグビーの準決勝は、1月 ___ 日です。", instr="completa", size=19, gap=6)
e.head("C　ことばと記録", 25)
e.bridge("第4版の記事から答えてください。")
e.ex("B1", "escolha múltipla", "B", "A banda tasuki é o testemunho do ekiden",
     "「タスキ」とは何ですか。 A. 駅伝の走る区切り　B. リレーのバトン　C. 優勝のトロフィー", size=19, gap=6)
e.ex("B1", "escolha múltipla", "C", "Campeões individuais masculinos e femininos têm prioridade para o Mundial de 2027",
     "男女シングルスの優勝者は、何の代表に優先して選ばれますか。 A. 紅白　B. M-1　C. 世界選手権", size=19, gap=6)
e.ex("B1", "escolha múltipla", "A", "Ekiden de Hakone: 2 e 3 de janeiro",
     "箱根駅伝はいつですか。 A. 1月2日と3日　B. 12月20日　C. 12月29日", size=19, gap=6)
e.ex("B1", "escolha múltipla", "B", "Programa livre masculino: 27 de dezembro",
     "男子のフリーはいつですか。 A. 12月26日　B. 12月27日　C. 12月25日", size=19, gap=6)
e.head("D　正しい・正しくない", 25)
e.bridge("文が正しければ○、正しくなければ×を書いてください。")
e.ex("B1", "verdadeiro ou falso", "×", "O nacional é em Osaka, não em Tóquio",
     "全日本フィギュアは、東京で行われます。", instr="verdadeiro ou falso", size=19, gap=6)
e.ex("B1", "verdadeiro ou falso", "○", "Ekiden feminino: 5 troços",
     "女子の駅伝は、5区間です。", instr="verdadeiro ou falso", size=19, gap=6)
e.ex("B1", "verdadeiro ou falso", "○", "Quartos de final da Taça do Imperador: 23 de dezembro",
     "天皇杯の準々決勝は、12月23日です。", instr="verdadeiro ou falso", size=19, gap=6)
e.ex("B1", "verdadeiro ou falso", "×", "Ekiden escolar: 20 de dezembro, não 19",
     "高校駅伝は、12月19日に行われました。", instr="verdadeiro ou falso", size=19, gap=6)
e.head("E　もう一度読もう", 25)
e.para("フィギュアは 24日から 27日、駅伝は 20日、天皇杯は 23日です。日付を声に出して、もう一度読みましょう。スポーツの年末は、忙しいです。", 20.5)
e.end_report()
p.foot(4)
p.save(f"{OUT}/p4-supotsu.svg")
print("P4 saved, exercises so far:", len(REG))
