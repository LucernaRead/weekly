FINAL

# Proofread round 2 (independent) — W53 zh-tw-fr VOL.10 (2026-12-28–2027-01-03)

Fresh full independent round, sceptical pass on the rendered product
(8 cards viewed page by page, P1 masthead top line + date string
enlarged crop, .text.md, SVG text layer, both PDFs). Nothing
modified except this report; no source edits, no insert/commit/push.
TO-FILL markers are by design, checked for equality with core below.

## Four SHA — recomputed, match dispatch/KIT

- `2026-w53-zh-tw-fr.text.md` 50,713 B
  8ad339ce43239681cd55ed11fa1997e86745b61acfc364dc31290ee35a7f5c19
- `Lucerna-VOL10-zh-tw-fr.pdf` 1,196,572 B
  d1a1a359c195edc731569e10188cad0d223285f9e7a984f0363527b7bb11c4d2
- `Lucerna-VOL10-zh-tw-fr-web.pdf` 960,770 B
  6b819a198a3ef1ea94b0469a02f3525ae00646534601ce31ad7f22237fd91ee2
- `ABSTRACT.txt` 593 B
  5ebe5a1a6973b1ed953a9d4c1aa51d07f7bd61054f1df7c2ba9e12fa5ba0b03c

## Mechanical gates re-run by me

- freeze diff --strict-cjk: added CJK = 18 chars, exactly 法/語
  (8 footers + P1 subline furniture 法語講解 replacing core
  英文講解; page line 第/版/共 → Page N sur 8). No core text
  added, removed or altered; adjudicated acceptable furniture,
  as documented in KIT Exceptions. Traditional-Chinese core layer
  frozen verbatim; checks.py PASS (8 golden quotes exactly 2×,
  SIMP_ONLY_HITS [], P4 timeline dots and P6 bar widths exact).
- p8 compare: CLEAN, 150/150 noted both sides, missing=[],
  extra_count=0, keydiff=[] (note-set equality 150/150).
- occlusion_audit: 0 flags (positive control fired).
  boxtitle_check: 46 titles, 0 DEFECT / 0 OBSERVE / 0 marginal.
  spill_sweep: 0 SPILL (143 OBSERVE). style_check rc=0, badges
  138, no mismatch. pdf_edge_scan: 8 pages, 0 TOUCH / 0 NEAR.
- PDFs: 8 pages, 1462.5×2025 pts; pdftotext -layout print = web
  byte-identical, 108,119 B each. pdffonts print and web: TC faces
  only (NotoSerifCJKtc / NotoSansCJKtc, web LucernaNoto*TC subsets)
  + Newsreader/UnifrakturMaguntia/DejaVuSans-Bold; no SC/JP face;
  all embedded/subset/unicode.
- TO-FILL: 24 in SVG and 24 in .text.md, per page P1×2 P2×2 P3×1
  P4×13 P5×6, identical counts to core-zh-tw page by page; none
  pre-filled, none invented.

## Rendered-product read (8 cards)

- P1 masthead enlarged crop: top line VOL.10 繁體中文版 /
  台灣　香港 TAÏWAN ET HONG KONG / 2026年12月28日至2027年1月3日
  — three strings well separated, no text-text collision; date
  string fully legible, no overlap with Lucerna masthead or the
  繁體中文週報 VOL.10 line below.
- No overflow, overlap, footer intrusion or cropped text on any
  page; captions match images and keep the source-qualifier
  half-sentences (P2 資料照片，非台灣實拍； P3 約1920年資料照片，
  非今年煙火實況； P4/P5/P7/P8 資料照片）, credit lines in French.
- French explanation layer native throughout (glosses, furniture,
  heads, captions, answer notes), tu address consistent; no
  English residue beyond proper names (Ultimate Song Chart
  Awards, My Favourite Song, WinterFest, GSAT, TPBL/P. LEAGUE+,
  FLOW, venue/team names) and pinyin in word notes. Conventions
  hold: "31 déc." / "1er janv.", "20 h 27", "30 900 NT$",
  "4,745 %", "Nouveau Taipei"; 本薪 "base" vs 基本工資
  "salaire de base" vs 最低工資 "salaire minimum" distinguished.
- Matching/cloze stems frozen Traditional Chinese; only the
  Compléter/Associer/Écriture labels and notes are French.
- Answers 1–150 continuous, keys in page order, notes agree with
  keys (spot-verified incl. Q31 B 23 embarcations, Q37/Q112
  躉船 barges avec pontons, Q44 b, Q124–149, writing model
  136 chars within 120–180).
- Dates/weekdays verified `date -d` Asia/Taipei: 2026-12-25 Fri,
  12-28 Mon, 12-30 Wed, 12-31 Thu, 2027-01-01 Fri, 01-02 Sat,
  01-03 Sun, 01-05 Tue, 01-22 Fri, 01-24 Sun — all as printed.
  Arithmetic re-derived: 999−360=639; 13 min 14 s=794 s;
  30 900−29 500=1 400; 30 900−20 008=10 892; 360 s=6 min;
  106 min=1 h 46; 10−3=7; Dec 28→Jan 22=25 days;
  Dec 30→Jan 3=4; Dec 31→Jan 3=3.

## .text.md and ABSTRACT

- Internal-semantics grep = 0: no standalone serif/sans, no colour
  values, no font names, no build-log fragments (the sole "FLOW"
  hit is the band name FLOW in the P3 article), no P*-col* stream
  labels. Exercise stems complete; golden-quote sources
  (p. 1)–(p. 6) all present, 8 quotes; `## Page 1`–`## Page 8`
  headings complete with page numbers.
- ABSTRACT: French, single line, no ASCII double quotes, frame
  «150 exercices à partir des thèmes de cette semaine» present,
  A2-B2, facts from this issue only.

## Verdict

FINAL — one full independent round, zero findings. TO-FILL 24
carried exactly as core, to be filled from the dated sources
before publication per KIT; that fill requires its own check of
the filled items. No insert/commit/push performed.
