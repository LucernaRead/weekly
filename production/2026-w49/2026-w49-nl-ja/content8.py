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
f.ex("B1", "穴埋め選択", "B", "Pakjesavondは12月",
     "Pakjesavond is op zaterdag ___ december. (A. november · B. december)", size=13.8, gap=0)
f.ex("B1", "穴埋め選択", "B", "シンタクラース・ニュース 18:00",
     "Het Sinterklaasjournaal is elke dag om ___ uur. (A. 12:00 · B. 18:00)", size=13.8, gap=0)
f.ex("B1", "穴埋め選択", "A", "新しいシンタクラースはGijs Naber",
     "De nieuwe Sinterklaas heet ___. (A. Gijs Naber · B. Stefan de Walle)", size=13.8, gap=0)
f.ex("B1", "穴埋め選択", "B", "投票週間は11月30日に始まる",
     "De Stemweek begint op maandag ___ november. (A. 24 · B. 30)", size=13.8, gap=0)
f.ex("B1", "穴埋め選択", "A", "Pepernootは第47週41位",
     "Pepernoot staat op nummer ___ in week 47. (A. 41 · B. 57)", size=13.8, gap=0)
f.ex("B1", "穴埋め選択", "B", "PSVは29ポイントでエールディヴィジ首位",
     "PSV staat bovenaan met ___ punten. (A. 28 · B. 29)", size=13.8, gap=0)
f.ex("B1", "穴埋め選択", "B", "AZ–PSV、土曜日20:00",
     "AZ – PSV is op zaterdag 5 december om ___ uur. (A. 16:30 · B. 20:00)", size=13.8, gap=0)
f.ex("B1", "穴埋め選択", "B", "ティアルフ・ワールドカップは12月4–6日",
     "De wereldbeker in Thialf is van 4 tot ___ december. (A. 5 · B. 6)", size=13.8, gap=0)
f.head("B　ALGEMENE VRAGEN", 21, OLIVE, 5)
f.ex("A2", "選択問題", "B", "待降節第2主日は12月6日",
     "De tweede zondag van de advent is op... A. 29 november · B. 6 december · C. 19 december", size=13.8, gap=0)
f.ex("A2", "選択問題", "B", "ライトフェスティバルは1月17日まで続く",
     "Het Light Festival duurt tot... A. 27 december · B. 17 januari · C. 31 januari", size=13.8, gap=0)
f.ex("A2", "選択問題", "B", "ロイヤル・クリスマス・フェアはハーグにある",
     "De Royal Christmas Fair is in... A. Amsterdam · B. Den Haag · C. Maastricht", size=13.8, gap=0)
f.ex("B1", "選択問題", "B", "Stefan de Walleは15年間シンタクラースを演じた",
     "Stefan de Walle speelde Sinterklaas... A. vijf jaar · B. vijftien jaar · C. zesentwintig jaar", size=13.8, gap=0)
f.ex("B1", "選択問題", "B", "フェイエノールトはエクセルシオールに2–3で負けた",
     "Feyenoord verloor met 2–3 van... A. Ajax · B. Excelsior · C. AZ", size=13.8, gap=0)
f.ex("B1", "選択問題", "A", "トップ10は12月7日に発表される",
     "De top 10 van de Top 2000 hoor je op... A. maandag 7 december · B. zaterdag 5 december · C. maandag 14 december", size=13.8, gap=0)
f.ex("B2", "選択問題", "A", "3党は下院150議席のうち66議席しか持っていない",
     "De drie partijen hebben in de Tweede Kamer... A. 66 van de 150 zetels · B. 76 van de 150 zetels · C. 150 van de 150 zetels", size=13.8, gap=0)
f.ex("B1", "選択問題", "C", "ロビンソンの決勝は2027年2月28日",
     "De finale van Expeditie Robinson is op... A. 6 december · B. 25 december · C. 28 februari 2027", size=13.8, gap=0)
f.head("C　LEES EN ANTWOORD", 21, OLIVE, 5)
f.para("Sanne woont in Amsterdam. Op maandag 30 november stemt zij voor de Top 2000: haar nummer één is Babydoll. Elke dag kijkt zij om 18:00 uur naar het Sinterklaasjournaal. Vrijdag 4 december is de laatste gewone aflevering. Zaterdag 5 december is het pakjesavond: zij geeft haar surprise met een gedicht van vier regels. Zondag 6 december is de tweede zondag van de advent. Op zondagavond kijkt zij ook naar Expeditie Robinson.", 15, lh=1.3, split=False)
f.ex("A2", "選択問題", "B", "サンネはアムステルダムに住んでいる",
     "Waar woont Sanne? A. in Grave · B. in Amsterdam · C. in Rotterdam", size=13.8, gap=0)
f.ex("A2", "選択問題", "B", "彼女は11月30日にTop 2000に投票する",
     "Wat doet Sanne op maandag 30 november? A. Zij kijkt naar Robinson · B. Zij stemt voor de Top 2000 · C. Zij leest een boek", size=13.8, gap=0)
f.ex("A2", "選択問題", "B", "パッケスアーフォントに彼女は小さな詩つきのサプライズを贈る",
     "Wat geeft Sanne op pakjesavond? A. een boek · B. een surprise met een gedicht · C. een lampion", size=13.8, gap=0)
f.ex("B1", "選択問題", "B", "彼女は毎日18:00にシンタクラース・ヨーナールを見る",
     "Wanneer kijkt Sanne naar het Sinterklaasjournaal? A. om 12:00 uur · B. om 18:00 uur · C. om 20:00 uur", size=13.8, gap=0)
f.head("D　MAAK DE ZINNEN", 21, OLIVE, 5)
f.ex("A2", "文を作る", "Het Sinterklaasjournaal begint om 18:00 uur.", "主語 + 動詞 + 時間",
     "het sinterklaasjournaal / begint / om 18:00 uur → ___", instr="文を作る", size=13.8, gap=0)
f.ex("B1", "文を作る", "Wij stemmen maandag voor de Top 2000.", "主語 + 動詞 + 時間 + 目的",
     "wij / stemmen / maandag / voor de top 2000 → ___", instr="文を作る", size=13.8, gap=0)
f.ex("B1", "文を作る", "Ik maak een surprise met een gedicht.", "主語 + 動詞 + 目的語 + 方法",
     "ik / maak / een surprise / met een gedicht → ___", instr="文を作る", size=13.8, gap=0)
f.ex("B1", "文を作る", "Sanne kijkt zondagavond naar Robinson.", "主語 + 動詞 + 時間 + 目的語",
     "sanne / kijkt / zondagavond / naar robinson → ___", instr="文を作る", size=13.8, gap=0)
f.head("E　VERTAAL", 21, OLIVE, 5)
f.ex("A2", "翻訳", "シンタクラース・ニュースは毎日18:00に放送される。", "3ページの記事と比べよう",
     "Het Sinterklaasjournaal is elke dag om 18:00 uur te zien. → ___", instr="日本語に訳す", size=13.8, gap=0)
f.ex("B1", "翻訳", "PSVは敵地でNECに4–1で勝ち、29ポイントで首位。", "4ページの原文",
     "PSV won met 1–4 bij NEC en staat bovenaan met 29 punten. → ___", instr="日本語に訳す", size=13.8, gap=0)
f.ex("B1", "翻訳", "Het Light Festival in Amsterdam duurt tot 17 januari.", "動詞duurtに注意",
     "アムステルダム・ライトフェスティバルは1月17日まで続く。 → ___", instr="オランダ語に訳す", size=13.8, gap=0)
f.ex("B2", "翻訳", "Ik maak een surprise met een kort gedicht.", "surprise は決まった言い方",
     "小さな詩つきのサプライズを作ります。→ ___", instr="オランダ語に訳す", size=13.8, gap=0)
f.head("F　WOORDEN VAN DE WEEK", 21, OLIVE, 5)
f.match_set("B2", "対応付け",
            ["pakjesavond", "de surprise", "de stembus", "het gedicht"],
            ["een klein versje bij een cadeau",
             "de bus die stemmen ophaalt in het land",
             "de avond van 5 december met de grote cadeaus",
             "een cadeau in een gekke verpakking"],
            ["c", "d", "b", "a"],
            ["pakjesavond=プレゼントの夜 c", "surprise=変装プレゼント d", "stembus=投票バス b", "gedicht=詩 a"],
            instr="語と意味を結ぶ")
f.head("G　DIALOOG BIJ DE SCHOEN", 21, OLIVE, 5)
f.ex("B1", "穴埋め選択", "A", "schoen = 靴",
     "— Mama, waar moet mijn ___? (A. schoen · B. boek)", size=13.8, gap=0)
f.ex("B1", "穴埋め選択", "A", "wortel = ニンジン（馬のため）",
     "— Bij de deur, met een ___ voor het paard. (A. wortel · B. lampion)", size=13.8, gap=0)
f.ex("B1", "穴埋め選択", "A", "verlanglijstje = 願い事リスト",
     "— En mijn ___ erin? (A. verlanglijstje · B. journaal)", size=13.8, gap=0)
f.ex("B1", "穴埋め選択", "B", "cadeautje = 小さな贈り物",
     "— Ja. Sinterklaas brengt 's nachts een ___. (A. mantel · B. cadeautje)", size=13.8, gap=0)
f.ex("B1", "穴埋め選択", "A", "18:00 = シンタクラース・ニュースの時間",
     "— Eerst kijken we om ___ uur naar het Sinterklaasjournaal. (A. 18:00 · B. 20:45)", size=13.8, gap=0)
f.head("H　SCHRIJF ZELF", 21, OLIVE, 5)
MODELO = ("Maandag 30 november stem ik voor de Top 2000: mijn nummer één is Babydoll. "
          "Elke dag kijk ik om 18:00 uur naar het Sinterklaasjournaal. "
          "Op dinsdag zingt Ilse DeLange in Goes — ik luister naar de radio. "
          "Op vrijdag is de laatste gewone aflevering. "
          "Zaterdag 5 december is het pakjesavond: ik geef mijn surprise met een gedicht van vier regels. "
          "Zondag is de tweede zondag van de advent. "
          "'s Avonds kijk ik naar Expeditie Robinson, aflevering 6. "
          "De Top 2000 Stembus was in Groningen — ik was er niet, maar ik heb gestemd. "
          "Wat een week vol muziek en licht!")
NWORDS = len(MODELO.split())
f.bridge("作文課題（正解は一つではない）；下のモデル文を見てください。")
f.ex("B1", "作文", "(自由課題、モデル文は下)", f"H のモデル文を見てください（{NWORDS}語）",
     "«Mijn week met pakjesavond en de Top 2000» Schrijf 80–100 woorden: wat doe jij deze week, stem jij voor de Top 2000, en maak jij een surprise?", instr="作文", size=13.8, gap=0)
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
p.text(RIGHT, 1302, "答えにはどれも日本語の短い注がある　✓ は作文問題", 19.5, "sans", False, GREY, anchor="end")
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
