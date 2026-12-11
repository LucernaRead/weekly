# Proofread — round 1 for FIX1 (independent), 2026-w51-zh-tw-ja

Proofreader: independent proofreader, round 1 for this fix (W51 CJK font
correction campaign). Date: 2026-12-11. Every check below was re-run
independently from the installed sources; the fix log
(`FIX1-LOG.md`) was read only AFTER all findings were formed, so it
did not anchor any verdict. No edition file was edited, no commit, no
push, no weekly-direct touch. `append_answers.py` never run. Core
content run only via `tools/freeze.py` baseline.

Verdict: FINAL — 0 issues.

## 1. SHA / size re-verification (installed files)

| file | bytes | SHA-256 | expected |
|---|---|---|---|
| `Lucerna-VOL8-zh-tw-ja.pdf` (print, slimmed) | 1,300,681 | `25326666d3f3b8d9037602e4badde3346b90d011b5aac1126715940739b03ff4` | match |
| `Lucerna-VOL8-zh-tw-ja-web.pdf` (web, slimmed) | 2,327,555 | `424c3039c0b954dbfc675d88fda9a9d4a8040de3f521c9c4363f4517f9f5934d` | match |
| `2026-w51-zh-tw-ja.text.md` | 61,302 | `cf2ab1a11b8ba0c90afcd88d499df47bdb3faf950e90f350f9057c70408acad6` | match, unchanged from published |
| `ABSTRACT.txt` | **351** | `3f0a41b7fc59a0070af9c8ed4e002a6c7c7252bce76e931a311d3d676d724267` | SHA match; **byte count in the brief (299 B) is wrong, not the file** — installed and pristine copies are both 351 B |

Published baseline (proof `build-pristine/`): print SHA
`5432e7ea527720975bc42bcb30966097b911745ad335fcd06fe254e4a1538dd1`
(14,841,656 B); web SHA
`d16483d5c17cd9d9965100780666b36d51cdafdc65784a968089d89d50e79bb6`
(2,596,140 B).

## 2. Census re-run (own script run, named `census.py` — the script's
`caller_file()` skips frames named `census.py`, so any other filename
breaks the content8 P8-key branch)

TOTAL 9,918 Han occurrences; CORE 7,435 occ / 811 distinct; READER
2,483 occ / 406 distinct; overlap 294 chars (core 4,637 occ / reader
1,892 occ); reader differing-set 233 distinct / 1,235 occ; core
differing-set 492 / 3,898 occ; overlap differing-set 173 chars; mixed
strings resolved 219; REG 150 (單選 67, 完形單選 12, 完成句子 54,
寫作 1, 配對 16); notes with kana 144/150; no PUA chars in source.
Byte-identical to the proof's `census.json`. Independent TOTAL check
via PyMuPDF on all four PDFs (installed print/web, published
print/web): 9,918 each, identical per-page counts
[922, 1233, 1386, 982, 1297, 963, 1000, 2135].

## 3. Font evidence

- `pdffonts` installed print (re-run for this report): CJK faces only
  NotoSansCJKtc Bold/Regular, NotoSansCJKjp Regular/Bold,
  NotoSerifCJKtc Bold/Regular, NotoSerifCJKjp Regular ×1; plus
  Newsreader, CairoFont-5-0, DejaVuSans-Bold. **0 KR, 0 SC. No
  UnifrakturMaguntia in print** (the masthead is CairoSVG vector
  paths; UnifrakturMaguntia appears only in the web PDF).
- `pdffonts` installed web: only LucernaNotoSans/SerifCJKTC + CJKJP
  faces, plus Newsreader, UnifrakturMaguntia, DejaVu. **0 KR, 0 SC.**
- Published print/web baselines: ONLY JP CJK faces (confirms the
  published defect: core was rendered in Japanese glyphs).
- Pixel check (own re-run, PROOF = installed print, PUB = published
  print): **22/22 rows decisive, values identical to the fix log** —
  proof core rows all TC, proof reader rows all JP, published all JP.
  Minority JP-wins inside core rows (e.g. 流 2/57, 北 3/64) are
  majority-verdict rows, as in the proof.
- Own contact sheet (`scratch-proofread1-fix1-zh-tw-ja-dec11/eye/contact-own.png`,
  installed p1 at 300 dpi): same char 週, same line/box title
  ("本週大事" TC vs "今週の出来事" JP), same size 18.8 pt, same weight
  bold — visibly different glyph shapes. Same-char-different-face
  confirmed by eye.

## 4. Gate set (all re-run independently)

- Render lock claimed 2026-12-11 11:16:30 UTC
  (`tools/render.lock.d/owner.txt`); memory AVAILABLE 986–1,751 MB
  during runs (≥ 500 MB gate). Lock released after this report (see
  §9).
- `run.py` on installed sources: TOTAL 150, 0 warnings; by level A2
  44 / B1 74 / B2 32; by page 10/18/18/18/18/18/12/38. Build SVGs
  byte-identical to installed SVGs.
- Freeze baseline (core-zh-tw via `tools/freeze.py`): **8/8
  byte-identical**; core SVGs unchanged.
- Freeze diff (core vs installed): +4,366 CJK chars, per-page
  +202/+436/+232/+347/+441/+262/+664/+1,782; added Latin 37. **Added
  Han NOT in census: NONE** (net multiset-diff 259 distinct /
  1,129 occ; the proof's "490 distinct / 2,831 occ" is the gross
  count, no netting — both reproduce exactly from the same diff).
  Added kana 126 distinct / 3,020 occ matches proof.
- P8: extract installed 150/150, core 150/150; compare **CLEAN**,
  0 keydiffs. Three-way (fresh registries): (a) registry vs core
  150/150; (b) registry vs printed keys 150/150 (Q150 printed key
  '✓' by design); (c) noted set edition 150/150, core 150/150.
- Occlusion: selftest OK (6 planted classes fired), **0 flags** on
  installed SVGs.
- Boxtitle: **65 titles, 1,701 body lines, 0 DEFECT, 0 OBSERVE,
  0 marginal**; JSON identical to fix agent's.
- Spill: **42 boxes, 212 candidates, 0 SPILL, 212 OBSERVE**; JSON
  identical to fix agent's.
- Text multiset identity (own PyMuPDF script): installed-print vs
  published-print, installed-web vs published-web, installed-print
  vs installed-web, published-print vs published-web — **all
  identical on all 8 pages**; per-page chars
  1688/2571/2864/2378/2776/1950/2303/7059 (total 23,589).
- Line scan (own copy, PUB = pristine svg, PROOF = installed svg):
  **1,295 lines both, 3 mismatched lines, all p3 (lines 80/81/84)**
  — identical to proof; script VERDICT reads FAIL on its strict
  any-mismatch rule (see adjudication §7a). Family split in
  installed SVGs: Serif TC 1576 + Serif JP 73; Sans TC 1415 + Sans
  JP 1319.
- Kinsoku second independent pass (own SVG line-start/end checker):
  13 flags on installed, **identical 13 flags on published** — all
  pre-existing designed em-dash leaders (p3 caption "— Public
  domain…" and 12 P8 key lines starting "— "). **0 NEW kinsoku
  issues from Method C.**
- Render diffs (own PyMuPDF 100 DPI script): installed-print vs
  installed-web **0.000529** per-page [0.002206, 0.00057, 0.000409,
  0.000343, 0.00036, 0.000002, 0.000164, 0.000175]; published-print
  vs published-web **0.000592** [0.002206, 0.000899, 0.000481,
  0.000399, 0.000421, 0.000002, 0.000146, 0.000179]; installed vs
  published print 0.004161; installed vs published web 0.003927;
  FAT-print vs installed-print (slim) 0.000326; FAT-web vs
  installed-web (slim) 0.000091.
- `checks.py` on the installed edition: **PASS** (8 P7 quotes ×2;
  SIMP_ONLY_HITS []; chart dots exact).

## 5. Eye check (own, pdftoppm 200 dpi — not PyMuPDF)

Viewed installed p1/p5/p7 against published p1/p5/p7: identical
glyphs/layout/line breaks, no visible degradation, no overflow, no
tofu, no clipping. P1: masthead, lead meteor-shower article, gloss
boxes, rail boxes, quiz all clean. P5: 福袋 para/fiche read correctly
(12月1日開賣, 現金1萬元 20名, 開卡立即抽10股 300名, 登錄抽開獎
2027年2月19日); 動漫展小檔 dates correct; harbour photo + caption
clean. P7: three vocab columns, 易錯診所, 本週句式, 讀者園地,
本週金句, 下期預告 (冬至12月22日、平安夜8年最大滿月12月24日) all
clean.

## 6. Content verification (full text.md re-read, P1–P8)

- Prior fixes intact in installed text/sources (greps): Bocchi
  11月13日起 ×2; Leslie 展到2027年1月4日 ×1; Hi-Life 12月1日開賣;
  DoReMi 12月4日起 ×2; 冬至12月22日 ×1; 12月21日 0×; 平安夜8年最大
  滿月12月24日 ×1; spoonbill 四分之一 ×5 content, 三分之一 ×2
  (distractor options only); Hi-Life 現金1萬元 ×1, 開卡立即抽10股
  ×1; Monet caption fixed (美國芝加哥藝術學院藏 ×1; false
  "真跡正在富邦美術館展出" 0×); old strings 0× (展到12月13日,
  登錄序號可以抽, 約3分の1, 3分の1). D2 legend
  `content8.py:131` has `注釈はすべて日本語\u3000✓\u3000= 作文のモデル`
  (both U+3000 in place); measured gap on installed
  `cards/p8-test.png` band y 1315–1345: clear gap between ✓ and =
  groups (~22 px at threshold 150). (text.md search for the legend
  returns 0× only because the export splits the legend across lines
  — an export artifact, not a defect; text.md SHA matches published.)
- P2/P3 widows: para ends 都已經漲過了。 / 年底最密集的一週。
  present in text.md.
- Weekdays verified with `date` (Asia/Taipei): 12/14 Mon, 12/15 Tue,
  12/16 Wed, 12/18 Fri, 12/19 Sat, 12/20 Sun, 12/22 Tue, 12/24 Thu,
  12/30 Wed, 12/31 Thu — all match the edition.
- Fresh external checks (2026-12-11): Geminids confirmed vs Taipei
  Astronomical Museum — peak Dec 14 (Mon) ~22:00, ZHR ~150, moon
  sets ~21:30 (edition says 21:33 Taipei, corroborated by a source
  citing CWA 21:33), radiant overhead ~02:00 Dec 15, parent 3200
  Phaethon, ~35 km/s, fireballs common; travel.taipei confirms Dec 24
  (Thu) largest full moon since 2018, moon 望 09:28. Dune/Avengers
  confirmed: Avengers: Doomsday Taiwan Dec 16 (Wed), 2 days before
  US Dec 18; Dune: Part Three Taiwan official Dec 16, US Dec 18,
  with Dec 15 advance screenings — the edition's "12月15日（週二）
  在台灣搶先上映" (early release) is defensible for the advance
  screenings. Taipei Marathon confirmed vs official regulations via
  taiwanwhatson/hermesstats/fatmarathoner: Dec 20 (Sun) 06:30 start,
  City Hall Plaza, full 9,000 / half 19,000 / ~28,000 total, Gold
  Label, full finishes Taipei Stadium — all match the edition.
- P8 keys spot-checked against articles (113–118, 59, 70, 76–78, 90,
  96–97, 126–128, 150): all consistent. Arithmetic in the edition:
  32−17=15, 40+5=45, 249+249=498, 10×5=50, 500−400=100 — all correct.
  Day-count keys: 12/14→12/20 = 6天, 12/16→12/20 = 4天,
  12/15→12/16 = 1天, 12/14→12/15 = 1天 — all correct.
- All 8 P7 金句 quotes are verbatim from their cited pages (checks.py
  verified ×2 as well).
- **TO-FILL ×1 still present** (P2 weather box: "12月14〜20日の毎日の
  気温はTO-FILL：中央氣象署の週間予報が出てから補う") — known
  pending item, fill due after ~Dec 13; not a finding for this
  proofread.

## 7. Independent adjudications of the three known items

(a) **p3 line-scan re-wrap — acceptable, not a defect.** I extracted
the gloss sentence from both SVGs: published lines 80/81/84 read
"…《沙丘》に、《復" / "聯5》は「INFINITY VISION」でシリーズ初の" /
"非IMAX上映。"; installed reads "…《沙丘》に、" / "《復聯5》は「INFINITY
VISION」でシリーズ初" / "の非IMAX上映。" Joined gloss text is
character-identical; same 3 visual lines, same y baselines (1134.9,
1161.0, 1187.1); line count unchanged; run.py 0 overflows. The new
break is typographically better (keeps 《復聯5》 together instead of
splitting 復聯 across lines). New line 81 starts with 《 (opening
bracket, allowed) and line 84 with の (allowed). The script's FAIL is
its strict any-mismatch rule.

(b) **Print-vs-web render diff 0.000529 vs the 0.0005 gate — no Method
C divergence; parity is the correct reading.** Installed pair
(0.000529) diverges LESS than the published pair (0.000592); p1 is
identical in both pairs (0.002206, the dominant term,
pipeline-inherent); p2–p5 are lower in the installed pair than
published. The literal 0.0005 gate would also fail the published
baseline itself (0.000592), so it cannot be a Method C regression
test. No rework indicated.

(c) **Slimmed print 1,300,681 B, 300,681 B over the 1,000,000 B soft
target — confirmed size; standing coordinator decision accepts
as-is** (print PDF excluded from the commit). Noted only.

## 8. FAT-web 1-byte discrepancy (checked independently)

Fix agent's FAT web SHA `c4ee049f…` (2,898,084 B) vs proof FAT web
SHA `408b86dd…` (2,898,085 B): **confirmed in substance, with one
mechanism refinement.** Text identical per page on all 8 pages; all
68 embedded fonts match by name (including subset tags); all 7 CJK
subsets BYTE-IDENTICAL. Only 4 Latin fonts differ (DejaVuSans-Bold,
Newsreader-Bold, Newsreader-Regular, UnifrakturMaguntia-Regular):
for each, `head.modified` is IDENTICAL in both files (3879833317),
`head.created` identical, cmap identical, glyph count identical,
glyf outline hash identical; the ONLY differing table is `head`, and
the only differing field is `checkSumAdjustment`. So the difference
is a fontTools checksum recomputation artifact, not a
`head.modified` timestamp difference as the fix log describes it —
glyphs, cmap and text are identical either way. No bearing on
correctness; does not block FINAL.

## 9. Notes for the record

- Render lock released after this report: `tools/render.lock.d/owner.txt`
  removed only (owner.txt still named this claim,
  "proofread-round1-fix1 zh-tw-ja", pid 2044, started
  2026-12-11T11:16:30Z); lock directory never removed.
- My scratch (all re-run artifacts):
  `hidden_files/w51/scratch-proofread1-fix1-zh-tw-ja-dec11/`
  (census.py/.log/.json, pixel_check.py/.log/.json, build/ re-run,
  core-baseline/, freeze-diff-my.json, p8-*-my.json,
  registry-my.json, core-registry-my.json, line_scan-my.log,
  kinsoku_my.py, render_diff_my.py, text_multiset_my.py, eye/,
  inst-print-layout.txt, occlusion/, boxtitle/, spill/,
  dump_reg_my.py, dump_core_reg_my.py, three_way_my.py).
- Fix log's gate numbers reproduce exactly in my independent re-runs
  (render diffs per-page values, pixel-check counts, census numbers,
  gate counts all identical); the two refinements above (ABSTRACT
  byte count in the brief; FAT-web mechanism) touch descriptions
  only, not the edition.

Verdict: FINAL — 0 issues.
