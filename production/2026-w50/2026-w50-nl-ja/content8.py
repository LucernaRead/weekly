# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P8 · TOETS EN ANTWOORDEN =================
CURPAGE[0] = 8
p = BSPage4()
p.band("TOETS EN ANTWOORDEN　テストと解答", "De Lucerna", "8ページ　De grote toets van de week + alle antwoorden")

f = Flow(p, [(COLX[i], CW) for i in range(4)], 180, 1252, tag="P8-ex")
f.head("A　VUL DE KRONIEK IN", 21, OLIVE, 5)
f.ex("B1", "空所補充", "B", "トップ10は12月7日に発表",
     "De top 10 hoor je op maandag ___ december. (A. 5 · B. 7)", size=13.8, gap=0)
f.ex("B1", "空所補充", "B", "投票は16:00まで",
     "Stemmen kan tot ___ uur. (A. 12:00 · B. 16:00)", size=13.8, gap=0)
f.ex("B1", "空所補充", "A", "ゴウダのキャンドルライトは12月11日",
     "Gouda bij Kaarslicht is op vrijdag ___ december. (A. 11 · B. 13)", size=13.8, gap=0)
f.ex("B1", "空所補充", "A", "木はノルウェーから来た",
     "De boom in Gouda komt uit ___. (A. Noorwegen · B. Zweden)", size=13.8, gap=0)
f.ex("B1", "空所補充", "B", "PSVは32ポイントで首位",
     "PSV staat bovenaan met ___ punten. (A. 30 · B. 32)", size=13.8, gap=0)
f.ex("B1", "空所補充", "B", "上院の採決は12月15日",
     "De Eerste Kamer stemt op dinsdag ___ december. (A. 8 · B. 15)", size=13.8, gap=0)
f.ex("B1", "空所補充", "B", "3voor12大賞はエルマーに",
     "De 3voor12 Award ging naar ___. (A. De Staat · B. Elmer)", size=13.8, gap=0)
f.ex("B1", "空所補充", "B", "ロビンソン第7話は12月13日",
     "Expeditie Robinson, aflevering 7, is op zondag ___ december. (A. 6 · B. 13)", size=13.8, gap=0)
f.head("B　ALGEMENE VRAGEN", 21, OLIVE, 5)
f.ex("A2", "選択問題", "B", "シンタクラースの船は17:45ごろマイデンから出発",
     "De boot met Sinterklaas vertrekt uit Muiden om... A. 17:15 uur · B. 17:45 uur · C. 18:30 uur", size=13.8, gap=0)
f.ex("A2", "選択問題", "C", "クーフォルデンでの見送りは18:30ごろ",
     "In Coevorden is het uitzwaaimoment om... A. 17:15 uur · B. 17:45 uur · C. 18:30 uur", size=13.8, gap=0)
f.ex("A2", "選択問題", "A", "ドルドレヒトの12月マーケットは12月10–13日",
     "De Decembermarkt in Dordrecht is van... A. 10 tot 13 december · B. 11 tot 13 december · C. 17 tot 20 december", size=13.8, gap=0)
f.ex("B1", "選択問題", "B", "BabydollはTop 40の1位",
     "Babydoll staat in de Top 40 op... A. nummer 21 · B. nummer 1 · C. nummer 26", size=13.8, gap=0)
f.ex("B1", "選択問題", "B", "オランダ・ダービーは1–1の引き分け",
     "Feyenoord – Ajax eindigde in... A. 0–1 · B. 1–1 · C. 5–1", size=13.8, gap=0)
f.ex("A2", "選択問題", "A", "トップ10は12月7日に発表",
     "De top 10 van de Top 2000 hoor je op... A. maandag 7 december · B. zaterdag 12 december · C. maandag 14 december", size=13.8, gap=0)
f.ex("B2", "選択問題", "B", "上院は可決か否決しかできず、修正はできない",
     "De Eerste Kamer kan een wetsvoorstel... A. wijzigen · B. alleen aannemen of verwerpen · C. negeren", size=13.8, gap=0)
f.ex("B1", "選択問題", "C", "ロビンソンの決勝は2027年2月28日",
     "De finale van Expeditie Robinson is op... A. 13 december · B. 25 december · C. 28 februari 2027", size=13.8, gap=0)
f.head("C　LEES EN ANTWOORD", 21, OLIVE, 5)
f.para("Sanne woont in Utrecht. Op maandag 7 december luistert zij om 17:00 uur naar de top 10 van de Top 2000: haar nummer één is Bohemian Rhapsody. Vrijdag 11 december gaat zij naar Gouda bij Kaarslicht: om 19:50 uur gaan de lichtjes in de boom aan. Zaterdag 12 december gaat zij naar de kerstmarkt in Haarlem. Zondag 13 december is de derde zondag van de advent. Op zondagavond kijkt zij ook naar Expeditie Robinson.", 15, lh=1.3, split=False)
f.ex("A2", "選択問題", "B", "サンネはユトレヒトに住んでいる",
     "Waar woont Sanne? A. in Gouda · B. in Utrecht · C. in Haarlem", size=13.8, gap=0)
f.ex("A2", "選択問題", "B", "彼女は12月7日にトップ10を聴く",
     "Wat doet Sanne op maandag 7 december? A. Zij kijkt naar Robinson · B. Zij luistert naar de top 10 · C. Zij leest een boek", size=13.8, gap=0)
f.ex("A2", "選択問題", "B", "木の灯りは19:50に点く",
     "Wanneer gaan de lichtjes in de boom aan? A. om 17:00 uur · B. om 19:50 uur · C. om 22:00 uur", size=13.8, gap=0)
f.ex("B1", "選択問題", "B", "彼女は日曜の夜にロビンソンを見る",
     "Wanneer kijkt Sanne naar Expeditie Robinson? A. op zaterdagavond · B. op zondagavond · C. op maandagavond", size=13.8, gap=0)
f.head("D　MAAK DE ZINNEN", 21, OLIVE, 5)
f.ex("A2", "文を作る", "De top 10 is op 7 december.", "主語 + 動詞 + 時間",
     "de top 10 / is / op 7 december → ___", instr="文を作る", size=13.8, gap=0)
f.ex("B1", "文を作る", "Wij gaan zaterdag naar de kerstmarkt.", "主語 + 動詞 + 時間 + 場所",
     "wij / gaan / zaterdag / naar de kerstmarkt → ___", instr="文を作る", size=13.8, gap=0)
f.ex("B1", "文を作る", "Ik kijk vrijdag naar Gouda bij Kaarslicht.", "主語 + 動詞 + 時間 + 目的語",
     "ik / kijk / vrijdag / naar gouda bij kaarslicht → ___", instr="文を作る", size=13.8, gap=0)
f.ex("B1", "文を作る", "Sanne luistert maandag naar de top 10.", "主語 + 動詞 + 時間 + 目的語",
     "sanne / luistert / maandag / naar de top 10 → ___", instr="文を作る", size=13.8, gap=0)
f.head("E　VERTAAL", 21, OLIVE, 5)
f.ex("A2", "翻訳", "トップ10は12月7日月曜日17:00に聴ける。", "1ページの記事と比べよう",
     "De top 10 hoor je op maandag 7 december om 17:00 uur. → ___", instr="日本語に訳す", size=13.8, gap=0)
f.ex("B1", "翻訳", "PSVはホームでゴー・アヘッド・イーグルスに4–0で勝ち、32ポイントで首位。", "4ページの原文",
     "PSV won met 4–0 van Go Ahead Eagles en staat bovenaan met 32 punten. → ___", instr="日本語に訳す", size=13.8, gap=0)
f.ex("B1", "翻訳", "De ceremonie van Gouda bij Kaarslicht is voor de Waag.", "ceremonieの位置に注意",
     "ゴウダのキャンドルライトの式典はワーグの前で行われる。→ ___", instr="オランダ語に訳す", size=13.8, gap=0)
f.ex("B2", "翻訳", "De Eerste Kamer kan het Belastingplan alleen aannemen of verwerpen, niet wijzigen.", "aannemen/verwerpen/wijzigenの3つの動詞",
     "上院は税制計画を可決するか否決するかしかできず、修正はできない。→ ___", instr="オランダ語に訳す", size=13.8, gap=0)
f.head("F　WOORDEN VAN DE WEEK", 21, OLIVE, 5)
f.match_set("B2", "対応付け",
            ["de top 10", "het kaarslicht", "de stembus", "de stemming"],
            ["het licht van kaarsen in het donker",
             "de bus die stemmen ophaalt in het land",
             "de tien beste liedjes aller tijden",
             "het moment waarop de Kamer ja of nee zegt"],
            ["c", "a", "b", "d"],
            ["top 10=トップ10 c", "kaarslicht=ろうそくの光 a", "stembus=投票バス b", "stemming=採決 d"],
            instr="単語と意味を組み合わせる")
f.head("G　DIALOOG OP DE KERSTMARKT", 21, OLIVE, 5)
f.ex("B1", "空所補充", "A", "kraam = 屋台",
     "— Mama, wat is dat? (A. een kraam · B. een boek)", size=13.8, gap=0)
f.ex("B1", "空所補充", "A", "lichtjes = 小さな灯り",
     "— Een kraam met ___ en cadeaus. (A. lichtjes · B. boeken)", size=13.8, gap=0)
f.ex("B1", "空所補充", "A", "kaars = ろうそく",
     "— Mag ik een ___ kopen? (A. kaars · B. schoen)", size=13.8, gap=0)
f.ex("B1", "空所補充", "A", "ゴウダのキャンドルライトはゴウダで",
     "— Ja. En daarna gaan we naar Gouda bij ___. (A. Kaarslicht · B. Robinson)", size=13.8, gap=0)
f.ex("B1", "空所補充", "A", "17:00 = トップ10の放送時間",
     "— Maandag luisteren we om ___ uur naar de top 10. (A. 17:00 · B. 20:45)", size=13.8, gap=0)
f.head("H　SCHRIJF ZELF", 21, OLIVE, 5)
MODELO = ("Maandag 7 december luister ik om 17:00 uur naar de top 10 van de Top 2000: mijn nummer één is Bohemian Rhapsody. "
          "Op woensdag kijk ik naar PSV – Atlético Madrid. "
          "Op vrijdag ga ik naar Gouda bij Kaarslicht: rond 19:50 uur gaan de lichtjes in de boom aan. "
          "Zaterdag ga ik naar de kerstmarkt in Haarlem. "
          "Zondag is de derde zondag van de advent. "
          "'s Avonds kijk ik naar Expeditie Robinson, aflevering 7. "
          "Ik heb gestemd op de Top 2000 — en ik heb een kaartje voor het Top 2000 Café gekocht. "
          "Wat een week vol muziek en licht!")
NWORDS = len(MODELO.split())
f.bridge("作文問題（唯一の答えはない）；モデル文は下記。")
f.ex("B1", "作文", "（自由課題、モデル文は下記）", f"モデル文は本ページのH欄（{NWORDS} 語）",
     "«Mijn week met de Top 2000 en Gouda bij Kaarslicht» Schrijf 80–100 woorden: wat doe jij deze week, stem jij op de Top 2000, en ga jij naar een kerstmarkt?", instr="作文", size=13.8, gap=0)
f.para("Tekstmodel: " + MODELO, 14.5, lh=1.3, split=False)
f.end_report()
print("P8-ex flow ended col", f.ci, "y", round(f.y, 1), "(bottom 1252)")

# ---- P8 photo (W47: every page carries a public-domain image) ----
# Placed in the final exercise column, below the flow, only if it fits
# above the answers rule at y=1264 (image + caption must end by 1252).
if f.ci == 3 and f.y + 16 + 200 + 78 <= 1252:
    _px = COLX[f.ci]
    _py = f.y + 16
    image(p, "pen.jpg", _px, _py, CW, 200)
    _cy = caption(p, _px, _py + 200, CW, "Een vulpen op een schrift. Schrijf je opstel eerst met de hand — dan in het net.",
                  "Foto: Aaron Burden / Unsplash — CC0")
    print("P8 photo placed at", _px, _py, "ends", _cy)
else:
    print("!! P8 photo NOT placed: flow ended col", f.ci, "y", round(f.y, 1))

# ================= ANTWOORDEN =================
p.hline(MX, RIGHT, 1264, OLIVE, 2)
p.text(MX, 1302, "ANTWOORDEN　解答 — ページごとに並んでいます：番号を探そう", 25, "sans", True, OLIVE)
p.text(RIGHT, 1302, "各問に短い解説つき　✓ はモデル文の課題", 19.5, "sans", False, GREY, anchor="end")
by_page = {}
for e_ in REG:
    by_page.setdefault(e_["page"], []).append(e_)
af = Flow(p, [(COLX[i], CW) for i in range(4)], 1328, 2560, tag="P8-keys")
for pg in sorted(by_page):
    af.para(f"— {pg} ページ —", 14, "sans", True, OLIVE, lh=1.16, gap=2, split=False)
    for e_ in by_page[pg]:
        txt = f"{e_['n']}. {e_['key']} — {e_['note']}"
        if e_["type"] == "作文":
            txt = f"{e_['n']}. ✓ {e_['note']}"
        af.para(txt, 13.5, lh=1.16, gap=0.5, split=False)
af.end_report()
p.foot(8)
p.save(f"{OUT}/p8-toets.svg")
print("P8 saved, TOTAL exercises:", len(REG))
from collections import Counter
print("by level", dict(Counter(e["level"] for e in REG)))
print("by page", dict(sorted(Counter(e["page"] for e in REG).items())))
print("model words:", NWORDS)
