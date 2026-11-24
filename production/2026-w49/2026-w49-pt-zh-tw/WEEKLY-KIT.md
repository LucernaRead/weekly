# WEEKLY-KIT — A Lucerna VOL.6 · PT fan-out, reader ZH-TW · 2026-W49

Edition: `2026-w49-pt-zh-tw` (target pt, reader native zh-tw).
Issue week: Mon 2026-11-30 – Sun 2026-12-06. VOL.6.
Core: `production/2026-w49/core-pt/` (edition `2026-w49-pt-zh-cn`).
Source core fingerprint (verified before fan-out; weekday-fix re-render
2026-11-24, core KIT §11):
print `A-Lucerna-VOL6.pdf` 14,467,555 bytes, sha256
`e84cf4f3aa07ee05d6011beace5de486c2469959cce44a9331a9be930b4b1341`;
web `2026-w49-pt-zh-cn.web.pdf` 1,411,873 bytes, sha256
`fda25aa3b989572442ed6242b66e2c09f0dbfd5b0117afc1cafdc503bda6ccf1`;
text layers print/web 43,585 bytes each, byte-identical.
Target-language text, numbers, facts and answer keys are FROZEN from
the core — only the explanation layer is rewritten in Traditional
Chinese, natively (never converted from Simplified Chinese, never
machine-translated). Simplified and Traditional Chinese are independent
editions; no transcoding was used anywhere in this build.
Build: `hidden_files/w49/scratch-pt-fanout/` (transform.py +
tables_zh_tw.py + furniture.py + make_gates.py + textmd49.py +
check_final49.py, W48 PT fan-out machinery adapted for W49).

NOTE (2026-11-23, renewal builder): this KIT was a verbatim copy of
the core KIT until this rewrite — it still carried the core header
(`2026-w49-pt-zh-cn`), core hashes and core §9/§10, and the edition
directory held a copy of the core print PDF (sha256 `85fcd780…`,
byte-identical to the core print PDF — NOT a zh-tw render) plus copies
of the core cards. The fake print PDF and the 8 copied cards were
deleted before rendering, and the edition was rendered from scratch
from its own zh-tw SVGs (lock 20:57:10Z–21:01:22Z, see below). This
KIT replaces the core copy in full; every hash and byte count below is
measured from the rendered zh-tw files.

Core `2026-w49-pt-zh-cn.text.md` was generated during this fan-out
from the core build sources with `make_textmd_pt_w49.py` (W48 exporter
adapted: VOL.6, 30 Nov–6 Dec 2026, new handlers for
`A SEMANA DAS FINAIS!`, `A SEMANA DO DINHEIRO, DIA A DIA`,
`PALAVRAS DO SAMBA`, `O CAMINHO ATÉ O ESTUDO`,
`A DESIGUALDADE EM NÚMEROS`): 36,304 bytes, sha256
`fc82438334546e1140a89f983d703901103db37e2355ced1f9fd098b68b00592`
(weekday-fix re-export 2026-11-24, core KIT §11; pre-fix
`88ffafe706b0f27af587eadf1e94d7ce6fcaadf9f5d7f45a8703ebdb0c90229a`),
150 exercises, 8 page markers, 8 quotes, respostas appendix, model text
90 words. SHA + bytes recorded in the core KIT §8.

## Deliverables

- Print PDF: `A-Lucerna-VOL6.pdf`, 14,531,350 bytes, 8 pages,
  sha256 `39828a098520555c14c007b9f1ec3cf3fd3278b9f892e370241e48148742d569`.
- Web PDF: `2026-w49-pt-zh-tw.web.pdf`, 1,520,746 bytes, 8 pages,
  43,768 text bytes, sha256
  `1cf4c40e07e5290c92c29d18483af878b1de2aefdbc8982319f472c79e8a4ad6`.
  (Font-variant fix re-render 2026-11-24, see fix record below;
  pre-fix print 14,523,714 B `6b18eaa1…`, web 1,519,185 B `ee04eb11…`.)
- Text: `2026-w49-pt-zh-tw.text.md`, 36,287 bytes, 538 lines,
  sha256 `897a6cf3c5ad718bfb797b004cdf5d6baa224277d7d29c5e05268d1c66228bcf`.
- Cards: `cards/` p1–p8 PNG, 1950×2700 (re-rendered from the zh-tw
  SVGs; the earlier core copies were deleted first).
- ABSTRACT.txt: Traditional-Chinese one-liner, no ASCII double quotes,
  556 bytes, sha256
  `d3b25055fef2277c496faa329cb9beb0ea56b0ec9f47141911bd33f466395ff6`.
- TO-FILL slots ×5 (P1×1, P4×4) passed through unchanged; fill round is
  2026-11-29, not this task.

## Gate records

- `run.py` (re-run 2026-11-24, `run-fontfix.log`): exit 0, TOTAL 150,
  by level A2 48 / B1 71 / B2 31, by page 10/18/18/18/18/18/12/38,
  model words 90. **Zero FLOW OVERFLOW / HEAD TOO WIDE** (0 matches
  in the log). P7 col3 ends 1810.5 (see P7 note below).
- `gates.py` (re-run 2026-11-24, `gates-fontfix.log`): **17/17
  PASS**, FAILURES: none (P7-quote gate: all 8 quotes count 2×; gloss
  headwords survive in render: 0 missing; P1 masthead fits 1820:
  {330: 319.2, 372: 160.0}; same-baseline collisions 0; P1 top-strip
  PIL gap 474.1px; page-frame ink crossings 0, min margins L/R/T/B =
  [47.0, 47.5, 36.0, 33.0]).
- `boxtitle_check.py` (re-run 2026-11-24, `boxtitle-fontfix.log`): **0 DEFECT, 0 OBSERVE** (30 titles, 344 body
  lines).
- `occlusion_audit.py` (re-run 2026-11-24): selftest OK (6 planted
  classes fired, clean controls silent); **0 flags**.
- `p8.py extract --total 150` (re-run 2026-11-24, `p8-extract-fontfix.log`): noted set = **150 of 150**.
  `p8.py compare` vs core (re-run 2026-11-24, `p8-compare-fontfix.log`): **CLEAN**, missing=[] extra=0,
  keydiff=[137, 138] (expected — the E translation answers).
- `freeze.py baseline` (re-run 2026-11-24, `freeze-fontfix`):
  **8/8 SVGs byte-identical**; core integrity OK (shipped core SVGs
  unchanged). SVG SHA-256 (first 16 hex): p1 `85c731c3798026ae`,
  p2 `abdf2232aae495b9`, p3 `b42cae956c3b616e`, p4 `517457c1b3746bc7`,
  p5 `5c3ca3fae46e30d1`, p6 `a25085e57d1cb664`, p7 `8a16aaaf14333f82`,
  p8 `e6d35e190739ac14`. (All 8 changed vs the weekday-fix render —
  the TC font-family strings + TC PIL measurement; text unchanged.)
- `freeze.py diff` core vs edition: added CJK characters **976**
  (Traditional Chinese); added Latin strings 0.
- PT-freeze source-level check (string-literal multiset diff core vs
  edition build sources, via `ast`): every non-CJK literal in the core
  is byte-identical in the edition except 1 expected case — the P1
  y=372 tagline, replaced whole-line by the ZH-TW badge372 furniture
  by design (zh-tw does not convert the 4 P4 fullwidth `：`, unlike
  the Latin-script editions).
- `text.md` (textmd49.py from the core text.md): 49 lines changed of
  539, remaining CJK 686 (all Traditional Chinese), question numbers
  1–150 all present, 0 PT-only lines changed except header/masthead.
  The 3 changed lines vs the pre-fix export are exactly the §10 fix
  lines (L227, L443, L496); the rest of the file is byte-identical to
  the proofreader-verified export, which passed the strict
  simplified-only character scan (0 lines). textmd_extra
  (3 entries, in furniture.py): band line `決賽週 · 11月28日解放者盃
  決賽 · 12月6日巴西盃決賽`, day-box pre-text, `150. ✓ … H 區
  （90 詞）` → `範文見本版 H 區（90 詞）`.
- `check_final49.py` (re-run 2026-11-24 post-fontfix, `checkfinal-fontfix.log`): pages print=8
  web=8, words print=7024 web=7024, **multiset-diff 0**; P8
  answer-region min size **10.125pt** (611 spans, 852 words).
- `pdftotext`: raw print/web 43,768 bytes each, **byte-identical**
  (diff 0 lines).
- Residual-language scan of the edition SVGs: CJK characters 2,558
  total (433 distinct), of which 121 are U+3000 furniture separators;
  the rest are Traditional Chinese explanation text, as designed.
  (Pre-fix total was 2,572: the §10 fix removed 7 × "青年" = 14 chars.)
- Render: `locked_render_zh-tw_fix.sh` (session pid 16671); memory
  gate waited once (950 MB → 2,526 MB) before claiming; lock claimed
  2026-11-23 22:22:14Z at 5s-tight-poll attempt #28 (2,132 MB
  available); render.py RC=0 (print PDF 14,523,711 bytes), webpdf.py
  RC=0 (`WROTE 2026-w49-pt-zh-tw.web.pdf: 1519177 bytes, 43768 text
  bytes`); lock released 22:24:07Z after verifying owner.txt was our
  own pid. Re-rendered after the weekday fix (2026-11-24, see fix record
  below): lock claimed 03:09:18Z at attempt 5 of foreground 2 min
  polling (pid 2207; memory gate passed at 2,852 MB, 1,410 MB at claim —
  other lines rendering concurrently); render.py rc 0 (print PDF
  14,523,714 bytes), webpdf.py rc 0; lock released immediately after
  webpdf (rm owner.txt only). Re-rendered after the font-variant fix
  (2026-11-24, see fix record below): lock claimed 12:51:49Z at once,
  no wait (pid 31160; memory gate passed at 2,336 MB available);
  render.py rc 0 (print PDF 14,531,350 bytes), webpdf.py rc 0
  (`WROTE 2026-w49-pt-zh-tw.web.pdf: 1520746 bytes, 43768 text
  bytes`); lock released 12:54:11Z after verifying owner.txt was our
  own pid. The hashes above are from this latest render.
- Visual inspection of all 8 cards (2026-11-23 ~21:05 UTC, renewal
  builder, `qc-zh-tw/` half-size renders + full-res P8 bottom crop):
  no overflow, no collision, no missing image, no tofu; P1 top strip
  clean, "Cyber Monday" intact; P2 day-box glosses fit on 2 lines
  with the Atenção line clear; P4 table + TO-FILL rows clean; P6 chart
  bars + timeline clean; P7 quotes + readers' corner disclosure
  complete, col3 clear of the FRASES box (see below); P8 all sections
  A–H present, RESPOSTAS 1–150 legible, key 150
  `✓ 範文見本版 H 區（90 詞）` fully rendered with a clear gap above
  the footer line, image + caption present. Changed pages P4/P7/P8
  re-inspected after the §10 fix (2026-11-23 ~22:30 UTC): band gloss
  "博卡青年奪得南美盃", E-você "博卡青年配得上冠軍嗎？", Frases
  "博卡青年 2 比 0 贏了，是冠軍。", Q139 stem and answers 47/48 all
  read with a single 青年; no reflow, no new overflow.
  Re-inspected after the font-variant fix (2026-11-24 ~13:00 UTC):
  all 8 cards re-viewed (2 contact sheets + full-res P1/P7 masthead
  strips): no tofu, no missing glyphs, no overflow, no layout shift;
  Traditional glyph shapes render crisply throughout （葡萄牙語週報、
  決賽週、體育、文化、青年、深讀、語言、練習與答案）; the only
  change vs the pre-fix cards is glyph shapes.

## P7 footer note

- P7 col3 (ERROS COMUNS + A PALAVRA + CARTAS DOS LEITORES) ends at
  **1810.5** (`run-zh-tw-fix.log`: `P7 col3 ends 1810.5`); the FRASES DA
  SEMANA title sits at y=1850.5, i.e. the 40px clearance the layout
  code enforces (`fy = max(1712, col3_end + 16)`); right-column max
  text baseline above the FRASES box is 1800.92. Occlusion 0 flags,
  gates "P7 quotes clear of preview box" PASS, visual check clean —
  the P7 footer fix is in place. (The run-log's figure 1769.7 for
  pt/zh-tw does not match this measurement; it appears to belong to
  another edition or an earlier state. The operative checks —
  clearance + 0 flags + visual — all pass, and the measured value is
  recorded here.)
- "ambos saem" check: the strings `ambas saem` / `ambos saem` occur
  **0 times** in this edition (content*.py, .text.md, SVG); the only
  `ambas` hits anywhere are the substring inside the word `sambas`
  (false positive). The frozen Portuguese text contains no such
  gender-agreement error — that fix belongs to another edition
  (ja-pt), not to the pt-target family. Nothing to fix here.
- P8-keys check: run.py reports **zero** FLOW OVERFLOW for this
  edition, and the full-res P8 bottom crop shows key 150 complete
  with footer clearance. The 29px P8-keys overflow (5 long notes
  shortened) is fixed in this build.

## §10 — Proofread fix round: "博卡青年青年" (2026-11-23)

Independent proofread found "博卡青年青年" (青年 doubled) 7× in
print, 7× in web, 7× in SVG, 3× in `.text.md`. Cause (verified):
`new_tables_zh_tw.py` SEG rule `"博卡": "博卡青年"` fired inside
OVR-produced "博卡青年" — OVR runs first (longest-first), then SEG
fires on the bare "博卡" inside the OVR values, doubling it.
Fix (source, not symptom): the bare `"博卡"` SEG rule was REMOVED
from `new_tables_zh_tw.py` (with a comment forbidding re-adding it).
It is redundant: every bare-博卡 occurrence in the core (8 in the
build sources, 3 in the `.text.md`) is already covered by a longer
key — OVRs for the band / E-você / ex / quote / stem lines, plus the
longer SEG key `"博卡 2 比 0 赢了"` (line 155), which still maps to
"博卡青年 2 比 0 贏了" (unit-tested after the fix). Regenerated the
merged `tables_zh_tw.py` (`gen_tables49.py`: SEG 436, OVR 269),
re-ran transform on a fresh core copy, and diffed: the rebuild differs
from the shipped edition in exactly the 8 doubled lines
(content34.py ×5, content7.py ×1, content8.py ×2) — all other files
byte-identical. Re-ran simulation (`simulate49.py zh_tw`, residual
247/247 as expected; composed output 0× doubled, 6× 博卡青年).
Verification after re-render: "博卡青年青年" = 0 in print PDF, web
PDF, SVG and `.text.md` (grep + pdftotext); bare "博卡" (not followed
by 青年) = 0 in all build sources; "博卡青年" = 7× in print,
3× in `.text.md`; freeze diff added CJK 990 → 976 (−14 = 7 × 2 chars).
All gates re-run post-fix (see Gate records above): run.py 0 overflow,
gates 17/17, occlusion 0, p8 150/150 CLEAN, freeze 8/8,
check_final49 diff 0, P8 min 10.125pt. The TO-FILL ×5 items are
untouched by this fix (still pending the 11-29 fill round).

## Translation mapping

- `tables_zh_tw.py`: SEG 436 (base W48 275 + 163 new), OVR 269 (base
  154 + 115 new); sources `new_tables_zh_tw.py` + `gen_tables49.py` in
  scratch. Simulation residual 247/247 (all Traditional Chinese
  counted as CJK, expected); OUT-line simplified scan: only 2 hits,
  both FURN-handled lines (model_bridge, model_note). OUT=SRC lines
  (21) are all Traditional/Simplified-homograph words （文化、青年、
  高考、生活 etc.) or template lines, all legitimate. Composed output
  reviewed in full.
- Conventions: Taiwan usage per the W48 shipped edition （過去式、
  虛擬式未來、十二碼、博卡青年、高考保留、講解｜无冒号） + Taiwan
  standard terms （森巴、嘉年華、身分證件）; dates ("11月28日",
  "12月6日"), scores ("7 比 0"), "第十三薪", "網購星期一",
  "解放者盃", "巴西盃"; polite neutral register; PT proper names kept
  in PT spelling inside Traditional-Chinese explanations.
- Furniture (`furniture.py`, W49): VOL.6; masthead fits 1820
  ({330: 319.2, 372: 160.0}); disc VOL.5 promised / VOL.7 carry;
  model_bridge/note in Traditional Chinese
  （範文見本版 H 區（90 詞）); gloss `講解｜`; badge372 ZH-TW
  edition line.

## Accepted findings (not defects)

- C-01 observation (P2/P3/P5/P6 middle-column systematic whitespace)
  is a core-layout observation, non-blocking, untouched.
- Independent proofread round 2 (SOP §8.4) still required before
  shipping; this KIT records the fan-out build only and does not declare
  the edition finalised.

## Reproduction

```
# transform (once, on a fresh copy of core-pt):
tools/venv/bin/python transform.py . zh_tw
tools/venv/bin/python make_gates.py . zh_tw
tools/venv/bin/python run.py
tools/venv/bin/python gates.py
tools/venv/bin/python tools/boxtitle_check.py .
tools/venv/bin/python tools/occlusion_audit.py --selftest
tools/venv/bin/python tools/occlusion_audit.py <edition>/svg
tools/venv/bin/python tools/p8.py extract --p8 <edition>/svg/p8-avaliacao.svg --total 150
tools/venv/bin/python tools/p8.py compare --core-p8 core-pt/svg/p8-avaliacao.svg --edition-p8 <edition>/svg/p8-avaliacao.svg --total 150
tools/venv/bin/python tools/freeze.py baseline --build <edition> --core-svg <edition>/svg --out <scratch>/freeze-zh-tw-self
tools/venv/bin/python tools/freeze.py diff --core-svg core-pt/svg --edition-svg <edition>/svg
# text.md (from scratch-pt-fanout):
tools/venv/bin/python textmd49.py core-pt/2026-w49-pt-zh-cn.text.md <edition> zh_tw
# render (lock + ≥1500 MB available first):
tools/venv/bin/python render.py   # in the edition dir
tools/venv/bin/python tools/webpdf.py <edition>/svg <edition>/2026-w49-pt-zh-tw.web.pdf
tools/venv/bin/python check_final49.py <edition>
```

## Weekday-fix round (2026-11-24; core KIT §11)

Focused re-proofread (`scratch-pt-proof/REPORT-recheck.md`) found 3
weekday errors in shared core-pt text (`content34.py` L83/L132/L161).
Fix in core, full pt re-fan-out. This edition's `content34.py` got the
identical 3 edits (byte-identical to what transform re-derivation
produces — OVR/SEG tables never touch these lines, verified by grep);
`.text.md` re-exported from the fixed core (diff vs pre-fix: exactly
the 3 lines); all gates re-run; both PDFs re-rendered.

Fixes: `a rodada 36 termina na quarta, 26` → `na quinta, 26`;
`(seg 23 a qua 26)` → `(seg 23 a qui 26)`; Q33 option C `no sábado, 20`
→ `no domingo, 20`. Answer key (B, Fri 25 Dec) unaffected. Neighbours
`no sábado, 21` / `na quarta, 2` verified correct, untouched.

Re-verification (this round, logs in `scratch-pt-fanout/`):
run.py TOTAL 150, 0 overflow (`run-zh-tw-fix.log`); gates.py 17/17 PASS
(`gates-zh-tw-fix.log`); boxtitle 0 DEFECT 0 OBSERVE (30 titles, 344
body lines); occlusion selftest OK, 0 flags; p8 extract 150/150,
compare vs core CLEAN, keydiff=[137, 138]; freeze baseline 8/8
byte-identical, freeze diff added CJK 976 (the Traditional Chinese
translation), added Latin 0; SVG p3 `46e08dce…`, p4 `f242fc43…` (only
p3/p4 changed vs pre-fix).
Render 2026-11-24 03:09–03:10 UTC (lock 2min#5, pid 2207; memory gate
passed at 2,852 MB, 1,410 MB at claim — other lines rendering
concurrently): print 14,523,714 B, sha256
`6b18eaa188da5e01738e2aa4c78e1f5f363d4289e2782c81fd838ff4fc4a9709`
(pre-fix 14,523,711 B `1c653dc8…`); web 1,519,185 B, sha256
`ee04eb1165ec36969aef6d4425faff9eb2cd662a436aab9f36f0407c26db788f`
(pre-fix 1,519,177 B `b519692f…`); pdftotext 43,768/43,768 bytes,
diff 0; check_final49 pages 8/8, words 7024/7024, multiset-diff 0,
P8 min 10.125pt; text.md 36,287 B, sha256
`897a6cf3c5ad718bfb797b004cdf5d6baa224277d7d29c5e05268d1c66228bcf`.
Fix check in rendered output: old strings `quarta, 26` / `qua 26` /
`sábado, 20` = 0 in print + web (plain and `-layout`); new `qui 26`,
`domingo, 20` present; `quinta, 26` wraps across two lines in the
article column (`na quinta,` + `26.`, SVG consecutive lines — single-line
grep 0 is the wrap, not a miss). TO-FILL ×5 unchanged. No visual
re-inspection of this edition's cards this round (change is 3 words on
P3/P4; core P3/P4 cards visually checked, no overflow); focused
re-proofread of all 11 editions pending (coordinator to dispatch).

## Font-variant fix round (2026-11-24)

Defect (coordinator-verified on the SHIPPED file with pdffonts,
2026-11-24 — the shipped `issues/` PDF still carries the defect; the
fixed PDFs below are in this production directory, awaiting
re-insert): the shipped PDF embedded ONLY Simplified-Chinese
CJK faces (`LucernaNotoSans/SerifCJKSC`, SC=22, TC=0). Reader language
is Traditional Chinese (zh-tw); the explanation layer rendered
Simplified glyph shapes for Traditional text. HARD defect — same class
that failed ru-zh-tw and fr-zh-tw at proofread. Text codepoints were
already correct Traditional (0 SC-only glyphs); only the embedded font
variant was wrong.

Fix (minimal, mirroring the CORRECT precedent
`2026-w49-nl-zh-tw/svglib.py`): in THIS edition's own `svglib.py`
only, 5 lines changed — L11 `def _sc_index(path):` →
`def _tc_index(path):`; L15 `endswith("SC")` → `endswith("TC")`;
L25 `_IDX = {p: _sc_index(p) ...}` → `_IDX = {p: _tc_index(p) ...}`;
L76 `"serif": "Noto Serif CJK SC"` → `"Noto Serif CJK TC"`; L77
`"sans": "Noto Sans CJK SC"` → `"Noto Sans CJK TC"`. After the fix
this file is byte-identical to the nl-zh-tw precedent `svglib.py`
(diff empty; the remaining "CJK SC" mentions are comments, identical
in the precedent). TTC face index now 3 (TC) for all four faces
(JP=0 / KR=1 / SC=2 / TC=3 / HK=4 per `tools/tables.json`). The
W47-era `apply_variant.py` was NOT used (hardcoded to 2026-w47,
rewrites more than variant lines). Nothing else in the edition source
changed — no text, no layout, no other file.

Re-verification (this round, logs in
`hidden_files/w49/scratch-pt-zh-tw-fontfix/`):
run.py TOTAL 150, 0 overflow (`run-fontfix.log`); gates.py 17/17 PASS,
FAILURES: none (`gates-fontfix.log`); boxtitle 0 DEFECT 0 OBSERVE
(30 titles, 344 body lines); occlusion selftest OK, 0 flags; p8
extract 150/150, compare vs core CLEAN, keydiff=[137, 138]; freeze
baseline 8/8 byte-identical, freeze diff added CJK 976 (unchanged),
added Latin 0; SVG p1–p8 all changed (TC family strings + TC PIL
measurement — first-16 hashes in Gate records above); cards p1–p8
re-rendered.
Render 2026-11-24 12:51–12:54 UTC (lock claimed 12:51:49Z at once,
pid 31160; memory gate passed at 2,336 MB available; lock released
12:54:11Z after verifying owner.txt was our own pid): print
14,531,350 B, sha256
`39828a098520555c14c007b9f1ec3cf3fd3278b9f892e370241e48148742d569`
(pre-fix 14,523,714 B `6b18eaa1…`); web 1,520,746 B, sha256
`1cf4c40e07e5290c92c29d18483af878b1de2aefdbc8982319f472c79e8a4ad6`
(pre-fix 1,519,185 B `ee04eb11…`); pdftotext 43,768/43,768 bytes,
diff 0; check_final49 pages 8/8, words 7024/7024, multiset-diff 0,
P8 min 10.125pt; text.md unchanged, 36,287 B, sha256
`897a6cf3c5ad718bfb797b004cdf5d6baa224277d7d29c5e05268d1c66228bcf`.
Fix check in rendered output (both new PDFs, `pdffonts`):
TC=22, SC=0, KR=0, JP=0 (print AND web — was SC=22, TC=0).
Text layer: new print text byte-identical to pre-fix print text
(`cmp` clean) and to new web text; simplified-only glyph scan of the
new text layer = 0 hits. Visual: all 8 cards re-viewed + full-res
P1/P7 masthead strips — no tofu, no missing glyphs, no overflow, no
layout shift; the ONLY change vs pre-fix is glyph shapes. TO-FILL ×5
unchanged. Files changed vs pre-fix (19): `svglib.py`, the 2 PDFs,
8 SVGs, 8 cards — nothing else in the edition directory.
