# FIX-LOG — 2026-w51-ja-it (fan-out build, 2026-12-07)

Fixes made during the fan-out build (round 1, before self-proofread).
Japanese target content is byte-identical to core-ja in all cases; only the
Italian explanation layer was changed. All fixes verified in build 3
(`build3-run.log`): run.py TOTAL 150, 0 FLOW OVERFLOW / 0 HEAD TOO WIDE /
0 BOX TITLE TOO WIDE; P7 col3 ends 1793.94 and teaser ends 2553.94
(exactly the core values); `flow[P8-keys]` ends y=2444 (bottom 2540).

## Fix 1 — P8 answer notes overflow (build 1)

- Found: `flow[P8-keys]` ended y=2569 vs bottom 2540 (29 px over);
  three `FLOW OVERFLOW [P8-keys]` warnings. Cause: Italian P8 answer
  notes are longer than the Chinese ones they replace (21 of 150 key
  lines wrapped to 2 lines at 13.3 pt serif in 422.5 px).
- Fix: shortened 15 P8 answer notes (note/notes-role translations) so
  each wraps to one line (verified with `svglib.wrap()` before/after):
  - #19 「头奖加前后奖共10亿日元」 "Primo premio con premi anteriore e
    posteriore: 1 miliardo di yen in tutto" → "Primo premio + anteriore
    e posteriore: 1 miliardo di yen"
  - #21 「年末调整每人减税3万至6万日元」 "Regolazione di fine anno: da
    30.000 a 60.000 yen di tasse in meno a persona" → "Regolazione di
    fine anno: 30.000–60.000 yen" (per-person detail stays in the P2
    article text)
  - #23 「100万日元中奖本数是去年的1.5倍」 "I premi da 1 milione di yen
    sono 1,5 volte quelli dello scorso anno" → "Premi da 1 milione di
    yen: 1,5 volte quelli del 2025"
  - #42 「主语＋地点＋副词＋动词」 "Soggetto + luogo + avverbio +
    verbo" → "Soggetto + luogo + avv. + verbo"
  - #44 「紅白歌合戦＝除夕夜的歌唱节目 b」 "紅白歌合戦 = il programma di
    canto della vigilia di Capodanno b" → "紅白歌合戦 = il canto della
    vigilia di Capodanno b"
  - #59 「混合团体是2028年洛杉矶奥运会新项目」 "La gara a squadre
    miste debutta alle Olimpiadi di Los Angeles 2028" → "Squadre
    miste: debutto a Los Angeles 2028"
  - #74 「罗森福袋预告获得100万次展示」 "Il teaser del fukubukuro
    Lawson ha avuto 1 milione di visualizzazioni" → "Teaser fukubukuro
    Lawson: 1 milione di visualizzazioni"
  - #105 「璃来龙一是花滑双人滑组合的爱称」 "«Rikuryu» è il soprannome
    della coppia di pattinaggio artistico" → "«Rikuryu»: soprannome
    della coppia di pattinaggio"
  - #110 「中央银行决定的利率叫政策利率」 "Il tasso deciso dalla banca
    centrale si chiama tasso di riferimento" → "Il tasso della banca
    centrale è il tasso di riferimento"
  - #111 「物价上行风险＝物价涨过头的担忧」 "物価の上振れリスク
    significa il timore che i prezzi salgano troppo" → "物価の上振れリスク
    = timore che i prezzi salgano troppo"
  - #115 「日本银行会议在12月17日（周四）开始」 "La riunione della
    Banca del Giappone inizia giovedì 17 dicembre" → "Riunione della
    Banca del Giappone: giovedì 17 dicembre"
  - #116 「日本银行决定结果在12月18日（周五）揭晓」 "La decisione della
    Banca del Giappone esce venerdì 18 dicembre" → "Decisione della
    Banca del Giappone: venerdì 18 dicembre"
  - #118 「M-1决赛与高中接力赛在12月20日（周日）」 "Finale dell’M-1 ed
    ekiden delle superiori: domenica 20 dicembre" → "Finale M-1 ed
    ekiden: domenica 20 dicembre"
  - #119 「天皇杯四分之一决赛在12月23日（周三）」 "Quarti di finale
    della Coppa dell’Imperatore: 23 dicembre (mercoledì)" → "Quarti di
    Coppa dell’Imperatore: 23 dicembre (mercoledì)"
  - #120 「全日本花滑锦标赛在12月24日（周四）开幕」 "I campionati
    giapponesi di pattinaggio artistico si aprono il 24 dicembre
    (giovedì)" → "Campionati di pattinaggio: 24 dicembre (giovedì)"
  - Deliberately NOT shortened: #133/#135/#136 (2-line notes with long
    frozen Japanese keys) and #137/#139/#140 (E-section keys, kept
    identical to the P7 quote translations); #138 note form unified
    (see Fix 3).
- Verified (build 2): `flow[P8-keys]` ends y=2444 (bottom 2540), zero
  overflow warnings. Core P8-keys ends 2397; the +47 px is the Italian
  layer, within the 96 px margin. Same fix shape as W51 ja-en (their
  Fix 1, 12 notes shortened).

## Fix 2 — P7 error-clinic note wrapping to 2 lines (build 1)

- Found: P7 col3 ended 1820.46 (core: 1793.94, +26.52 px) and the
  teaser ended 2580.46, past the 2560 content bottom. Cause: the
  error-clinic note 「い形容词要用「て」形连接。」 rendered as "Unisci
  gli aggettivi in い con la forma in て." wrapped to 2 lines at
  19.5 pt sans in 378.5 px (second line just "て."), while the Chinese
  fits one line. The letter note (lcn) already fits 3 lines, as the
  core's does.
- Fix: "Unisci gli aggettivi in い con la forma in て." → "Unisci gli
  aggettivi in い con て." (verified 1 line with `svglib.wrap()`).
- Verified (build 2): P7 col3 ends 1793.94, teaser ends 2553.94 —
  exactly the core values.

## Fix 3 — P8 cross-reference form unified (build 2 review)

- Found: freeze diff showed Q138's key note as "— Vedi pagina 3"
  (W50 reuse value for 「对照第3版」) while Q137/Q139/Q140 read
  "Vedi pag. 1/4/7" (W51 NEW values). The W50 Italian table itself
  mixed "Confronta pag. 1" with "Vedi pagina 2/3/6".
- Fix: added 「对照第3版」 → "Vedi pag. 3" to the W51 NEW table
  (NEW wins over W50 reuse). All four P8 cross-references now read
  "Vedi pag. N".
- Verified (build 3): p8 SVG contains "Vedi pag. 3" ×1, "Vedi pagina 3"
  ×0; build 3 run log clean (see above).

## Not a defect — P1-geminids 8 px over nominal bottom

- `flow[P1-geminids]` ends y=2298 vs bottom 2290 in BOTH the edition
  and the core (same in W51 ja-en build 1). Japanese content is
  byte-identical to the core; the quiz hline at 2346 leaves 48 px
  clearance. No action taken.

## Not a defect — D2 junction scan negatives (adjudicated)

- `junction_scan_it.py`: 1904 junctions, 0 COLLAPSED-risk. Spaced
  junctions (real inter-word gaps): 188, minimum ink gap 2.4 px
  (the "___ " fill-in blanks before Japanese continuations — same
  geometry as the core, stems frozen), 0 zero-width gaps.
- Negative-mid no-space junctions are model artifacts, not overlaps:
  gloss entries whose next run starts with U+3000 (the full-width
  space is real, the model counts 0 for it), and correct Japanese
  no-space typography identical to the core (e.g. "（8面", "VIVANT』",
  "午前10時"). The worst, P7 "（8面" mid −10.2, was visually verified
  on the core's rendered P7 card (`qc-p7-kanjibox-8men.png`): clean
  spacing, no touch. Occlusion audit: 0 flags.

## Cascade — re-fan-out from the FIXED core-ja (round-7 FINAL), 2026-12-07

Cascade agent: 2026-12-07. The core's round-4 caption fix and round-5
watermark crop had not yet been ported to this edition, so the round-2
FINAL build was not publishable as-is. Re-fan-out from the fixed core
(print SHA `1c5d6e60…`, 930,374 B; web SHA `989f5da1…`, 2,626,490 B)
with the original apply script
(`scratch-cascade-ja-it-dec07/apply_fanout_ja_it.py`, a copy of
`scratch-fanout-ja-it-dec07/apply_fanout_ja_it.py` repointed to the
fixed core + a scratch build dir; never run pointed at the edition
dir). `translations.json` already contained the shortened Fix 1/2/3
values, so the re-fan-out reproduces all three original fixes.

### Re-fan-out diff (fresh build vs the shipped edition sources)

Exactly the two core fixes, nothing else:

1. `content12.py:122`: `映画館の客席。` → `映画館の外観。`
   (frozen caption role, carried byte-identical from the core);
   `assets/CREDITS.md`: "Cinema auditorium" → "Cinema facade
   (exterior)".
2. `assets/kiyomizu-red-house.jpg`: 960×720 (`651cb3de…`) → 960×668
   (`4c0b0ace…`, bottom 52 px removed, watermark gone).
3. `ja-core-checks.py` differs only in its dump-path scratch dir name
   (not copied into the edition — the edition keeps its original).
   All other sources byte-identical (`content34/56/7/8.py`, `bslib4.py`,
   `render.py`, `run.py`, `svglib.py`, `ja-core-bandscan.py`, other
   assets).

### Rebuild

- `run.py` in the scratch build: TOTAL 150, 0 FLOW OVERFLOW / 0 HEAD
  TOO WIDE / 0 BOX TITLE TOO WIDE; `flow[P8-keys]` ends y=2444,
  P7 col3 1793.94, teaser 2553.94 — the core values.
- Changed SVGs vs the shipped edition: p1 and p3 ONLY (p2, p4–p8
  byte-identical). Token-level diff of p1: exactly one token,
  `映画館の客席。『` → `映画館の外観。『`. p3: zero structural
  differences; only the embedded JPEG bytes (hash `651cb3de…` →
  `4c0b0ace…`, placement x=1439.5 y=200 w=422.5 h=290 unchanged).
- The 5 changed files (content12.py, kiyomizu asset, CREDITS.md,
  p1/p3 SVGs) were copied into the edition dir with SHA-256
  verification, then the edition was rebuilt cleanly via
  `tools/run_build.py --build <edition> --out <scratch>/run-build
  --steps run,render` under the render lock (`cascade-ja-it-dec07`,
  claimed 22:31:53Z, released 22:34:36Z; memory available 1405 MB).
  This time the run completed cleanly — no post-run integrity abort
  (nothing was written into the edition dir during the run; the
  FIX-LOG/KIT/proofread writes all happened after). Build-copy SVGs
  matched the edition SVGs 8/8; cards + slimmed print PDF promoted
  with SHA-256 verification (9/9 PROMOTE-OK).
- Render: run.py exit 0, render.py exit 0; raw print PDF 14,896,081 B
  → JPEG passthrough 9,585,501 B → font dedup 796,152 B (< 1 MB).
  Kiyomizu in the slim pass: 960×668 → 269×202 (placement unchanged).
- Web PDF + `.text.md` built under the same lock claim
  (`tools/webpdf.py svg Lucerna-VOL8-JA-IT-web.pdf`, 2,361,859 B,
  52,557 text bytes; `export_textmd_it.py`, 54,646 B, 3,838 lines).
  `.text.md` line 339 now reads `映画館の外観。『`.

### Verification of the two fixes (rebuilt edition)

- Caption: `映画館の外観` ×1 / `客席` ×0 in content12.py, p1 SVG,
  print AND web PDF text layers, and `.text.md`. Seen on the P1 card
  under the Opéra facade photo.
- Watermark: placed asset 960×668 SHA `4c0b0ace…`; rendered P3 photo
  viewed at 2× (full photo + bottom strip): clean red temple gate, no
  "REDMI NOTE 13 PRO", no "2026.06.18 06:49", no text in the image.
- P8 true last baseline: y=2514.92 (SVG `<text y>` and PDF span
  origins agree to 0.00 px; guide 2560; the gate's bbox-bottom figure
  is 2518.4). Same as the round-2 true baseline (2514.9).
- Freeze diff vs core is byte-identical to the original build's:
  added CJK 23, added Latin 420, per-page counts equal.
- Full gate suite (`gates_w51_it.py`): OVERALL ALL PASS — see
  `WEEKLY-KIT.md` §3 for the table.
- Self-proofread round 3 (`proofread-round3.md`): all 8 cards
  inspected; 0 issues. **Verdict: FINAL — 0 issues.**

### Files (old → new)

- Print PDF `Lucerna-VOL8-JA-IT.pdf`: 797,850 B,
  `6da2f055498f447cfa612f6d213ca18679ed49e321cca18661b4d35263d5e270`
  → 796,152 B,
  `e00354c2a1b644fee8e3761e48df5dcc4839c6656643f7d34d5dfdaceb7071cb`
- Web PDF `Lucerna-VOL8-JA-IT-web.pdf`: 2,374,752 B,
  `6cbbd76eefdb9aa674f0ce2c0f743eaa411dc8010cb7d62b3a23ed13db95e0d5`
  → 2,361,859 B,
  `6e655941f48cc43b1a7c42336704ba8986dafd7f256297202586ba56892461e3`
- `.text.md`: 54,646 B,
  `7e47bef5e9bdd31fa17dd4155880965c0da32c4ff2a10a80468e74340dd762ce`
  → 54,646 B,
  `1a76caacc4d6717f404c6d45889837e7b8e3328cb2a252707fa1caa4d5995eec`
- ABSTRACT.txt: unchanged (491 B, `25dabf62…`).
- SVG SHA-256 (first 16): p1 `37386e844d55dbcb`, p2 `19fb472d0299d839`,
  p3 `39e563213423cae2`, p4 `414d180b36b70d9b`, p5 `aea862c150719433`,
  p6 `eadb21674fcf3c2a`, p7 `b44cf6b4b1795d04`, p8 `a37a610d2957955b`.
- Card SHA-256 (first 16): p1 `c079edf8846b1e33`, p2 `16d4eb15abf8797c`,
  p3 `2467990bc8a2789d`, p4 `fd0a2cd7e39489fb`, p5 `ba05e625259fb157`,
  p6 `94cfac7a1f57a31d`, p7 `4dcef475fba3bd94`, p8 `50dae30f523dd802`.

### Status

Cascade complete. No commit, no push. A fresh INDEPENDENT proofread
round follows per SOP §8 (round 3 here is the cascade agent's own
self-proofread, not the gate).
