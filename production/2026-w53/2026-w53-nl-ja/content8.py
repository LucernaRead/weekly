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
f.ex("B1", "穴埋め選択", "A", "NKスケート決勝は12月28日月曜日",
     "De finales van het NK schaatsen zijn op maandag ___ december. (A. 28 · B. 31)", size=13.8, gap=0)
f.ex("B1", "穴埋め選択", "B", "大晦日の夜は12月31日木曜日",
     "Oudejaarsavond is op donderdag ___ december. (A. 25 · B. 31)", size=13.8, gap=0)
f.ex("B1", "穴埋め選択", "A", "海水浴は1月1日金曜日正午",
     "De Nieuwjaarsduik is op vrijdag ___ januari om 12:00 uur. (A. 1 · B. 2)", size=13.8, gap=0)
f.ex("B1", "穴埋め選択", "B", "Wie is de Mol? は1月2日土曜日に初放送",
     "«Wie is de Mol?» begint op zaterdag ___ januari. (A. 1 · B. 2)", size=13.8, gap=0)
f.ex("B1", "穴埋め選択", "B", "ダーツ決勝は1月3日日曜日",
     "De finale van het WK darts is op zondag ___ januari. (A. 2 · B. 3)", size=13.8, gap=0)
f.ex("B1", "穴埋め選択", "A", "学校は1月4日月曜日に始まる",
     "De school begint weer op maandag ___ januari. (A. 4 · B. 8)", size=13.8, gap=0)
f.ex("B1", "穴埋め選択", "B", "EKスケートは1月8日に始まる",
     "Het EK schaatsen begint op vrijdag ___ januari. (A. 4 · B. 8)", size=13.8, gap=0)
f.ex("B1", "穴埋め選択", "A", "禁止は8月1日から",
     "Het vuurwerkverbod geldt sinds ___ augustus 2026. (A. 1 · B. 31)", size=13.8, gap=0)
f.head("B　ALGEMENE VRAGEN", 21, OLIVE, 5)
f.ex("A2", "選択問題", "B", "F1の花火だけがまだ許されている",
     "Welk vuurwerk mag nog? A. F2 · B. F1, zoals sterretjes · C. F4", size=13.8, gap=0)
f.ex("A2", "選択問題", "A", "海水浴はスヘフェニンゲンで",
     "De Nieuwjaarsduik is in... A. Scheveningen · B. Rotterdam · C. Leeuwarden", size=13.8, gap=0)
f.ex("A2", "選択問題", "C", "オリーボルには粉砂糖がかかっている",
     "Op oliebollen zit... A. kaas · B. zout · C. poedersuiker", size=13.8, gap=0)
f.ex("B1", "選択問題", "B", "Claudia de Breij は4回目の大晦日ショー",
     "Claudia de Breij doet de conference voor de... A. eerste keer · B. vierde keer · C. twaalfde keer", size=13.8, gap=0)
f.ex("B1", "選択問題", "B", "ダーツ決勝は1月3日21:00",
     "De finale van het WK darts is op... A. 28 december · B. 3 januari om 21:00 uur · C. 8 januari", size=13.8, gap=0)
f.ex("B1", "選択問題", "A", "Top 2000の1位はBohemian Rhapsody",
     "Op nummer 1 van de Top 2000 staat... A. «Bohemian Rhapsody» · B. «Jolene» · C. «Avond»", size=13.8, gap=0)
f.ex("B2", "選択問題", "B", "第一院は2025年7月1日に禁止の法律を可決した",
     "De Eerste Kamer nam de wet aan op... A. 1 augustus 2026 · B. 1 juli 2025 · C. 31 december 2026", size=13.8, gap=0)
f.ex("B2", "選択問題", "C", "宝くじの1等は1枚で3000万ユーロ",
     "De hoofdprijs van de Oudejaarstrekking is... A. 15 miljoen euro · B. 25 miljoen euro · C. 30 miljoen euro", size=13.8, gap=0)
f.head("C　LEES EN ANTWOORD", 21, OLIVE, 5)
f.para("Lisa woont in Utrecht. Op donderdag 31 december koopt zij oliebollen bij de bakker en kijkt zij 's avonds naar de oudejaarsconference. Om 23:00 uur zet zij de radio aan voor het laatste uur van de Top 2000. Op vrijdag 1 januari om 12:00 uur doet zij mee aan de Nieuwjaarsduik in Scheveningen. Daarna eet zij erwtensoep.", 15, lh=1.3, split=False)
f.ex("A2", "選択問題", "B", "Lisa はユトレヒトに住んでいる",
     "Waar woont Lisa? A. in Scheveningen · B. in Utrecht · C. in Rotterdam", size=13.8, gap=0)
f.ex("A2", "選択問題", "B", "彼女は大晦日の夜に喜劇ショーを見る",
     "Wat doet Lisa op oudejaarsavond? A. Zij duikt de zee in · B. Zij kijkt naar de conference · C. Zij schaatst in Thialf", size=13.8, gap=0)
f.ex("A2", "選択問題", "C", "彼女は1月1日に海水浴に参加する",
     "Wanneer doet Lisa mee aan de Nieuwjaarsduik? A. op 31 december · B. op 2 januari · C. op 1 januari", size=13.8, gap=0)
f.ex("B1", "選択問題", "B", "彼女は23:00にラジオをつけて最後の1時間を聞く",
     "Hoe laat zet Lisa de radio aan? A. om 20:30 uur · B. om 23:00 uur · C. om 12:00 uur", size=13.8, gap=0)
f.head("D　MAAK DE ZINNEN", 21, OLIVE, 5)
f.ex("A2", "文の組み立て", "Nederland steekt zelf geen vuurwerk af.", "主語 + 動詞 + 目的語",
     "nederland / steekt / zelf geen vuurwerk af → ___", instr="文の組み立て", size=13.8, gap=0)
f.ex("B1", "文の組み立て", "Wij eten op 31 december oliebollen.", "主語 + 動詞 + 時間 + 目的語",
     "wij / eten / op 31 december / oliebollen → ___", instr="文の組み立て", size=13.8, gap=0)
f.ex("B1", "文の組み立て", "Ik kijk zaterdag naar Wie is de Mol?", "主語 + 動詞 + 時間 + 目的語",
     "ik / kijk / zaterdag / naar wie is de mol → ___", instr="文の組み立て", size=13.8, gap=0)
f.ex("B1", "文の組み立て", "Lisa duikt op 1 januari de zee in.", "主語 + 動詞 + 時間 + 目的語",
     "lisa / duikt / op 1 januari / de zee in → ___", instr="文の組み立て", size=13.8, gap=0)
f.head("E　VERTAAL", 21, OLIVE, 5)
f.ex("A2", "翻訳", "今年、オランダの人々は自分で花火を上げません。", "1ページ目参照",
     "Dit jaar steekt Nederland zelf geen vuurwerk af. → ___", instr="翻訳", size=13.8, gap=0)
f.ex("B1", "翻訳", "線香花火はよいが、ロケット花火はだめです。", "2ページの元の文",
     "Sterretjes mogen, pijlen niet. → ___", instr="翻訳", size=13.8, gap=0)
f.ex("B1", "翻訳", "De Nieuwjaarsduik is op vrijdag 1 januari om 12:00 uur in Scheveningen.", "om 12:00 uur に注意",
     "元日の海水浴は1月1日金曜日の正午にスヘフェニンゲンで行われます。→ ___", instr="翻訳", size=13.8, gap=0)
f.ex("B2", "翻訳", "De burgemeester kan een vereniging een ontheffing geven.", "kan + 不定詞は最後に",
     "市長は団体に免除の許可を与えることができます。→ ___", instr="翻訳", size=13.8, gap=0)
f.head("F　WOORDEN VAN DE WEEK", 21, OLIVE, 5)
f.match_set("B2", "語彙の組み合わせ",
            ["de oliebol", "sterretjes", "de Nieuwjaarsduik", "de ontheffing"],
            ["klein F1-vuurwerk dat vonken geeft",
             "toestemming van de burgemeester om iets toch te mogen",
             "een ronde bol van deeg met poedersuiker",
             "op 1 januari om 12:00 uur de koude zee in"],
            ["c", "a", "d", "b"],
            ["oliebol=揚げ菓子 c", "sterretjes=線香花火 a", "Nieuwjaarsduik=元日の海水浴 d", "ontheffing=免除の許可 b"],
            instr="言葉と意味の組み合わせ")
f.head("G　DIALOOG BIJ DE KRAAM", 21, OLIVE, 5)
f.ex("B1", "穴埋め選択", "B", "オリーボルの屋台は12月30日と31日が一番忙しい",
     "— Wanneer is het hier het drukst? (A. op 25 december · B. op 30 en 31 december)", size=13.8, gap=0)
f.ex("B1", "穴埋め選択", "A", "オリーボルには具なしとレーズン入りの2種類がある",
     "— Welke oliebollen zijn er? (A. zonder vulling en met krenten en rozijnen · B. met kaas en met vis)", size=13.8, gap=0)
f.ex("B1", "穴埋め選択", "B", "オリーボルには粉砂糖がかかっている",
     "— Wat zit er bovenop? (A. zout · B. poedersuiker)", size=13.8, gap=0)
f.ex("B1", "穴埋め選択", "A", "午後にはよく売り切れるので、予約がよい",
     "— Moet ik bestellen? (A. Ja, in de middag is alles vaak op · B. Nee, er is altijd genoeg)", size=13.8, gap=0)
f.ex("B1", "穴埋め選択", "B", "大晦日の夜はオリーボルを食べてショーを見る",
     "— Wat doe jij op oudejaarsavond? (A. Ik steek pijlen af · B. Ik eet oliebollen en kijk naar de show)", size=13.8, gap=0)
f.head("H　SCHRIJF ZELF", 21, OLIVE, 5)
MODELO = ("Donderdag 31 december is oudejaarsavond. "
          "Overdag sta ik in de rij bij de oliebollenkraam. "
          "Ik koop tien oliebollen met poedersuiker voor mijn familie. "
          "'s Avonds kijken wij naar de oudejaarsconference op tv. "
          "Om 23:00 uur zetten wij de radio aan voor het laatste uur van de Top 2000. "
          "Wij steken alleen sterretjes aan, want pijlen mogen niet meer. "
          "Om middernacht tellen wij af: tien, negen, acht … gelukkig nieuwjaar! "
          "Op 1 januari kijk ik naar de Nieuwjaarsduik in Scheveningen. "
          "Zelf duik ik niet, maar de erwtensoep eet ik graag mee.")
NWORDS = len(MODELO.split())
f.bridge("作文の問題です（正解は一つではありません。モデル文は下記。）")
f.ex("B1", "作文", "（正解は一つではありません。モデル文は下記。）", f"模範文はこのページのH欄（{NWORDS}語）",
     "«Mijn oudejaarsavond» Schrijf 80–100 woorden: wat eet jij op oudejaarsavond, kijk jij naar de conference of de Top 2000, en wat is jouw voornemen voor januari?", instr="作文", size=13.8, gap=0)
f.para("Tekstmodel: " + MODELO, 14.5, lh=1.3, split=False)
f.end_report()
print("P8-ex flow ended col", f.ci, "y", round(f.y, 1), "(bottom 1252)")

# ---- P8 photo ----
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
