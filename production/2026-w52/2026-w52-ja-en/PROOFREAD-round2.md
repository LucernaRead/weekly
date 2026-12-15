# PROOFREAD round 2 (independent) — W52 ja-en VOL.9

Verdict: **NOT FINAL** — 2 problems, both in the English explanation
layer. No Japanese core text, answer key, TO-FILL, or geometry defect
found. Read-only proofread; only this report was written.

## Problems

1. **P1, trend box footer — mistranslation / dropped scope.**
   Printed English: `Sources in each article; not exact.`
   The Japanese line directly above it reads
   `出典：各発表の日付は記事の中にあります` (the announcement dates
   are in the articles), and the core Chinese layer reads
   `来源与日期见各篇文章，非精确统计` (sources and dates in each
   article; not exact statistics). The English drops both "dates" and
   "statistics", so "not exact" now attaches to the sources themselves
   — a different, weaker claim than either source text.
   Suggested fix: `Sources and dates in each article; figures not exact.`

2. **P8, answer note 96 — までに scope shifted.**
   Printed: `96. 4,144 — 4,144 known by April 2027`.
   The question (P6 Q96) and article read
   `2027年は、4月までに4,144品目の値上げが分かっています` — price
   rises scheduled through April 2027 are already known; までに bounds
   the rises, not the knowing. "Known by April 2027" moves the
   deadline onto the knowledge, implying the figure becomes known by
   that date. (Contrast note 19 `Post cards by 27 December` and the P7
   pattern `please do … by …`, both correctly inclusive of the day.)
   Suggested fix: `96. 4,144 — 4,144 rises known through April 2027`.

## Verified clean

- **Four SHA recomputed, all match dispatch:** text
  `0d469708bbf3c8b82709473032b711dc15667ee51727d51206fd8a82c95f3acd`
  38,468 B; print
  `5ed6ec2fdd298c5edf1bd6bbc84540286460198b3195b7e8a9bd2b7e37caf075`
  702,866 B; web
  `367f1c4e5f5375af8ba15c68aa1d48561c3b1542b5807bce4cec00b846348708`
  1,346,994 B; ABSTRACT
  `881f7fe4fed0c0f7b3859fba28516bfebff7f96a7e9b2c56bfc8ac8a56a9d44a`
  307 B. Core four SHA likewise recomputed and match dispatch.
- **Full read:** P1–P8 line by line (text export + all 8 cards viewed
  full-size); 150 questions continuous per page
  (10/18/18/18/18/18/12/38), every answer key and English note
  rechecked against its question and article, including matching sets
  (25–28, 43–46, 141–144), sentence-order notes (39–42, 133–136),
  translation keys 137–140, and conversions (¥10 million prize,
  ¥19.38 billion, 13.28 million admissions, about 560 million cards,
  45,473/218,570 = 20.8%, 45,473/17,076 ≈ 2.7×, 5.6/7.5億 ≈ 25% fall).
  P6 chart bars exactly proportional (0.022 px per vote).
- **TO-FILL 5**, verbatim Japanese bridges on P1/P3/P4×3, identical
  to core.
- **Freeze diff vs core-ja:** added CJK 14 total (P1 2, P2 1
  ideographic space, P5 1 ideographic space, P8 10) — quoted core
  vocabulary inside English notes (敗者復活, ゆず湯, 言語化, 満月,
  家計, 値上げ) + furniture spaces; no new Japanese content. Text
  export diff vs core is explanation-layer only.
- **p8.py compare:** CLEAN, 150/150 noted both sides, keydiff
  [137, 138, 139, 140] (English translation keys, expected).
- **occlusion_audit:** selftest OK, 0 flags, NEW vs core 0.
  **boxtitle_check:** 35 titles, 441 body lines, 0 DEFECT.
- **PDFs:** 8 pages both; pdftotext print = web byte-identical,
  51,326 B each. pdffonts: Noto Sans/Serif CJK JP + Newsreader +
  UnifrakturMaguntia only, no SC face in print or web.
- **CJK↔Latin junction scan** (span gaps incl. negative): minimum
  −0.43 pt (P3 `BAR|に`), −0.14 pt `Lucerna|編集部`, −0.37 pt
  `___ km|です。` — font-bbox artefacts, visually clean on the cards,
  same junctions as core; no eaten spaces in the English layer
  (e.g. `Who is your 推し?`, `use までに.`, `the ツッコミ` all spaced).
- **Dates/weekdays** verified `date -d` Asia/Tokyo: 14 Mon, 20 Sun,
  21 Mon, 22 Tue, 23 Wed, 24 Thu, 25 Fri, 26 Sat, 27 Sun, 28 Mon,
  29 Tue, 31 Thu, 1/2 Sat, 1/3 Sun, 1/4 Mon, 1/10 Sun — all as printed.
- **English layer otherwise faithful:** glosses all occur in the body;
  deadline semantics correct at note 19 / P7 pattern / error clinic;
  first-time vs order correct (note 36, 7 first-time acts); priority
  not overstated (note 58, first in line for 2027 Worlds); no residual
  Chinese explanation; UK spelling consistent (Practise, favourite,
  labour).
- **ABSTRACT:** English, single line, no ASCII double quotes, names
  VOL.9, A2–B2, 150 exercises and the issue's real topics.

Fix the two notes above, re-render, and re-proofread the changed
pages (P1, P8) plus gates for a FINAL round.
