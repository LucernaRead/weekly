# Self-proofread round 1 — 2026-w53-nl-zh-tw (builder, not FINAL)

Full read of all 498 CJK string literals after rewrite, .text.md, and
8 cards viewed in full. Dutch core frozen (freeze baseline 8/8,
registry n/page/level 150/150 vs core, answers rechecked vs registry;
keydiff 137/138 are the Traditional translation answers, 150 label).

Findings fixed during build:
1. Native-vocab pass: 煙火/彩券/克漏字/詞彙/主詞/受詞/完成式/機率/
   國定假日/牛奶桶/範例信/大排長龍 etc.; leftover 于/内/允许/小烟花/
   自放/生词/日程 forms caught by full-string read and fixed (fix1.py).
2. Kinsoku: P1 bridge · line-start, P1 cijfers ） punct-only line,
   P7 。 punct-only line — gloss shortenings (fix2.py + P7 note),
   rescan 0 Chinese hits; 4 Dutch-only frozen wraps adjudicated.
3. Qualifiers verified in print: 據媒體, 單一店家例子：一顆油球1.50歐元,
   整張/半張, 今年已產生25位, 14%觀眾猜測不是證據, 建議不是禁令,
   範例信非真實來信, bron: Nederlandse Loterij + 真實數據.
4. Dates/weekdays date -d Europe/Amsterdam all match print + ABSTRACT.
5. Simplified-only probe {} (SVG/.text.md/ABSTRACT/pdftotext); pdffonts
   TC only, no SC/JP/KR; footer/badge pairing visible all 8 pages.

No remaining findings in this self round. Independent proofread still
required before insert; this round does not certify FINAL.
TO-FILL 8 verbatim (T1×2, T2×2, T3, T4, T5, T6) as core.
