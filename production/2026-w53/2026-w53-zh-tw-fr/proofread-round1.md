# Proofread round 1 (builder self-proofread) — W53 zh-tw-fr VOL.10

Builder self-check, not FINAL. Full French layer read on the 8
rendered cards + SVG/text layer; all 150 keys and answer notes
checked against stems/articles/chart; dates/weekdays with `date -d`
Asia/Taipei; arithmetic re-derived. TO-FILL markers are by design
(24, as core) and not findings.

## Finding fixed

1. P7 B1 head 「散場考試的話　Foule et examen」 HEAD TOO WIDE on
   first build → shortened to "Foule-examen"; whole issue rebuilt
   (run.py zero warnings), re-rendered under render lock, all gates
   re-run green. No other finding.

## Checked clean

- French layer: glosses, furniture, heads, captions, answer notes
  all French, tu address consistent; no English residue beyond
  proper names (Ultimate Song Chart, My Favourite Song, WinterFest,
  GSAT, TPBL/P. LEAGUE+, venue/team names) and pinyin in word notes.
  Dates "31 déc."/"1er janv.", times "20 h 27", thousands with
  space, decimal comma; 散場 = dispersion, 分流 = déviation,
  公眾假期 = jour férié, 躉船 = barges (23 embarcations en tout,
  barges avec pontons — core round-4 wording kept), 即場投票 =
  vote en direct, 收官 = dernier jour / finit.
- Core layer: Traditional Chinese verbatim (freeze baseline 8/8,
  diff added CJK = 法語 furniture only); SIMP_ONLY_HITS [];
  matching/cloze stems frozen; golden quotes 8× exactly 2 with
  (p. 1–6) sources; source-qualifier half-sentences kept in
  captions (file photo / c.1920 archive).
- Answers: numbering 1–150 continuous, keys in page order, p8
  compare CLEAN 150/150 keydiff=[]; notes agree with keys
  (incl. Q31 B 23 embarcations, Q37/Q112 躉船， Q44 b).
  Arithmetic: 999−360=639; 13 min 14 s=794 s; 30 900−29 500=1 400;
  30 900−20 008=10 892; 4,745 %; 360 s=6 min; 106 min=1 h 46;
  10−3=7; Dec 28→Jan 22=25 days; Dec 30→Jan 3=4; Dec 31→Jan 3=3.
  Writing model 136 chars (120–180).
- Dates/weekdays: Dec 25 Fri, Dec 28 Mon, Dec 30 Wed, Dec 31 Thu,
  Jan 1 Fri, Jan 2 Sat, Jan 3 Sun, Jan 5 Tue, Jan 22 Fri,
  Jan 24 Sun — all as printed.
- Geometry: occlusion 0 flags, boxtitle 0/0/0, spill 0 SPILL,
  edge scan 0 TOUCH/0 NEAR; 8 cards viewed, no overflow/overlap/
  footer intrusion; P8 last baseline y=2542.16 (margin 37.84 px).
- PDFs: 8 pages, text layer present, pdftotext print=web=raw
  byte-identical (108,119 B); q80 render diff print max 0.000145,
  web max 0.000106 (≤0.0005); pdffonts TC faces only.
- `.text.md`: internal-semantics grep 0; stems, golden-quote
  sources and `## Page N` headings complete; TO-FILL 24.
- ABSTRACT: French, single line, no ASCII double quotes, frame
  «150 exercices à partir des thèmes de cette semaine», A2-B2,
  facts from this issue only.

## Verdict

Self-proofread round 1 complete after the one fix above. Not
self-certified FINAL; independent full round required (SOP §8),
after TO-FILL fill. No insert/commit/push performed.
