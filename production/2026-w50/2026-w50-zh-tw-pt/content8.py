# -*- coding: utf-8 -*-
# W50 zh-tw core, VOL.7: P8 test & keys (keys generated from the registry).
# Test flow A-E, then a writing strip (task + model + photo), then keys.
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.expanduser("~/workspace/weekly-git/production/2026-w50/2026-w50-zh-tw-pt/svg")
os.makedirs(OUT, exist_ok=True)

# ============================================================ P8 · test & keys
CURPAGE[0] = 8
p = BSPage4()
p.band("Teste e respostas　Test & keys", "Lucerna", "Página 8　O grande teste da semana　Todas as respostas　This week's test and every answer key")

f = Flow(p, [(COLX[i], CW) for i in range(4)], 200, 1050, tag="P8-ex")
f.head("A　Verdadeiro ou falso　True or false", 21, OLIVE, 5)
f.ex("A2", "完形單選", "A", "A 12 de dezembro abrem as GENBLUE 幻藍小熊; o grande final é 盧廣仲.",
     "耶誕城演唱會12月12日由盧廣仲開場。(A. 錯 · B. 對)", size=13.8, gap=0)
f.ex("A2", "完形單選", "B", "Os bilhetes para os Stray Kids em Taipé já esgotaram todos.",
     "Stray Kids台北演唱會門票已經賣完了。(A. 錯 · B. 對)", size=13.8, gap=0)
f.ex("B1", "完形單選", "B", "Mercado alemão Taipé: domingo 20h00, não 21h00.",
     "德國聖誕市集台北場星期日到晚上9點。(A. 對 · B. 錯)", size=13.8, gap=0)
f.ex("B1", "完形單選", "A", "大雪 é o 21.º dos vinte e quatro termos solares.",
     "大雪是二十四節氣第21個。(A. 對 · B. 錯)", size=13.8, gap=0)
f.ex("B1", "完形單選", "A", "A 12 de dezembro, a TPBL tem dois jogos, não um.",
     "TPBL 12月12日只有一場比賽。(A. 錯 · B. 對)", size=13.8, gap=0)
f.ex("B2", "完形單選", "B", "A edição de colecionador de 阿凡達 sai a 8 de dezembro.",
     "阿凡達典藏版12月8日發行。(A. 錯 · B. 對)", size=13.8, gap=0)
f.head("B　O grande quiz　The big quiz", 21, OLIVE, 5)
f.ex("A2", "單選", "A", "《雙囍》 ganhou 3 prémios, tal como 《功夫》.",
     "《雙囍》得了幾項？ A. 3項 · B. 2項 · C. 4項", size=13.8, gap=0)
f.ex("A2", "單選", "A", "Crisântemos: 27/11–13/12, 17 dias.",
     "菊展展了幾天？ A. 17天 · B. 16天 · C. 18天", size=13.8, gap=0)
f.ex("B1", "單選", "B", "A árvore de Natal de Central tem 22 metros de altura.",
     "香港冬日巡禮中環聖誕樹有多高？ A. 12米 · B. 22米 · C. 30米", size=13.8, gap=0)
f.ex("B1", "單選", "C", "Com as novas regras das 零股, o mercado abre às 9h00.",
     "零股新制幾點開盤？ A. 8點30分 · B. 9點10分 · C. 9點", size=13.8, gap=0)
f.ex("B1", "單選", "C", "Em dois dias, os AAA esgotaram 100 mil bilhetes.",
     "AAA兩天一共賣出幾張門票？ A. 一萬張 · B. 五萬張 · C. 十萬張", size=13.8, gap=0)
f.ex("B1", "單選", "A", "O mercado alemão em Taipé, ao domingo, está aberto até às 20h00.",
     "德國聖誕市集台北場星期日到幾點？ A. 晚上8點 · B. 下午5點 · C. 晚上9點", size=13.8, gap=0)
f.ex("B2", "單選", "C", "A 12 de dezembro, às 14h30, os 特攻 defrontam os 雲豹.",
     "TPBL 12月12日下午2點半誰對誰？", opts=["A. 夢想家對國王", "B. 特攻對海神", "C. 特攻對雲豹"], size=13.8, gap=0)
f.ex("B2", "單選", "C", "De 7 a 13 de dezembro passam 6 dias.",
     "12月7日到12月13日，中間隔幾天？", opts=["A. 5天", "B. 7天", "C. 6天"], size=13.8, gap=0)
f.ex("B2", "單選", "C", "Bilhete mais caro Stray Kids Taipé: 6.880 dólares.",
     "Stray Kids台北場票價最高多少？", opts=["A. NT$2,880", "B. NT$7,880", "C. NT$6,880"], size=13.8, gap=0)
f.ex("B2", "單選", "B", "A 13 de dezembro, o grande final é dos 玖壹壹.",
     "耶誕演唱會12月13日誰壓軸？ A. 盧廣仲 · B. 玖壹壹 · C. 小男孩樂團", size=13.8, gap=0)
f.head("C　Completar　Fill in", 21, OLIVE, 5)
f.ex("A2", "完成句子", "壓軸", "盧廣仲 é o grande final do dia 12, os 玖壹壹 do dia 13.",
     "盧廣仲和玖壹壹___登場。", instr="Completar", size=13.8, gap=0)
f.ex("A2", "完成句子", "報到", "大雪 é o termo solar de 7 de dezembro.",
     "大雪在12月7日___。", instr="Completar", size=13.8, gap=0)
f.ex("B1", "完成句子", "熱紅酒", "No mercado alemão pode beber-se vinho quente.",
     "德國市集有熱___。", instr="Completar", size=13.8, gap=0)
f.ex("B1", "完成句子", "13", "A exposição de crisântemos dura só até 13 de dezembro.",
     "菊展12月___日閉幕。", instr="Completar", size=13.8, gap=0)
f.ex("B1", "完成句子", "四", "Esta semana, a TPBL tem quatro jogos.",
     "TPBL本週有___場比賽。", instr="Completar", size=13.8, gap=0)
f.ex("B1", "完成句子", "一", "Os Stray Kids fazem um só concerto em Taipé.",
     "Stray Kids台北只有___場。", instr="Completar", size=13.8, gap=0)
f.ex("B1", "完成句子", "時間軸", "Primeiro vê a linha do tempo, depois decide a que ir.",
     "先看___，再決定去哪一件。", instr="Completar", size=13.8, gap=0)
f.ex("B1", "完成句子", "取捨", "Num só dia não dá para ver tudo: é preciso escolher.",
     "同一天看不完所有活動，要學會___。", instr="Completar", size=13.8, gap=0)
f.ex("B2", "完成句子", "委託", "Com as novas regras das 零股, as ordens começam às 8h30.",
     "零股新制8點30分開放___。", instr="Completar", size=13.8, gap=0)
f.ex("B2", "完成句子", "45", "A Christmasland dura até 27 de dezembro: 45 dias no total.",
     "耶誕城展到12月27日，一共___天。", instr="Completar", size=13.8, gap=0)
f.head("D　Lê e responde　Read and answer", 21, OLIVE, 5)
f.para("阿明住在台北。12月12日（週六）上午，他去圓山花博公園逛德國聖誕市集，市集上午11點開到晚上9點。下午，他去士林官邸看菊展，菊展只展到12月13日。晚上，他去新北市民廣場看耶誕城演唱會，演唱會晚上6點開始，盧廣仲壓軸。同一天晚上，台北大巨蛋也有Stray Kids的演唱會，阿明只能選一件。", 15, lh=1.3, split=False)
f.ex("A2", "單選", "C", "De manhã, 阿明 vai ao mercado do Yuanshan Expo Park.",
     "阿明上午去哪裡？ A. 士林官邸 · B. 新北市民廣場 · C. 圓山花博公園", size=13.8, gap=0)
f.ex("B1", "單選", "C", "O mercado alemão de Natal abre às 11h00.",
     "德國聖誕市集上午幾點開？ A. 10:00 · B. 9:00 · C. 11:00", size=13.8, gap=0)
f.ex("B1", "單選", "C", "À tarde, 阿明 vai ver a exposição de crisântemos em Shilin.",
     "阿明下午去哪裡？ A. 中正紀念堂 · B. 台北大巨蛋 · C. 士林官邸", size=13.8, gap=0)
f.ex("B1", "單選", "A", "A ordem é: primeiro o mercado, depois a exposição de crisântemos.",
     "這一天他的順序是？", opts=["A. 先逛市集，再看菊展", "B. 先看菊展，再逛市集", "C. 先看演唱會，再逛市集"], size=13.8, gap=0)
f.ex("B2", "單選", "C", "À noite, 阿明 vai ao concerto da Christmasland.",
     "12日晚上，阿明去看什麼？ A. AAA頒獎典禮 · B. 金馬獎頒獎典禮 · C. 耶誕城演唱會", size=13.8, gap=0)
f.head("E　Dizê-lo no contexto　Say it in context", 21, OLIVE, 5)
f.ex("B1", "完形單選", "B", "A 12 de dezembro, as GENBLUE 幻藍小熊 abrem o espetáculo.",
     "— 耶誕城演唱會誰開場？ — ___(A. 盧廣仲 · B. GENBLUE幻藍小熊)", size=13.8, gap=0)
f.ex("B1", "完形單選", "A", "O mercado alemão de Natal em Taipé é no Yuanshan Expo Park.",
     "— 德國聖誕市集台北場在哪裡？ — ___(A. 圓山花博公園 · B. 市民廣場)", size=13.8, gap=0)
f.ex("B1", "完形單選", "B", "A exposição de crisântemos é no Parque Shilin.",
     "— 菊展在哪裡？ — ___(A. 中正紀念堂 · B. 士林官邸公園)", size=13.8, gap=0)
f.ex("B1", "完形單選", "B", "A 12 de dezembro, a TPBL tem dois jogos.",
     "— TPBL 12月12日有幾場比賽？ — ___(A. 一場 · B. 兩場)", size=13.8, gap=0)
f.ex("A2", "完形單選", "A", "Com as novas regras das 零股, o mercado abre às 9h00.",
     "— 零股新制幾點開盤？ — ___(A. 9點 · B. 9點10分)", size=13.8, gap=0)
f.ex("B2", "完形單選", "B", "A Christmasland tem concertos e também um mercado de Natal.",
     "— 耶誕城不但有演唱會，還有什麼？ — ___(A. 游泳池 · B. 聖誕市集)", size=13.8, gap=0)
f.end_report()

# ================= F · writing strip (task + model) =================
# The notes photo fills the flow's last column below the last test item.
img_y = int(f.y) + 30
image(p, "notes.jpg", COLX[3], img_y, CW, 200)
caption(p, COLX[3], img_y + 206, CW, "寫下來，才記得住（資料照片）。",
        "Photo: Taking notes with a pencil — CC0 (Unsplash)")
MODELO = ("早上我先查好時間和天氣，才出門。"
          "12月12日是星期六，也是德國聖誕市集台北場的第二天。上午，我打算去圓山花博公園逛市集，買一個聖誕裝飾。"
          "下午，我打算去士林官邸看菊展，菊花開得很美。晚上，我打算去新北市民廣場看耶誕城演唱會，看盧廣仲壓軸，全場一起唱。"
          "我很期待這一天，聖誕節快到了，出門要記得保暖。")
NCHARS = len(MODELO.replace(" ", ""))
print("MODEL chars:", NCHARS)
wy = 1050 + 30  # full-width strip below the test flow (bottom 1050)
# F separator stops at the end of column 3 (1411.5): the notes photo sits in
# column 4 (x 1439.5, y 976-1176) and the old full-width line at y=1064
# crossed straight through it (R3 D11). Keys separator below stays full-width.
p.hline(MX, COLX[2] + CW, wy - 16, OLIVE, 2)
wx, ww = span_x(0, 3)
p.text(wx, wy + 26, "F　Escrever　Writing", 25, "sans", True, OLIVE)
n = reg_ex("B2", "寫作", "(開放題，範文如下)", f"Tarefa aberta — o modelo está acima, {NCHARS} caracteres")
chip(p, wx, wy + 48, "B2")
p.text(wx + 72, wy + 48 + 23, f"{n}.", 24, "sans", True, OLIVE)
p.text(wx + 142, wy + 48 + 23, "Escrever", 19.5, "sans", False, GREY)
ly = p.para(wx, wy + 48 + 36 + 20, "寫一寫《我的一天：12月12日》：12月12日你打算做什麼？去了哪裡？出門前要查什麼？寫 120～180 字。", 20, "serif", False, INK, ww, 1.45) + 6
ly = p.para(wx, ly + 18, "範文：" + MODELO, 16, "serif", False, INK, ww, 1.35)
strip_end = ly
print("P8 writing strip ends", strip_end, "(flow ended", f.y, ")")

# ================= keys =================
ky = strip_end + 30
p.hline(MX, RIGHT, ky - 14, OLIVE, 2)
p.text(MX, ky + 26, "Respostas　Answer keys — in page order, with a short note for every item", 25, "sans", True, OLIVE)
p.text(RIGHT, ky + 26, "Todas as notas em português　✓ = a tarefa de escrita", 19.5, "sans", False, GREY, anchor="end")
by_page = {}
for e_ in REG:
    by_page.setdefault(e_["page"], []).append(e_)
af = Flow(p, [(COLX[i], CW) for i in range(4)], ky + 48, 2560, tag="P8-keys")
for pg in sorted(by_page):
    af.para(f"— Página {pg} —", 13.0, "sans", True, OLIVE, lh=1.12, gap=1, split=False)
    for e_ in by_page[pg]:
        txt = f"{e_['n']}. {e_['key']} — {e_['note']}"
        if e_["type"] == "寫作":
            txt = f"{e_['n']}. ✓ {e_['note']}"
        af.para(txt, 13.0, "sans", False, INK, lh=1.12, gap=1, split=False)
af.end_report()
p.foot(8)
p.save(f"{OUT}/p8-test.svg")
print("P8 saved, exercises total:", len(REG))
