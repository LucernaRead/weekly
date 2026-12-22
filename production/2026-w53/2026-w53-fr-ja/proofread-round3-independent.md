NOT FINAL

# Proofread round 3 — W53 fr-ja independent proofread (VOL.10)

Independent, skeptical, full-volume re-proof after the round-2 fix.
No files changed except this report; nothing published. Scratch (gate
logs, QC crops, scratch-copy builds):
`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w53/scratch-reproof-fr-ja/`
(QC crops in `qc/`, no f-prefixed names). `run.py` was run only in the
scratch copy, never in the edition directory.

## Four SHA (recomputed, all match the dispatch/KIT)

- text 50,595 B `c45b642db308978b9e38be13049274c81bdb07d96f6961303dd27ab62a3ceb89`
- print 775,240 B `f1a8c0eef6bd114026513fca6cdf593792c21335d60e606700e9b1cfaf6d5433`
- web 760,531 B `a827f9d378d164a16fb423b0885fc2e35c89dc9e6624a27f3bb1869dd9640068`
- ABSTRACT 484 B `6b1422dae44143ecaa5d28af9a500942c477351783f73687b070efc16241b45a`

## Issues (1)

1. **P5 gloss — missing space before the colon (French punctuation,
   unique in the book).**
   原文 (P5 解説 box, last line, rendered card + SVG run
   `résolution: `): `résolution: 新年の誓い。`
   应为：`résolution : 新年の誓い。`
   证据：every other gloss entry in the same box and the whole book
   keeps the French space before the colon (`une sortie : 新作…`,
   `un monde ouvert : 探索…`, `le mercato : 選手…`, `au sort : 名前…`,
   `poucet : 勇敢…` — zoom crop `qc/qc-p5-gloss.png`); a scan of all
   8 SVGs for `[A-Za-zÀ-ÿ]:` in text runs returns exactly this one
   hit. The source string in expl.py g5 does carry the space
   (`une résolution : 新年の誓い。`); the wrap/run split dropped it
   in rendering. (The two other no-space hits in the book,
   `Marseille;` and `chose?` on P5, are frozen core French,
   cmp-identical to core-fr, not this edition's layer.)

## Round-2 fixes (8) — all verified on the rendered surface

1. P8 note 104: `104. était （半過去：était）` ✓ (card + zoom
   `qc/qc-p8-notes-right.png`; 条件法：était absent).
2. P8 note 113: `113. propose （現在形で「上映する」）` ✓
   (提案する absent).
3. P7 gp3: `文法ポイント：単純未来形 — sera、今度の土曜日（1月2日）について。`
   ✓ (来週の土曜日 absent; 2 Jan 2027 = Saturday, `date -d`).
4. P3 gloss kinsoku: line now ends `une sortie :`, 新作映画 starts
   the next line ✓ (card p3); full-book kinsoku rescan 0 flags.
5. P8 #150: key `自由作文 — モデルは隣の枠にあります（課題の条件に沿って採点）`,
   writing prompt `正解は一つではありません。モデル文は右隣の枠にあります。`
   ✓ — model box is indeed the right-hand box on the same row;
   自由問題/配点/モデル文は下記/求められた点で採点 all absent.
6. P2 ET VOUS: `読者の手紙欄（7ページ）へ投稿してください。` ✓.
7. Naturalness 3: P6 `予定表です。変更されることがあります — 結果と混同しないでください。`,
   P7 `VOL.11では皆さんの実際の投稿にコメントします。`,
   P2 `フランス語で日付を完成させなさい（曜日に注意）。` ✓ all three.
8. KIT seed: `férié : le` in WEEKLY-KIT.md (seed, 2 places) and
   SYNC-LOG.md (1 place) ✓; the one remaining `férié: le` in the KIT
   is the FIX log quoting old -> new. Donor verified against the
   published sibling `2026-w53-fr-en.md`: excerpt verbatim
   «Cette année, la Saint-Sylvestre tombe un jeudi. Le lendemain,
   vendredi 1er janvier, est un jour férié : le week-end dure donc
   trois jours, jusqu'au dimanche 3 janvier.», exercises=150 ✓.

## Full-volume checks (all re-run / re-read by me)

- Japanese explanation layer read page by page (P1–P8, incl. all
  printed answer notes): natural and correct apart from issue 1;
  gloss headwords all occur in the body; no French explanation
  residue (remaining French = core text, headwords, stems, matching
  definitions, French box titles as adjudicated in round 2).
- Furniture vs W52 fr-ja: footer_left, page_line
  `{n}ページ（全{total}ページ）`, gloss_prefix `解説 — `, badge
  フランス語テキスト　日本語の解説 — 日本語読者のための版 identical
  except VOL.9 -> VOL.10; フランス語週刊 in masthead/footer ✓.
- All 150 keys re-checked against stems/articles/chart: correct
  (incl. 25+21=46, poll gap ≤1 point, comparative/agreement items);
  no key wrong. Registry vs core: n/page/level/type identical
  150/150, numbering continuous 1–150, levels A2 51/B1 76/B2 23,
  pages 10/15/18/18/17/18/12/42, key diff only #150, note diffs 142.
- Scratch-copy run.py: TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE
  / warnings; 8/8 produced SVGs byte-identical to shipped.
- French frozen: content12/34/56/7/8.py, bslib4.py, run.py,
  dump_reg.py cmp-identical to core-fr. freeze baseline 8/8 core
  SVGs byte-identical, core integrity unchanged; freeze diff rc=0,
  added CJK 3,680 chars (Japanese layer), added Latin 380 strings
  (run fragments at CJK boundaries, no new French core text).
- p8.py compare: CLEAN, noted 121/150 both, missing=[],
  extra_count=0, uncertain=[], keydiff=[150].
- occlusion_audit: selftest OK (6 planted classes fired), 0 flags.
  boxtitle_check: 46 titles, 391 body lines, 0 DEFECT / 0 OBSERVE /
  0 marginal. spill_sweep: 33 boxes, 122 candidates, 0 SPILL /
  122 OBSERVE.
- Seam scan both directions: 743 CJK<->Latin/digit run joins
  (Latin->CJK 394, CJK->Latin 349), 0 negative-gap flags. P8 all
  printed notes zoom-checked (`qc/qc-p8-notes-left.png`,
  `qc/qc-p8-notes-right.png`), plus P2/P3/P5/P6/P7/P8-writing crops:
  no overstrike. Kinsoku: 0 flags, all 8 pages.
- Fonts: SVG census Newsreader / Noto Sans CJK JP / Noto Serif CJK
  JP / UnifrakturMaguntia / DejaVu Sans — JP face only, no SC/TC/KR.
  pdffonts print+web: Noto Sans/Serif CJK jp/JP only among CJK
  faces, all embedded/subset/ToUnicode. JP glyph forms correct on
  cards/zooms.
- pdfinfo both 8 pages, 1462.5 x 2025 pts. pdftotext print vs web
  byte-identical, 50,751 B each.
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

Verdict: NOT FINAL — 1 minor issue (P5 gloss colon spacing, this
edition's explanation layer). All 8 round-2 fixes verified on the
rendered surface; all mechanical gates pass; no answer key is wrong.
