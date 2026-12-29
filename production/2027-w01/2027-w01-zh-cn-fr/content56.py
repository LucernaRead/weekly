# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *
OUT = "/home/hatch/workspace/weekly-git/production/2027-w01/2027-w01-zh-cn-fr/svg"
os.makedirs(OUT, exist_ok=True)
# ================= P5 青年 (B1) =================
CURPAGE[0] = 5
p = BSPage4()
p.band("青年　Jeunesse", "Lucerna", "Niveau B1　游戏　听歌报告　Jeux et musique")
f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1560, tag="P5-feature")
f.title("祈愿1月5日截止，报告晒了吗", 32)
f.byline("Rédaction Lucerna　Niveau de lecture B1")
f.para("《原神》7.3版12月16日上线，上半祈愿1月5日星期二17:59截止：五星角色安娜斯塔夏和达妮卡，还有武器祈愿，都在这一天结束。想抽的人，先看时间。")
f.para("活动“风之歌与花之名”12月31日11:00开始，到1月18日04:59。魔神任务的时限奖励到1月26日。下半祈愿是谁，以官方公告为准，不猜名单。")
f.para("注意分清：祈愿截止是1月5日，活动结束是1月18日，任务奖励到1月26日。三个日期，三件事，不要混。")
f.para("《王者荣耀》暖冬礼包到1月7日星期四。游戏活动有截止日，返岗第一周，先工作，再游戏；活动别错过，觉也别少睡。")
f.para("听歌的人还在晒报告：网易云音乐2026年度听歌报告12月26日8时上线，这是第十年。分享热度怎么样，热门歌曲有哪些，见补填框，不编榜单。")
f.para("年度字词也还没走远：12月21日揭晓，年度字“智”，年度词“词元”。新的一年，词还在用，生活继续向前。")
f.para("新年的年轻人，一边返岗，一边打游戏，一边买年货。游戏是休息，年货是准备。")
f.para("“爱你老己”还是那句话：老己，就是自己。新年第一周，先爱自己，再爱世界。忙，也要好好吃饭。")
f.para("听歌报告晒不晒，自己决定。报告是机器算的，歌是自己听的；晒出来是分享，不晒也是生活。")
f.gloss("qíyuàn 祈愿 — un vœu (bannière gacha) · jiézhǐ 截止 — date limite, se clore · bàogào 报告 — un bilan · shàitu 晒图 — partager une image en ligne.")
f.para("学游戏词，要学意思，也要学场合：祈愿、截止、活动，和朋友聊天可以用，考试作文里要小心。")
f.para("这一周的青年生活很满：返岗，打游戏，买年货，看新片。忙完这一周，周末好好休息。")
f.para("你的2027年，第一个愿望是什么？用一个词说，又是什么？第8版写作，就写这个。")
f.para("游戏活动有截止日：《原神》祈愿到1月5日17:59，《王者荣耀》暖冬礼包到1月7日。日期记在手机里，别错过。")
f.para("年度字“智”和年度词“词元”都和AI有关。到了2027年，机器继续学，人也继续学中文。")
f.para("听歌报告里有你听得最多的歌，也有你听歌的时间。把报告晒出来，朋友就知道你去年喜欢什么。歌是小事，分享是大事。")
f.para("返岗第一周的青年人：有人在办公室，有人在游戏里，有人在买年货。手机里全是日历提醒。")
f.para("流行语学一学就好，正式写作里少用；正式文章里，还是用平常的词。新的一年，词要慢慢学。")
f.para("新词年年有，留得下来的不多。明年再看，哪些词还在，哪些词已经不见了。")
f.para("年货节也是青年人的事：给爸妈买吃的，给朋友买小礼物，给自己买新衣服。先列单，再下单，和第2版说的一样。")
f.para("冰雪节的照片这一周会很多：冰雕、亮灯、烟花。晒图之前，先想一想：照片里的人，同意你发吗？分享是好事，尊重也是好事。")
f.box("这一周的高频词　Mots de la semaine", [
    ("祈愿 — 1月5日17:59截止。", "serif", False, INK, 20, 1.35),
    ("截止 — 日期到了，就结束。", "serif", False, INK, 20, 1.35),
])
f.box("新年清单　Liste du Nouvel An", [
    ("写下你的2027年第一个愿望。", "serif", False, INK, 20, 1.35),
    ("晒一张听歌报告，或者听一首老歌。", "serif", False, INK, 20, 1.35),
    ("给朋友发一句新年快乐。", "serif", False, INK, 20, 1.35),
    ("列好年货单子。", "serif", False, INK, 20, 1.35),
])
f.end_report()
ix = COLX[3]
image(p, "phone.jpg", ix, 200, CW, 220)
cy3 = caption(p, ix, 420, CW, "Un téléphone (photo d'archive). Vœux, bilans et achats du Nouvel An : tout sur le téléphone.", "Photo : NeONBRAND — CC0 (Wikimedia Commons)")
facts = ["1月5日17:59 — 《原神》上半祈愿截止", "1月7日 — 《王者荣耀》暖冬礼包到这一天", "1月18日04:59 — 「风之歌与花之名」结束", "1月26日 — 魔神任务时限奖励到这一天"]
sy3 = cy3 + 24
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in facts) + 32
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "青年小日历　Dates jeunesse", 24, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ay3 = sy3 + sh + 26
tfbox = ["TO-FILL-6（到期2027-01-04）：年度听歌报告分享热度与官方热门歌曲榜。"]
th = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 14 for t in tfbox) + 30
p.rect(ix, ay3, CW, th, fill=BOX)
yy3 = ay3 + 16
p.text(ix + 22, yy3 + 26, "截稿前补填　À compléter", 24, "sans", True, OLIVE)
yy3 += 52
for t in tfbox:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 8
ey3 = ay3 + th + 26
etvous = "你呢？你打游戏吗？你晒听歌报告吗？写两句中文寄来。"
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("Et vous ? Jouez-vous ? Partagez-vous votre bilan d'écoute ? Écrivez deux phrases en chinois.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(ix, ey3, CW, eh, fill=BOX)
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "说说你自己　Et vous ?", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(ix + 22, yy3 + 20, "Et vous ? Jouez-vous ? Partagez-vous votre bilan d'écoute ? Écrivez deux phrases en chinois.", 20, "sans", False, GREY, CW - 44, 1.42)
print("P5 col3 ends", ey3 + eh)
ey = 1620
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "练习　Exercices", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Réponses page 8　答案见第8版", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2560, tag="P5-ex")
e.head("A　读一读选一选　Lire et choisir", 25)
e.glossline("Lisez la page 5 et choisissez la meilleure réponse.")
e.ex("B1", "单选", "C", "Mardi 5 janv., 17 h 59.", "《原神》上半祈愿什么时候截止？ A. 1月7日 · B. 1月18日 · C. 1月5日17:59", size=20, gap=26)
e.ex("B1", "单选", "B", "Anastasya et Danica.", "上半祈愿的五星角色是谁？ A. 周深 · B. 安娜斯塔夏和达妮卡 · C. 小林", size=20, gap=26)
e.ex("B1", "单选", "A", "Jusqu'au 18 janv., 04 h 59.", "活动“风之歌与花之名”到什么时候？ A. 1月18日04:59 · B. 1月5日 · C. 1月26日", size=20, gap=26)
e.ex("B1", "单选", "B", "26 déc., 08 h 00.", "网易云年度听歌报告什么时候上线？ A. 12月21日 · B. 12月26日8时 · C. 1月5日", size=20, gap=26)
e.ex("B1", "单选", "A", "Attendre l'annonce officielle.", "下半祈愿名单，要信谁？ A. 官方公告 · B. 网传名单 · C. 评论区", size=20, gap=26)
e.head("B　词语填空　Mots à compléter", 25)
e.glossline("Complétez chaque blanc avec le bon mot.")
e.ex("B1", "完成句子", "祈愿", "La bannière de vœux.", "《原神》上半___1月5日截止。", instr="Complétez", size=20, gap=26)
e.ex("B1", "完成句子", "截止", "Date limite.", "日期到了就结束，叫___。", instr="Complétez", size=20, gap=26)
e.ex("B1", "完成句子", "报告", "Bilan d'écoute.", "年度听歌___在手机上晒。", instr="Complétez", size=20, gap=26)
e.ex("B1", "完成句子", "晒图", "Partager une image.", "把图片发出来给人看，叫___。", instr="Complétez", size=20, gap=26)
e.ex("B1", "完成句子", "原神", "Genshin Impact 7.3.", "《___》7.3版12月16日上线。", instr="Complétez", size=20, gap=26)
e.head("C　时间与数字　Heures et chiffres", 25)
e.glossline("Répondez avec les dates et chiffres de la page 5.")
e.ex("B1", "完成句子", "5", "5 janv., 17 h 59.", "上半祈愿1月___日17:59截止。", instr="Complétez", size=20, gap=26)
e.ex("B1", "完成句子", "26", "26 déc.", "年度听歌报告12月___日8时上线。", instr="Complétez", size=20, gap=26)
e.ex("B1", "完成句子", "十", "La dixième année.", "听歌报告功能今年是第___年。", instr="Complétez", size=20, gap=26)
e.ex("B1", "完成句子", "18", "Jusqu'au 18 janv.", "活动“风之歌与花之名”到1月___日。", instr="Complétez", size=20, gap=26)
e.head("D　词语配对　Apparier", 25)
e.match_set("B1", "词汇配对", ["祈愿", "截止", "报告", "晒图"],
    ["把图片发出来给人看", "游戏里的抽卡活动", "日期到了就结束", "年度听歌的总结"],
    ["b", "c", "d", "a"],
    ["bannière de vœux, b", "date limite, c", "bilan, d", "partager une image, a"],
    instr="Appariez les mots")
e.end_report()
rbx = COLX[3]
p.rect(rbx, ey + 56, CW, 560, fill=BOX)
p.text(rbx + 22, ey + 96, "本版复盘　Bilan", 24, "sans", True, OLIVE)
rev = ["1月5日17:59 — 祈愿截止", "爱你老己 — 先爱自己", "12月26日8时 — 听歌报告上线", "三个日期，不要混", "Dites-le : 我的新年愿望是……"]
ryy = ey + 130
for t in rev:
    ryy = p.para(rbx + 22, ryy + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 14
p.foot(5)
p.save(f"{OUT}/p5-qingnian.svg")
print("P5 saved, exercises so far:", len(REG))
# ================= P6 深读 (B2) =================
CURPAGE[0] = 6
p = BSPage4()
p.band("深读　Lecture approfondie", "Lucerna", "Niveau B2　年货节：满减算账　Lire les offres")
f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1180, tag="P6-feature")
f.title("年货节：满减不是直降", 32)
f.byline("Rédaction Lucerna　Niveau de lecture B2")
f.para("第2版有两组日期。天猫年货节1月7日星期四现货开售，卖到1月31日；京东年货节1月14日星期四20:00开售，卖到2月13日。同一句“年货节”，平台不同，日期不同。")
f.para("京东的规则有两组。一组是跨店满减：每满200元减30元，上限40000元。满200减30，实付170元；满400减60，实付340元。减30元是满200才有，不是每件商品都便宜30元。")
f.para("再算比例：200元减30元，减了15%。400元减60元，还是15%。满减的比例不变，可是要凑满才减；差10元不满200，就一分不减。这叫满减，不叫直降。")
f.para("另一组是多买多返：满500返5元，满2000返30元，满5000返100元，满10000返300元，满30000返1200元。返的是返利，不是下单时直接少付的钱。")
f.para("下面的条形图把返利算成比例：500返5是1%，2000返30是1.5%，5000返100是2%，10000返300是3%，30000返1200是4%。买得越多，返的比例越高。")
f.para("再算差：4%比1%高3个百分点。注意：百分点不是百分比。4%是1%的四倍，可是差是3个百分点，两种说法都对，意思不同。")
f.para("还要看上限：跨店满减上限40000元。买得再多，减的钱也有顶。规则里的小字，和大字一样重要。")
f.para("还要分清阶段：京东12月26日到1月13日是新年购物季，1月14日年货节才开售；两段合计50天。天猫1月3日20:00到6日是新年焕新，1月7日年货节开售。名字不同，阶段不同。")
f.gloss("mǎnjiǎn 满减 — remise dès un seuil d'achat · fǎnlì 返利 — remboursement différé · shífù 实付 — montant réellement payé · bǎifēndiǎn 百分点 — points de pourcentage.")
f.para("还要看单位：15%、1%、4%，都是百分比，可是比的东西不一样。读促销规则，先读条件，再读数字。")
f.para("元旦假期实际出行多少人，要等官方发布（TO-FILL-1，第1版）。在那之前，热度只能叫热度。")
f.para("生活里的数字也一样：满200减30，是170元实付；满500返5，是1%。数字拆开看，才看得懂。")
f.para("再看日期：天猫1月7日开售，京东1月14日开售，差7天。等一周，规则可能不同，价格也可能不同。先买还是等一等，看自己缺不缺。")
f.para("再看阶段名：新年焕新、新年购物季、年货节，三个名字，三个阶段。名字听起来都像过年，规则要分开看。")
f.head("这一周，先看什么", 25)
f.para("先看平台，再看规则：满减和直降，不是一回事；返利和少付，也不是一回事。")
f.end_report()
ly = 1210
p.text(MX, ly + 26, "京东年货节多买多返：返利占满额的比例（按公布规则计算）", 26, "sans", True, OLIVE)
p.hline(MX, COLX[2] + CW, ly + 40, OLIVE, 2)
rows = [("满500返5", 1, "1%"), ("满2000返30", 1.5, "1.5%"), ("满5000返100", 2, "2%"), ("满10000返300", 3, "3%"), ("满30000返1200", 4, "4%")]
SCALE = 170
BARX0 = MX + 260
by0 = ly + 60
for i, (name, val, lab) in enumerate(rows):
    yy = by0 + i * 46
    p.text(MX, yy + 28, name, 23, "sans", True, INK)
    bw_ = val * SCALE
    p.rect(BARX0, yy + 4, bw_, 28, fill=OLIVE if i == 4 else CLOTH)
    p.text(BARX0 + bw_ + 14, yy + 28, lab, 23, "serif", True, INK)
p.para(MX, by0 + 5 * 46 + 12, "规则来源：京东年货节公布的多买多返档位，比例由本报计算。返利不是下单时直接少付的钱。", 20.5, "serif", False, GREY, 1323, 1.4)
p.para(MX, by0 + 5 * 46 + 44, "Paliers de remboursement du Festival des achats du Nouvel An de JD, pourcentages calculés par Lucerna.", 20.5, "serif", False, GREY, 1323, 1.4)
ix = COLX[3]
facts = ["每满200减30 — 京东跨店满减", "15% — 200元减30元的比例", "1%到4% — 多买多返的返利比例", "1月7日/1月14日 — 天猫/京东开售"]
sy3 = 200
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in facts) + 32
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "深读要点　Points clés", 24, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ay3 = sy3 + sh + 26
qs = ["1. 这是哪个平台的规则？", "2. 这是满减，还是直降？", "3. 这是返利，还是少付？"]
qh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 14 for t in qs) + 30
p.rect(ix, ay3, CW, qh, fill=BOX)
yy3 = ay3 + 16
p.text(ix + 22, yy3 + 26, "读新闻三问　Trois questions", 24, "sans", True, OLIVE)
yy3 += 52
for t in qs:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 8
ey3 = ay3 + qh + 26
etvous = "你呢？你买年货先看什么？你算满减吗？写两句中文寄来。"
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("Et vous ? Que vérifiez-vous d'abord en achetant pour le Nouvel An ? Calculez-vous la remise ? Écrivez deux phrases.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(ix, ey3, CW, eh, fill=BOX)
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "说说你自己　Et vous ?", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(ix + 22, yy3 + 20, "Et vous ? Que vérifiez-vous d'abord en achetant pour le Nouvel An ? Calculez-vous la remise ? Écrivez deux phrases.", 20, "sans", False, GREY, CW - 44, 1.42)
print("P6 col3 ends", ey3 + eh)
ey = 1620
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "练习　Exercices", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Réponses page 8　答案见第8版", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2560, tag="P6-ex")
e.head("A　读一读选一选　Lire et choisir", 25)
e.glossline("Lisez la page 6 et choisissez la meilleure réponse.")
e.ex("B2", "单选", "A", "30 yuans de moins tous les 200.", "京东跨店满减是什么？ A. 每满200元减30元 · B. 每件减30元 · C. 满200返30元", size=20, gap=26)
e.ex("B2", "单选", "B", "4 % moins 1 % font 3 points de pourcentage.", "4%比1%高多少？ A. 3% · B. 3个百分点 · C. 30个百分点", size=20, gap=26)
e.ex("B2", "单选", "C", "170 yuans réellement payés.", "满200减30，实付多少？ A. 200元 · B. 30元 · C. 170元", size=20, gap=26)
e.ex("B2", "单选", "A", "Un remboursement n'est pas une remise immédiate.", "返利等于下单时少付吗？ A. 不等于 · B. 等于 · C. 返利就是直降", size=20, gap=26)
e.ex("B2", "单选", "B", "15 pour cent de moins sur 200 yuans.", "200元减30元，减了百分之几？ A. 30% · B. 15% · C. 5%", size=20, gap=26)
e.head("B　词语填空　Mots à compléter", 25)
e.glossline("Complétez chaque blanc avec le bon mot.")
e.ex("B2", "完成句子", "30", "30 yuans de moins tous les 200.", "每满200元减___元。", instr="Complétez", size=20, gap=26)
e.ex("B2", "完成句子", "60", "60 yuans de moins sur 400.", "满400元减___元。", instr="Complétez", size=20, gap=26)
e.ex("B2", "完成句子", "3", "4 % moins 1 % = 3 points.", "4%比1%高___个百分点。", instr="Complétez", size=20, gap=26)
e.ex("B2", "完成句子", "40000", "Plafonné à 40 000 yuans.", "跨店满减上限___元。", instr="Complétez", size=20, gap=26)
e.ex("B2", "完成句子", "满减", "Remise dès un seuil, pas remise directe.", "凑满才减，叫___，不叫直降。", instr="Complétez", size=20, gap=26)
e.head("C　图表读数　Lire le graphique", 25)
e.glossline("Lisez le graphique page 6.")
e.ex("B2", "完成句子", "30000", "Le palier 30 000 est le plus haut, à 4 %.", "图里比例最高的是满___返1200。", instr="Complétez", size=20, gap=26)
e.ex("B2", "完成句子", "2", "100 sur 5 000 font 2 %.", "满5000返100，比例是___%。", instr="Complétez", size=20, gap=26)
e.ex("B2", "完成句子", "京东", "Paliers de remboursement JD.", "这张图是___年货节的规则。", instr="Complétez", size=20, gap=26)
e.ex("B2", "完成句子", "返利", "Remboursement, pas remise immédiate.", "图里的钱是___，不是下单时少付。", instr="Complétez", size=20, gap=26)
e.head("D　词语配对　Apparier", 25)
e.match_set("B2", "词汇配对", ["满减", "返利", "实付", "百分点"],
    ["两个百分比的差", "凑满才减", "买完以后返的钱", "实际付的钱"],
    ["b", "c", "d", "a"],
    ["remise dès un seuil, b", "remboursement, c", "montant payé, d", "points de pourcentage, a"],
    instr="Appariez les mots")
e.end_report()
rbx = COLX[3]
p.rect(rbx, ey + 56, CW, 560, fill=BOX)
p.text(rbx + 22, ey + 96, "本版复盘　Bilan", 24, "sans", True, OLIVE)
rev = ["先看平台，再看规则", "满减和直降，不是一回事", "返利不是少付", "百分点不是百分比", "Dites-le : 先看规则，再看数字。"]
ryy = ey + 130
for t in rev:
    ryy = p.para(rbx + 22, ryy + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 14
p.foot(6)
p.save(f"{OUT}/p6-shendu.svg")
print("P6 saved, exercises so far:", len(REG))
