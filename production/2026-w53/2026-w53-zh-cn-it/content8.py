# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *
OUT = "/home/hatch/workspace/weekly-git/production/2026-w53/2026-w53-zh-cn-it/svg"
os.makedirs(OUT, exist_ok=True)
# ================= P8 测验与答案 =================
CURPAGE[0] = 8
p = BSPage4()
p.band("测验与答案　Test e risposte", "Lucerna", "第8版　本周大测验 + 全部答案　Il test della settimana e tutte le risposte")
f = Flow(p, [(COLX[i], CW) for i in range(4)], 194, 1300, tag="P8-ex")
f.head("A　判断对错　Vero o falso", 24, OLIVE, 5)
f.ex("A2", "完形单选", "A", "Giovedì 31 dic.", "跨年夜是12月31日星期四。(A. 对 · B. 错)", size=17.5, gap=0)
f.ex("A2", "完形单选", "A", "1-3 gen, tre giorni.", "元旦放假3天，无调休。(A. 对 · B. 错)", size=17.5, gap=0)
f.ex("A2", "完形单选", "B", "Niente autostrada gratuita a Capodanno.", "元旦假期高速公路免费。(A. 对 · B. 错)", size=17.5, gap=0)
f.ex("B1", "完形单选", "A", "31 dic, 19:30.", "B站跨年晚会12月31日19:30播出。(A. 对 · B. 错)", size=17.5, gap=0)
f.ex("B1", "完形单选", "A", "Salita il 1 gen, sedi principali Changping e Jiangshan.", "1月1日全国新年登高举行。(A. 对 · B. 错)", size=17.5, gap=0)
f.ex("B1", "完形单选", "A", "Guangdong contro Liaoning il 31 dic.", "12月31日CBA广东对辽宁。(A. 对 · B. 错)", size=17.5, gap=0)
f.ex("B1", "完形单选", "B", "Zhi è il carattere; ciyuan è la parola.", "年度词是“智”。(A. 对 · B. 错)", size=17.5, gap=0)
f.ex("B2", "完形单选", "B", "Il calore delle prenotazioni non è flusso di passeggeri.", "预订热度就是实际客流。(A. 对 · B. 错)", size=17.5, gap=0)
f.head("B　本周大测验　Il grande quiz", 24, OLIVE, 5)
f.ex("A2", "单选", "A", "17 dic.", "12月31日火车票哪天开售？ A. 12月17日 · B. 12月28日 · C. 1月1日", size=17.5, gap=0)
f.ex("A2", "单选", "B", "Nove giorni: 2 + 4 + 3.", "请四天年假连休几天？ A. 7天 · B. 9天 · C. 3天", size=17.5, gap=0)
f.ex("A2", "单选", "C", "917 proposte.", "上海文旅产品共多少项？ A. 430项 · B. 487项 · C. 917项", size=17.5, gap=0)
f.ex("A2", "单选", "A", "31 dic.", "《沙丘3》哪天上映？ A. 12月31日 · B. 2月6日 · C. 12月17日", size=17.5, gap=0)
f.ex("B1", "单选", "C", "Oltre 1 miliardo di yuan entro il 17 dic.", "截至12月17日贺岁档票房多少？ A. 超1亿元 · B. 超5亿元 · C. 超10亿元", size=17.5, gap=0)
f.ex("B1", "单选", "A", "Sei partite il 1 gen.", "1月1日CBA共几场？ A. 6场 · B. 2场 · C. 4场", size=17.5, gap=0)
f.ex("B1", "单选", "B", "26 dic, 08:00.", "年度听歌报告什么时候上线？ A. 12月21日 · B. 12月26日8时 · C. 1月5日", size=17.5, gap=0)
f.ex("B1", "单选", "C", "21 dic.", "“汉语盘点2026”哪天揭晓？ A. 12月1日 · B. 12月26日 · C. 12月21日", size=17.5, gap=0)
f.ex("B2", "单选", "A", "+337% per Guangzhou (Tongcheng).", "飞广州热度涨多少？ A. 337% · B. 325% · C. 超过225%", size=17.5, gap=0)
f.ex("B2", "单选", "C", "12 punti percentuali.", "广州比哈尔滨高多少？ A. 12% · B. 21个百分点 · C. 12个百分点", size=17.5, gap=0)
f.head("C　完成句子　Completa le frasi", 24, OLIVE, 5)
f.ex("A2", "完成句子", "31", "31 dic.", "跨年夜在12月___日星期四。", instr="Completa", size=17.5, gap=0)
f.ex("A2", "完成句子", "拼假", "Attaccare le ferie annuali a una festa.", "请四天年假连休九天，叫___。", instr="Completa", size=17.5, gap=0)
f.ex("A2", "完成句子", "倒数", "Conto alla rovescia.", "零点以前，大家一起___。", instr="Completa", size=17.5, gap=0)
f.ex("A2", "完成句子", "3", "Tre giorni.", "元旦放假___天。", instr="Completa", size=17.5, gap=0)
f.ex("B1", "完成句子", "活久久", "Huojiujiu il 31 dic.", "12月31日上映的国产片叫《___》。", instr="Completa", size=17.5, gap=0)
f.ex("B1", "完成句子", "登高", "Salita il 1 gen.", "1月1日，全国新年___。", instr="Completa", size=17.5, gap=0)
f.ex("B2", "完成句子", "口径", "Controlla la base di calcolo.", "读数字，先看___。", instr="Completa", size=17.5, gap=0)
f.ex("A2", "完成句子", "9", "Nove giorni.", "拼假能连休___天。", instr="Completa", size=17.5, gap=0)
f.ex("B1", "完成句子", "词元", "Token.", "国内年度词是“___”。", instr="Completa", size=17.5, gap=0)
f.ex("A2", "完成句子", "4", "Rientro al lavoro il 4 gen.", "1月___日星期一返岗。", instr="Completa", size=17.5, gap=0)
f.head("D　读一读，答一答　Leggi, rispondi", 24, OLIVE, 5)
f.para("小林住在成都。12月28日星期一，小林请了四天年假，开始连休九天。12月31日星期四跨年夜，小林和朋友看晚会，一起倒数。1月1日星期五元旦，小林去登高。1月2日星期六，小林在家听歌，看年度听歌报告。1月3日星期日，小林准备返程；1月4日星期一返岗。这一周，又忙又开心。", 19.5, lh=1.3, split=False)
f.ex("A2", "单选", "B", "Chengdu.", "小林住在哪里？ A. 北京 · B. 成都 · C. 上海", size=17.5, gap=0)
f.ex("A2", "单选", "C", "Guarda il galà e fa il conto alla rovescia.", "12月31日，小林做什么？ A. 去登高 · B. 返岗 · C. 看晚会、倒数", size=17.5, gap=0)
f.ex("B1", "单选", "A", "Sale in alto il 1 gen.", "1月1日，小林做什么？ A. 去登高 · B. 看晚会 · C. 准备返程", size=17.5, gap=0)
f.ex("B1", "单选", "B", "Ascolta musica a casa.", "1月2日，小林做什么？ A. 去登高 · B. 在家听歌 · C. 返岗", size=17.5, gap=0)
f.ex("B1", "完成句子", "成都", "Chengdu.", "小林住在___。", instr="Completa", size=17.5, gap=0)
f.ex("A2", "完成句子", "9", "Nove giorni.", "小林连休___天。", instr="Completa", size=17.5, gap=0)
f.head("E　情景说话　In conversazione", 24, OLIVE, 5)
f.ex("B1", "完形单选", "A", "Conto alla rovescia insieme.", "— 跨年夜做什么？ — 一起___。(A. 倒数 · B. 返岗)", size=17.5, gap=0)
f.ex("B1", "完形单选", "A", "Tre giorni, nessun recupero.", "— 元旦放假几天？ — 3天，无___。(A. 调休 · B. 倒数)", size=17.5, gap=0)
f.ex("B1", "完形单选", "A", "Controlla prima la base di calcolo.", "— 这条新闻可信吗？ — 先看___，再看数字。(A. 口径 · B. 评论)", size=17.5, gap=0)
f.head("F　写一写　Scrittura", 24, OLIVE, 5)
MODELO = ("我的2026年度字是“行”。今年，我学会了自己买票、自己订房，去了两座新城市。"
          "跨年夜，我和朋友看晚会，一起倒数；元旦第一天，我去登高，站在高处看城市。"
          "行，就是出发，也是做到。明年，我想再去一座城，听一场演唱会，先锁房，再抢票。"
          "新的一年，慢慢行，认真行。")
NCHARS = len(MODELO.replace(" ", ""))
f.glossline(f"Scrittura — non c'è una sola risposta giusta. Segue un modello di {NCHARS} caratteri.")
f.ex("B1", "写作", "(开放题，范文如下)", f"Compito aperto — modello nella sezione F qui sopra ({NCHARS} caratteri)",
     "写一写《我的2026年度字》：你的年度字是什么？为什么？写 120~180 字。", instr="Scrittura", size=17.5, gap=0)
f.para("Risposta modello: " + MODELO, 18.5, lh=1.3, split=False)
f.end_report()
print("P8 test flow ends col/y:", f.ci, round(f.y, 1))
iy8 = f.y + 24
image(p, "writing.jpg", COLX[3], iy8, CW, 210)
cy8 = caption(p, COLX[3], iy8 + 210, CW, "写一写：先想一想，再下笔。（资料图）", "Photo: Tookapic — CC0 (Wikimedia Commons)")
print("P8 image ends", round(cy8, 1))
p.hline(MX, RIGHT, 1320, OLIVE, 2)
p.text(MX, 1358, "答案　Risposte — per pagina, con una nota su ogni risposta", 25, "sans", True, OLIVE)
p.text(RIGHT, 1358, "Tutte le note in italiano　✓ = il compito di scrittura", 19.5, "sans", False, GREY, anchor="end")
by_page = {}
for e_ in REG:
    by_page.setdefault(e_["page"], []).append(e_)
af = Flow(p, [(COLX[i], CW) for i in range(4)], 1384, 2560, tag="P8-keys")
for pg in sorted(by_page):
    af.para(f"— Pagina {pg} —", 13.3, "sans", True, OLIVE, lh=1.16, gap=2, split=False)
    for e_ in by_page[pg]:
        txt = f"{e_['n']}. {e_['key']} — {e_['note']}"
        if e_["type"] == "写作":
            txt = f"{e_['n']}. ✓ {e_['note']}"
        af.para(txt, 13.3, lh=1.16, gap=0, split=False)
af.end_report()
print("P8 keys flow ends col/y:", af.ci, round(af.y, 1))
p.foot(8)
p.save(f"{OUT}/p8-ceyan.svg")
print("P8 saved, exercises total:", len(REG))
from collections import Counter
print("levels:", Counter(e_["level"] for e_ in REG))
print("writing model chars:", NCHARS)
