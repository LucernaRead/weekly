FINAL

# Proofread round 2 (independent) — W53 zh-tw-it VOL.10 (2026-12-28–2027-01-03)

Fresh full independent round, sceptical pass on the rendered product
(8 cards viewed page by page + text.md line by line + SVG text layer +
both PDFs). Nothing modified except this report; no source edits, no
git, nothing published. TO-FILL markers are by design, checked for
equality with core below.

## Four SHA — recomputed at start and end, identical, match dispatch/KIT

- `2026-w53-zh-tw-it.text.md` 49,437 B
  8980094bc450e3fc350c4840fd160c3e5194b345dedaa8a14aef5c2ee95552d3
- `Lucerna-VOL10-zh-tw-it.pdf` 1,191,513 B
  46858a1441766fa32be990c59235c8ba98c62fd946a5db9fd5cf36425ad56950
- `Lucerna-VOL10-zh-tw-it-web.pdf` 955,717 B
  e61418388cfe3b9d46f9924d013004e5484aef3c34487c6cc300facddcf57378
- `ABSTRACT.txt` 551 B
  67edb43c99c76ef1edd19f67eba29d4af1bbeff5db278207d0d8509d64e7c70a

## Mechanical gates re-run by me (scratch-proof-zh-tw-it-ind)

- freeze baseline: 8/8 core SVGs byte-identical, core integrity OK.
- freeze diff --strict-cjk: added CJK = 36 chars, exactly 義/大/利/語
  ×9 (8 footers + P1 subline furniture 義大利語講解）; removed
  CJK-bearing strings are only 英文講解 furniture and 第/版／共/版
  page-line furniture. No core text added/removed/altered.
- p8 compare: CLEAN, 150/150 noted both sides, missing=[],
  extra_count=0, keydiff=[] (note-set equality holds).
- occlusion_audit svg: 0 flags (positive control fired, all six
  classes).
- boxtitle_check: 46 titles, 0 DEFECT / 0 OBSERVE / 0 marginal.
- spill_sweep: 0 SPILL (136 OBSERVE).
- style_check: rc=0, 8 pages, badges 138 no mismatch, P8 min font
  9.75 pt; palette extras are the chart/moth set, identical to core.
- pdf_edge_scan: 8 pages, 0 TOUCH / 0 NEAR.
- checks.py: PASS — 8 golden quotes exactly 2× each verbatim,
  SIMP_ONLY_HITS [], P4 timeline dots and P6 bar widths exact.
- pdftotext -layout print vs web: byte-identical, 107,134 B each;
  both PDFs 8 pages, 1462.5×2025 pts, text layer present.
- pdffonts: print NotoSerifCJKtc / NotoSansCJKtc only (+ Newsreader /
  DejaVu / CairoFont), web LucernaNotoSerifCJKTC / LucernaNotoSansCJKTC
  subsets; no SC/JP face; every font embedded/subset/unicode=yes.

## Content — full round, clean

- All visible text read (text.md + 8 cards): Traditional Chinese core
  frozen as core-zh-tw; explanation layer fully Italian (glosses,
  furniture, captions, instruction labels Completa/Abbina/Scrittura,
  answer notes), no English residue — P8 note 116 reads
  "Causeway Bay chiude il 3 gen."; proper names (Ultimate Song Chart
  Awards, My Favourite Song, GSAT, WinterFest, Christmasland) are
  event names, not gloss residue. P7 A2 head 「A2　跨年的話
  Capodanno」 fits on one line, no HEAD TOO WIDE.
- Gloss headwords all occur in the core text （倒數/拼假/散場/曙光/
  分流/學測/試場/公眾假期/躉船/即場投票/收官）.
- All 150 exercises re-derived against stems/articles/chart; numbering
  1–150 continuous in stems and in the answer key, keys in page order,
  levels as badged; writing model 136 chars (120–180).
- Arithmetic: 999−360=639; 13分14秒=794秒； 30,900−29,500=1,400
  (4.745%); 30,900−20,008=10,892; 360秒=6分鐘； 106分=1小時46分；
  10−3=7; Dec 28→Jan 22=25 days; Dec 30→Jan 3=4; Dec 31→Jan 3=3.
- Dates/weekdays `date -d` Asia/Taipei: Dec 25 Fri, Dec 28 Mon,
  Dec 30 Wed, Dec 31 Thu, Jan 1 Fri, Jan 2 Sat, Jan 3 Sun, Jan 5 Tue,
  Jan 21 Thu, Jan 22 Fri, Jan 24 Sun, Feb 25 Thu — all as printed.
- Facts spot-re-verified against fresh sources: minimum wage
  NT$30,900 / NT$205 from 2027-01-01, +NT$1,400 / +4.745%, 11th
  straight rise, ~2.61M workers (Ministry of Labor); Victoria Harbour
  15 min, >50,000 shells, 23 vessels (barges with pontoons), 1.3 km,
  eight recommended viewing spots (HKTB 2026-12-15 release).
- TO-FILL: 24 markers, page/date sequence identical to core in order
  (P1×2, P2×2, P3×1, P4×13, P5×6), none pre-filled.
- Images/captions: 8 cards viewed, no overflow/overlap/footer
  intrusion; captions match pictures and credits (Belinda CC0 sunrise
  file photo explicitly not Taiwan; unknown-author public-domain
  harbour c.1920 archive; Bain News Service public domain; Thought
  Catalog CC0 notes; Eli Francis CC0 old books).
- ABSTRACT.txt: Italian, single line, no ASCII double quotes, real
  topics + A2–B2 + 150 esercizi, facts from this issue only.
- Outward content: no internal semantics (no SOP/proofread/geometry/
  week-code/cover wording; TO-FILL is the by-design marker only); no
  international politics, no mainland-China domestic politics.

## Verdict

Zero findings in this full independent round. FINAL.
