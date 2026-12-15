NOT FINAL

# Proofread round 2 (independent) — 2026-w52-it-ja — 2026-12-14

Independent full proofread (fresh, sceptical). 1 defect found; therefore
not FINAL. No files changed except this report. No insert/commit/push.

## Defect (1)

### D-1. P1 IN BREVE / SCI: 「（4ペー」— opening parenthesis and digit 4 overlap in ink (D2 junction)

- Location: P1, IN BREVE box, SCI item, last-but-one visual line:
  `ディア、水曜日カンピーリオ。（4ペー` / `ジ）`
  (source: `content12.py:125`,
  `"ナイターの回転が2つ：月曜日アルタ・バディア、水曜日カンピーリオ。（4ページ）"`).
- Evidence (print PDF char origins, PyMuPDF rawdict, 15 pt):
  `（` origin x=1306.12 pt, `4` origin x=1316.62 pt — advance only
  10.50 pt = 0.70 em. The same construction elsewhere in the same box
  is full-width: `（3ページ）` `（` x=1126.12 → `3` x=1141.12
  (15.00 pt), `（6ページ）` `（` x=1156.12 → `6` x=1171.12
  (15.00 pt).
- Evidence (visual): 6x nearest-neighbour crop of
  `cards/p1-prima.png` at that line shows the `4` sitting on the right
  stroke of `（` (ink overlap), whereas `（3` in the SANREMO item
  above is cleanly separated. Scratch crops:
  `scratch-proof-it-ja-r2/crop-paren4.png` vs `crop-paren3.png`
  (under `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w52/`).
- Scan of all 268 CJK→Latin junctions in the print PDF (origin
  advance / font size): this is the sole outlier at 0.70 em; the next
  tightest is 0.846 em (`は1`, P8 answer 124, visually clean), all
  others ≥ 0.908 em. So this is a single-site defect, not a class.
- Note: the builder's D2 approximation (spaced junctions with
  bbox gap > 1 pt, min 1.082 pt) cannot see this junction because its
  bbox gap is negative (−4.5 pt); the occlusion audit also reports
  0 flags. It is only visible on the rendered card / by origin scan.
- Required fix (builder's call): reflow that item so `（4ページ）`
  is set at full advance (e.g. break before `（`, or shorten the SCI
  line), rebuild, and re-proof. The `ペー／ジ` line split itself is
  not a kinsoku violation.

## Everything else checked clean

### Four SHA (recomputed at start, all match dispatch and KIT)
- text `1d8385039570f7c25eeb0b7573aaf0cb00777ce0524c977d92a8a5f6395f414f` 50,837 B
- print `6e910bd0e41f467996f21a1322303e77023d5a83463f548968cab7e1b54c6d61` 669,453 B
- web `4160f5225bd658214c64835c91240e8cc9749a93ab37e13866a9b83df6e4bfb1` 809,746 B
- ABSTRACT `b8a80ea15ff737f4629d0ea3fd7f2a6d3b3f498a428159f009b3b862ccd80396` 399 B
- Core four SHA also recomputed, all match dispatch (text ea4a3694…
  47,151 B; print 83c8c4ca… 428,296 B; web 59f8a14f… 358,207 B;
  ABSTRACT 1e8f85c0… 263 B).

### Italian core frozen
- `freeze.py diff` core vs edition SVG: rc=0; added CJK 4,059 chars
  (Japanese explanation layer), added Latin 233 strings. I adjudicated
  every added pure-Latin string per page: all are answer keys, cited
  Italian terms, numbers, furniture fragments, or rewrap fragments of
  core text (e.g. `la sosta` / `natalizia` from the P1 gloss rewrap);
  no new Italian prose. Removed strings are the Italian explanations.
- Source diff core vs edition (`content12/34/56/7/8.py`): changes are
  explanation/furniture strings only; articles, headlines, stems,
  tables, model text unchanged. `assets/` byte-identical (`diff -rq`
  clean). `svglib.py` diff = JP face (`_jp_index`, Noto Serif/Sans
  CJK JP families) + kinsoku wrap only; `bslib4.py` diff = Japanese
  footer/page line/gloss prefix only.
- Exercise registry by AST over both trees: 138 `ex()` calls each
  (+ 3 matching groups of 4 = 150); level counts identical
  (ex() A2 42 / B1 67 / B2 29; with matching groups A2 46 / B1 71 /
  B2 33, as KIT); keys identical positionally except ex.150's
  parenthetical (translated, never printed as a key).

### Japanese explanation layer
- Read in full via `2026-w52-it-ja.text.md` (all 8 pages, bridges,
  glosses, captions/credits, exercise instructions, 150 answer notes,
  FRASI glosses, P7 error explanations, ABSTRACT). Native Japanese
  throughout; Italian retained only as cited terms, verb-form grammar
  notes (e.g. `scegliere: noi scegliamo`), section heads, and the
  `LETTERE DEI LETTORI` box title (W51 precedent, boxtitle-driven).
  Gloss-list boxes (P2/P3/P4/P5/P6) list Italian vocab under `解説 —`
  exactly as the core lists them under `Nota —`; no definitions were
  dropped relative to core.
- Numbers localised consistently in Japanese notes (42.0%, 181.60
  euro, 約6,558件) and match core values (39/34/33/32 points, 46%,
  25 Campioni, 95-word model — model recounted: 95 words).
- Captions match their images (San Siro 1950s postcard, panettone,
  Mina 1960, Stadio Olimpico, stage singer, Manzoni/Hayez, Vermeer
  letter) and credits/licences match `assets/CREDITS.md`
  (public domain / CC0 as printed).

### Answers 1–150
- Every key re-derived from its stem/text/chart: all 150 correct,
  including matching sets 25–28 (b,a,d,c), 52–55 (b,a,d,c),
  141–144 (b,d,c,a); arithmetic 85 (39−34=5), 86 (34+34=68);
  grammar keys (presente, passato prossimo incl. `è stato acceso`,
  futuro incl. `ci saranno`, congiuntivo 93–96/105–108, periodo
  ipotetico 109–112, comparativi 56–59). Numbering continuous
  1–150; page distribution P1 10 / P2 18 / P3 18 / P4 18 / P5 18 /
  P6 18 / P7 12 / P8 38 as KIT. Cross-references (contents page,
  FRASI page refs, LA PAROLA → P1, E TU? → VOL.10 P7) all correct.
- `p8.py compare --target it --total 150` (own run): CLEAN,
  core 150 noted = edition 150 noted, missing=[], extra_count=0,
  uncertain=[], keydiff=[].

### CJK typography
- `pdffonts` print and web (own run): CJK fonts are
  `NotoSansCJKjp` / `NotoSerifCJKjp` subsets only; 0 CJKsc anywhere.
  SVG font families: Newsreader, Noto Serif CJK JP, Noto Sans CJK JP,
  UnifrakturMaguntia only.
- Kinsoku: builder scanner 0 flags; own PDF line-level scan
  (PyMuPDF lines, NO_START/NO_END sets incl. small kana and ー):
  0 flags.
- D2 junctions: see D-1 — one ink overlap; all other junctions
  visually clean on the cards (incl. P8 answer columns at crop
  magnification).

### Mechanical gates (own runs, logs in scratch-proof-it-ja-r2/)
- `occlusion_audit.py` edition vs core: selftest OK (6 planted
  classes fired), edition 0 flags, core 0 flags, NEW 0. rc=0.
- `boxtitle_check.py`: 25 titles, 242 body lines, 0 DEFECT,
  0 OBSERVE, 0 marginal. rc=0.
- `spill_sweep.py`: 29 boxes, 99 candidates, 0 SPILL, 99 OBSERVE. rc=0.
- `pdftotext` print vs web: byte-identical plain (51,544 B) and
  `-layout` (107,179 B). Both PDFs 8 pages, 1462.5×2025 pt.
  P8 minimum span size 9.75 pt (PyMuPDF), as KIT.

### Dates / weekdays (`date -d`, Europe/Rome)
2026-12-21 Mon, 22 Tue, 23 Wed, 24 Thu, 25 Fri, 26 Sat, 27 Sun;
31 Thu; 2027-01-02 Sat, 01-06 Wed, 01-07 Thu; 2027-02-16 Tue,
02-20 Sat; also 2026-12-11 Fri, 13 Sun, 14 Mon, 16 Wed, 18 Fri,
19 Sat, 28 Mon, 29 Tue. Every Italian and Japanese date/weekday
string in the edition matches (決勝は12月22日火曜日, クリスマスは
12月25日金曜日, 聖ステファノの日は12月26日土曜日, セリエAは
1月2日土曜日, サンレモ2027は2月16日から20日まで, etc.).

### TO-FILL / promises / ABSTRACT
- TO-FILL: 11 markers in edition text, same 11 sites as core,
  verbatim Italian, unfilled; matches KIT's 7-item list.
- W51 it promises present: Dunesday bilancio box (TO-FILL),
  Natale/Santo Stefano coverage, Capodanno preview, Serie A January
  resumption preview, LETTERE editor's example + Japanese disclosure
  with VOL.10 promise.
- ABSTRACT.txt: Japanese, single line (+ trailing newline), no ASCII
  double quote, 399 B; names masthead, VOL.9, dates, real topics,
  8 pages, A2–B2, 150 exercises. No forbidden phrasing.

### Visual (8 cards, each inspected)
P1–P8: no overflow, overlap (except D-1), footer intrusion, or
image/caption mismatch; JP glyph forms throughout (no Simplified
forms spotted); P8 answers end with a clean gap above the footer
rule; badges/levels legible and consistent with the registry.

## Verdict
NOT FINAL — 1 defect (D-1, P1 `（4` ink overlap). Fix and rebuild,
then a fresh full independent round is required; everything else in
this round was clean.
