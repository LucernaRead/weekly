FINAL

# Proofread round 4 — W53 fr-ja independent proofread (VOL.10)

Independent, skeptical, full-volume re-proof after the round-3 fix
(FIX2). No files changed except this report; nothing published.
Scratch (gate logs, QC crops, scratch-copy builds):
`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w53/scratch-reproof2-fr-ja/`
(QC crops in `qc/`, no f-prefixed names). `run.py` was run only in the
scratch copy, never in the edition directory.

## Four SHA (recomputed, all match the dispatch/KIT)

- text 50,596 B `00ad92f33198abc406199bf5dcbc33b4b6ecd675b769ba2c45e2342d61ddc3f7`
- print 775,237 B `02b6a295ce84df99b414633e122a3b8c3b5eafd497526933aa8f6224fe6e855e`
- web 760,535 B `bae38f3afed5d854acfca750b57af599b584d86058855b54d1882bcef0724f87`
- ABSTRACT 484 B `6b1422dae44143ecaa5d28af9a500942c477351783f73687b070efc16241b45a`

## Issues (0)

None. The single round-3 issue is fixed on the rendered surface, and
the full-volume re-read found no new issue.

## Round-3 fix — verified on the rendered surface

- P5 gloss last line now prints `résolution : 新年の誓い。` with the
  French space before the colon (card p5 + zoom `qc/qc-p5-gloss.png`;
  SVG run `résolution : `).
- Full-book SVG text-run scan for `[A-Za-zÀ-ÿ]:`: 0 hits in the
  edition (explanation layer included) and 0 in core-fr.
- Frozen core not collateral-changed: P2 `2027?` still prints in core
  form (card p2, SVG run `2027?`); content12/34/56/7/8.py, bslib4.py,
  run.py, dump_reg.py cmp-identical to core-fr. The svglib.py diff vs
  core is the JP face / kern-off measurement / junction pad / kinsoku
  block, with the FIX2 colon-space preservation scoped to the sans
  explanation layer.
- Japanese kinsoku: 0 line-start / 0 line-end flags, all 8 pages
  (CJK-containing lines; the two ASCII `;`/`:` line-starts on P2/P5
  are frozen core French, present in core-fr at the same positions).

## Full-volume checks (all re-run / re-read by me)

- Japanese explanation layer read page by page (P1–P8, incl. all
  printed answer notes): natural and correct; gloss headwords all
  occur in the body; no French explanation residue (remaining French
  = core text, headwords, stems, matching definitions, French box
  titles). Round-2 fixes still in place (P8 notes 104 半過去 / 113
  上映する, P7 gp3 今度の土曜日（1月2日）, P3 gloss colon at line
  end, P8 #150 自由作文 / 右隣の枠, P2 読者の手紙欄へ投稿, P6/P7/P2
  naturalness items).
- Furniture vs W52 fr-ja: footer_left, page_line
  `{n}ページ（全{total}ページ）`, gloss_prefix `解説 — `, badge
  フランス語テキスト　日本語の解説 — 日本語読者のための版 identical
  except VOL.9 -> VOL.10; フランス語週刊 in masthead/footer, VOL.10
  throughout (VOL.11 only as next-issue references) ✓.
- All 150 keys re-checked against stems/articles/chart: correct
  (incl. 25+21=46, poll gap ≤1 point, comparative/agreement items);
  no key wrong. Registry vs core: n/page/level/type identical
  150/150, numbering continuous 1–150, levels A2 51/B1 76/B2 23,
  pages 10/15/18/18/17/18/12/42, key diff only #150, note diffs 142.
- Scratch-copy run.py: TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE
  / warnings; 8/8 produced SVGs byte-identical to shipped.
- freeze baseline 8/8 core SVGs byte-identical, core integrity
  unchanged; freeze diff rc=0, added CJK 3,680 chars (Japanese
  layer), added Latin 380 strings (run fragments at CJK boundaries,
  no new French core text).
- p8.py compare: CLEAN, noted 121/150 both, missing=[],
  extra_count=0, uncertain=[], keydiff=[150].
- occlusion_audit: selftest OK (6 planted classes fired), 0 flags.
  boxtitle_check: 46 titles, 391 body lines, 0 DEFECT / 0 OBSERVE /
  0 marginal. spill_sweep: 33 boxes, 122 candidates, 0 SPILL /
  122 OBSERVE.
- Seam scans both directions: 743 CJK<->Latin/digit run joins
  (Latin->CJK 394, CJK->Latin 349), 0 negative-gap flags; second
  scan 768 joins, 0 tight/overlap flags. P8 all printed notes
  zoom-checked (`qc/qc-p8-notes-left.png`,
  `qc/qc-p8-notes-right.png`), plus P5 gloss and P2 crops: no
  overstrike.
- Fonts: SVG census Newsreader / Noto Sans CJK JP / Noto Serif CJK
  JP / UnifrakturMaguntia / DejaVu Sans — JP face only, no SC/TC/KR.
  pdffonts print+web: Noto Sans/Serif CJK jp/JP only among CJK
  faces, all embedded/subset/ToUnicode. JP glyph forms correct on
  cards/zooms. Min font by page (PyMuPDF): P1–P4 11.62 pt,
  P5–P7 12.75 pt, P8 11.25 pt, both PDFs.
- pdfinfo both 8 pages, 1462.5 x 2025 pts. pdftotext print vs web
  byte-identical, 50,752 B each.
- Insert seed vs published donor `2026-w53-fr-en.md`: excerpt
  verbatim «Cette année, la Saint-Sylvestre tombe un jeudi. Le
  lendemain, vendredi 1er janvier, est un jour férié : le week-end
  dure donc trois jours, jusqu'au dimanche 3 janvier.» (space
  before the colon included), exercises=150 ✓.
- TO-FILL: 14 markers / 11 items in text.md, print and web, same
  dates in the same order as core (31, 30, 27, 30, 28 Dec; 4, 3, 3,
  8 Jan; 31 Dec, 3 Jan, 27 Dec, 31 Dec, 3 Jan), none pre-written,
  no answer depends on them.
- Dates/weekdays `TZ='Europe/Paris' date -d`: 16/18/19/20/27 Dec
  Wed/Fri/Sat/Sun/Sun, 28 Dec Mon … 3 Jan Sun, 4 Mon, 6 Wed, 9 Sat,
  10 Sun, 15 Fri, 28 Thu, 1 Feb Mon, 2 Feb Tue, 18 Apr Sun,
  2 May Sun — all match print.
- ABSTRACT.txt: single line, no ASCII double quotes, Japanese;
  facts match the issue (Thu Saint-Sylvestre, Fri 1 Jan holiday/
  three-day weekend, Champs-Élysées countdown, 46 % Dry January
  intention, galette before Épiphanie, Ligue 1/Top 14 restart,
  January games, 1 Jan changes, presidential polls); carries
  Le Lucerna VOL.10, フランス語, A2–B2,
  `今週の話題を素材にした150問の練習`, dates ✓.
- 8 cards viewed in full: no overflow/overlap/footer intrusion;
  badge and footer pairing visible every page; images match
  captions/credits (Arc de Triomphe CC0, Serre Chevalier public
  domain, galette CC0, Lens–PSG Sept 2020 archive CC0).
- .text.md internal-semantics scan (Newsreader/Noto/Unifraktur/
  DejaVu/SOP/proofread/geometry/freeze/scratch/occlusion/kinsoku/
  serif/sans-serif, word-bounded): 0 hits. Reader surface carries
  no internal semantics beyond the inherited TO-FILL markers.

Verdict: FINAL — whole round zero issues. The round-3 P5 colon-space
issue is fixed; all mechanical gates pass; no answer key is wrong.
