# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P1　表紙 (A2) =================
CURPAGE[0] = 1
p = BSPage4()

p.text(MX, 92, "VOL.10　第10号", 23, "sans", True, OLIVE)
p.text(975, 92, seg_title("毎週、日本語で　todas as semanas　日本人が読んでいる日本語を読む"), 21, "sans", False, GREY, anchor="middle")
p.text(RIGHT, 92, "2026年12月28日（月）〜2027年1月3日（日）", 23, "sans", False, GREY, anchor="end")
p.hline(MX, RIGHT, 112, OLIVE, 1.6)
p.text(975, 262, "Lucerna", 196, family="UnifrakturMaguntia", anchor="middle")
p.text(975, 330, "日本語版　VOL.10　箱根　紅白　初詣", 40, "serif", True, INK, anchor="middle")
p.text(975, 372, "日本語を学ぶ人のための週刊新聞 — 本物の日本を、日本語で", 19, "sans", False, GREY, anchor="middle")
p.hline(MX, RIGHT, 420, OLIVE, 2)
moth(p, 975, 420)

p.rect(MX, 470, RIGHT - MX, 118, fill=CLOTH)
p.text(MX + 30, 524, "箱根駅伝、往路は1月2日！", 36, "sans", True, ONCLOTH)
p.text(MX + 30, 568, "21チームが、たすきをつないで走ります。", 23, "serif", False, ONCLOTH)
p.text(RIGHT - 30, 524, "紅白、曲目が出そろった", 24, "sans", True, GOOSE, anchor="end")
p.text(RIGHT - 30, 568, "12月31日（木）19時20分から生放送", 21, "sans", False, GOOSE, anchor="end")

hy = 590
p.text(MX, hy + 26, seg_title("トップニュース　Manchete"), 22, "sans", True, OLIVE)
hy = p.para(MX, hy + 92, "たすきをつなぐ正月、箱根駅伝", 56, "serif", True, INK, 1388, 1.06)
p.text(MX, hy + 30, "往路は1月2日、復路は1月3日。21チームの決戦です", 25, "serif", False, GREY)
hy += 46
p.text(MX, hy + 28, "Lucerna編集部　読むレベル：A2", 20, "sans", False, GREY)
hy += 48
f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], hy, 1828, tag="P1-headline")
f.para("箱根駅伝の往路は、1月2日に行われます。朝8時に東京の大手町を出て、箱根の芦ノ湖まで走ります。次の日、1月3日は復路です。芦ノ湖から大手町へ帰ります。")
f.bridge("TO-FILL：1月2日と3日のレースの後に、往路・復路・総合の優勝校をここに入れます。")
f.para("出るのは21チームです。シードの10校と、予選会を通った10校と、関東学生連合です。12月10日に、各チーム16人、全部で336人の名前が発表されました。")
f.para("12月29日（火よう日）には、区間エントリーがあります。どの選手がどの区間を走るか、発表されます。当日の朝に選手を変えることもできます。（4面）")
f.para("大みそか、12月31日（木よう日）の夜は、紅白歌合戦です。曲目は、12月18日に発表されました。詳しくは、3面をご覧ください。")
f.para("元日、1月1日（金よう日）には、ニューイヤー駅伝があります。実業団の37チームが走ります。正月は、駅伝の三日間です。（4面）")
f.para("12月28日（月よう日）には、高校サッカー選手権が開幕します。1月2日には、皇居で新年一般参賀もあります。正月は、行事の多い一週間です。")
f.gloss("往路 ida　復路 volta　区間 etapa　予選会 qualificação　大みそか véspera de Ano Novo.")
f.box("数字で見る今週　Em números", [
    ("21 — 箱根駅伝は21チームです", "serif", False, INK, 20, 1.35),
    ("336 — エントリーは全部で336人です", "serif", False, INK, 20, 1.35),
    ("42 — 紅白は紅組21組と白組21組です", "serif", False, INK, 20, 1.35),
    ("37 — ニューイヤー駅伝は37チームです", "serif", False, INK, 20, 1.35),
])
f.head("今すぐ練習　Pratica já", 25)
f.ex("A2", "completar", "21", "Ekiden de Hakone: 21 equipas",
     "箱根駅伝に出るのは ___ チームです。", size=19.5, gap=6)
f.ex("A2", "completar", "336", "336 atletas inscritos",
     "エントリーは、全部で ___ 人です。", size=19.5, gap=6)
f.ex("A2", "completar", "2", "Ida a 2 de janeiro",
     "往路は、1月 ___ 日に行われます。", size=19.5, gap=6)
f.ex("A2", "completar", "3", "Volta a 3 de janeiro",
     "復路は、1月 ___ 日に行われます。", size=19.5, gap=6)
f.ex("A2", "completar", "29", "Inscrição por etapas a 29 de dezembro",
     "区間エントリーは、12月 ___ 日です。", size=19.5, gap=6)
f.ex("A2", "completar", "37", "Ekiden de Ano Novo: 37 equipas",
     "ニューイヤー駅伝は ___ チームです。", size=19.5, gap=6)
f.end_report()

gx, gw = COLX[3], CW
gy = 590
p.rect(gx, gy, gw, 700, fill=BOX)
p.text(gx + 22, gy + 40, "今週のトレンド", 27, "sans", True, OLIVE)
p.text(gx + 22, gy + 76, "日本の「今、熱い話題」", 24, "sans", True, OLIVE)
p.text(gx + 22, gy + 106, "発表と日程の日付つきでお届けします", 19, "sans", False, GREY)
topics = [
    "箱根駅伝 — 1月2日（土）往路、3日（日）復路",
    "紅白歌合戦 — 31日（木）19時20分から",
    "初詣 — 三が日に神社や寺へ行きます",
    "帰省と福袋 — 9連休の人もいます",
]
byy = gy + 150
for i, t in enumerate(topics):
    yy_t = p.para(gx + 22, byy + 22, f"{i+1}. {t}", 20, "serif", True, INK, gw - 44, 1.32)
    byy = yy_t + 14
yy_n = p.para(gx + 22, byy + 14, "紅白の曲目は、12月18日の発表です。", 19, "serif", False, GREY, gw - 44, 1.35)
yy_n2 = p.para(gx + 22, yy_n + 14, "箱根の人数は、12月10日の発表です。", 19, "serif", False, GREY, gw - 44, 1.35)
p.text(gx + 22, gy + 636, "出典：各発表の日付は記事の中にあります", 17, "sans", False, GREY)
p.text(gx + 22, gy + 664, mark_reader("Fontes e datas nos artigos; valores não exatos"), 19, "sans", False, GREY)

sy = 1306
p.rect(gx, sy, gw, 330, fill=BOX)
p.text(gx + 22, sy + 40, seg_title("この号の内容　Neste número"), 24, "sans", True, OLIVE)
som = [
    ("2面", "帰省と初詣と初売り", "A2"),
    ("3面", "紅白と除夜の鐘", "A2→B1"),
    ("4面", "箱根と正月のスポーツ", "B1"),
    ("5面", "お年玉と若者の年末", "B1"),
    ("6面", "旅行の予測と寄附", "B2"),
    ("7面", "正月と駅伝のことば", "A2→B2"),
    ("8面", "テストと答え", "全部"),
]
yy = sy + 82
for pg, t, lv in som:
    p.text(gx + 22, yy, pg, 21, "sans", True, OLIVE)
    p.text(gx + 108, yy, t, 20, "serif", False, INK)
    p.text(gx + gw - 22, yy, lv, 18, "sans", True, OLIVE, anchor="end")
    yy += 37

my = 1646
p.text(gx, my + 24, seg_title("今週のことば　Palavra da semana"), 22, "sans", True, OLIVE)
p.hline(gx, gx + gw, my + 38, OLIVE, 2)
y2 = p.para(gx, my + 76, "「たすき」 — 駅伝で、選手から選手へ渡す布の帯です。チームの気持ちも一緒に渡します。箱根駅伝では、たすきをつないで走ります。", 21.5, "serif", False, INK, gw, 1.4)
p.para(gx, y2 + 28, mark_reader("Tasuki = faixa de tecido passada entre atletas."), 19, "sans", False, GREY, gw, 1.35)

p.hline(MX, RIGHT, 1884, LINE, 1.2)
iy = 1908
ix, iw = span_x(0, 2)
image(p, "microphone-blue.jpg", ix, iy, iw, 320)
caption(p, ix, iy + 320, iw,
        "マイク。紅白歌合戦は、12月31日の夜です。（3面）",
        "写真：Kelly Sikkema — CC0（Wikimedia Commons）")
f2 = Flow(p, [(COLX[2], CW)], 1908, 2290, tag="P1-kouhaku")
f2.head("紅白、曲目が出そろった", 25)
f2.para("第77回紅白歌合戦の曲目は、12月18日（金よう日）に発表されました。紅組21組・白組21組の歌が決まりました。（3面）", 22.5)
f2.para("放送は12月31日（木よう日）19時20分から23時45分までです。テーマは「こえていこう、歌とともに。」です。", 22.5)
f2.end_report()
bx = COLX[3]
p.rect(bx, 1908, CW, 430, fill=BOX)
p.text(bx + 22, 1938, seg_title("短いニュース　Breves"), 24, "sans", True, OLIVE)
brefs = [
    ("一般参賀", "1月2日（土）に皇居で新年一般参賀があります。（3面）"),
    ("高校サッカー", "12月28日（月）に選手権が開幕します。（4面）"),
    ("年末ジャンボ", "抽せんは12月31日（木）です。1枚300円でした。"),
]
byy = 1968
for h, b in brefs:
    p.text(bx + 22, byy + 22, h, 20, "sans", True, OLIVE)
    byy = p.para(bx + 22, byy + 50, b, 20, "serif", False, INK, CW - 44, 1.36) + 8

qy = 2346
p.hline(MX, RIGHT, qy, OLIVE, 2)
p.text(MX, qy + 36, seg_title("クイズ　Perguntas rápidas"), 26, "sans", True, OLIVE)
p.text(RIGHT, qy + 36, mark_reader("Lê a primeira página e escolhe a resposta certa — respostas na página 8"), 20, "sans", False, GREY, anchor="end")
qf = Flow(p, [(COLX[i], CW) for i in range(4)], qy + 54, 2540, tag="P1-quiz")
qf.ex("A2", "escolha múltipla", "A", "Ida de Hakone a 2 de janeiro",
      "箱根駅伝の往路はいつですか。 A. 1月2日　B. 12月31日　C. 1月1日", size=21)
qf.ex("A2", "escolha múltipla", "B", "Lista do Kōhaku anunciada a 18 de dezembro",
      "紅白の曲目はいつ発表されましたか。 A. 12月10日　B. 12月18日　C. 12月29日", size=21)
qf.ex("A2", "escolha múltipla", "C", "Ekiden de Ano Novo a 1 de janeiro",
      "ニューイヤー駅伝はいつですか。 A. 12月28日　B. 12月31日　C. 1月1日", size=21)
qf.ex("A2", "escolha múltipla", "A", "Hakone: 21 equipas",
      "箱根駅伝は何チームですか。 A. 21チーム　B. 37チーム　C. 42チーム", size=21)
qf.end_report()
p.foot(1)
p.save(f"{OUT}/p1-hyoushi.svg")
print("P1 saved, exercises so far:", len(REG))

# ================= P2　生活 (A2) =================
CURPAGE[0] = 2
p = BSPage4()
p.band("生活　くらし", "Lucerna", "レベル A2　帰省と初詣と初売り　Regresso, hatsumōde e primeiras vendas")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1540, tag="P2-feature")
f.title("帰省の列車、初詣の朝", 37)
f.byline("Lucerna編集部　読むレベル：A2")
f.para("年末年始は、帰省の季節です。官公庁の休みは、12月29日（火よう日）から1月3日（日よう日）までです。12月28日（月よう日）も休む人は、12月26日から1月3日までの9連休になります。")
f.para("東海道・山陽新幹線の「のぞみ」は、12月25日から1月5日まで、全席指定席です。自由席はありません。帰る日が決まったら、早く予約しましょう。")
f.para("大みそか、12月31日（木よう日）の夜は、年越しそばを食べる家が多いです。細く長く生きられますように、という願いです。大掃除をして、新しい年を迎えます。")
f.para("元日、1月1日（金よう日）からは、初詣です。三が日（1月1日から3日）に、神社や寺へ行きます。明治神宮は、三が日で約300万人の参拝者と言われます。")
f.para("初日の出は、東京で1月1日の朝6時50分ごろです。海の近くで見ると、空が明るくなります。寒いので、温かい服で行きましょう。")
f.para("百貨店は、1月1日に休む店が多いです。初売りは、1月2日の店と1月3日の店に分かれます。福袋は、予約や抽選の店もあります。")
f.para("仕事始めは、1月4日（月よう日）の会社が多いです。学校の冬休みも、終わりに近づきます。正月の計画を、カレンダーに書きましょう。")
f.para("帰省の列車は、混みます。下りは年末、上りは1月3日ごろが混む見込みです。荷物は少なくして、時間に余裕を持ちましょう。")
f.para("初詣では、二礼二拍手一礼が基本です。おみくじを引く人もいます。新しい年の願いを、心の中で言いましょう。")
f.para("大掃除は、少しずつ進めましょう。窓、台所、玄関。きれいな家で、新しい年を迎えたいですね。")
f.gloss("帰省 regresso a casa　指定席 lugar reservado　参拝者 visitantes　初売り primeiras vendas　福袋 saco da sorte.")
f.para("年越しそばは、温かくても冷たくてもおいしいです。家族で食べながら、紅白歌合戦を見る家も多いです。")
f.para("初売りの福袋は、中身が見えないものもあります。値段と中身をよく見て、買いましょう。")
f.para("おせち料理は、正月に食べる料理です。煮物や焼き魚などを、重箱に入れます。家族で少しずつ食べます。初売りでは、福袋の列ができる店もあります。")
f.para("年末年始は、店の休みも多いです。買い物は、早めに済ませましょう。病院や薬局の休みも、確認しておくと安心です。")
f.head("1月2日は一般参賀", 25)
f.para("1月2日（土よう日）には、皇居で新年一般参賀があります。箱根駅伝の往路と同じ日です。東京の正月は、行事が多いです。")
f.gloss("一般参賀 saudação de Ano Novo no Palácio Imperial.")
f.end_report()

ix = COLX[3]
nums = ["29日 — 官公庁の休みは12月29日からです",
        "31日 — 大みそかは12月31日です",
        "6時50分 — 東京の初日の出は6時50分ごろです",
        "4日 — 仕事始めは1月4日が多いです"]
sy3 = 200
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in nums) + 32
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "正月の数字", 24, "sans", True, OLIVE)
yy3 += 52
for t in nums:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
iy3 = sy3 + sh + 26
image(p, "osechi-nishime.jpg", ix, iy3, CW, 260)
cy3 = caption(p, ix, iy3 + 260, CW, "おせち料理の煮物。正月の料理です。",
              "写真：Ocdp — CC0（Wikimedia Commons）")
ey3 = cy3 + 20
etvous = "あなたは？あなたの国では、新年に何を食べますか。日本語で2文、書いて、送ってください。"
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("E tu? No teu país, o que se come no Ano Novo? Escreve duas frases em japonês e envia-as.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(ix, ey3, CW, eh, fill=BOX)
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, seg_title("あなたは？　Fala de ti"), 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(ix + 22, yy3 + 20, mark_reader("E tu? No teu país, o que se come no Ano Novo? Escreve duas frases em japonês e envia-as."), 20, "sans", False, GREY, CW - 44, 1.42)
print("P2 col3 ends", ey3 + eh)

dy = 1566
p.hline(MX, RIGHT, dy - 12, OLIVE, 2)
p.text(MX, dy + 28, seg_title("正月のことば　Palavras do Ano Novo"), 28, "sans", True, OLIVE)
p.text(RIGHT, dy + 28, seg_title("年末年始の4つの言葉　Quatro palavras do fim e do início do ano"), 20, "sans", False, GREY, anchor="end")
words = [
    ("大みそか", "一年の最後の日、12月31日", "O último dia do ano, 31 de dezembro"),
    ("初詣（はつもうで）", "新年に初めて神社や寺へ行くこと", "Primeira visita do ano ao santuário"),
    ("帰省（きせい）", "ふるさとの家へ帰ること", "Voltar à casa da terra natal"),
    ("福袋（ふくぶくろ）", "初売りの、中身が見えない袋", "Saco das primeiras vendas, surpresa"),
]
for i, (t, lab, cn) in enumerate(words):
    bx = COLX[i]
    p.rect(bx, dy + 52, CW, 150, fill=BOX)
    p.text(bx + 22, dy + 106, t, 28, "serif", True, OLIVE)
    yy = p.para(bx + 22, dy + 140, lab, 20.5, "serif", False, INK, CW - 44, 1.32)
    p.para(bx + 22, yy + 19, mark_reader(cn), 19, "sans", False, GREY, CW - 44, 1.3)
p.para(MX, dy + 234, "文で覚えましょう：『初詣は、三が日に行きます。』", 20.5, "serif", False, INK, RIGHT - MX, 1.42)

ey = dy + 250
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, seg_title("練習　Exercícios da página 2"), 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, mark_reader("Respostas na página 8　Os níveis vêm misturados: procura pelo número"), 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P2-ex")
e.head("A　理解", 25)
e.bridge("第2版の文章を読んで、正しい答えを選んでください。")
e.ex("A2", "escolha múltipla", "B", "Férias dos serviços públicos desde 29 de dezembro",
     "官公庁の休みはいつからですか。 A. 12月25日　B. 12月29日　C. 1月1日", size=19, gap=6)
e.ex("A2", "escolha múltipla", "C", "Na véspera de Ano Novo come-se toshikoshi-soba",
     "年越しそばを食べるのは、いつですか。 A. 元日　B. 1月2日　C. 大みそか", size=19, gap=6)
e.ex("A2", "escolha múltipla", "A", "Hatsumōde: santuário ou templo nos três primeiros dias",
     "初詣は、どこへ行きますか。 A. 神社や寺　B. 学校　C. 会社", size=19, gap=6)
e.ex("A2", "escolha múltipla", "B", "Tóquio: primeiro nascer do sol cerca das 6h50",
     "東京の初日の出は何時ごろですか。 A. 5時50分　B. 6時50分　C. 7時50分", size=19, gap=6)
e.ex("A2", "escolha múltipla", "C", "Muitas empresas recomeçam a 4 de janeiro",
     "仕事始めは、何日の会社が多いですか。 A. 1月1日　B. 1月2日　C. 1月4日", size=19, gap=6)
e.head("B　ことば", 25)
e.bridge("言葉や数字を入れてください。")
e.ex("A2", "completar", "大みそか", "31 de dezembro é a véspera de Ano Novo",
     "12月31日は「___」です。", instr="completa", size=19, gap=6)
e.ex("A2", "completar", "初詣", "Primeira visita do ano ao santuário: hatsumōde",
     "新年に初めて神社へ行くことを「___」と言います。", instr="completa", size=19, gap=6)
e.ex("A2", "completar", "帰省", "Voltar à casa da terra natal: kisei",
     "ふるさとの家へ帰ることを「___」と言います。", instr="completa", size=19, gap=6)
e.ex("A2", "completar", "29", "Férias dos serviços públicos desde 29 de dezembro",
     "官公庁の休みは12月 ___ 日からです。", instr="completa", size=19, gap=6)
e.ex("A2", "completar", "9", "Há quem tenha 9 dias seguidos de férias",
     "12月28日も休む人は、___ 連休になります。", instr="completa", size=19, gap=6)
e.head("C　数字と日付", 25)
e.bridge("第2版の数字と日付で答えてください。")
e.ex("A2", "completar", "300", "Santuário Meiji: cerca de 3 milhões de visitantes em três dias",
     "明治神宮は、三が日で約 ___ 万人の参拝者と言われます。", instr="completa", size=19, gap=6)
e.ex("A2", "completar", "25", "Nozomi só com reserva desde 25 de dezembro",
     "「のぞみ」は12月 ___ 日から全席指定席です。", instr="completa", size=19, gap=6)
e.ex("A2", "completar", "5", "Reserva obrigatória no Nozomi até 5 de janeiro",
     "「のぞみ」の全席指定席は、1月 ___ 日までです。", instr="completa", size=19, gap=6)
e.ex("A2", "completar", "4", "Muitas empresas recomeçam a 4 de janeiro",
     "仕事始めは、1月 ___ 日の会社が多いです。", instr="completa", size=19, gap=6)
e.head("D　ペアにしましょう", 25)
e.match_set("A2", "relacionar",
            ["大みそか", "初詣", "帰省", "福袋"],
            ["ふるさとの家へ帰ること",
             "初売りの袋",
             "一年の最後の日",
             "新年に初めて神社や寺へ行くこと"],
            ["c", "d", "a", "b"],
            ["大みそか＝último dia do ano c", "初詣＝primeira visita do ano d", "帰省＝regresso a casa a", "福袋＝saco da sorte b"],
            instr="relacionar")
e.end_report()
p.foot(2)
p.save(f"{OUT}/p2-kurashi.svg")
print("P2 saved, exercises so far:", len(REG))
