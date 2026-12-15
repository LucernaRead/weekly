# WEEKLY-KIT — 2026-w52-ja-zh-tw (VOL.9)

Japanese target × Traditional Chinese reader （繁中講解層）, issue week
2026-12-21–2026-12-27. Fan-out of `core-ja` (independent proofread
round 4 FINAL). Japanese core frozen verbatim; explanation layer
rewritten natively in Traditional Chinese (Taiwan usage), never
converted from Simplified. Builder self-proofread complete
(`proofread-round1.md`); **not self-certified FINAL — independent
proofread required.** No insert/commit/push; `weekly-direct` untouched;
`index.json` unchanged.

## Four SHA (measured 2026-12-15)

- text `2026-w52-ja-zh-tw.text.md` 39,944 B
  `95627997b1333da6aa1056a39943ee3d14ca1a7c51c354fe1e186168bb1bd0fe`
- print `Lucerna-VOL9-ja-zh-tw.pdf` 1,003,434 B
  `b318972ba2c3ddb547d6b4f4ba92c14b02dd7e2816452c05a13129a7638ffd3e`
- web `Lucerna-VOL9-ja-zh-tw.web.pdf` 1,895,778 B (q80, diff max 0.000187)
  `78887dc146fa3ec81a1c26a26460fb1e6cf1bc85de0e3155ff653aad61f4881b`
- ABSTRACT `ABSTRACT.txt` 354 B
  `1b1c0b77367ce4a95583b0302ee465412cba64e2d0d4706e47c64c87cc3cd084`

Core four SHA re-verified unchanged after build (text 38,325 /
print 916,947 / web 1,732,763 / ABSTRACT 357, hashes as core KIT).

## Spec (measured)

- 8 pages; 150 exercises (P1 10 / P2–P6 18 each / P7 12 / P8 38;
  A2 48 / B1 75 / B2 27); types 完成句子50 單選51 詞彙配對12 造句8
  判斷對錯11 完形單選13 翻譯4 寫作1; MCQ keys A17/B17/C17,
  two-option A7/B6; P8 writing model 152 chars.
- Headline `M-1グランプリ、新王者が決定`; 2026 年度漢字「嵐」;
  紅白 紅21+白21, 特別企劃2另計; Q31 key A = 42組.
- Masthead pairing badge `正文日語　講解繁體中文` (reader-marked
  segment); footer `Lucerna　日語週報 VOL.9　正文日語　講解繁體中文`.
- text.md first line contains 刊名/VOL.9/主題； 527 items, pages 1–8,
  box titles present (textmd.py unwraps seg_title/mark_reader/
  _join_marked args — core export drops them).
- ABSTRACT: Traditional Chinese, single line, no ASCII double quotes.
- P8 SVG: min font-size 13.3px; max text baseline y=2624.0.
- Cards: 8 × 1950×2700 PNG.

## TO-FILL 5 (verbatim, with dates)

1. P1 M-1 champion after Dec 20 final.
2. P3 紅白 song list when NHK announces.
3. P4 figure-skating champions after Dec 26 women / Dec 27 men.
4. P4 高校駅伝 men's+women's champion schools after Dec 20.
5. P4 天皇杯 quarter-final results after Dec 23.

## Gates (all measured)

- run.py rc=0, TOTAL 150, zero FLOW/HEAD/OPTION/MATCH/BOX warnings.
- ja-core-checks: golden phrases 1 each (8), kinsoku [], TO-FILL=5,
  VOL.9=10, VOL.8=0.
- p8 extract: noted set 150/150. p8 compare vs core: CLEAN,
  missing=[], extra=0, uncertain=[], **keydiff=[137,138,139,140]**
  (translation keys only: 137 今年的漢字是「嵐」。/ 138 冬至在12月22日。/
  139 ボンドロ貼紙受年輕人歡迎。/ 140 12月有167個品目漲價。).
- freeze diff vs core rc=0: added CJK 953 (TC explanation layer,
  adjudicated; strict-cjk n/a for zh-tw fan-out), added Latin 0;
  all per-page changes explanation-layer.
- Kana multiset per page identical to core P1–P7; P8 +20 kana =
  「りくりゅう」quoted in 4 TC answer notes (reader layer, adjudicated).
- occlusion_audit: selftest OK, 0 flags, NEW vs core 0.
- boxtitle_check: 35 titles, 499 body lines, 0 DEFECT / 0 OBSERVE /
  0 marginal. spill_sweep: 35 boxes, 153 candidates, 0 SPILL.
- Simplified-leak scan: 1 leak found and fixed （賀年卡1枚85日圓）;
  remaining hits adjudicated Japanese kanji / TC-valid.
- Dates verified with `TZ=Asia/Tokyo date -d`; all printed weekdays agree.
- Render: lock claimed atomically (owner.txt `w52-ja-zh-tw-builder`,
  2026-12-15T07:34:52Z, MemAvailable 1242MB ≥500MB; one earlier claim
  at 444MB released without rendering), own lock released after.
- pdfinfo: print 8 pages, web 8 pages. pdffonts both: Noto Sans/Serif
  CJK **JP + TC only, no SC** (dual-CJK layering: core JP face,
  reader TC face TTC index 3).
- pdftotext print == web byte-identical, 51,750 B
  `90c979becd15da9cf21da6ce606884e1f34647cc7f7080cc0e314462327ede55`
  (web PDF has real text layer).
- Web image compression q80: render diff vs web-raw max 0.000187
  (≤0.0005 gate, q85 not needed).
- Print slim (jpeg passthrough at placed size/A4 150ppi + font dedup):
  12,907,172 → 1,003,434 B; render diff vs raw max 0.005535, driven
  by photo downscale to 150ppi placed size (P7 no-photo page 0.000422);
  text layer byte-identical to web.
- Cards P1/P4/P7/P8 visually inspected: badge/footer pairing visible,
  TC notes clean, no overflow; P7 letter disclosure + VOL.10 carry-over
  complete; VOL.10 whole on one line after independent-round1 fix
  (TC note shortened: 非真實來信；上期最佳作文尚未收到，將刊於VOL.10).

## Method

Literal map (`build_map.py`/`map.json`/`apply_map.py` in scratch,
two-phase count-verified): 211 entries / 404 replacements incl. leak
fix. Code changes: svglib reader face SC→TC, bslib4 footer/gloss/
quote-layer, content12 masthead badge segment, textmd title unwrap,
render.py BASE + print name. See `SYNC-LOG.md`.
