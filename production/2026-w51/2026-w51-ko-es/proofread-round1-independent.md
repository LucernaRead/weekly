# Proofread round 1 (independent) — 2026-w51-ko-es FIX2: KDCA week-48 dates

Proofreader: independent round 1 for this fix (2026-12-11). Fix agent:
fix-ko-es-r2-dec11 (`FIX2-LOG.md`). This report was written from my own
re-runs only; the fix log was read LAST, after all findings were formed,
so it did not anchor any result. No edition file was edited, nothing
committed, nothing pushed, `weekly-direct` not touched, `core-ko` not
touched. `append_answers.py` never run.

Verdict: FINAL — 0 issues.

## The fix, verified independently

- Change: `content12.py:172`, P2 flu paragraph, one string:
  `48주(11월 23~29일)` → `48주(11월 22~28일)`.
- KDCA weeks run Sunday–Saturday. Verified fresh, not from the fix log:
  - `date -d` (Asia/Seoul): 2026-11-22 Sunday, 2026-11-28 Saturday;
    2026-11-23 Monday, 2026-11-29 Sunday; week 47 = Nov 15 (Sun) – Nov 21 (Sat).
  - KDCA's own week-49 release (kdca.go.kr): "’26년 49주(11.29.~12.5.)"
    with 48주 48.2 — so week 48 is the week before, Nov 22–28.
  - Korea JoongAng Daily: week 49 "from Nov. 29 to Saturday", 48.2 in week 48.
  - Metro Seoul: "49주차(11월29~12월5일)".
  - Injoys (week-48 analysis): "질병관리청이 2026년 12월 3일 공개한 48주차
    주간소식지", 48.2 per 1,000, epidemic threshold 12.9.
  - The shipped "11월 23~29일" is the ISO Mon–Sun week and is wrong for
    KDCA. The new "11월 22~28일" is correct.
- Old string: 0 occurrences in the installed edition outside the logs
  (`text.md` 0, `content12.py` 0, PDFs 0). New string: exactly 1 occurrence
  each in `2026-w51-ko-es.text.md:181` and `content12.py:172`.
- `core-ko` still carries the old string (`core-ko/content12.py:172`, 1
  occurrence; new string 0) — fixed last, separately, as sequenced. Not
  touched.

## SHA re-verification (all four expected values confirmed)

| File | Bytes | SHA-256 |
|---|---|---|
| `2026-w51-ko-es.text.md` | 40,650 | `610b7e301ea5878ca2bc241e9ff2714b4f49eae82fdebb3a4ef41d074f20576a` |
| `Lucerna-VOL8-ko-es.pdf` (print, slimmed) | 582,697 | `842f6022eb045f5090d7af3df657e09fb6b2b8803e0c0ce55afe4e200fec6b28` |
| `Lucerna-VOL8-ko-es.web.pdf` (slimmed) | 1,352,036 | `2287264ca42874abdf34861fe04662ca3dba39586d0646a84f35bcfe1e06bf91` |
| `ABSTRACT.txt` | 390 | `816b83df49b7cff682baa1cee0a8a27305145605a28b65115ffbf0d25ab2f4a4` (unchanged) |

Print is under the 1,000,000 B soft target.

## Text diff vs published — exactly one line

Published text.md taken from commit `1dd96be18` ("Add 2026-w51-ko-es",
w50-direct branch; SHA `bb7073590fd22f03ac17bfc9fee9d92dee3ec8348320ab3475a89baed76a29d9`,
40,650 B — matches the KIT's recorded published SHA). Published web PDF
from the same commit (`c8632ef278fa095019228d6ebc0a0a422dee63d915140d3180780b2e3fecc19b`,
2,270,651 B; frontmatter `pdfBytes`/`pdfSha256` agree). `diff`
published vs installed text.md:

```
181c181
< 독감이 빠르게 퍼지고 있어요. 질병관리청 표본감시 기준 48주(11월 23~29일) 독감 의사환자 분율은 외래환자 1,000명당 48.2명이에요. 6주 연속 증가했어요. 유행 기준 12.9명의 약 3.7배예요. 학교와 직장, 가정 모두의 일상과 직결돼 있어요.
---
> 독감이 빠르게 퍼지고 있어요. 질병관리청 표본감시 기준 48주(11월 22~28일) 독감 의사환자 분율은 외래환자 1,000명당 48.2명이에요. 6주 연속 증가했어요. 유행 기준 12.9명의 약 3.7배예요. 학교와 직장, 가정 모두의 일상과 직결돼 있어요.
```

Exactly one line, line 181, digits only. No other difference.

## Gates re-run (all mine, tools venv)

- `run.py`: rc=0, **TOTAL 150** (A2 50 / B1 73 / B2 27; pages
  10/18/18/18/18/18/12/38; types Completar 48 / Opción múltiple 52 /
  Relacionar 16 / Transformar 4 / Formar frases 8 / Verdadero o falso 4 /
  Texto con huecos 13 / Traducir 4 / Escribir 1), **0** FLOW OVERFLOW /
  HEAD TOO WIDE / NOSPACE. Rebuilt SVGs byte-identical to installed
  (all 8 SHAs; p2 is the new fixed hash, p1/p3–p8 match the KIT).
- `freeze.py baseline` (core-ko): **8/8 SVGs byte-identical**, core
  integrity confirmed (shipped core SVGs unchanged).
- `freeze.py diff` (core-ko → edition): added CJK **1** (P7 `중`, the
  adjudicated clinic quote); added Latin **435** — my own adjudication of
  the JSON: every digit-bearing change is a legitimate translation/format
  change (month numbers → month words, `25억` → `2.500 millones`,
  `1,216억` → `121.600 millones`, `10点` → `22:00`, per-1,000 notes);
  no value changed. P2: `23~29` removed / `22~28` added, the fix.
  Multiset totals match the log exactly (P1 +35/-35 … P8 +198/-782).
- `p8.py extract`: edition **150/150**, core **150/150**.
  `p8.py compare`: **CLEAN**, `keydiff=[137, 138, 139]` (expected Spanish
  model translations).
- Three-way (own script, own registry dumps — edition dump in-map,
  core dump inside freeze.py's repointed build-copy; core SVGs hashed
  identical before/after): (a) registry vs core **146/150, diffs exactly
  [137, 138, 139, 150]** (translation items + open-exercise marker);
  (b) registry vs printed keys **150/150**, 0 mismatches, Q150 prints
  `✓`; (c) noted sets 150/150 both. P8 min font 13.3 SVG units = **9.975 pt**
  rendered, same as core. P8-keys flow ends 2516/2540; last body span
  y=1900.41 pt (Q38 line), footer at 1971.38 pt, ~71 pt clear.
- Occlusion audit — **REAL audit** (`occlusion_audit.py ./svg`, no
  `--selftest`): selftest OK (all 6 planted classes fired, clean controls
  silent); **0 flags** on the real SVGs. The KIT's recorded command
  carries `--selftest` and never audits the SVGs; the real audit was run
  here as the fix agent did.
- Boxtitle: **0 DEFECT, 0 OBSERVE, 0 marginal** (109 titles, 1061 body lines).
- Spill: **0 SPILL, 413 OBSERVE** (56 boxes).
- `check_core.py`: rc=0 (gloss fails 0, P7 phrases 8/8 verbatim, orphan 0,
  dates verified).
- `check_gloss.py`: 15 misses — the SAME 15 as build 2, same adjudicated
  classes (instruction lines ×8, wrap-split headwords ×7). No new miss.
- Line scan (pre-fix SVGs vs new SVGs, own script): **1,272 lines both
  sides, exactly 1 diff** — P2 line 24, y 537.4 unchanged,
  `23~29일) 독감 의사환자 분율은` → `22~28일) 독감 의사환자 분율은`.
  Zero layout shifts. Kinsoku (quote-aware sets: `'`/`"` are title
  quotes in this text, legitimate open/close; 23 such lines counted
  separately): **0 violations** on all 8 pages.
- P2 flu-paragraph junction check: all 7 feature lines are substrings of
  the source sentence, in order, and every line break falls on a source
  space — including the fix junction `48주(11월` / `22~28일)`. No eaten
  space.
- 0 Han chars in edition SVG text (all 8 pages).

## PDF text layers (PyMuPDF multisets + pdftotext layout)

- Installed print vs installed web: **identical on all 8 pages**
  (27,731 chars; per-page [2367, 2681, 2651, 2239, 2872, 2408, 2667, 9846]).
- Pre-fix print vs installed print: identical p1, p3–p8; p2 delta exactly
  `{'2': +1, '9': -1, '3': -1, '8': +1}` (one `3`→`2`, one `9`→`8`),
  totals 2681→2681. Same for pre-fix web vs installed web.
- Installed web vs published web (commit `1dd96be18`): differ on exactly
  one wrapped line on p2 (`23~29일) 독감 의사환자 분율은` →
  `22~28일) 독감 의사환자 분율은`); all other pages byte-identical in
  layout extraction. Same for installed print vs pre-fix print.
  (Published web vs KIT-build web text layers are identical on all pages;
  their 1,285 B size difference is metadata only.)
- FAT print vs slim print / FAT web vs slim web: multisets identical all
  pages; `pdftotext` byte-identical.

## Render reproduction (lock claimed, memory gate respected)

- Both lock dirs free at claim; claimed 18:43:11Z (owner files in
  `production/.render-lock/` and `tools/render.lock.d/`), released
  immediately after by removing only my own owner files. Memory
  **751 MB available** at claim, 716 MB at `render.py` start (gate:
  available ≥ 500 MB). No cache dropping.
- `render.py` rc=0: FAT print 53,612,754 B, SHA
  `0e4e345051fe09bf283b13fbd6063186ee4fb542d68d31a0ddbba19b23fb7017` —
  **byte-identical to the fix agent's print-fat.pdf**. Cards all 8
  byte-identical after re-render.
- `webpdf.py` rc=0: 8 pages, 613 chars, 53,296 text bytes, 2,269,373 B —
  6 B smaller than the fix agent's web-fat (2,269,379 B); text layers
  byte-identical and renders pixel-identical (p1/p2/p5/p7 mean 0.000000,
  0 differing pixels). The 6 B sit inside a compressed font stream:
  fontTools subset output is not byte-stable run-to-run (the KIT build,
  the published file, the fix build and my build are four different sizes
  for the same content). Content-identical; not a defect.
- `textmd.py` re-export: SHA `610b7e30…` — **byte-identical to installed
  text.md** (555 items, 8 pages).
- Installed slim PDFs + text.md were backed up before rendering and
  restored after; final SHAs re-verified against the expected values
  above. The fix rebuild is faithful: FAT print vs pre-fix FAT print is
  pixel-identical on p1/p3–p8 (mean 0.000000) and differs on p2 only by
  the flu-date glyphs (mean 0.000020, 148 px>80).

## Render diffs (pdftoppm -r 100, mean |diff|/255)

- Web FAT → slim web (**gate 0.0005**): p1 0.000275, p2 0.000090,
  p3 0.000067, p4 0.000117, p5 0.000000, p6 0.000000, p7 0.000328,
  p8 0.000063. **Worst 0.000328 — PASS.**
- Print FAT → slim1 (JPEG step): p1 0.002154, p2 0.000568, p3 0.000396,
  p4 0.000647, p5 0.000000, p6 0.000000, p7 0.000241, p8 0.000292 —
  photo-localized (p5, which has no photo, is 0.000000).
- Print slim1 → slim2 (font-dedup step): p1 0.004675, p2 0.004233,
  p3 0.005303, p4 0.003740, p5 0.004627, p6 0.004590, p7 0.003889,
  p8 0.000487. Above 0.0005 — same band as FIX3/FIX4. Isolated to the
  dedup step (the JPEG step is clean on p5). Cause: `font_dedup.py`
  re-subsets the same disk Noto CJK fonts; glyph outlines and text layer
  are unchanged, rasterization shifts at sub-pixel level. Adjudication by
  eye (below): not visible at 200 dpi. The web PDF (the published
  artifact) is not deduped and is inside its gate.

## Eye check (pdftoppm, 200 dpi, installed slim print)

- **P1, P5, P7 full pages viewed**: identical glyphs, layout and line
  breaks vs the pre-fix renders; no visible degradation, no missing or
  broken glyphs, no overlap. Masthead, lead photo (P1 battery cells),
  gloss boxes, exercise blocks, P7 clinic (the `«중»` quote renders in
  correct Korean glyph form) and the 1893 hockey photo all clean.
- **P2 flu paragraph crop viewed**: reads "질병관리청 표본감시 기준
  48주(11월 22~28일) 독감 의사환자 분율은 외래환자 1,000명당 48.2명이에요.
  6주 연속 증가했어요. 유행 기준 12.9명의 약 3.7배예요. 학교와 직장, 가정
  모두의 일상과 직결돼 있어요." — clean, correct wrap (`48주(11월` /
  `22~28일)`), no overflow, no reflow damage.
- **Dedup side-by-side** (same P5 text region, slim1 vs installed slim2,
  200 dpi): no visible difference — same glyphs, weight, positions, line
  breaks. The 0.0046 mean pixel delta is invisible at this zoom.

## Content re-read (full text.md)

- Flu numbers cross-checked against the KDCA week-48 newsletter as
  reported Dec 3 (not the later restatement): 48.2 per 1,000, 6 straight
  increases (42→48: 17.7, 19.2, 22.8, 28.9, 37.0, 41.1, 48.2), threshold
  12.9 (≈3.7×), hospitalizations **1,356** (5 straight increases,
  prior week 978, last-season peak 708 ≈ 2×), 7–12 rate 110.4, 65+
  share ~65% (46주 65.4%), A(H1N1)pdm09, 65+ vaccination ~75%
  (75.2% on Nov 22). All match. Note: the Dec 10 week-49 release restates
  week-48 hospitalizations as 1,361 — a later data revision, not an
  edition error; the edition correctly used the Dec 3 figure.
- Solstice: "2026년 동지는 12월 22일 화요일 오전 5시 50분… 음력 11월 14일…
  중동지" — confirmed against 한국천문연구원 calendar data (multiple
  sources). Weekdays all verified (`check_core.py` list + `date -d`):
  Dec 6 Sun, Dec 7 Mon, Dec 14 Mon, Dec 15 Tue, Dec 16 Wed, Dec 18 Fri,
  Dec 19 Sat, Dec 20 Sun, Dec 22 Tue, Dec 3 Thu, Nov 28 Sat, Nov 29 Sun.
- Prior fixes intact: boxtitle 0 DEFECT / spill 0 SPILL (F1 fixes hold);
  P4 relegation-playoff TO-FILL placeholder is the documented inherited
  core state, not a regression; no regression anywhere in the re-read.
- Spanish explanation layer: spot-checked against the KIT's documented
  conversions (month words, `2.500 millones`, `121.600 millones`,
  `22:00`, per-1,000 denominators) — all consistent; P8 keys 137–139 are
  the designed Spanish translations.

## Notes (not issues)

1. The fix log's "exactly 4 characters" for the SVG diff is imprecise:
   the differing text element is `23~29` → `22~28` (5 chars, 2 digit
   positions change: `3`→`2`, `9`→`8`); the multiset delta confirms it.
   Log wording only; the product is exact.
2. `webpdf.py` output is not byte-stable run-to-run (6 B font-stream
   difference, renders pixel-identical). Same as the KIT/published
   history. Not a defect.
3. The fix agent's memory read dipped to 489 MB available immediately
   before `render.py`; the render completed rc=0. Judged on the product
   and the gates, per the task: no issue. My own render ran at 716 MB
   available.
4. `WEEKLY-KIT.md` still lists pre-fix PDF/text.md sizes + SHAs (known
   stale measurement, also notes the installed print as FAT 53.6 MB; it
   is now the slimmed 582,697 B file). Not a defect in this edition.
5. Sibling scope (read-only): `core-ko` + ko-it, ko-ja, ko-nl, ko-pt
   still carry `11월 23~29일` (verified for core-ko); ko-de, ko-en,
   ko-fr, ko-ru, ko-zh-cn, ko-zh-tw already carry the fix. Sequencing is
   the coordinator's; core-ko last.

## Scratch

`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-ko-es-dec11/`
(run/freeze/p8/occlusion/boxtitle/spill/check logs, registries,
three-way, line-scan/kinsoku, multiset, render-diff, eye renders,
published text/PDF from commit `1dd96be18`, my render reproductions,
installed-file backup).
