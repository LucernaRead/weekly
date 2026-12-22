# SYNC-LOG — 2026-W53 nl-ja

- Source: core-nl FINAL (proofread-round6-independent.md, 2026-12-21, zero
  findings); core four SHA verified before building (see WEEKLY-KIT.md).
- Dutch target text frozen byte-for-byte; only the explanation layer was
  rewritten, natively in Japanese (core Chinese explanations not translated
  literally). Furniture inherits W52 nl-ja slots, VOL.9 → VOL.10; writing
  form 正解は一つではありません。モデル文は下記。
- Translation applied by two-phase count-asserted replacement script
  (scratch trans.py): 257 entries, 495 occurrences, map.json in scratch.
  Edition .py sources edited only via exec Python replacement scripts with
  count assertions.
- svglib.py taken from W53 en-ja (JP faces, _D5_READER=cjk, kinsoku, D2
  trailing-space advance, Latin→CJK junction pad, all-runs kern-off).
  Fixes during build: P1 box title shortened to 今週の数字 (boxtitle);
  P7 golden-sentence translations shortened (occlusion COVER);
  P1 agenda line and P7 F1 golden translation shortened (visual QC);
  P6 Dutch head set 24pt for kern-off width (text unchanged);
  億万長者 corrected to 百万長者 for miljonair (P6 caption + note 86).
- Render: atomic lock /home/hatch/workspace/weekly-git/tools/render.lock.d
  with owner.txt, own lock only released; final claim
  2026-12-22T02:59:59Z, available 2039 MB. render.py + webpdf.py inside
  lock; flate_to_jpeg --quality 80 (print+web) and font_dedup (print)
  outside lock. Intermediates kept in scratch.
- Gates: see WEEKLY-KIT.md (run TOTAL 150 zero warnings; freeze baseline
  8/8, diff rc 0; p8 CLEAN keydiff [137, 138]; occlusion 0; boxtitle 0;
  spill 0 SPILL; pdftotext print=web; render diff ≤0.0005; pdffonts JP
  only; junction/kinsoku scans clean; TO-FILL 8).
- TO-FILL T1–T6 carried equal to core, same order, not pre-written.
- Not published: no insert, commit, push, git operation, or index.json
  change. Independent proofreading pending.
