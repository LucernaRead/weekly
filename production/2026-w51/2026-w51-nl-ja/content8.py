# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P8 · TOETS EN ANTWOORDEN =================
CURPAGE[0] = 8
p = BSPage4()
p.band("TOETS EN ANTWOORDEN　練習と答え", "De Lucerna", "第8ページ　De grote toets van de week + alle antwoorden")

f = Flow(p, [(COLX[i], CW) for i in range(4)], 180, 1252, tag="P8-ex")
f.head("A　VUL DE KRONIEK IN", 21, OLIVE, 5)
f.ex("B1", "空所補充", "B", "ブマは12月17日の期限に間に合わない",
     "Buma haalt de deadline van ___ december niet. (A. 15 · B. 17)", size=13.8, gap=0)
f.ex("B1", "空所補充", "A", "彼の助言が届くのは1月15日頃",
     "Zijn advies komt pas rond ___ januari. (A. 15 · B. 17)", size=13.8, gap=0)
f.ex("B1", "空所補充", "A", "クリスマス休暇は12月19日土曜日に始まる",
     "De kerstvakantie begint op zaterdag ___ december. (A. 19 · B. 20)", size=13.8, gap=0)
f.ex("B1", "空所補充", "A", "NSの新時刻表は12月13日日曜日に始まる",
     "De nieuwe dienstregeling van NS gaat in op zondag ___ december. (A. 13 · B. 14)", size=13.8, gap=0)
f.ex("B1", "空所補充", "B", "PSVは15節を終えて35ポイントで首位",
     "PSV staat bovenaan met ___ punten. (A. 32 · B. 35)", size=13.8, gap=0)
f.ex("B1", "空所補充", "B", "上院は12月15日火曜日に採決する",
     "De Eerste Kamer stemt op dinsdag ___ december. (A. 14 · B. 15)", size=13.8, gap=0)
f.ex("B1", "空所補充", "A", "Serious Requestは12月18日金曜日に始まる",
     "Serious Request begint op vrijdag ___ december. (A. 18 · B. 20)", size=13.8, gap=0)
f.ex("B1", "空所補充", "A", "ダーツ世界選手権は1月3日に終わる",
     "Het WK darts eindigt op ___ januari. (A. 3 · B. 11)", size=13.8, gap=0)
f.head("B　ALGEMENE VRAGEN", 21, OLIVE, 5)
f.ex("A2", "選択", "B", "完全版リストは12月14日月曜日に発表",
     "De hele Top 2000-lijst hoor je op... A. maandag 7 december · B. maandag 14 december · C. donderdag 24 december", size=13.8, gap=0)
f.ex("A2", "選択", "B", "光の祭典には19点のライトアート作品がある",
     "Het Amsterdam Light Festival heeft... A. 15 kunstwerken · B. 19 kunstwerken · C. 28 kunstwerken", size=13.8, gap=0)
f.ex("A2", "選択", "B", "イェルーン・クラーメルは20年以上シンタクラース番組の記者を務めた",
     "Jeroen Kramer stopte na... A. 10 jaar · B. ruim 20 jaar · C. 30 jaar", size=13.8, gap=0)
f.ex("B1", "選択", "B", "フェイエノールトはアウェーでヴィレムIIに1−0で敗北",
     "Feyenoord verloor bij Willem II met... A. 0–1 · B. 1–0 · C. 1–1", size=13.8, gap=0)
f.ex("B1", "選択", "B", "ダーツ世界選手権の決勝は1月3日",
     "De finale van het WK darts is op... A. 20 december · B. 3 januari · C. 11 december", size=13.8, gap=0)
f.ex("B1", "選択", "B", "Lil Kleineはオランダで最も再生されたアーティスト",
     "De meest gestreamde artiest van Nederland is... A. Frenna · B. Lil Kleine · C. Ronnie Flex", size=13.8, gap=0)
f.ex("B2", "選択", "B", "ファットバイクの最低年齢は14歳",
     "De minimumleeftijd voor de fatbike is... A. 12 jaar · B. 14 jaar · C. 16 jaar", size=13.8, gap=0)
f.ex("B2", "選択", "B", "Intersolveは12月2日にオフラインになった",
     "Intersolve ging offline op... A. 1 december · B. 2 december · C. 7 december", size=13.8, gap=0)
f.head("C　LEES EN ANTWOORD", 21, OLIVE, 5)
f.para("Lisa woont in Amsterdam. Op maandag 7 december luistert zij om 17:00 uur naar de top 10 van de Top 2000: haar nummer één is Bohemian Rhapsody. Op zaterdag 19 december gaat zij naar de kerstmarkt in Maastricht. Op zondag 20 december is het de vierde zondag van de advent. 's Avonds kijkt zij naar Expeditie Robinson, aflevering 8.", 15, lh=1.3, split=False)
f.ex("A2", "選択", "B", "リサはアムステルダムに住んでいる",
     "Waar woont Lisa? A. in Maastricht · B. in Amsterdam · C. in Deventer", size=13.8, gap=0)
f.ex("A2", "選択", "B", "彼女は12月7日にトップ10を聴く",
     "Wat doet Lisa op maandag 7 december? A. Zij kijkt naar Robinson · B. Zij luistert naar de top 10 · C. Zij leest een boek", size=13.8, gap=0)
f.ex("A2", "選択", "C", "彼女は12月19日にクリスマスマーケットへ行く",
     "Wanneer gaat Lisa naar de kerstmarkt? A. op 7 december · B. op 13 december · C. op 19 december", size=13.8, gap=0)
f.ex("B1", "選択", "B", "彼女は日曜の夜に無人島番組を見る",
     "Wanneer kijkt Lisa naar Expeditie Robinson? A. op zaterdagavond · B. op zondagavond · C. op maandagavond", size=13.8, gap=0)
f.head("D　MAAK DE ZINNEN", 21, OLIVE, 5)
f.ex("A2", "文を作る", "Buma haalt de deadline niet.", "主語＋動詞＋目的語",
     "buma / haalt / de deadline niet → ___", instr="文を作る", size=13.8, gap=0)
f.ex("B1", "文を作る", "Wij gaan zaterdag naar de kerstmarkt.", "主語＋動詞＋時間＋場所",
     "wij / gaan / zaterdag / naar de kerstmarkt → ___", instr="文を作る", size=13.8, gap=0)
f.ex("B1", "文を作る", "Ik kijk zondag naar Robinson.", "主語＋動詞＋時間＋目的語",
     "ik / kijk / zondag / naar robinson → ___", instr="文を作る", size=13.8, gap=0)
f.ex("B1", "文を作る", "Lisa luistert maandag naar de top 10.", "主語＋動詞＋時間＋目的語",
     "lisa / luistert / maandag / naar de top 10 → ___", instr="文を作る", size=13.8, gap=0)
f.head("E　VERTAAL", 21, OLIVE, 5)
f.ex("A2", "翻訳", "ブマは12月17日の期限に間に合わない。", "1ページの記事と見比べよう",
     "Buma haalt de deadline van 17 december niet. → ___", instr="翻訳", size=13.8, gap=0)
f.ex("B1", "翻訳", "PSVは35ポイントで首位に立っている。", "4ページの原文",
     "PSV staat bovenaan met 35 punten. → ___", instr="翻訳", size=13.8, gap=0)
f.ex("B1", "翻訳", "De kerstvakantie begint op zaterdag 19 december.", "zaterdag の位置に注意",
     "クリスマス休暇は12月19日土曜日に始まる。→ ___", instr="翻訳", size=13.8, gap=0)
f.ex("B2", "翻訳", "De Eerste Kamer kan het Belastingplan alleen aannemen of verwerpen, niet wijzigen.", "aannemen／verwerpen／wijzigen の3つの動詞",
     "上院は税制案を可決・否決するだけで、修正はできない。→ ___", instr="翻訳", size=13.8, gap=0)
f.head("F　WOORDEN VAN DE WEEK", 21, OLIVE, 5)
f.match_set("B2", "語彙",
            ["de fatbike", "het lijnnummer", "de stembus", "het pepernoten-pensioen"],
            ["het nummer van de treinlijn",
             "een grapje over het afscheid van Jeroen Kramer",
             "een dikke, zware elektrische fiets",
             "de bus die stemmen ophaalt in het land"],
            ["c", "a", "d", "b"],
            ["fatbike=ファットバイク c", "lijnnummer=ライン番号 a", "stembus=投票バス d", "pepernoten-pensioen=ペーパーノーテン年金（冗談） b"],
            instr="語と意味を結ぼう")
f.head("G　DIALOOG IN HET GLAZEN HUIS", 21, OLIVE, 5)
f.ex("B1", "空所補充", "B", "ガラスの家は今年アーネムにある",
     "— Waar staat het Glazen Huis dit jaar? (A. in Amsterdam · B. in Arnhem)", size=13.8, gap=0)
f.ex("B1", "空所補充", "A", "3人の司会者はバーレント、ヴァイナント、ネリー",
     "— Wie zijn de dj's? (A. Barend, Wijnand en Nellie · B. Jeroen en Merel)", size=13.8, gap=0)
f.ex("B1", "空所補充", "B", "Serious Requestは12月18日から始まる",
     "— Wanneer begint Serious Request? (A. op 14 december · B. op 18 december)", size=13.8, gap=0)
f.ex("B1", "空所補充", "B", "寄付金はオランダ火傷財団へ",
     "— Voor wie is het geld? (A. voor de Top 2000 · B. voor de Brandwonden Stichting)", size=13.8, gap=0)
f.ex("B1", "空所補充", "B", "毎日24時間放送",
     "— Hoe lang maken de dj's radio per dag? (A. 12 uur per dag · B. 24 uur per dag)", size=13.8, gap=0)
f.head("H　SCHRIJF ZELF", 21, OLIVE, 5)
MODELO = ("Maandag 14 december hoor ik de hele Top 2000-lijst: mijn nummer één is Bohemian Rhapsody. "
          "Op dinsdag stemt de Eerste Kamer over het Belastingplan — ik kijk naar het nieuws. "
          "Op vrijdag begint Serious Request: ik vraag mijn favoriete liedje aan. "
          "Zaterdag ga ik naar de kerstmarkt in Maastricht. "
          "Ik neem de trein, lijnnummer IC6. "
          "Zondag is de vierde zondag van de advent. "
          "'s Avonds kijk ik naar Expeditie Robinson, aflevering 8. "
          "Ik heb gestemd op de Top 2000 — en ik heb een kaartje voor het Top 2000 Café gekocht. "
          "Wat een week vol muziek en licht!")
NWORDS = len(MODELO.split())
f.bridge("作文は自由課題。モデル文は下記。")
f.ex("B1", "作文", "（自由課題、モデル文は下記）", f"モデル文は本ページ H 欄（{NWORDS} 語）",
     "«Mijn week met de Top 2000 en de kerstmarkt» Schrijf 80–100 woorden: wat doe jij deze week, stem jij op de Top 2000, en ga jij naar een kerstmarkt?", instr="作文", size=13.8, gap=0)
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
p.text(MX, 1302, "ANTWOORDEN　解答 — ページ順に並んでいます。問題番号で探してください", 25, "sans", True, OLIVE)
p.text(RIGHT, 1302, "各問に日本語の解説つき　✓は作文問題", 19.5, "sans", False, GREY, anchor="end")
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
