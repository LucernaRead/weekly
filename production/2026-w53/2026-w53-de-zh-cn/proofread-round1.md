# Proofread round 1 — builder self-check, 2026-w53-de-zh-cn (not FINAL)

Scope: full explanation layer read in .text.md (443 CJK lines) + 8 cards
viewed in full + registry/keys three-way vs core + all mechanical gates.

Findings during build (all fixed, re-gated):
1. P8 keys overflow: flow ended y=2579 (bottom 2560) because Chinese
   answer notes are wider than the German ones. Notes shortened
   (retained German fragments trimmed, e.g. cloze/dialogue person notes;
   时间状语在前→时间在前； 主语—动词—宾语→主—谓—宾）, end y=2548,
   last answer bbox bottom 1897.2 pt, footer clear. Note-set unchanged
   (p8 compare CLEAN, 150/150, keydiff=[]).
2. Occlusion LINEX P2: RECHNEN rule crossed feature text
   ('am 30. Dezember.') — the 2-line Chinese etvous (German: 4 lines)
   pulled the section up 61 units. Etvous lengthened to 3 lines
   （还是要上班？…告诉我们你的假期！), re-audit 0 flags, P2-ex ends
   col 3/3 y=2247.

Checked clean:
- German core frozen: freeze baseline 8/8, diff removed strings are
  German explanation/furniture + P8 rewrap only; registry
  n/page/level/key identical 150/150; P7 verbatim phrases ≥2 (phrase 1 = 3).
- Explanation layer: all Simplified Chinese, Traditional-only probe {}
  (SVG + .text.md), no HINWEIS/ERKLÄRUNGEN AUF DEUTSCH/Antworten auf
  Seite 8 residue; qualifiers kept (caption 2021 qualifier, Glücksbringer
  据说， gesetzt fixed seed number, 556 Milliarden，即5560亿， 每季393欧元）;
  gloss headwords all occur in the articles; captions match image crops
  (P1 fireworks, P3 crowned Sternsinger, P4 1907 jump, P7 reading room,
  P8 darts in board); photo credits carried （照片：… — CC0/公共领域）.
- Furniture: 德语周报 VOL.10 女子跳四山， footer 正文德语　讲解简体中文 +
  第N版／共8版 8/8, gloss prefix 译注｜, MUSTER 范文（100词） = 100 words.
- Fonts SC only (pdffonts print/web), no TC/JP/KR; CJK↔Latin junctions
  clean on cards; no tofu/overflow/overlap/footer intrusion.
- Dates/weekdays date -d verified (Europe/Berlin); TO-FILL 10 markers
  verbatim in text.md and both PDFs; .text.md internal-semantics grep
  all zero classes (Sophie false positives only).
- ABSTRACT single line, no ASCII double quotes, VOL.10/A2–B2/150.

Retained as-is (core-frozen, by design): German section bands/box titles
(LEBEN/KULTUR/SPORT/JUGEND/VERTIEFUNG/SPRACHE, UND SIE?, ÜBUNGEN SEITE n),
chart source lines, match-set right-hand definitions, P7 lesson paras/
examples, reader letter + invite, teaser, writing prompt.

Conclusion: builder self-check clean after the two fixes above.
Independent proofread round still required before FINAL (SOP §8.4).
