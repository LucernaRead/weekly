# WEEKLY-KIT — 2026-w51-de-zh-tw

German target, Traditional Chinese reader explanations. Lucerna Weekly
VOL.8, week 14–20 December 2026. Fan-out of the FINAL de-zh-cn sibling
(builder round 1: 0 issues; independent round 2: FINAL, 0 issues,
2026-12-09), itself a fan-out of FINAL core `core-de` (independent
round 5, 0 issues). Built from the sibling per the W51 precedent
documented in the en-zh-tw KIT: build the zh-tw explanation map from
the zh-cn map via OpenCC s2t, then correct Taiwan standard forms by
hand. The SOP ban on 簡繁互譯 applies to zh-cn/zh-tw as *target*
editions; the explanation-layer conversion is the established W51
precedent.

- Source core: `/home/hatch/workspace/weekly-git/production/2026-w51/core-de/`
  - Print 7,428,649 B,
    SHA-256 `cc4747e5988dfa8b6ecc26e4349ecdf1dba219245d0360e4e3276b90b2839b5d`
  - Web 1,193,560 B,
    SHA-256 `1a85075675f315d10bbee968f27be59456519e09f94b08020b844c8856b88bd0`
  - 150 exercises (A2 69 / B1 68 / B2 13); MUSTER 100 words.
    Lead: «Vier Kerzen, ein Finale». 6 TO-FILL.
- Sibling source: `2026-w51-de-zh-cn` — print 8,498,279 B, web (slim)
  634,205 B, text.md 48,123 B.
- This edition: 8 pages, 150 exercises, same numbering and keys.
- Scratch/logs:
  `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-fanout-de-zh-tw-dec09/`

## Translation conventions (explanation layer only)

Frozen byte-identical: German articles, exercise prompts/options/matching
words, keys (3rd arg), MUSTER text, captions, heads, box titles/items,
chart labels, table rows, P7 lesson paras/examples, clinic wrong/right
sentences, `label`/`invite`/reader letter, teaser, P8 writing prompt,
`— 第n版 —` separators (page separators translated), P8 keys header
German parts. Notes (4th arg): 84 of 150 translated where explanatory
(German grammar terms kept, glossed in Chinese); pure facts kept
verbatim (dates, scores, amounts, arithmetic, verb forms).

Translated: bridges/glosses (German term kept, explanation in
Traditional Chinese), vocab `words` lists (term kept, gloss in
Chinese), P7 `tb` explanations after `=`, clinic notes (3rd element),
P7 intro, `defer`, word-of-week explanation, phrases second elements,
masthead/tagline/top strip, "More on page 3", "More on pages 3 and 7",
BLITZQUIZ caption, "Answers on page 8", "The data of the week",
etvous ("And you? … Write two sentences in German!"), instr + type
labels, P7 golden-sentence glosses.

- Type labels: Lückentext→完形填空, Multiple Choice→選擇題,
  Richtig oder falsch→判斷對錯, Satzbau→造句, Umschreiben→改寫,
  Wortpaare→詞語配對, Dialog→對話, Schreiben→寫作.
- instr: Ergänzen→填空, Rechnen→計算, Entscheiden→判斷, Ordnen→排序,
  Ordnen Sie zu→配對, Umschreiben→改寫.
- Furniture: footer `Die Lucerna　德語週報 VOL.8　正文德語　講解繁體中文`
  + `第{n}版／共{total}版`; gloss prefix `譯註｜`; top strip
  `WÖCHENTLICH AUF DEUTSCH　每週一期`; subtitle
  `德語週報　VOL.8　第四個降臨節與手球決賽`; tagline
  `德語正文　繁體中文講解 — 為中文讀者編寫的版本`; P8 band
  `ÜBUNGEN & ANTWORTEN　練習與答案` /
  `SCHLUSSTEST　期末測驗　Alle Antworten unten auf dieser Seite　全部答案見本頁下方`;
  MUSTER label `MUSTER　範文（100詞）`; ANTWORTEN header
  `ANTWORTEN　全部答案及簡要註釋（第1–8版）`; page separators
  `— 第{pg}版 —`; "Options:"→`選項：`; "Answers on page 8"→`答案見第8版`.

Applied via `scratch-fanout-de-zh-tw-dec09/build_map.py` (OpenCC s2t
over the de-zh-cn map + Taiwan post-fixes: 爲→為, 裏→裡, 着→著,
想象→想像, 泄露→洩露, 泄漏→洩漏, 祕→秘, 統計周→統計週, 鍾→鐘,
啓→啟, 衆→眾, 隻有→只有, 發佈→發布, 簡體中文→繁體中文) and
`apply_map.py` (exact-count assertions, longest-first, idempotent).
**162 map entries, 244 literal replacements.** All 162 NEW sides read
in full during review; variant-char sweep clean; SIMP_PROBE 0.
SIMP_PROBE set used (面 and 台 excluded as ambiguous — 面 exists in
Traditional; 台/臺灣 ambiguous). 里 kept in probe (Taiwan standard
裡; verified 0 occurrences).

## Build steps

Venv python (cairosvg lives only there):
`/home/hatch/workspace/weekly-git/tools/venv/bin/python`

1. Scratch build copy at `scratch-fanout-de-zh-tw-dec09/build/`
   (content*.py, bslib4.py, svglib.py, run.py, render.py,
   render_serial.py, verify.py, dump_reg.py, assets/ — copied from the
   de-zh-cn sibling). Repoint the COPY's `verify.py` BUILD line to the
   scratch build dir (the edition's `verify.py` keeps the edition
   path). Run `run.py` ONLY in the scratch copy, NEVER in the edition
   dir (an in-place run rewrites the shipped SVGs).
2. `run.py`: require 0 FLOW OVERFLOW / TOO WIDE, TOTAL 150, P8-keys
   flow end inside 2560. Final: P1-headline 1836, P1-quiz 2486,
   P2-feature 1358, P2-ex 2270, P3-main 1285, P3-ex 1954, P4-ex 2283,
   P5-ex 2220, P6-ex 2235, P7 col3 1395.5, P8-battery 1274, P8-keys 2327
   (identical to de-zh-cn).
3. `dump_reg.py` in the build copy → `scratch-…/registry.json`;
   compare vs `registry-core.json` (page/level/key identical 150/150;
   types differ legitimately by the translated labels; 84 notes
   translated).
4. `verify.py` in the build copy; require rc=0. Re-run in the edition
   dir after shipping to confirm the shipped copy verifies
   (SVGs byte-identical after the re-run).
5. Render under the shared lock
   (`/home/hatch/workspace/weekly-git/tools/render.lock.d/`): claim ONLY
   with a single `&&`-chained command + EXIT trap releasing only if this
   agent created the lock; 3-line owner.txt (`agent:`/`pid:`/`start:`);
   on mkdir failure sleep and re-check; NEVER touch another holder's
   lock; stale-lock removal only if owner.txt is >30 min old AND the
   owner PID is verified dead; foreground 5-second tight poll allowed
   when 2-minute polling repeatedly misses. Check free memory ≥500 MB
   first. `render_serial.py` per page + `pdf` merge, then
   `webpdf.py svg/ Die-Lucerna-VOL8-de-zh-tw.web.pdf` (first arg is the
   SVG directory, not the print PDF). Driver:
   `scratch-…/render_driver.sh` (all 8 cards). Lock claimed
   2026-12-09 22:43:19Z as `w51-fanout-de-zh-tw`, released cleanly
   22:44:05Z.
6. Gates (logs in scratch dir): `freeze.py baseline` (core re-render),
   `freeze.py diff` core-svg vs edition-svg, `p8.py extract` +
   `p8.py compare`, `occlusion_audit.py`, `pdftotext` print vs web (one
   explicit file each, stdout `-`).
7. Slim the web PDF personally with
   `tools/flate_to_jpeg.py --quality 80` (webpdf.py output is Flate raw
   pixels, not JPEG — de-ko lesson); see `SLIM-LOG.md`.
8. Export `.text.md` via
   `scratch-…/export_text_fanout_de_zh_tw.py` (writes
   `2026-w51-de-zh-tw.text.md` into the edition dir; cross-checks the
   registry vs core; item 150 intact).
9. Visual proofread round 1 on the rendered cards (all 8 + P8 keys at
   2×); see `proofread-round1.md`.
10. Copy final `svg/`, `cards/`, print PDF, slim web PDF into the
    edition dir. The edition `verify.py` BUILD points at the edition
    dir.

NEVER edit `.py` build sources with `muse.write`/`muse.edit` (they strip
bracketed text and flatten indentation); use exec Python replacements
only. NEVER pass a glob to `pdftotext`. NEVER render into /tmp (512MB
tmpfs) — all intermediates in scratch. Furniture was written by hand
following the en-zh-tw precedent — `tables.py furniture zh-tw` errors
("no established furniture column for native 'zh-tw'").

## Fixes made in this edition

First build was clean: `run.py` 0 overflow, `verify.py` rc=0,
all three gates green, no re-render needed. (The P2 RECHNEN fix
`dy = max(sy3 + sh + 26, 1545)` was inherited from the de-en donor,
whose shorter UND SIE box had required it; the zh-tw P2 flow ends
1358/2270 clear it.)

Fix round 2026-12-09 (independent proofread round 2, verdict NOT FINAL
— 3 issues; coordinator-verified; see FIX-LOG.md):

1. `content34.py:118` — P8 answer 40 note `紐倫堡和德累斯頓` →
   `紐倫堡和德勒斯登` (Taiwan usage for Dresden); re-exported
   `.text.md` line 1281, the only changed line.
2. `ABSTRACT.txt` — `薩克森-安哈爾特州` → `薩克森-安哈特邦`
   (Taiwan Judicial Yuan usage); KIT line 203 quote updated to match.
   ABSTRACT still single line, no ASCII double quotes, 303 B.
3. `svglib.py` (this edition's OWN copy only — shared tooling under
   `tools/` untouched): CJK font selection switched from SC to TC
   (`_sc_index` → `_tc_index`, TTC index 3; families `Noto Serif CJK
   TC` / `Noto Sans CJK TC`). Whole edition re-rendered (8 pages).
   Print PDF now embeds only `NotoSerifCJKtc` / `NotoSansCJKtc`
   (19 subsets, 0 SC); all 8 SVGs name TC families only (416 Sans TC
   + 63 Serif TC elements); 過/還/啟/別 spot-checked in Taiwan-standard
   shapes (two-dot 辶 in 過/還 visually confirmed on the cards).
   Flow numbers unchanged (TOTAL 150, P8-keys 2327, P7 col3 1395.5).

Fix-round scratch/logs:
`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-fix-de-zh-tw-dec09/`
(render lock claimed 2026-12-09 23:47:33Z as `w51-fix-de-zh-tw`,
released cleanly 23:48:20Z; memory 582–709 MB before each step, all
≥500 MB gate). Full re-render + all gates re-run green; new SHAs in
"Final files" above.

## Gates (final build, 2026-12-09)

- `run.py`: TOTAL 150, 0 FLOW OVERFLOW / TOO WIDE; P8-keys 2327.
- `verify.py`: rc=0 — TOTAL 150, numbering continuous, SVGs
  byte-identical after verify run, style audit clean, P7 verbatim 8/8
  at 2× each, all forbidden terms absent on all pages, Simplified-only
  probe chars `{}`, CJK present on all 8 pages, footer +
  `第N版／共8版` on all 8 pages, top band no overlap, P1 edition line
  width 649.6 < 1774, P5 bars 706.8/489.6/582, P6 bars 288.2/864.6,
  MUSTER label `MUSTER　範文（100詞）`, MUSTER 100 words, P8 min SVG
  font 13.0 → 9.75pt, registry freeze page/level/key OK 150/150.
- `verify.py` re-run in the edition dir after shipping: rc=0, same
  checks green.
- `freeze.py baseline` (core re-render): 8/8 SVGs byte-identical.
- `freeze.py diff` core vs edition: rc=0. Added CJK 1,793 chars total;
  added Latin 203 strings (identical totals to de-zh-cn), all
  adjudicated by `adjudicate_freeze.py` (v2: corpora derived from token
  multiset diff core→zh-cn + f-string middles + runtime-joined P8 keys
  text from both registries; rendered footer lines `Seite N von 8`
  allowed explicitly): 0 unmatched removed, 0 unmatched added, no
  Simplified chars.
- `p8.py extract`: 150/150 noted. `p8.py compare`: CLEAN, missing=[],
  extra_count=0, uncertain=[], keydiff=[].
- `occlusion_audit.py`: 0 flags (selftest OK — all 6 planted classes
  fired, clean controls silent).
- `pdftotext` print vs web (pre-slim): byte-identical, 45,941 bytes
  each, both modes.
- Web PDF slimming: 1,570,477 → 724,196 B (46.1%); 5/5 DCTDecode;
  pdftotext slim vs print byte-identical (both modes); render diff
  (web vs slim) worst 0.000332 ≤ 0.0005; see `SLIM-LOG.md`.
- Registry vs core: page/level/key identical 150/150.
- `.text.md` export: 48,125 bytes, 1502 lines, 150 exercises, registry
  match True, item 150 intact. CJK-stripped diff vs de-zh-cn text.md
  differs in only 2 header lines.
- Visual proofread round 1: 0 issues — see `proofread-round1.md`.

## Gates re-run (fix round, 2026-12-09 — all green)

- `run.py` (fix scratch build copy): TOTAL 150, 0 FLOW OVERFLOW /
  TOO WIDE; P8-keys 2327; flow ends identical to the first build.
- `verify.py` in the build copy: rc=0; in the edition dir after
  shipping: rc=0, SVGs byte-identical after the run, SIMP probe `{}`,
  registry freeze page/level/key OK 150/150, P8 floor 9.75pt.
- `freeze.py diff` core vs edition: rc=0. Added CJK 1,793 chars,
  added Latin 203 strings — identical totals to the first build;
  adjudicated (`adjudicate_freeze.py`, fix-scratch copy): 0 unmatched
  removed, 0 unmatched added, ADJUDICATED PASS. Freeze-diff JSON holds
  德勒斯登, no 德累斯頓; distinct added-CJK 393 (was 394: 累/頓 left
  with the fix, 登 was already present elsewhere).
- `p8.py compare`: CLEAN, 150/150 noted, missing=[], extra_count=0,
  uncertain=[], keydiff=[].
- `occlusion_audit.py`: selftest OK (all 6 planted classes fired,
  clean controls silent); edition 0 flags, core 0 flags, NEW vs core 0.
- `.text.md` re-export: 48,125 bytes, 1502 lines; diff vs pre-fix
  export is exactly line 1281 (德累斯頓 → 德勒斯登); numbering
  continuous 1–150; item 150 intact (`offene Aufgabe`, `自由評分`).
- Expanded sweep: Simplified-only scan (OpenCC STCharacters, 3,810
  Simplified-only chars) over `.text.md`, all 6 build sources and
  `ABSTRACT.txt`: **0** in rendered text (only code-comment hits:
  `bslib4.py:19` 數 and `svglib.py` comments 燈籠/重陽/自帶的 — not
  rendered). Mainland vocab/place-name sweep: 0 (德累斯頓/安哈爾特 0;
  no 视频/软件/网络/信息/质量/水平/激活/打印/鼠标/搜索/通过/屏幕/
  程序/概率; all place names in Taiwan forms; `聯邦州` only in the
  Bundesrat gloss `各聯邦州的議院`, a generic descriptive gloss
  already passed in round 2 — no change).
- Web PDF re-slim: 1,571,343 → 725,062 B (46.1%); 5/5 DCTDecode;
  pdftotext slim vs print byte-identical (both modes, 45,941 /
  101,556 B); render diff (web vs slim) worst 0.000261 ≤ 0.0005;
  P8 min span 9.75pt; see `SLIM-LOG.md`.
- TC fonts: print PDF embeds only `NotoSerifCJKtc`/`NotoSansCJKtc`
  (19 subsets, 0 SC); web PDF families TC only; all 8 SVGs name TC
  families only; SC-vs-TC reference renders differ for 過/還/啟/別
  (0.04–0.12 mean abs diff); card crops of 過 (P1 超過) and 還 (P3
  退還) show the Taiwan-standard two-dot 辶.

## Final files (SHA-256, lowercase)

- Print `Die-Lucerna-VOL8-de-zh-tw.pdf`: 8,561,859 B,
  `b45d6a6af2f970ef52dca40836b68892541290830138ba6e9f273bf8d4ce9b6f`
- Web `Die-Lucerna-VOL8-de-zh-tw.web.pdf` (slim): 725,062 B,
  `974194fd3c4a13a6ed2e3172a2435e9b02000354c1e8bd78e830e6a058982d51`
- `2026-w51-de-zh-tw.text.md`: 48,125 B,
  `e374571b88e140058bbc63834d15caf8e0d75a397e77face889561eb6340bfe0`
- `ABSTRACT.txt`: 303 B,
  `ee81f0bff600d585c357a681b368888a9a1b37e7a26cba0ec8d62ca6010770ab`

(Previous build: print 8,554,212 B `9327d1da…`, web slim 724,196 B
`e65b81e8…`, text 48,125 B `2a1234c3…`, ABSTRACT 306 B `67235264…` —
superseded by the 2026-12-09 fix round; see FIX-LOG.md.)

## TO-FILL (6, carried verbatim from the core)

Handball final + semi results, MD14 results, Darts-WM R1 results,
Bundesrat Pflege decision result, Sachsen-Anhalt vote result, real
reader letters. Nothing invented; no temperatures added.

## Notes

- Core has NO `.text.md` at core stage (fan-out generates it) — not a
  defect. No abstract section in `.text.md` (matches de-en and
  de-zh-cn); the abstract lives in `ABSTRACT.txt` + frontmatter at
  insert time.
- ABSTRACT.txt: `2026年12月14日至20日的話題：第四個降臨節與女子手球歐錦賽決賽、護理改革與薩克森-安哈特邦選舉、比特幣暴跌與Spotify年度回顧、飛鏢世錦賽與叢林營。德語週報VOL.8，A2–B2分級，150道以本週話題為素材的練習，繁體中文講解。` — converted from the de-zh-cn ABSTRACT with the same converter, then fix-round corrected 薩克森-安哈爾特州 → 薩克森-安哈特邦 (2026-12-09); single line, no ASCII double quotes.
- NO commit, NO push. Week 2026-w51 only; nothing under
  `production/2026-w50/`, `issues/`, `covers/`, `hidden_files/w50/`
  was touched. Core-de untouched (read-only; registry generated from a
  scratch copy).
- Render products (svg/cards/PDFs) are kept in this production dir as
  working state, same as the sibling W51 fan-outs; they are not
  committed (insert strips render products per the 2026-12-04 rule).
- The unslimmed (Flate) web PDF is kept only in scratch as backup
  (`scratch-fanout-de-zh-tw-dec09/web-orig-flate.pdf`).
- verify.py's forbidden list intentionally contains Simplified strings
  (e.g. `简体中文`, `选择题`) as forbidden terms — do not "fix" those.
