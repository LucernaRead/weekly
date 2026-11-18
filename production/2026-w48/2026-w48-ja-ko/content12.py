# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P1　表紙 (A2) =================
CURPAGE[0] = 1
p = BSPage4()

# top strip
p.text(MX, 92, "VOL.5　第5号", 23, "sans", True, OLIVE)
p.text(975, 92, "毎週、日本語で　매주　日本人が読んでいる日本語を読む", 21, "sans", False, GREY, anchor="middle")
p.text(RIGHT, 92, "2026年11月23日（月）〜29日（日）", 23, "sans", False, GREY, anchor="end")
p.hline(MX, RIGHT, 112, OLIVE, 1.6)
p.text(975, 262, "Lucerna", 196, family="UnifrakturMaguntia", anchor="middle")
p.text(975, 330, "日本語版　VOL.5　勤労感謝の日　黒い金曜日　相撲　紅葉", 40, "serif", True, INK, anchor="middle")
p.text(975, 372, "日本語を学ぶ人のための週刊新聞 — 本物の日本を、日本語で", 19, "sans", False, GREY, anchor="middle")
p.hline(MX, RIGHT, 420, OLIVE, 2)
moth(p, 975, 420)

# band
p.rect(MX, 470, RIGHT - MX, 118, fill=CLOTH)
p.text(MX + 30, 524, "3連休の月よう日は祝日！", 36, "sans", True, ONCLOTH)
p.text(MX + 30, 568, "11月23日（月）は勤労感謝の日、27日（金）はブラックフライデーです。", 23, "serif", False, ONCLOTH)
p.text(RIGHT - 30, 524, "월요일은 근로감사의 날이에요", 24, "sans", True, GOOSE, anchor="end")
p.text(RIGHT - 30, 568, "9일째까지 4명이 8–1　4면 참조", 21, "sans", False, GOOSE, anchor="end")

# ---- headline (span cols 0-2) ----
hy = 590
p.text(MX, hy + 26, "トップニュース　톱 뉴스", 22, "sans", True, OLIVE)
hy = p.para(MX, hy + 92, "勤労感謝の日と、黒い金よう日", 56, "serif", True, INK, 1388, 1.06)
p.text(MX, hy + 30, "働く人にありがとう、と言う日 — 11月の最後の3連休です", 25, "serif", False, GREY)
hy += 46
p.text(MX, hy + 28, "Lucerna編集部　読むレベル：A2", 20, "sans", False, GREY)
hy += 48
f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], hy, 1828, tag="P1-headline")
f.para("23日（月よう日）は、勤労感謝の日です。働く人に、ありがとう、と言う日です。2026年の11月の3連休は、21日（土よう日）から始まります。今年最後の3連休です。")
f.para("27日（金よう日）は、ブラックフライデーです。アメリカの感謝祭の次の日です。日本では、11月20日ごろから、大きなセールが始まっています。")
f.para("大相撲の九州場所は、9日目まで終わりました。9日目まで、4人が8勝1敗で並んでいます。大の里、霧島、熱海富士、若元春です。千秋楽は、22日（日よう日）です。優勝は、まだ決まっていません。")
f.para("紅葉の見頃は、東京へ移っています。日本気象株式会社の11月4日の予報では、東京の紅葉は11月30日ごろ、大阪は12月6日ごろです。イチョウは、東京が11月29日ごろ、大阪が11月27日ごろです。")
f.para("『Lucerna』日本語版の第5号です。今週も、本物の日本のニュースを、やさしい日本語でお届けします。どうぞ楽しんでください！")
f.gloss("勤労感謝の日 근로감사의 날　3連休 연휴　感謝祭 추수감사절　千秋楽 마지막 날　見頃 가장 보기 좋은 시기.")
f.box("数字で見る今週　숫자로 보는 이번 주", [
    ("23 — 勤労感謝の日は11月23日（月）です", "serif", False, INK, 20, 1.35),
    ("27 — ブラックフライデーは11月27日（金）です", "serif", False, INK, 20, 1.35),
    ("30 — 東京の紅葉は11月30日ごろです", "serif", False, INK, 20, 1.35),
    ("1 — 流行語のトップテンは12月1日（火）です", "serif", False, INK, 20, 1.35),
])
f.head("今すぐ練習　지금 바로 연습", 25)
f.ex("A2", "빈칸 채우기", "23", "근로감사의 날은 11월 23일 월요일이에요",
     "勤労感謝の日は11月 ___ 日（月よう日）です。", size=19.5, gap=6)
f.ex("A2", "빈칸 채우기", "27", "블랙 프라이데이는 11월 27일 금요일이에요",
     "ブラックフライデーは11月 ___ 日（金よう日）です。", size=19.5, gap=6)
f.ex("A2", "빈칸 채우기", "30", "도쿄 단풍은 11월 30일경 절정이에요",
     "東京の紅葉は11月 ___ 日ごろです。", size=19.5, gap=6)
f.ex("A2", "빈칸 채우기", "4", "9일째까지 네 명이 8–1이에요",
     "9日目まで、___ 人が8勝1敗です。", size=19.5, gap=6)
f.ex("A2", "빈칸 채우기", "1", "유행어 톱10은 12월 1일에 발표돼요",
     "流行語のトップテンは、12月 ___ 日に発表されます。", size=19.5, gap=6)
f.ex("A2", "빈칸 채우기", "勤労感謝の日", "11월 23일은 근로감사의 날이에요",
     "11月23日は「___」の日です。", size=19.5, gap=6)
f.end_report()

# ---- trend box (col 3) ----
gx, gw = COLX[3], CW
gy = 590
p.rect(gx, gy, gw, 700, fill=BOX)
p.text(gx + 22, gy + 40, "今週のトレンド", 27, "sans", True, OLIVE)
p.text(gx + 22, gy + 76, "日本の「今、熱い話題」", 24, "sans", True, OLIVE)
p.text(gx + 22, gy + 106, "発表と予報の日付つきでお届けします", 19, "sans", False, GREY)
topics = [
    "相撲九州場所 — 9日目まで4人が8勝1敗",
    "勤労感謝の日 — 23日（月）",
    "ブラックフライデー — 27日（金）",
    "紅葉の見頃 — 東京は30日ごろ",
]
byy = gy + 150
for i, t in enumerate(topics):
    yy_t = p.para(gx + 22, byy + 22, f"{i+1}. {t}", 20, "serif", True, INK, gw - 44, 1.32)
    byy = yy_t + 26
yy_n = p.para(gx + 22, byy + 24, "相撲の結果は、スポーツ報知とスポニチの報道（11月15日〜16日）です。", 19, "serif", False, GREY, gw - 44, 1.35)
yy_n2 = p.para(gx + 22, yy_n + 24, "紅葉の予報は、日本気象株式会社の発表（11月4日）です。", 19, "serif", False, GREY, gw - 44, 1.35)
p.text(gx + 22, gy + 636, "出典：各発表・予報の日付は記事の中にあります", 17, "sans", False, GREY)
p.text(gx + 22, gy + 664, "출처와 날짜는 기사에 있어요", 19, "sans", False, GREY)

# ---- contents (col 3) ----
sy = 1306
p.rect(gx, sy, gw, 330, fill=BOX)
p.text(gx + 22, sy + 40, "この号の内容　이번 호 내용", 24, "sans", True, OLIVE)
som = [
    ("2面", "勤労感謝の日と3連休", "A2"),
    ("3面", "ブラックフライデー", "A2→B1"),
    ("4面", "相撲9日目まで", "B1"),
    ("5面", "流行語30と紅葉の写真", "B1"),
    ("6面", "紅葉は東京へ", "B2"),
    ("7面", "勤労感謝と流行語", "A2→B2"),
    ("8面", "テストと答え", "모든 수준"),
]
yy = sy + 82
for pg, t, lv in som:
    p.text(gx + 22, yy, pg, 21, "sans", True, OLIVE)
    p.text(gx + 108, yy, t, 20, "serif", False, INK)
    p.text(gx + gw - 22, yy, lv, 18, "sans", True, OLIVE, anchor="end")
    yy += 37

# ---- word of the week (col 3) ----
my = 1646
p.text(gx, my + 24, "今週のことば　이번 주 단어", 22, "sans", True, OLIVE)
p.hline(gx, gx + gw, my + 38, OLIVE, 2)
y2 = p.para(gx, my + 76, "「勤労感謝（きんろうかんしゃ）」 — 働く人に、ありがとう、と言う日です。11月23日の祝日です。", 21.5, "serif", False, INK, gw, 1.4)
p.para(gx, y2 + 28, "근로감사의 날 = 11월 23일.", 19, "sans", False, GREY, gw, 1.35)

# ---- row B ----
p.hline(MX, RIGHT, 1884, LINE, 1.2)
iy = 1908
ix, iw = span_x(0, 2)
image(p, "hokusai-rice.jpg", ix, iy, iw, 320)
caption(p, ix, iy + 320, iw,
        "葛飾北斎の浮世絵。秋の収穫です。勤労感謝の日は、もと収穫を祝う祭りです。（2面）",
        "가쓰시카 호쿠사이 — CC0 (클리블랜드 미술관, Wikimedia Commons)")
# col 2 mini feature
f2 = Flow(p, [(COLX[2], CW)], 1908, 2290, tag="P1-ryukougo")
f2.head("流行語の発表は12月1日", 25)
f2.para("「新語・流行語大賞」のトップテンと大賞は、12月1日（火よう日）午後2時に、東京會舘で発表されます。11月5日から30日まで、トップテンの予想キャンペーンもあります。（5面）", 22.5)
f2.end_report()
# col 3 brief box
bx = COLX[3]
p.rect(bx, 1908, CW, 430, fill=BOX)
p.text(bx + 22, 1938, "短いニュース　짧은 뉴스", 24, "sans", True, OLIVE)
brefs = [
    ("相撲", "9日目まで、4人が8勝1敗で並んでいます。（4面）"),
    ("紅葉", "東京の紅葉は30日ごろ、大阪は12月6日ごろです。（6面）"),
    ("J1", "J1は28日・29日に第17節です。（4面）"),
]
byy = 1968
for h, b in brefs:
    p.text(bx + 22, byy + 22, h, 20, "sans", True, OLIVE)
    byy = p.para(bx + 22, byy + 50, b, 20, "serif", False, INK, CW - 44, 1.36) + 8

# ---- lightning quiz ----
qy = 2346
p.hline(MX, RIGHT, qy, OLIVE, 2)
p.text(MX, qy + 36, "クイズ　순간 퀴즈", 26, "sans", True, OLIVE)
p.text(RIGHT, qy + 36, "1면을 읽고 고르세요　답은 8면", 20, "sans", False, GREY, anchor="end")
qf = Flow(p, [(COLX[i], CW) for i in range(4)], qy + 54, 2540, tag="P1-quiz")
qf.ex("A2", "객관식", "A", "근로감사의 날은 11월 23일 월요일이에요",
      "勤労感謝の日はいつですか。 A. 23日（月）　B. 27日（金）　C. 29日（日）", size=21)
qf.ex("A2", "객관식", "B", "블랙 프라이데이는 11월 27일 금요일이에요",
      "ブラックフライデーはいつですか。 A. 23日（月）　B. 27日（金）　C. 30日（月）", size=21)
qf.ex("A2", "객관식", "C", "9일째까지 네 명이 8–1이에요",
      "9日目まで、何人が8勝1敗ですか。 A. 2人　B. 3人　C. 4人", size=21)
qf.ex("A2", "객관식", "B", "도쿄 단풍은 11월 30일경 절정이에요",
      "東京の紅葉はいつごろですか。 A. 11月29日　B. 11月30日ごろ　C. 12月14日", size=21)
qf.end_report()
p.foot(1)
p.save(f"{OUT}/p1-hyoushi.svg")
print("P1 saved, exercises so far:", len(REG))

# ================= P2　生活 (A2) =================
CURPAGE[0] = 2
p = BSPage4()
p.band("生活　くらし", "Lucerna", "レベル A2　勤労感謝の日と3連休　근로감사의 날과 연휴")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1540, tag="P2-feature")
f.title("働く人に、ありがとう", 37)
f.byline("Lucerna編集部　読むレベル：A2")
f.para("勤労感謝の日は、働く人にありがとうと言う日です。11月23日の祝日です。家族や友達に、ありがとう、と伝える人もいます。")
f.para("勤労感謝の日は、もと秋の収穫を祝う祭り、新嘗祭です。米や野菜の収穫に感謝する日でした。今も、食べ物に感謝する日です。")
f.para("11月の3連休は、今年最後の3連休です。3連休は、21日（土よう日）から23日（月よう日）までです。12月は、祝日がありません。")
f.gloss("収穫 수확　新嘗祭 니이나메사이 (수확 축제)　感謝 감사　祝日 공휴일.")
f.head("3連休の楽しみ方", 25)
f.para("3連休には、紅葉を見に行く人もいます。東京のイチョウは、11月29日ごろ見頃です。家でゆっくり休む人もいます。")
f.para("23日は、勤労感謝の日です。働く人に、ありがとう、と言いましょう。")
f.gloss("ゆっくり 천천히　休む 쉬다.")
f.end_report()

# col 3: numbers box + words box + あなた (sequential, measured)
ix = COLX[3]
nums = ["23日 — 勤労感謝の日は11月23日（月）です",
        "3日 — 3連休は21日から23日までです",
        "12月 — 12月は祝日がありません",
        "7日 — 次の節気、大雪は12月7日です"]
sy3 = 200
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in nums) + 32
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "勤労感謝の日の数字", 24, "sans", True, OLIVE)
yy3 += 52
for t in nums:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
fc = ["勤労感謝 — 働く人にありがとうと言うこと",
      "3連休 — 土・日・祝日の3日の休み",
      "新嘗祭 — 秋の収穫を祝う祭り"]
fy3 = sy3 + sh + 26
fh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in fc) + 32
p.rect(ix, fy3, CW, fh, fill=BOX)
yy3 = fy3 + 16
p.text(ix + 22, yy3 + 26, "11月のことば", 24, "sans", True, OLIVE)
yy3 += 52
for t in fc:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ey3 = fy3 + fh + 26
etvous = "あなたは？3連休に、何をしたいですか。日本語で2文、書いて、送ってください。"
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("연휴에 무엇을 하고 싶어요? 일본어로 두 문장을 써서 보내주세요.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(ix, ey3, CW, eh, fill=BOX)
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "あなたは？　이제 당신 차례", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(ix + 22, yy3 + 20, "연휴에 무엇을 하고 싶어요? 일본어로 두 문장을 써서 보내주세요.", 20, "sans", False, GREY, CW - 44, 1.42)
print("P2 col3 ends", ey3 + eh)

# ---- season words strip ----
dy = 1566
p.hline(MX, RIGHT, dy - 12, OLIVE, 2)
p.text(MX, dy + 28, "11月のことば　11월의 단어", 28, "sans", True, OLIVE)
p.text(RIGHT, dy + 28, "勤労感謝と秋の4つの言葉　근로감사의 날과 가을의 네 단어", 20, "sans", False, GREY, anchor="end")
words = [
    ("勤労感謝（きんろうかんしゃ）", "働く人にありがとうと言うこと", "일하는 사람들에게 고마움 전하기"),
    ("3連休（さんれんきゅう）", "土・日・祝日の3日の休み", "토요일, 일요일, 공휴일"),
    ("感謝祭（かんしゃさい）", "アメリカの11月の祝日", "미국의 11월 명절"),
    ("ブラックフライデー", "感謝祭の次の日の大セール", "추수감사절 다음 날 세일"),
]
for i, (t, lab, cn) in enumerate(words):
    bx = COLX[i]
    p.rect(bx, dy + 52, CW, 150, fill=BOX)
    p.text(bx + 22, dy + 106, t, 28, "serif", True, OLIVE)
    yy = p.para(bx + 22, dy + 140, lab, 20.5, "serif", False, INK, CW - 44, 1.32)
    p.para(bx + 22, yy + 19, cn, 19, "sans", False, GREY, CW - 44, 1.3)
p.para(MX, dy + 234, "文で覚えましょう：『23日に、働く人にありがとうと言います。』", 20.5, "serif", False, INK, RIGHT - MX, 1.42)

# ---- P2 exercises ----
ey = dy + 250
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "練習　2면 연습", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "답은 8면　수준이 섞여 있어요 — 번호를 찾으세요", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P2-ex")
e.head("A　理解", 25)
e.bridge("第2版の文章を読んで、正しい答えを選んでください。")
e.ex("A2", "객관식", "A", "근로감사의 날은 일하는 사람들에게 고마움을 전하는 날이에요",
     "勤労感謝の日は、何の日ですか。 A. 働く人にありがとうと言う日　B. 新しい年　C. 夏祭り", size=19, gap=6)
e.ex("A2", "객관식", "B", "연휴는 11월 21일부터 23일까지예요",
     "3連休は、いつからいつまでですか。 A. 23日〜25日　B. 21日〜23日　C. 27日〜29日", size=19, gap=6)
e.ex("A2", "객관식", "A", "니이나메사이 수확 축제에서 왔어요",
     "勤労感謝の日は、もと何ですか。 A. 秋の収穫を祝う祭り　B. 春の祭り　C. 海の祭り", size=19, gap=6)
e.ex("A2", "객관식", "B", "12월에는 공휴일이 없어요",
     "12月は、祝日がありますか。 A. あります　B. ありません　C. 3つあります", size=19, gap=6)
e.ex("A2", "객관식", "B", "도쿄 은행나무는 11월 29일경 절정이에요",
     "東京のイチョウの見頃はいつごろですか。 A. 11月23日　B. 11月29日ごろ　C. 12月7日", size=19, gap=6)
e.head("B　ことば", 25)
e.bridge("言葉や数字を入れてください。")
e.ex("A2", "빈칸 채우기", "勤労感謝の日", "11월 23일은 근로감사의 날이에요",
     "11月23日は「___」の日です。", instr="빈칸 채우기", size=19, gap=6)
e.ex("A2", "빈칸 채우기", "新嘗祭", "니이나메사이는 가을 수확 축제예요",
     "秋の収穫を祝う祭りを「___」と言います。", instr="빈칸 채우기", size=19, gap=6)
e.ex("A2", "빈칸 채우기", "23", "근로감사의 날은 11월 23일 월요일이에요",
     "勤労感謝の日は11月 ___ 日（月）です。", instr="빈칸 채우기", size=19, gap=6)
e.ex("A2", "빈칸 채우기", "3", "연휴는 3일이에요",
     "3連休は、___ 日の休みです。", instr="빈칸 채우기", size=19, gap=6)
e.ex("A2", "빈칸 채우기", "大雪", "다음 절기 다이세쓰는 12월 7일이에요",
     "次の節気は「___」です。", instr="빈칸 채우기", size=19, gap=6)
e.head("C　数字と日付", 25)
e.bridge("第2版の数字と日付で答えてください。")
e.ex("A2", "빈칸 채우기", "21", "연휴는 11월 21일 토요일에 시작해요",
     "3連休は11月 ___ 日（土）から始まります。", instr="빈칸 채우기", size=19, gap=6)
e.ex("A2", "빈칸 채우기", "23", "연휴는 11월 23일 월요일에 끝나요",
     "3連休は11月 ___ 日（月）までです。", instr="빈칸 채우기", size=19, gap=6)
e.ex("A2", "빈칸 채우기", "7", "다이세쓰는 12월 7일이에요",
     "大雪は12月 ___ 日です。", instr="빈칸 채우기", size=19, gap=6)
e.ex("A2", "빈칸 채우기", "29", "도쿄 은행나무는 11월 29일경 절정이에요",
     "東京のイチョウは11月 ___ 日ごろ見頃です。", instr="빈칸 채우기", size=19, gap=6)
e.head("D　ペアにしましょう", 25)
e.match_set("A2", "연결하기",
            ["勤労感謝", "3連休", "新嘗祭", "感謝祭"],
            ["アメリカの11月の祝日",
             "秋の収穫を祝う祭り",
             "土・日・祝日の3日の休み",
             "働く人にありがとうと言うこと"],
            ["d", "c", "b", "a"],
            ["勤労感謝 = 일하는 사람들에게 고마움 전하기 d", "3連休 = 토요일, 일요일, 공휴일의 3일 c", "新嘗祭 = 가을 수확을 축하하는 축제 b", "感謝祭 = 미국의 11월 명절 a"],
            instr="짝 맞추기")
e.end_report()
p.foot(2)
p.save(f"{OUT}/p2-kurashi.svg")
print("P2 saved, exercises so far:", len(REG))
