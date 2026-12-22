# Proofread round 1 — builder self-check, 2026-w53-de-zh-tw (not FINAL)

Scope: full explanation layer read in .text.md (446 CJK lines) + 8 cards
viewed in full + registry/keys three-way vs core + all mechanical gates.

Findings during build (all fixed, re-gated):
1. P8 keys overflow: flow ended y=2564 (bottom 2560) because Traditional
   Chinese answer notes are wider than the German ones. Notes shortened
   (retained German fragments trimmed, e.g. cloze/dialogue person notes;
   動詞放在第二位→動詞第二位； 主—謂—賓； 時間在前）, end y=2548,
   last answer bbox bottom 1897.2 pt, footer clear. Note-set unchanged
   (p8 compare CLEAN, 150/150, keydiff=[]).

Checked clean:
- German core frozen: freeze baseline 8/8, diff removed strings are
  German explanation/furniture + P8 rewrap only; registry
  n/page/level/key identical 150/150; all 150 answers rechecked against
  core keys; P7 verbatim phrases ≥2 (phrase 1 = 3).
- Explanation layer: all Traditional Chinese, authored natively from the
  German (Taiwan usage: 週報/講解/計畫/手機/路跑/受詞）, simplified-only
  probe {} (SVG + .text.md; shared 面/里/後 adjudicated TC-valid),
  no HINWEIS/ERKLÄRUNGEN AUF DEUTSCH/Antworten auf Seite 8 residue;
  qualifiers kept (caption 攝於2021年新年，一如每年午夜， Glücksbringer
  據說， gesetzt fixed seed number, 556 Milliarden，即5560億， 每季393歐元）;
  gloss headwords all occur in the articles; captions match image crops
  (P1 fireworks, P3 crowned Sternsinger, P4 1907 jump, P7 reading room,
  P8 darts in board); photo credits carried （照片：… — CC0/公共領域）.
- Furniture: 德語週報 VOL.10 女子跳四山， footer 正文德語　講解繁體中文 +
  第N版／共8版 8/8, gloss prefix 譯註｜, MUSTER 範文（100詞） = 100 words.
- Fonts TC only (index 3; pdffonts print/web), no SC/JP/KR; CJK↔Latin
  direct adjacency 0, junctions clean on cards; kinsoku visual-line scan
  1,460 lines, 0 violations; no tofu/overflow/overlap/footer intrusion.
- Dates/weekdays date -d verified (Europe/Berlin); TO-FILL 10 markers
  verbatim in text.md and both PDFs; .text.md internal-semantics grep
  all zero classes; stems/golden-sentence sources/TOC present.
- ABSTRACT single line, no ASCII double quotes, VOL.10/A2–B2/150.

Retained as-is (core-frozen, by design): German section bands/box titles
(LEBEN/KULTUR/SPORT/JUGEND/VERTIEFUNG/SPRACHE, UND SIE?, ÜBUNGEN SEITE n),
chart source lines, match-set right-hand definitions, P7 lesson paras/
examples, reader letter + invite, teaser, writing prompt.

Conclusion: builder self-check clean after the one fix above.
Independent proofread round still required before FINAL (SOP §8.4).
