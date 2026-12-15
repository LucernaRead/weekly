# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P8 · TOETS EN ANTWOORDEN =================
CURPAGE[0] = 8
p = BSPage4()
p.band("TOETS EN ANTWOORDEN　テストと答え", "De Lucerna", "8ページ　De grote toets van de week + alle antwoorden")

f = Flow(p, [(COLX[i], CW) for i in range(4)], 180, 1252, tag="P8-ex")
f.head("A　VUL DE KRONIEK IN", 21, OLIVE, 5)
f.ex("B1", "穴埋め選択", "B", "ガラスの家は12月24日に閉まる",
     "Het Glazen Huis sluit op donderdag ___ december. (A. 23 · B. 24)", size=13.8, gap=0)
f.ex("B1", "穴埋め選択", "A", "Top 2000 は12月25日0時に開始",
     "De Top 2000 begint op vrijdag ___ december om 00:00 uur. (A. 25 · B. 26)", size=13.8, gap=0)
f.ex("B1", "穴埋め選択", "A", "最も短い日は12月21日月曜日",
     "De kortste dag is op maandag ___ december. (A. 21 · B. 22)", size=13.8, gap=0)
f.ex("B1", "穴埋め選択", "B", "Jolene は98位から10位へ",
     "«Jolene» steeg van plek 98 naar plek ___. (A. 1 · B. 10)", size=13.8, gap=0)
f.ex("B1", "穴埋め選択", "B", "PSV は16節を終えて38ポイントで首位",
     "PSV staat bovenaan met ___ punten. (A. 35 · B. 38)", size=13.8, gap=0)
f.ex("B1", "穴埋め選択", "B", "上院は12月15日火曜日に採決した",
     "De Eerste Kamer stemde op dinsdag ___ december. (A. 14 · B. 15)", size=13.8, gap=0)
f.ex("B1", "穴埋め選択", "A", "NK スケートは12月27日日曜日に開始",
     "Het NK schaatsen begint op zondag ___ december. (A. 27 · B. 28)", size=13.8, gap=0)
f.ex("B1", "穴埋め選択", "A", "ダーツ世界選手権は1月3日に終了",
     "Het WK darts eindigt op ___ januari. (A. 3 · B. 11)", size=13.8, gap=0)
f.head("B　ALGEMENE VRAGEN", 21, OLIVE, 5)
f.ex("A2", "選択問題", "B", "全ランキングは12月14日月曜日に発表",
     "De hele Top 2000-lijst werd bekend op... A. maandag 7 december · B. maandag 14 december · C. donderdag 24 december", size=13.8, gap=0)
f.ex("A2", "選択問題", "B", "光の祭典には光の芸術作品が19点",
     "Het Amsterdam Light Festival heeft... A. 15 kunstwerken · B. 19 kunstwerken · C. 28 kunstwerken", size=13.8, gap=0)
f.ex("A2", "選択問題", "B", "Efteling 夜間チケットは33ユーロ",
     "Het avondticket voor de Winter Efteling kost... A. 10 euro · B. 33 euro · C. 56 euro", size=13.8, gap=0)
f.ex("B1", "選択問題", "A", "グローニンゲンが6–5でフェイエノールトに勝った",
     "FC Groningen won van Feyenoord met... A. 6–5 · B. 5–6 · C. 6–6", size=13.8, gap=0)
f.ex("B1", "選択問題", "B", "ダーツ世界選手権の決勝は1月3日",
     "De finale van het WK darts is op... A. 20 december · B. 3 januari · C. 11 december", size=13.8, gap=0)
f.ex("B1", "選択問題", "B", "2000位は Touch Me",
     "Nummer 2000 van de lijst is... A. «Jolene» · B. «Touch Me» · C. «Avond»", size=13.8, gap=0)
f.ex("B2", "選択問題", "B", "F1類の花火だけがまだ許されている",
     "Welk vuurwerk mag nog? A. F2 · B. F1, zoals sterretjes · C. F4", size=13.8, gap=0)
f.ex("B2", "選択問題", "B", "花火禁止は8月1日に施行",
     "Het vuurwerkverbod geldt sinds... A. 1 juli · B. 1 augustus · C. 1 december", size=13.8, gap=0)
f.head("C　LEES EN ANTWOORD", 21, OLIVE, 5)
f.para("Lisa woont in Amsterdam. Op maandag 21 december is het de kortste dag: om 16:29 uur gaat de zon onder. Op donderdag 24 december kijkt zij om 23:00 uur naar de Openingsshow van de Top 2000. Op vrijdag 25 december eet zij met haar familie: zij gaan gourmetten. Haar nummer één is Bohemian Rhapsody.", 15, lh=1.3, split=False)
f.ex("A2", "選択問題", "B", "Lisa はアムステルダムに住んでいる",
     "Waar woont Lisa? A. in Maastricht · B. in Amsterdam · C. in Arnhem", size=13.8, gap=0)
f.ex("A2", "選択問題", "B", "彼女は12月24日にオープニングショーを見る",
     "Wat doet Lisa op donderdag 24 december? A. Zij gaat gourmetten · B. Zij kijkt naar de Openingsshow · C. Zij leest een boek", size=13.8, gap=0)
f.ex("A2", "選択問題", "C", "彼女は12月25日に家族と卓上の小さな鍋を囲む",
     "Wanneer gaat Lisa gourmetten? A. op 21 december · B. op 24 december · C. op 25 december", size=13.8, gap=0)
f.ex("B1", "選択問題", "B", "12月21日の日没は16:29",
     "Hoe laat gaat de zon onder op 21 december? A. om 08:48 uur · B. om 16:29 uur · C. om 21:50 uur", size=13.8, gap=0)
f.head("D　MAAK DE ZINNEN", 21, OLIVE, 5)
f.ex("A2", "文の組み立て", "Nederland luistert de kerst door.", "主語 + 動詞 + 目的語",
     "nederland / luistert / de kerst door → ___", instr="文の組み立て", size=13.8, gap=0)
f.ex("B1", "文の組み立て", "Wij gaan vrijdag gourmetten.", "主語 + 動詞 + 時間 + 不定詞",
     "wij / gaan / vrijdag / gourmetten → ___", instr="文の組み立て", size=13.8, gap=0)
f.ex("B1", "文の組み立て", "Ik kijk zondag naar het schaatsen.", "主語 + 動詞 + 時間 + 目的語",
     "ik / kijk / zondag / naar het schaatsen → ___", instr="文の組み立て", size=13.8, gap=0)
f.ex("B1", "文の組み立て", "Lisa luistert vrijdag naar de Top 2000.", "主語 + 動詞 + 時間 + 目的語",
     "lisa / luistert / vrijdag / naar de top 2000 → ___", instr="文の組み立て", size=13.8, gap=0)
f.head("E　VERTAAL", 21, OLIVE, 5)
f.ex("A2", "翻訳", "オランダの人々はラジオを聞いてクリスマスを過ごす。", "1ページ目参照",
     "Nederland luistert de kerst door. → ___", instr="翻訳", size=13.8, gap=0)
f.ex("B1", "翻訳", "PSV が38ポイントで首位です。", "4ページの元の文",
     "PSV staat bovenaan met 38 punten. → ___", instr="翻訳", size=13.8, gap=0)
f.ex("B1", "翻訳", "De Top 2000 begint op vrijdag 25 december om middernacht.", "om middernacht に注意（真夜中に）",
     "Top 2000 は12月25日金曜日の真夜中に始まります。→ ___", instr="翻訳", size=13.8, gap=0)
f.ex("B2", "翻訳", "Sterretjes mogen nog wel, maar vuurpijlen zijn verboden.", "mogen / verboden の対比",
     "線香花火はまだ使えますが、ロケット花火は禁止されています。→ ___", instr="翻訳", size=13.8, gap=0)
f.head("F　WOORDEN VAN DE WEEK", 21, OLIVE, 5)
f.match_set("B2", "語彙の組み合わせ",
            ["gourmetten", "de kerststol", "het Glazen Huis", "sterretjes"],
            ["brood met vruchten en amandelspijs",
             "klein F1-vuurwerk dat vonken geeft",
             "aan tafel je eigen pannetje bakken",
             "de glazen radiostudio van Serious Request"],
            ["c", "a", "d", "b"],
            ["gourmetten = 卓上の小さな鍋 c", "kerststol = クリスマスのパン a", "Glazen Huis = ガラスの家 d", "sterretjes = 線香花火 b"],
            instr="言葉と意味の組み合わせ")
f.head("G　DIALOOG IN HET GLAZEN HUIS", 21, OLIVE, 5)
f.ex("B1", "穴埋め選択", "B", "ガラスの家は今年アーネムにある",
     "— Waar staat het Glazen Huis dit jaar? (A. in Amsterdam · B. in Arnhem)", size=13.8, gap=0)
f.ex("B1", "穴埋め選択", "A", "司会者3人は Barend、Wijnand、Nellie",
     "— Wie zijn de dj's? (A. Barend, Wijnand en Nellie · B. Tim en Ruud)", size=13.8, gap=0)
f.ex("B1", "穴埋め選択", "B", "Serious Request は12月24日に終了",
     "— Wanneer eindigt Serious Request? (A. op 18 december · B. op 24 december)", size=13.8, gap=0)
f.ex("B1", "穴埋め選択", "B", "寄付金はオランダ熱傷財団へ",
     "— Voor wie is het geld? (A. voor de Top 2000 · B. voor de Brandwonden Stichting)", size=13.8, gap=0)
f.ex("B1", "穴埋め選択", "B", "毎日24時間放送",
     "— Hoe lang maken de dj's radio per dag? (A. 12 uur per dag · B. 24 uur per dag)", size=13.8, gap=0)
f.head("H　SCHRIJF ZELF", 21, OLIVE, 5)
MODELO = ("Maandag 21 december is de kortste dag: om half vijf is het al donker. "
          "Ik ga met vrienden naar een korte film in de bioscoop. "
          "Donderdagavond kijk ik naar de Openingsshow van de Top 2000 op NPO 1. "
          "Om middernacht hoor ik het eerste liedje: Touch Me van The Doors. "
          "Vrijdag eet ik met mijn familie: wij gaan gourmetten en er is kerststol. "
          "Mijn nummer één is Bohemian Rhapsody, maar Jolene vind ik ook mooi. "
          "Zondag kijk ik naar het schaatsen in Thialf. "
          "Wat een week vol muziek, licht en lekker eten!")
NWORDS = len(MODELO.split())
f.bridge("作文問題（唯一の答えはありません）；模範文は下にあります。")
f.ex("B1", "作文", "（自由問題、模範文は下にあります）", f"模範文はこのページのH欄（{NWORDS}語）",
     "«Mijn kerstweek met radio en gourmetten» Schrijf 80–100 woorden: wat doe jij deze week, luister jij naar de Top 2000, en wat eet jij met Kerstmis?", instr="作文", size=13.8, gap=0)
f.para("Tekstmodel: " + MODELO, 14.5, lh=1.3, split=False)
f.end_report()
print("P8-ex flow ended col", f.ci, "y", round(f.y, 1), "(bottom 1252)")

# ---- P8 photo (W47: every page carries a public-domain image) ----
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
p.text(MX, 1302, "ANTWOORDEN　答え — ページごとに並んでいるので、番号を探してください", 25, "sans", True, OLIVE)
p.text(RIGHT, 1302, "各問題に日本語の短い解説付き　✓は模範文の問題", 19.5, "sans", False, GREY, anchor="end")
by_page = {}
for e_ in REG:
    by_page.setdefault(e_["page"], []).append(e_)
af = Flow(p, [(COLX[i], CW) for i in range(4)], 1328, 2560, tag="P8-keys")
for pg in sorted(by_page):
    af.para(f"— PAGINA {pg} —", 14, "sans", True, OLIVE, lh=1.16, gap=2, split=False)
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
