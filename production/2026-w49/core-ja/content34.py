# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.expanduser("~/workspace/weekly-git/production/2026-w49/core-ja/svg")
os.makedirs(OUT, exist_ok=True)

# ================= P3　文化 (A2→B1) =================
CURPAGE[0] = 3
p = BSPage4()
p.band("文化　ぶんか", "Lucerna", "レベル A2→B1　FNS歌謡祭と紅白　FNS歌谣祭与红白")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1500, tag="P3-feature")
f.title("歌の祭典、12月2日", 37)
f.byline("Lucerna編集部　読むレベル：A2→B1")
f.para("FNS歌謡祭は、2日（水よう日）です。2026年は、第55回です。12月2日（水よう日）の18時30分から23時18分まで、生放送です。")
f.para("司会は、相葉雅紀さんと井上清華さんです。第1夜には、Snow Man、Number_i、M!LK、乃木坂46、JO1、Stray Kids、ゆず、緑黄色社会などが出ます。第1弾は36組です。第2夜は、12月9日（水よう日）です。")
f.para("紅白歌合戦の出演者も、11月13日に発表されました。41組が出ます。初めて出るのは、7組です。=LOVE、CUTIE STREET、Ayumu Imazu、Aぇ! group、EBiDAN、マカロニえんぴつ、モナキです。テーマは、「こえていこう、歌とともに。」です。司会は、堺雅人さん、二宮和也さん、芦田愛菜さん、鈴木奈穂子さんです。放送は、12月31日（木よう日）の19時20分から23時45分までです。")
f.para("12月は、イルミネーションの季節です。東京ミッドタウン日比谷のイルミネーションは、11月12日から2027年2月28日までです。日比谷公園のイルミネーションは、11月12日から12月20日までです。六本木けやき坂のイルミネーションは、12月25日までです。丸の内のイルミネーションは、2027年2月14日まで楽しめます。")
f.gloss("生放送 直播　司会 主持人　出演者 出演者　テーマ 主题。")
f.head("歌とことば", 25)
f.para("M!LKの『好きすぎて滅！』は、流行語のノミネートにも入っています。モナキも、ノミネートに入っています。歌と流行語は、今年の同じ話題です。（5面）")
f.gloss("入っている 被列入。")
f.end_report()

# col 3: illumination image + calendar + あなた
ix = COLX[3]
image(p, "tokyo-tower-illumination.jpg", ix, 200, CW, 290)
cy3 = caption(p, ix, 490, CW, "東京タワーとクリスマスのイルミネーション。12月は、街が光ります。",
              "写真：Syced — CC0（Wikimedia Commons、2024年）")
cal = ["1日（火）映画の日・流行語の発表",
       "2日（水）FNS歌謡祭 第1夜",
       "3日（木）M-1準決勝",
       "4日（金）・5日（土）・6日（日）J1第18節",
       "6日（日）大阪の紅葉",
       "9日（水）FNS歌謡祭 第2夜（予告）"]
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
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("你呢？FNS歌谣祭想听谁的歌？写两句日语寄来。", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(ix, ey3, CW, eh, fill=BOX)
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "あなたは？　说说你自己", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(ix + 22, yy3 + 20, "你呢？FNS歌谣祭想听谁的歌？写两句日语寄来。", 20, "sans", False, GREY, CW - 44, 1.42)
print("P3 col3 ends", ey3 + eh)

# ---- P3 exercises ----
ey = 1580
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "練習　第3版练习", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "答案见第8版　题目可跨级混排，按题号找答案", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P3-ex")
e.head("A　理解", 25)
e.bridge("第3版の文章を読んで、正しい答えを選んでください。")
e.ex("A2", "单选", "A", "FNS歌谣祭第1夜在12月2日（周三）",
     "FNS歌謡祭の第1夜はいつですか。 A. 12月2日　B. 12月9日　C. 12月31日", size=19, gap=6)
e.ex("A2", "单选", "A", "FNS主持人是相叶雅纪与井上清华",
     "FNS歌謡祭の司会はだれですか。 A. 相葉雅紀と井上清華　B. 堺雅人と芦田愛菜　C. 櫻井翔と二宮和也", size=19, gap=6)
e.ex("B1", "单选", "A", "红白首次出场7组",
     "紅白の初出場は何組ですか。 A. 7組　B. 41組　C. 36組", size=19, gap=6)
e.ex("B1", "单选", "A", "红白播出在12月31日",
     "紅白の放送はいつですか。 A. 12月31日　B. 12月2日　C. 12月9日", size=19, gap=6)
e.ex("A2", "单选", "A", "日比谷公园灯饰到12月20日",
     "日比谷公園のイルミネーションはいつまでですか。 A. 12月20日　B. 12月25日　C. 2月28日", size=19, gap=6)
e.head("B　ことば", 25)
e.bridge("言葉や数字を入れてください。")
e.ex("A2", "完成句子", "55", "2026年FNS歌谣祭是第55届",
     "FNS歌謡祭は、2026年で第 ___ 回です。", instr="填空", size=19, gap=6)
e.ex("A2", "完成句子", "36", "第1批出演36组",
     "FNS歌謡祭の第1弾の出演者は ___ 組です。", instr="填空", size=19, gap=6)
e.ex("B1", "完成句子", "41", "红白共41组出演",
     "紅白には ___ 組が出ます。", instr="填空", size=19, gap=6)
e.ex("B1", "完成句子", "20", "日比谷公园灯饰到12月20日",
     "日比谷公園のイルミネーションは12月 ___ 日までです。", instr="填空", size=19, gap=6)
e.ex("A2", "完成句子", "司会", "主持人是相叶雅纪与井上清华",
     "FNS歌謡祭の ___ は、相葉雅紀さんと井上清華さんです。", instr="填空", size=19, gap=6)
e.head("C　文を作りましょう", 25)
e.bridge("言葉を並べて、正しい文を作ってください。")
e.ex("B1", "造句", "FNS歌謡祭は12月2日です。", "主语＋时间",
     "FNS歌謡祭は / 12月2日です → ___", instr="造句", size=19, gap=6)
e.ex("A2", "造句", "紅白は12月31日に放送されます。", "主语＋时间＋动词",
     "紅白は / 12月31日に / 放送されます → ___", instr="造句", size=19, gap=6)
e.ex("B1", "造句", "イルミネーションを見に行きます。", "宾语＋动词",
     "イルミネーションを / 見に行きます → ___", instr="造句", size=19, gap=6)
e.ex("B1", "造句", "モナキは紅白に初めて出ます。", "主语＋副词＋动词",
     "モナキは / 紅白に / 初めて出ます → ___", instr="造句", size=19, gap=6)
e.head("D　ペアにしましょう", 25)
e.match_set("B1", "词汇配对",
            ["FNS歌謡祭", "紅白歌合戦", "イルミネーション", "生放送"],
            ["街の明かりの飾り",
             "12月2日の歌の祭典",
             "大みそかの歌の番組",
             "その場で放送すること"],
            ["b", "c", "a", "d"],
            ["FNS歌謡祭＝12月2日的歌唱庆典 b", "紅白歌合戦＝除夕夜的歌唱节目 c", "イルミネーション＝街头的灯光装饰 a", "生放送＝现场直播 d"],
            instr="把词和释义配对")
e.end_report()
p.foot(3)
p.save(f"{OUT}/p3-bunka.svg")
print("P3 saved, exercises so far:", len(REG))

# ================= P4　スポーツ (B1) =================
CURPAGE[0] = 4
p = BSPage4()
p.band("スポーツ　体育", "Lucerna", "レベル B1　大の里優勝とNHK杯　大之里夺冠与NHK杯")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1440, tag="P4-feature")
f.title("大の里、横綱で初連覇", 37)
f.byline("Lucerna編集部　読むレベル：B1")
f.para("大の里が優勝しました。13勝2敗です。千秋楽は、11月22日（日よう日）、福岡国際センターです。")
f.para("結びの一番で、大の里は豊昇龍に押し出しで勝ちました。若元春と13勝2敗で並びました。優勝決定戦で、大の里は若元春に渡し込みで勝ちました。")
f.para("2場所連続の優勝です。第7回目の優勝です。横綱になって初めての連覇です。九州場所で初めての優勝です。前の場所は、秋場所でした。")
f.para("豊昇龍は、9勝6敗です。熱海富士は、11勝4敗です。若元春は、13勝2敗です。優勝決定戦で負けました。")
f.para("大の里は、23日の会見で、来年の目標を話しました。14勝と、全勝優勝です。")
f.gloss("結びの一番 最后一场　押し出し 推出　渡し込み 相扑招式　連覇 连续夺冠。")
f.box("九州場所の記録　千秋楽まで", [
    ("初日（8日）— 大の里 ●、豊昇龍 ○", "serif", False, INK, 20, 1.35),
    ("9日目（16日）— 大の里 ○、豊昇龍 ●", "serif", False, INK, 20, 1.35),
    ("千秋楽（22日）— 大の里 ○、13勝2敗で優勝", "serif", False, INK, 20, 1.35),
    ("決定戦 — 大の里 ○、若元春 ●", "serif", False, INK, 20, 1.35),
    ("豊昇龍 — 9勝6敗", "serif", False, INK, 20, 1.35),
    ("熱海富士 — 11勝4敗", "serif", False, INK, 20, 1.35),
    ("若元春 — 13勝2敗", "serif", False, INK, 20, 1.35),
])
f.para("前号（VOL.5）では、9日目までの結果をお知らせしました。今号で、千秋楽の結果をお知らせします。")
f.gloss("前号 上一期　星取 战绩。")
f.end_report()

# col 3: yokozuna box + words box
ix = COLX[3]
ys = ["大の里 — 初日 ●、それでも13勝2敗で優勝",
      "豊昇龍 — 9勝6敗、結びで敗れました",
      "若元春 — 13勝2敗、決定戦で敗れました"]
sy3 = 200
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in ys) + 32
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "横綱の15日間", 24, "sans", True, OLIVE)
yy3 += 52
for t in ys:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ws = ["優勝 — いちばんになること",
      "連覇 — 2回続けて優勝すること",
      "決定戦 — 優勝を決める一番"]
wy3 = sy3 + sh + 26
wh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in ws) + 32
p.rect(ix, wy3, CW, wh, fill=BOX)
yy3 = wy3 + 16
p.text(ix + 22, yy3 + 26, "相撲のことば", 24, "sans", True, OLIVE)
yy3 += 52
for t in ws:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ot = "●は負け、○は勝ちです。優勝決定戦は、同じ星の力士が優勝を決める一番です。"
oy = wy3 + wh + 26
oh = 62 + len(wrap(ot, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("※記録は各日の報道によるものです。千秋楽までの結果です。", "serif", False, 19.5, CW - 44)) * 27 + 20 + 8
p.rect(ix, oy, CW, oh, fill=BOX)
yy3 = oy + 16
p.text(ix + 22, yy3 + 26, "●と○の意味", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, ot, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(ix + 22, yy3 + 20, "※記録は各日の報道によるものです。千秋楽までの結果です。", 19.5, "serif", False, GREY, CW - 44, 1.38)
print("P4 col3 ends", oy + oh)

# ---- closing strip (full width) ----
ty = 1490
p.text(MX, ty + 26, "千秋楽は22日（日） — 大の里が優勝しました", 26, "sans", True, OLIVE)
p.hline(MX, RIGHT, ty + 40, OLIVE, 2)
p.para(MX, ty + 78, "13勝2敗、2場所連続の優勝です。横綱として初めての連覇です。来年の目標は、14勝と全勝優勝です。", 20.5, "serif", False, INK, RIGHT - MX, 1.42)
p.para(MX, ty + 138, "NHK杯は、11月27日（金よう日）から29日（日よう日）まで、東京で開かれました。結果は、___ です。（TO-FILL：11月29日以後の結果を入れます）", 20.5, "serif", False, INK, RIGHT - MX, 1.42)
p.para(MX, ty + 198, "J1は、12月4日（金よう日）から6日（日よう日）まで第18節です。2026-27シーズンは秋春制で、2027年6月7日まで続きます。最終節ではありません。結果は、___ です。（TO-FILL：12月4日・5日・6日以後の結果を入れます）", 20.5, "serif", False, INK, RIGHT - MX, 1.42)

# ---- P4 exercises ----
ey = 1840
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "練習　第4版练习", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "答案见第8版　题目可跨级混排，按题号找答案", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P4-ex")
e.head("A　理解", 25)
e.bridge("第4版の文章を読んで、正しい答えを選んでください。")
e.ex("B1", "单选", "A", "千秋乐在11月22日（周日）",
     "千秋楽はいつですか。 A. 11月22日　B. 11月16日　C. 12月1日", size=19, gap=6)
e.ex("B1", "单选", "A", "最后一场输给大之里的是丰升龙",
     "結びの一番で大の里に敗れたのはだれですか。 A. 豊昇龍　B. 若元春　C. 熱海富士", size=19, gap=6)
e.ex("B1", "单选", "A", "决定战中大之里战胜若元春",
     "優勝決定戦で大の里に敗れたのはだれですか。 A. 若元春　B. 豊昇龍　C. 霧島", size=19, gap=6)
e.ex("B1", "单选", "A", "这是大之里第7次优胜",
     "大の里は、何回目の優勝ですか。 A. 7回目　B. 2回目　C. 13回目", size=19, gap=6)
e.ex("B1", "单选", "A", "丰升龙9胜6负",
     "豊昇龍は何勝何敗ですか。 A. 9勝6敗　B. 13勝2敗　C. 11勝4敗", size=19, gap=6)
e.head("B　数字", 25)
e.bridge("第4版の数字を入れてください。")
e.ex("B1", "完成句子", "13", "大之里赢了13场",
     "大の里の勝ち星は ___ です。", instr="填空", size=19, gap=6)
e.ex("B1", "完成句子", "2", "大之里输了2场",
     "大の里の負け星は ___ です。", instr="填空", size=19, gap=6)
e.ex("B1", "完成句子", "7", "这是大之里第7次优胜",
     "大の里は、第 ___ 回目の優勝です。", instr="填空", size=19, gap=6)
e.ex("B1", "完成句子", "22", "千秋乐在11月22日",
     "千秋楽は11月 ___ 日です。", instr="填空", size=19, gap=6)
e.ex("B1", "完成句子", "11", "热海富士赢了11场",
     "熱海富士の勝ち星は ___ です。", instr="填空", size=19, gap=6)
e.head("C　ことばと記録", 25)
e.bridge("第4版の記事から答えてください。")
e.ex("B1", "单选", "A", "连霸＝连续两次夺冠",
     "「連覇」とは何ですか。 A. 2回続けて優勝すること　B. 初めての優勝　C. 引き分け", size=19, gap=6)
e.ex("B1", "单选", "A", "决定战＝决定优胜的一场",
     "「決定戦」とは何ですか。 A. 優勝を決める一番　B. 初日の一番　C. 練習", size=19, gap=6)
e.ex("B1", "单选", "A", "九州场所在福冈国际中心",
     "九州場所はどこですか。 A. 福岡国際センター　B. 横浜スタジアム　C. 東京ドーム", size=19, gap=6)
e.ex("B1", "单选", "A", "大之里明年的目标是14胜与全胜优胜",
     "大の里の来年の目標は何ですか。 A. 14勝と全勝優勝　B. 13勝2敗　C. 引退", size=19, gap=6)
e.head("D　正しい・正しくない", 25)
e.bridge("文が正しければ○、正しくなければ×を書いてください。")
e.ex("B1", "判断对错", "×", "大之里首日输了",
     "大の里は、初日に勝ちました。", instr="判断", size=19, gap=6)
e.ex("B1", "判断对错", "○", "大之里连续两个场所夺冠",
     "大の里は、2場所連続で優勝しました。", instr="判断", size=19, gap=6)
e.ex("B1", "判断对错", "○", "若元春13胜2负",
     "若元春は、13勝2敗です。", instr="判断", size=19, gap=6)
e.ex("B1", "判断对错", "×", "优胜在千秋乐才决定",
     "優勝は、千秋楽の前に決まっていました。", instr="判断", size=19, gap=6)
e.end_report()
p.foot(4)
p.save(f"{OUT}/p4-supotsu.svg")
print("P4 saved, exercises so far:", len(REG))
