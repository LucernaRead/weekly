# WEEKLY-KIT — 2027-w01-zh-tw-nl, VOL.11 (2027-01-04–01-10)

## Spec
- Target: Traditional Chinese (Taiwan/Hong Kong), native production,
  never converted from Simplified; zh-cn not consulted.
- Explanation layer: Dutch (glosses with meanings, answer notes,
  furniture, ABSTRACT), native-written; core layer byte-identical
  except translation keys / reverse stems / masthead badge
  (繁體中文正文　Tekst in traditioneel Chinees, uitleg in het Nederlands).
- 8 pages, 150 exercises 1–150 (10/18/18/18/18/18/12/38;
  A2 44 / B1 74 / B2 32). P8 writing model 126 chars.

## Contents / trend / licences / TO-FILL / promises
Identical to core-zh-tw WEEKLY-KIT.md (trend-zh-tw.md). TO-FILL 31
preserved verbatim: [2026-12-27]×4, [2027-01-01]×6, [2027-01-03]×9,
[2027-01-05]×2, [2027-01-10]×10. Core text SHA
4da8b7f99be6fbef477c225143a6709c2e26cd73e7e6cef1d1b1f6ce043cbf9d (48,154 B).

## Build reproduction
Python = /home/hatch/workspace/weekly-git/tools/venv/bin/python.
Never run run.py in the edition dir: tools/run_build.py --build
<edition> --out <scratch> --steps run, then --steps render under
render lock + memory gate (available ≥500 MB; measured 1,691 MB).
Then tools/webpdf.py, flate_to_jpeg.py --quality 80 and
font_dedup.py on both PDFs; export_zhtw_textmd.py svg
2027-w01-zh-tw-nl.text.md "Lucerna — Weekblad traditioneel Chinees, VOL.11".
Translation: scratch map.json (263 entries, count-checked two-phase
apply_map.py) + overflow trims (P4/P6 glosses, P7 heads).

## Measurements
- Print PDF 893,252 B, web PDF 900,731 B, 8 pages.
- pdftotext -layout print vs web byte-identical, 105,496 B.
  Web raw vs final max render diff 0.000476 (≤0.0005).
- Fonts: Noto Serif/Sans CJK TC + Newsreader (web Lucerna*TC);
  pdffonts: no SC/JP/KR face.
- Gates: run TOTAL 150 zero FLOW OVERFLOW/HEAD TOO WIDE;
  checks.py PASS (SIMP_ONLY_HITS []); freeze baseline 8/8
  byte-identical; freeze diff --strict-cjk added CJK 0;
  p8 compare CLEAN missing=[] extra=0 keydiff=[] (150/150);
  occlusion_audit 0 flags (positive control fired);
  boxtitle_check 46 titles 0 DEFECT/0 OBSERVE/0 marginal;
  spill_sweep 46 boxes 0 SPILL (164 OBSERVE, core class).
- P8 keys min font 13.0; last answer baseline y=2542.16, footer 2624.
- SHA-256 / bytes:
  - 2027-w01-zh-tw-nl.text.md 49,018 B
    b64665594678a6b407bea28daa68904009e78c252bcda6432cdba33d63dde895
  - Lucerna-VOL11.pdf 893,252 B
    2fe87f847c42d1603b125eb8374790d5157c952b556cd1fdd7a310912ac8272f
  - Lucerna-VOL11-web.pdf 900,731 B
    de39fd9fbb36b789047bcbdbb14506985f2003a4d668d31aee8f9d830a8c77c5
  - ABSTRACT.txt 549 B
    91f023cb637e22da0d2266f9dbfc475833a7324f0bd6a69f5f3ab399c8c09399

## Proofread record
Builder self-proofread round 1 complete: proofread-round1.md
(8 cards viewed, Dutch layer read in full, dates weekday-checked
with date -d Asia/Taipei, answers vs registry via p8 CLEAN).
Independent proofread round 2 (proofread-round2.md) found 2 items,
both fixed 2026-12-28 (see FIX-LOG.md): P6 core sentence
「比連假前多兩天、後多一天，共多三天」 and Dutch
nieuwjaarsinkopen (P2 gloss + ABSTRACT; compound scan clean).
All gates re-run green; 8 cards viewed. Not self-certified FINAL;
awaiting independent re-proofread.
No insert/commit/push/index change.
