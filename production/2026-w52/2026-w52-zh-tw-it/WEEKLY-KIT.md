# WEEKLY-KIT — W52 zh-tw-it (VOL.9, 2026-12-21–2026-12-27)

## Edition identity

- Pairing: Traditional Chinese text × Italian explanations
  (`2026-w52-zh-tw-it`). Masthead Lucerna, badge
  `繁體中文正文　義大利語講解`, footer pairing on all 8 pages.
- 8 pages, 1462.5 x 2025 pts, 150 exercises (A2 44 / B1 74 / B2 32;
  by page 10/18/18/18/18/18/12/38; types 單選 67 / 完成句子 54 /
  配對 16 / 完形單選 12 / 寫作 1; MCQ keys A 27 / B 29 / C 23),
  same registry, layout, images and charts as the core.
  P8 model text 132 chars. P8 answer font 9.75pt; per-page minimum
  font pt: P1 12.0, P2–P5/P7 11.62, P6 12.75, P8 9.75.
- Traditional Chinese is native Taiwan/Hong Kong production; never
  converted from Simplified. Explanation layer rewritten natively in
  Italian; Chinese examples shown in original form.

## Core (frozen, re-verified 2026-12-14)

`production/2026-w52/core-zh-tw/` FINAL round 4: text
`be28c8dc4596a3412e03df35425f41dc463ae6da2ed066b642bb7ad84aa04bfd`
49,446 B; print
`392ed9bb524eb504343fc4d2444dde40cdd8f16d8b808803e1b5ac85123a972e`
1,137,577 B; web
`cbd344583b63339ca6161135b6f9509e621d974ad22d7da819d8043da1959114`
905,689 B; ABSTRACT
`b866c129fa7e759ab4df7d6e1f92310315d0a19b48df18d5ce6d3960632f9c04`
465 B. All four match dispatch, before and after this build.
Core not modified.

## Build method

Translation table `map.json` (253 entries, 338 replacements,
[old, new, count], literal string replacement, longest-first,
two-phase count-then-write, abort on any zero) applied to a copy of
the core sources; re-applying the map to fresh core copies reproduces
the edition sources byte-identically (verified). Scratch:
`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w52/scratch-fanout-zh-tw-it/`
(translations.py, apply_map.py, map.json, gate logs, raw PDFs).
Core-copy leftovers (core text.md/PDFs/FIX-LOG/proofread rounds 2–4)
moved to scratch `core-copy-leftovers/`, not deleted.

Fit fixes (Italian longer than English): P3 glosses shortened to
restore line counts (flow end 2573 -> 2324, bottom 2560); P7 B1 head
`Viaggi ed esami` -> `Viaggi, esami` (HEAD TOO WIDE 424.3 > 422.5).
Self-proofread fixes: answer note 83 wording, Palace-museum gloss
(exhibitions close, not the museum), marathon gloss finishers count.

## Build reproduction

Python: `/home/hatch/workspace/weekly-git/tools/venv/bin/python`.
Render under render lock + memory gate (available ≥500 MB) only.

```bash
cd /home/hatch/workspace/weekly-git/production/2026-w52/2026-w52-zh-tw-it
PY=/home/hatch/workspace/weekly-git/tools/venv/bin/python
T=/home/hatch/workspace/weekly-git/tools
S=/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w52/scratch-fanout-zh-tw-it
$PY run.py                 # TOTAL 150, zero warnings
$PY checks.py              # CHECKS PASS
$PY export_zhtw_textmd.py svg 2026-w52-zh-tw-it.text.md "Lucerna — Settimanale in cinese tradizionale, VOL.9"
$PY $T/occlusion_audit.py svg
$PY $T/boxtitle_check.py .
$PY $T/spill_sweep.py .
$PY $T/freeze.py diff --core-svg /home/hatch/workspace/weekly-git/production/2026-w52/core-zh-tw/svg --edition-svg svg --strict-cjk
$PY $T/p8.py compare --core-p8 /home/hatch/workspace/weekly-git/production/2026-w52/core-zh-tw/svg/p8-test.svg --edition-p8 svg/p8-test.svg --total 150
# claim render lock (atomic mkdir + owner.txt), then:
$PY render.py              # cards/*.png + Lucerna-VOL9-zh-tw-it.pdf (raw print)
cp Lucerna-VOL9-zh-tw-it.pdf $S/print-raw.pdf
$PY $T/webpdf.py svg $S/web-raw.pdf
# release own lock, then JPEG passthrough q80 + font dedup (print AND web):
$PY $T/flate_to_jpeg.py --quality 80 $S/print-raw.pdf $S/print-jpeg.pdf
$PY $T/font_dedup.py $S/print-jpeg.pdf Lucerna-VOL9-zh-tw-it.pdf
$PY $T/flate_to_jpeg.py --quality 80 $S/web-raw.pdf $S/web-jpeg.pdf
$PY $T/font_dedup.py $S/web-jpeg.pdf Lucerna-VOL9-zh-tw-it-web.pdf
```

## Measurements / gates (2026-12-14; logs in scratch)

- run.py TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE warnings.
  Flow ends: P1-lead 1784/1935, P1-quiz 2130/2560, P2 2540/2560,
  P3 2324/2560, P4-main 881/1020, P4-ex 1919/2560, P5 2259/2560,
  P6-main 819/860, P6-ex 2364/2560, P7 a2/b1/b2 1277/1376/1378 of
  1560, P8-ex 856/1050, P8-keys 2272/2560.
- checks.py PASS (8 golden quotes exactly 2x, SIMP_ONLY_HITS [],
  P4 dots [188.0, 864.29, 1371.5], P6 bars [578.1, 782.6, 521.7, 980.0]).
- occlusion_audit 0 flags (positive control fired).
- boxtitle_check 46 titles, 609 body lines, 0 DEFECT / 0 OBSERVE /
  0 marginal.
- spill_sweep 0 SPILL (163 OBSERVE, all adjudicated non-spill:
  neighbouring column/box text).
- freeze baseline: 8/8 SVGs byte-identical on rebuild.
- freeze diff --strict-cjk rc=1 ADJUDICATED PASS: added CJK only
  義大利語 (badge + footer, 36 multiset = 4 per page + 4 masthead),
  edition CJK charset − core = {義} only (from 義大利語), core −
  edition = {英} (英文講解 removed); added Latin 453 = Italian
  explanation layer. No new target-language text.
- p8.py extract 150/150 noted; compare CLEAN, missing=[], extra=0,
  uncertain=[], keydiff=[] (printed keys identical to core).
- TO-FILL 19 markers verbatim (P2x2 2026-12-21, P3x1 2026-12-27,
  P4x13 = 8x 2026-12-20 + 5x 2026-12-27, P5x3 2026-12-26) in SVG
  and text.md; none filled or invented.
- Render: lock claimed 2026-12-14T17:18:48Z (avail 1428 MB),
  released 17:22:01Z after print + web raw; only own lock touched.
- Slimming q80 + font_dedup: print raw 7,974,813 -> JPEG 5,745,521
  -> final 1,135,152 B; web raw 2,144,046 -> JPEG 1,663,452 ->
  final 903,283 B. Render diff raw->final (100 dpi, mean abs/255):
  print max 0.000045, web max 0.000205; both ≤0.0005 at q80,
  no q85 needed.
- pdftotext -layout byte-identical at every stage and print == web,
  110,253 B. Web PDF has a real text layer.
- pdffonts: Noto Serif/Sans CJK TC faces only (no SC/JP), Newsreader
  Latin, DejaVu Sans symbols. 8 pages, 1462.5 x 2025 pts both PDFs.
- CJK↔Latin junction scan (PDF ink bboxes, incl. negative gaps):
  1,144 junctions, min gap 0.30 pt, negative 0, identical profile
  to core (D2 0.12em pad inherited); Latin space junctions min
  2.37 pt at 9.75 pt, no eaten spaces. Print and web identical.
- P8 lowest answer baseline origin 1906.62 pt (bbox bottom
  1909.20 pt), footer rule at 1947.0 pt; no footer collision.
- All 8 cards visually inspected: no overflow, overlap, footer
  collision, lone punctuation or broken Italian wraps; captions
  match images (harbour.jpg is the c.1920 public-domain photo,
  caption says so).

## Translation decisions

- Italian dates (22 dicembre), thousands dot (28.000, 1.000,
  356.738 km), decimal comma (4,8 milioni), NT$/HK$ as
  dollari taiwanesi / dollari di Hong Kong, metres -> metri.
- Deadline semantics: entro il 24 dicembre / entro le 17:00 del
  23 dicembre (inclusive). Modality kept (potrebbe far scendere…
  vicino a 14 gradi; può comunque portare ondate di freddo).
- First/sequence kept (primo cantante solista giapponese al Taipei Dome, quarto
  titolo record, ultima tappa estera, prima quelle in chiusura,
  Prima prenota, poi organizza).
- 行憲紀念日 = Giorno della Costituzione; Hong Kong 25 + 27 Dec = Natale e la prima
  domenica dopo Natale; 胡桃夾子 = Lo Schiaccianoci;
  故宮 = Museo del Palazzo; 自由座 = posti senza posto assegnato;
  公眾假期 = giorno festivo ufficiale; 團年飯 = cena in famiglia.
- Proper names kept (Christmasland di Nuova Taipei, WinterFest,
  Taipei Dome/Arena, HBL, WTT, NTU/NTHU/NSYSU, Sweet John,
  Enno Cheng, Haikyu, Shaqiu/Shaqiu Hanzhan, pinyin terms).
  Photo credits kept in English, as in W51 zh-tw-it and zh-tw-de.
- text.md H1 in Italian; export-template English page headings
  retained, as in sibling editions.

## TO-FILL list (19 markers, fill after the dates)

1. Daily weather 2026-12-21–27 (P2).
2. Taipei Marathon champions / finisher count (P4).
3. HBL boys last eight (P4).
4. HBL girls progress to 2026-12-27 (P4).
5. Christmasland closing attendance (P3/P4).
6. First-night setlists, both domes (P5).

## Files (four SHA)

- `2026-w52-zh-tw-it.text.md`
  `d62a556fc807b499db480acaff2fc9cf58314fd3aec96a39bf9ae6c8b3c215e5`
  51,970 B
- `Lucerna-VOL9-zh-tw-it.pdf`
  `4bb335f7ae351bdfc39a69f110c4d83b4d49f7b8521b8ef8f1187f64c3732d0a`
  1,135,152 B
- `Lucerna-VOL9-zh-tw-it-web.pdf`
  `4e96857bb638cb2f0b9e61c10b4c35670996f8493963cb451d2cac860b5570a1`
  903,283 B
- `ABSTRACT.txt` (Italian, one line, no ASCII double quotes)
  `4fffb97c557dcec55556ff627f2ebcc4bf4b33f5a5a1299d7d954596b94ab674`
  615 B

## Proofread record

- Round 1 self-proofread: `proofread-round1.md` — READY FOR
  INDEPENDENT PROOFREAD (builder does not self-certify FINAL).
- No insert / commit / push by builder.


## Takeover fix (2026-12-15, supersedes SHA/measurements above)

Independent round 2 found 18 defect groups (NOT FINAL); the previous
fixer fixed the sources/ABSTRACT/SVG/text.md but died mid-render
(p3 card incomplete, PDFs stale). Takeover verified all 18 groups
count-checked in the sources, swept the same classes (Italian
preposition + partitive, bare dollari/ferrovie/Palazzo, feste/extra),
rebuilt and re-rendered clean. Full record: `FIX-LOG.md`.
New four SHA: text
`5a9cf4f614dfcb65a2ed2ceeb6a1d6dfadc398b80a3ae8ed62a01b5e01e37833`
52,630 B; print
`64203054bb05290a0f1dd53ea274a803ccc3ced8fb0d3c9a8cbdf9532d6d4e96`
1,135,237 B; web
`13f37ee8942b2b6be2a1b32db3828556a166b9d7d7bef6a8bec784dd80570e14`
903,368 B; ABSTRACT
`6bb740ec931daaa3449a57cf2ecee233e00d4fa2ca71edc167ccfaf0c685e9aa`
659 B. Gates: TOTAL 150 zero warnings, checks PASS, occlusion 0,
boxtitle 0, spill 0 SPILL, freeze diff added CJK 36 furniture only,
p8 CLEAN, TO-FILL 19, pdftotext print == web 116,376 B, q80 render
diff print max 0.000045 / web max 0.000205, TC fonts only, 8 cards
visually inspected. Not FINAL; ready for independent round 3.
