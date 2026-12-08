# WEEKLY-KIT — 2026-w51-ru-ja

Edition: Russian target × Japanese reader, VOL.8, week 14–20 December
2026. Slug `2026-w51-ru-ja`. No commit, no push (parent handles
insertion).

## Source

- Core: `/home/hatch/workspace/weekly-git/production/2026-w51/core-ru/`
  (FINAL, round 3, 0 issues — as copied at build start; see the
  palladium note below for the one post-copy core change). Core print
  PDF 17,000,656 B, sha256
  `3ef3447b5379cea97028ddfe198b5c5b70a9e4afd455f43abad437d32803891b`;
  core web PDF 2,454,802 B, sha256
  `b977da43c08aa451913af45ca410fa3764bb5e216f0aa6b618ca70a7d70f98b4`;
  core text 70,218 B, sha256
  `08dbef97501c39d05a6d8b14f840c55d897ec91e4cb5e7698b98ef04b9f54b25`.
  Lead: Russian Figure Skating Championships, Chelyabinsk 17–20 Dec.
- Reference: W50 ru-ja fan-out (same pair precedent for which strings
  are translated) and the W51 ru-es edition (KIT + `gates.py` +
  `apply_map.py` / `adjudicate_w51.py` templates).
- SOP: `hidden_files/w51/SOP-2026-w51.md`.
- Scratch (this build):
  `hidden_files/w51/scratch-fanout-ru-ja-dec07/` (apply_map.py,
  inventory.py/.txt, adjudicate_w51.py, d2_scan.py, d2_locate.py,
  render_lock.sh, build/ [translated sources + svg/ + cards/ + PDFs],
  run1/2/3.log, check-core*.log, freeze-baseline*.log,
  freeze-diff*.log/json, p8-extract/compare*.log, occlusion*.log,
  gates1/2.log, boxtitle*.log, spill*.log, render*.log, print*.txt,
  web*.txt, textmd.log).

## Build

- Copied the FINAL ru core sources (content12/34/56/7/8.py, bslib4.py,
  svglib.py, run.py, render.py, ru_textmd.py, check_core.py,
  dump_cjk.py, assets/) unchanged, then applied the Japanese
  explanation map with `apply_map.py` (AST span replacement for
  `.ex()` / `.match_set()` / `.gloss()` / `.bridge()` note args +
  literal replacements with verified counts): 391 AST replacements
  (68+93+101+48+81 — same count as ru-es), all literals matched, no
  unmapped notes after adding two missed notes (`Трусова — единственная`
  → `トルソワが唯一のロシア人選手`; `Маша — студентка` →
  `マーシャは大学生`). Changed lines vs core: content12 101 /
  content34 126 / content56 144 / content7 80 / content8 100 /
  bslib4 14 / run.py 2 / render.py 4 / svglib.py 0 (byte-identical to
  core — no D2/D3 port; see Gates). TO-FILL counts identical per file
  (content12 2, content34 7, content56 1, content7 0, content8 0).
  Only the explanation layer changed (verified by freeze diff
  adjudication, see Gates).
- run.py (in scratch build copy — never in the edition dir): rc=0,
  0 FLOW OVERFLOW / 0 HEAD TOO WIDE, TOTAL 150, model essay 86 words.
  By level A2 41 / B1 84 / B2 25 (matches core). By page
  10/18/18/18/18/18/12/38. By type: 空所補充 54 / 選択 55 /
  組み合わせ 5 groups (20 items) / 文を作る 12 / 書き換え 4 /
  言い換え 4 / 作文 1. Flow ends: P1-headline col 2/2 y=1539;
  P1-snow y=2161; P1-quiz y=2521; P2-feature col 2/2 y=615; P2-ex
  y=2290; P3-feature col 2/2 y=501 (core 538); P3-ex y=1883;
  P4-main col 2/2 y=859; P4-ex y=1990; P5-feature col 1/2 y=1405
  (core 1434); P5-ex col 2/3 y=2594 (bottom 2580 — cursor overshoot,
  see Notes); P6-main col 2/2 y=358 (post cascade fix — the longer
  palladium sentence repacks the P6 main article across columns;
  pre-fix it was col 1/2 y=1153 vs core col 2/2 y=387; still inside
  bottom 1180, fixed calendar at dy=1300 unaffected);
  P6-ex y=2248; P7-a2 y=1157 / b1 y=1154 / b2 y=1124; P8-ex y=929;
  P8-keys col 3/3 y=2174.89 (flow cursor — NOT the acceptance measure);
  P8 Morozko ends 2516.49 (image IS drawn in this edition — keys end
  earlier, same conditional code/asset as core).
- Render (under the render lock, in the scratch build copy; render 1
  lock 18:29:15Z, render 2 lock ~18:47Z after waiting through ru-it /
  zh-tw holders, both released cleanly; memory 1885 MB / 1100 MB ≥
  500 MB gate): 8 cards (1950×2700 PNG) + `Lucerna-VOL8-ru-ja.pdf`
  (print) + `Lucerna-VOL8-ru-ja-web.pdf` (via `tools/webpdf.py`, real
  text layer). Render lock procedure: `render_lock.sh` (mkdir-atomic
  acquire, 5 s foreground tight poll, trap-based release, nohup
  detached + log polling); never touched another agent's lock.
- Print PDF: `Lucerna-VOL8-ru-ja.pdf` — 25,029,896 B, sha256
  `eb588dfe986dc688a490d3cf3b89460f0412292c4b4c07f07f2acd3335ee9091`
  (~25 MB matches the W50 ru-ja precedent 25.8 MB — full CJK fonts
  embedded by CairoSVG). Re-rendered 2026-12-08 06:29 UTC for the
  palladium cascade fix (was 25,029,868 B,
  `bb14bdfc4c0d615bade0a359d748bcf117d9aeeeb891c9c3f66426356a7edbaa`).
- Web PDF: `Lucerna-VOL8-ru-ja-web.pdf` — 3,069,379 B, sha256
  `bebd368bcee623f8da3fee9e92822c18de0117fdffc5fd0863d74e53e623405e`
  (59,907 text bytes). Re-rendered 2026-12-08 06:30 UTC for the
  palladium cascade fix (was 3,069,337 B,
  `1c539b3ec2f26ca6119b331eb73b2eda940bd61fa8cf927be0171c3bfe453b25`,
  59,857 text bytes).
- Text export: `2026-w51-ru-ja.text.md`, 65,102 B, sha256
  `a8fa890d1ba02cb780df41664625068eeb3b7e36b6e900a36057ed08f505c1ca`
  (150 exercises, 288 blocks; exported from the build sources, not from
  the PDF; ex. 71 key `трилогия` unchanged; TO-FILL 10 occurrences).
  Re-exported 2026-12-08 for the palladium cascade fix (was 65,054 B,
  `bae213e6a311a020b75702a271b4a073522560359ede175777e4b9f203f8201b`);
  diff vs the pre-fix export is exactly line 469, the palladium
  sentence only.
- ABSTRACT.txt: Japanese, one line, practice framing, no ASCII double
  quotes (543 B, sha256
  `e2262f3ccc740b29571c7df65e677af81f5c29bf250af1de1bdebd141114ea63`).

## §5 — Edition SVG hashes (freeze baseline, final render)

- p1-pervaya `b742bb116800fd09`
- p2-zhizn `585b90e1c55914e6`
- p3-kultura `5ea444d668acde40`
- p4-sport `c32b873b8f67b21e`
- p5-molodezh `676a6c6940b1d029`
- p6-razbor `a84eaadc56283036` (post cascade fix; was
  `95a6becfc22f696f`)
- p7-yazyk `a2dcb437cc32a14e`
- p8-test `cc11fd2dc18f7f29`

## Gates (final render, 2026-12-07)

- run.py: rc=0, TOTAL 150 (see Build).
- freeze.py baseline: 8/8 SVGs byte-identical (reproduction from the
  edition sources).
- freeze.py diff core vs edition, adjudicated with
  `adjudicate_w51.py` (mechanical rules from the translation map):
  **PASS** — bad_removed=0, bad_added=0, a4_only=0. Re-run
  2026-12-08 after the palladium cascade fix: the two P6 palladium
  re-wrap fragments from the pre-fix diff (added `Nature
  Communications.` and `Работа`) are gone, as expected — the edition
  now matches the fixed core on that sentence. Added CJK is the
  Japanese explanation layer (U+3000 ×24); added Latin 66, all
  Japanese explanation layer or P8 key lines. (Pre-fix diff:
  bad_removed=0, bad_added=0, a4_only=2 — both P6 palladium re-wrap
  fragments, listed for review; see Known core change below.)
- p8.py extract: 150/150 noted; compare vs core **CLEAN**,
  missing=[] extra=[] uncertain=[] keydiff=[] (`--total 150` flag
  required; without it the tool exits rc=2 — tool quirk, not a gate
  failure).
- occlusion_audit.py: 0 flags (selftest OK, all 6 classes fired on
  planted flags).
- gates.py (edition checks, adapted from ru-es): 17/17 PASS, rc=0
  (footer+page 8/8, TO-FILL == 10, P1 top-strip gap 354.9px, 0
  same-baseline collisions, 0 page-frame crossings, min margins
  L/R/T/B 47.0/7.7/35.0/33.0, P6 chart labels 0% coverage, gloss items
  21, P7 quotes 8 all ×2 with page tags + notes, readers-corner
  disclosure, images+credits 3/3, P7 quotes clear of preview box (max
  baseline 2372.67), headline 42 chars ≤ 56).
- check_core.py: GOLDEN 8, BAD 0, gloss fails 0, same-baseline
  collisions 0. Orphan line-starts 15 — all `」`-initial wraps on P7
  clinic notes + P8 key notes; same class as W50 ru-ja (shipped with
  14), observed not fixed.
- `checks.py` in the task's gate list = this edition's `gates.py`
  (no separate checks.py exists in tools/ or the sibling editions).
- pdftotext print vs web: byte-identical (59,907 B each, raw mode;
  107,989 B each with `-layout`). Re-verified 2026-12-08 after the
  cascade fix (was 59,857 B each).
- Slim print PDF (gate artifact only, in scratch — the deliverable
  print PDF stays the full CairoSVG render per SOP): JPEG passthrough
  (A4 × 150 PPI, q80) + font dedup on a copy of the rebuilt print PDF
  → 856,845 B (< 1 MB); pdftotext byte-identical to the print PDF.
  (JPEG passthrough alone: 6,049,441 B; fonts dominate until dedup.)
- P8 min font: 9.75pt (both PDFs, PyMuPDF spans; matches core).
- P8 keys LAST BASELINE y=2557.45 on the rendered P8 card
  (key 82, `82. «Чебурашка 3» выходит 1 января. — 主語＋動詞＋時`,
  col 2, 13pt) — NOT the flow cursor 2174.89; lowest key ink row 2560
  (pixel probe), footer ink from 2609, 49px clear; inside the 2560
  guide. Core last key baseline 2546.33; ru-es measured 2547.28.
- dump_cjk.py: Japanese explanation strings + U+3000 separators
  (expected for a ja edition).
- boxtitle_check.py (supplementary, not a task gate): 2 flags, IDENTICAL
  in the core — P1 `[BODY] 2026 ` +16.7px OBSERVE, P5 `[TITLE] КТО`
  +40.3px DEFECT; inherited core geometry, observed not fixed (the КТО
  flag is a tool artifact: the matcher first-matches the duplicate `КТО`
  run at x=1735.0 / -78.0px while the overflowing one is the second run
  at x=1853.3 / +40.3px in both core and edition — rect and runs
  byte-identical; ru-es got the identical flag).
- spill_sweep.py (supplementary): 0 SPILL, 203 OBSERVE (false
  positives — adjacent-section text, e.g. section heads below boxes;
  was 205 pre-fix — the P6 re-wrap changed two adjacency candidates).

## Known core change — palladium date (APPLIED at cascade, 2026-12-08)

- The core source changed AFTER this edition's copy was taken:
  `core-ru/content56.py:130` was `Работа вышла 2 декабря в журнале
  Nature Communications.` (journal date wrong: 2 Dec was the Skoltech
  news day; the paper was published 11 Sep 2026, Nature Communications
  “Published: 11 September 2026”). A core fix agent corrected it at
  18:37:49Z on 2026-12-07 to `О работе сообщили 2 декабря: она вышла
  в журнале Nature Communications 11 сентября.` and re-rendered
  `core-ru/svg/p6-razbor.svg` at 18:39:52Z (its hash is now
  `b301ff2b5848bab6`, no longer the core KIT's `15007ae7653fbdcb` — the
  core KIT/PDFs were not re-rendered yet; that is the fix agent's
  business). The coordinator decided (run-log 2026-12-07 18:51 UTC)
  that in-progress builds are NOT stopped and the patch comes at
  cascade time, so this edition kept the pre-fix sentence through
  round 1.
- **Cascade fix applied 2026-12-08 06:29–06:32 UTC** (see FIX-LOG.md,
  Fix 3): the one-sentence patch to `content56.py:130`, P6 re-rendered
  only, all gates re-run green. New `p6-razbor.svg` hash
  `a84eaadc56283036`. The freeze diff vs the current core SVG is back
  to the pre-change shape (adjudication PASS, a4_only=0 — the two
  palladium re-wrap fragments are gone). Round-1 FINAL predates this
  fix: a FRESH full independent proofread (round 2) is required before
  this edition can be called FINAL again.

## Translation decisions

Translated into Japanese (W50 pair precedent): explanation layer only —
types (Дополните→空所補充, Выберите→選択, Сопоставьте→組み合わせ,
Составьте→文を作る, Перепишите→書き換え, Перефразируйте→言い換え,
Сочинение→作文), instr values (Вставьте→空所補充, Соедините даты→
日付を結ぶ, Соедините пары→結ぶ, Составьте→文を作る, Перепишите→
書き換え, Перефразируйте→言い換え, Сочинение→作文), gloss/bridge
strings (headword kept Russian + Japanese gloss, `·` separated, no
dash), ex notes (verb pairs `→`, word glosses `＝`, grammar notes
translated, dates in Japanese, proper names kept Russian), match-set
notes (label translated, dash dropped, W51 en-ja precedent:
`12月11日 b`, `ローザ・フートル d`, `VDNKh c`, `くるみ割り人形 b`),
navigation heads, furniture (footer
`Lucerna　ロシア語週刊 VOL.8　本文はロシア語　解説は日本語`, page line
`{n}ページ（全{total}ページ）`, gloss prefix `解説 — `, EX_NOTE
`答えは8ページ　レベルは混ざることがあります。問題番号で探してください`,
P8 title `ОТВЕТЫ — ページごと：問題番号で探してください` + right note
`各問題に短い説明つき　✓＝作文`, quiz note
`1ページを読んで正しい答えを選びなさい　答えは8ページ`, masthead
badge line at y=614
`本文はロシア語　解説は日本語 — 日本の読者のためのロシア語週刊`),
P7 clinic 3rd strings, quote notes, word etymology, letters
disclosure (`本物の手紙は届きませんでした。ここは編集部の例です。
約束はVOL.9に持ち越します。`), P8 title/note, essay bridge/note,
P6 chart note (Russian kept + Japanese appended).
`NOTE_RIGHT = RIGHT - 10` added to bslib4.py. KEEP_NOTES (proper names
kept Russian): `«Мельница»`, `Григоровича`, `Мацуев`, `Вильнёва`,
`Челябинск`.

Kept Russian (byte-identical to the core copy): all article text,
headlines, captions + credits, box titles, section titles (target-
language newspaper furniture, W50 ru-ja precedent), P7 language-column
paras, quote strings, letters lt1/lt2, model essay, TO-FILL bodies,
P8 keys (Russian key parts), `Страница N` page tags in quotes.
`render.py` print PDF renamed to `Lucerna-VOL8-ru-ja.pdf`.

## Notes (cursor vs ink — read before misreading the logs)

- P5-ex flow cursor y=2594 vs bottom 2580 looks over, but the last ink
  baseline is y=2557.22 (ex. 82 `→ ___`), last ink row 2561, footer
  ink from 2609 — ~48px clear. The 2594 cursor is para-gap
  bookkeeping overshoot, not ink (confirmed on the rendered card +
  pixel probe).
- P8-keys flow cursor 2174.89 is likewise NOT the last baseline; the
  real last key baseline is 2557.45 (see Gates).
- P6-main ends col 2/2 y=358 (post cascade fix; pre-fix col 1/2
  y=1153) — column-break repacking from the longer palladium
  sentence, no visual defect (P6 card viewed 2026-12-08).
- Min right margin 7.7px (gates check): worst element is the P5 `КТО`
  run ending x=1902.3 — the inherited box-title overhang above;
  next is P1 `.` at 1891.8. Inside the page (edge 1950).
- D2/D3 junctions (measured on the rendered print PDF with PyMuPDF
  char bboxes + card-crop pixel probes, `d2_scan.py` /
  `d2_locate.py`): 31 cross-script letter junctions; 28 have gaps
  ≥2.33pt (3.11px). Of the 3 at 0.00pt char-bbox gap: `И`→`（` (P7
  title) 20px ink gap; `h`→`の` (P8 key 131, VDNKh) 3px core-ink gap
  — both clean. `は`→`V` (P7 disclosure, `約束はVOL.9に`) 0px ink gap
  at every threshold — but no space in the source, not in the D2/D3
  class (both fixes apply only to runs ending with a space), and the
  shipped W50 ru-ja has the identical junction (`約束はVOL.8に`, also
  0px): standard Japanese typesetting, glyphs legible and
  non-overlapping. Observed, not a defect; no svglib port.
  Cross-script spaces: 5,264, min width 2.26pt (3.02px), 0 collapsed
  — no lost spaces (was 5,259 pre-fix; +5 is exactly the five extra
  spaces in the longer palladium sentence). P8 `＝`: 19 spaces before
  `＝`, widths 2.32–2.44pt, none collapsed — the zh-tw-ja lesson (space
  before `=` collapsed to 0px) does not reproduce here.
- P8 Morozko: the image IS drawn in this edition (keys end earlier);
  caption in Russian, same as W50 ru-ja.

## TO-FILL ×10 (carried over verbatim, none filled)

- Grand Prix Final results (P1 lead).
- Moscow weather 14–20 Dec (P1 weather box).
- «Щелкунчик» Navka show reviews/box office, first week (P3).
- First Channel Cup results/scores (P4 table ×3 + closing para).
- KHL derby «Динамо» — «Спартак» result (P4 closing para).
- «Ёлки 13» box office, first week (P5).

## Standing rules honoured

- F-MAIL: no real letters; the editor's examples + disclosure are
  printed, in Japanese framing; no reader letter invented.
- P2 weather TO-FILL carried over verbatim, boxed, unfilled — never
  invent temperatures or results.
- Weekday/date pairings re-checked with `date -d` after translating
  (Asia/Tokyo + Europe/Moscow): 14 Dec Mon, 17 Dec Thu, 30 Dec Wed,
  11 Jan 2027 Mon, 10–13 Dec Thu/Fri/Sat/Sun — all match.
- No commit, no push (parent handles insertion).

## Proofread record

- Self-proofread round 1: `proofread-round1.md` in this directory.
  Full read of the .text.md (879 lines) + visual check of all 8 cards.
  **Verdict: FINAL — 0 issues.** (Known error excluded: the P6
  palladium date — already fixed in the core source, patch at cascade;
  see Known core change above. Per the ru-de precedent, a pre-known,
  pre-decided item is listed, not counted.)
- **Cascade fix (Fix 3, 2026-12-08) INVALIDATES the round-1 FINAL:**
  the fix postdates it. Builder self-check for the fix:
  `proofread-fix-palladium-builder-selfcheck.md` (builder self-check
  only — NOT FINAL, NOT independent). A FRESH full independent
  proofread (round 2) is required before this edition can be called
  FINAL again; the coordinator dispatches it separately.
- Fixes: see `FIX-LOG.md` (3 fixes — P1 bridge gloss, P2 word-card
  spill, P6 palladium date).
- Independent proofread: round 1 FINAL (predates the cascade fix —
  superseded); round 2 pending (this edition is ready for it).
