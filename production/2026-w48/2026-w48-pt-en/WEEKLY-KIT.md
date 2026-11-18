# WEEKLY-KIT — A Lucerna VOL.5 · PT fan-out, reader EN · 2026-W48

Edition: `2026-w48-pt-en` (target pt, reader native en).
Issue week: Mon 2026-11-23 – Sun 2026-11-29. VOL.5.
Core: `production/2026-w48/core-pt/` (formally final; independent
proofread round 2 concluded one full round with zero problems).
Target-language text, numbers, facts and answer keys are FROZEN from
the core — only the explanation layer is rewritten in English.
Build: `hidden_files/w48/scratch-fanout-pt/` (transform.py +
tables_en.py + furniture.py + make_gates.py, W47 PT fan-out machinery).

## Deliverables (fix round 2 re-rendered 2026-11-17 ~09:38 UTC — see §9 fix round 2)

- Print PDF: `A-Lucerna-VOL5.pdf`, 13,538,996 bytes, 8 pages,
  sha256 `bdfe5f8ca49d5dd51e1a06d9da2e7e86a4568edf479bf975af9fb2731c4393d7`.
- Web PDF: `2026-w48-pt-en.web.pdf`, 1,118,126 bytes, 8 pages,
  45,148 text bytes, sha256 `ded30cfef463e354c7aae318c9da02d72e78ca7fa94d98f012ced9ad58b775fa`.
- Text: `2026-w48-pt-en.text.md`, 36,699 bytes, 536 lines,
  sha256 `cc54d9708885373b222779a22845c9512fe27782ccd425196f872e78e3ab2d9d`
  (unchanged by fix round 2 — the two D sentences are not in text.md).
- Cards: `cards/` p1–p8 PNG, 1950×2700.
- ABSTRACT.txt: English one-liner, no ASCII double quotes.
- SUPERSEDED fix round 2026-11-17 ~05:57 UTC: print 13,538,989 bytes
  sha256 `d6f57acaa7ff361ce6d04b1e6cb2b5ca1186c5df0c4e5930798f191e47313bee`
  (the KIT previously recorded this hash as `d6d57a…` — a one-character
  transcription error, corrected here; the file itself was always the
  fix-round build); web 1,118,120 bytes sha256
  `4ff133ba5274e270816cd97e97e713226f3fc160811105c0e9c1d2a7fff9793e`;
  text.md 36,699 bytes sha256 `cc54d9708885373b222779a22845c9512fe27782ccd425196f872e78e3ab2d9d`.
- Cards: `cards/` p1–p8 PNG, 1950×2700.
- ABSTRACT.txt: English one-liner, no ASCII double quotes.
- SUPERSEDED 2026-11-16 build (pre-fix): print 13,538,995 bytes
  sha256 `0f3b80e0723c0a87e84f8ad765625ed62a5256af75eae6a10b2f13cf04ec7eb1`;
  web 1,118,134 bytes sha256 `0360828c6555cc0870ca92b693143cc67fa95069229a747aecb527963db2ddea`;
  text.md 36,700 bytes sha256 `3086351c745602ecdc8cd11e9f38528b48f16478956df42c497b70aa7a2c3a58`.
- SUPERSEDED first build (box titles fixed since): print 13,538,998
  bytes sha256 `06dce7fd988e8836611b06e648ac56e677f537c985a5a1f99c5b670a89b50ec8`;
  web 1,118,142 bytes sha256 `27d5690374bcf3cabd97e02db0ff0c3c91e55cfd3f62e754a0a05de8291aab8b`.
  The text.md is unchanged by the title fixes (box titles are not in
  text.md).

## Gate records (fix round 2 re-measured 2026-11-17; fix round records below)

- `run.py`: exit 0, TOTAL 150, 0 FLOW OVERFLOW, 0 HEAD TOO WIDE
  (head_check.py PASS, 0 defects).
- `gates.py`: **16/16 PASS** (16 `[PASS]` lines), FAILURES: none
  (P7-quote gate: all 8 quotes count 2×).
- `boxtitle_check.py`: **0 DEFECT, 0 OBSERVE** (26 titles, 260 body lines).
- `occlusion_audit.py`: selftest OK (6 planted classes fired, clean
  controls silent), **0 flags**.
- `p8.py extract --total 150`: noted set = **150 of 150**.
  `p8.py compare` vs core: **CLEAN**, missing=[] extra=0,
  keydiff=[137, 138] (expected — the E translation answers).
- `freeze.py baseline`: **8/8 SVGs byte-identical**; direct sha256
  re-run check also 8/8 stable.
- `text.md`: NOT re-exported in fix round 2 — the two D sentences do not
  occur in text.md (it lists only the Portuguese stems + key letters);
  text SHA unchanged `cc54d9708885…`. No textmd.py run, no "(" spacing
  change taken in.
- `check_final.py`: pages print=8 web=8, words print=8501 web=8501,
  **multiset-diff 0**; P8 answer-region min size **9.75pt**
  (180 spans, 1,524 words) — meets the ≥ 9.75pt floor.
- `pdftotext`: raw print/web 45,148 bytes each; `-layout` 104,136 bytes
  each, **diff 0 lines**.
- P8 key lines verified in print + web PDF text layers (p. 8): "84. B —
  The official answer key came out on the 3rd working day" 1× each,
  "115. B — The official answer key came out on Wednesday 18 November"
  1× each; old "comes out on the 3rd working day" 0×; old "115. B …
  comes out" 0×. The remaining 2× "comes out on Wednesday 18 November"
  are Q8.B/Q65.B key lines — legal present tense (their stems are
  present-tense "sai"), not D items. P7 gold quote 2 still past tense
  ("came out on Wednesday the 18th") 1× in print + web p. 7.
- Render (fix round 2): lock acquired 09:36:32 UTC (551 MB available at
  grab, ≥500 MB gate); render.py rc 0 at 09:37, webpdf.py rc 0 at 09:38;
  lock released immediately after webpdf (rm owner.txt, then rmdir —
  verified: lock dir gone). Wait history: three 5 s-poll windows
  (~30 min total; lock cycled core-zh-tw-fix2 → fanout-es-fix →
  fix-fanout-zh-tw-it-ja → fanout-es-fix → proof-fanout-zh-cn-r3,
  with memory below the 500 MB gate for long stretches during the
  proof agent's x9 freeze baseline). One webpdf misfire in the first
  render call (relative path `../../tools/webpdf.py` from the edition
  dir — no such file); re-ran with the absolute tools path, rc 0.
- Visual inspection of all 8 cards (fix-round-2 render, 2026-11-17
  ~09:39 UTC): contact sheet + P7 lower-half crop — no overflow, no
  collision, no missing image; P7 gold quote 2 reads "The official
  answer key came out on Wednesday the 18th. (Página 1)", readers'
  corner box complete with disclosure, preview bar clear of the
  quotes, footer "Page 7 of 8".

### Fix round records (2026-11-17 ~05:57 UTC, superseded)

- `run.py`: exit 0, TOTAL 150, 0 FLOW OVERFLOW, 0 HEAD TOO WIDE
  (head_check.py PASS, 0 defects).
- `gates.py`: **16/16 PASS** (16 `[PASS]` lines), FAILURES: none
  (P7-quote gate: all 8 quotes count 2×).
- `boxtitle_check.py`: **0 DEFECT, 0 OBSERVE** (26 titles, 260 body lines).
- `occlusion_audit.py`: selftest OK (6 planted classes fired, clean
  controls silent), **0 flags**.
- `p8.py extract --total 150`: noted set = **150 of 150**.
  `p8.py compare` vs core: **CLEAN**, missing=[] extra=0,
  keydiff=[137, 138] (expected — the E translation answers).
- `freeze.py baseline`: **8/8 SVGs byte-identical**; direct sha256
  re-run check also 8/8 stable.
- `textmd.py` re-export: see §9 fix round (text.md diff vs pre-fix = the
  1 D-item line only; the shared exporter's parallel pt-es spacing fix was
  NOT taken in — see FIX-LOG §4).
- `check_final.py`: pages print=8 web=8, words print=8501 web=8501,
  **multiset-diff 0**; P8 answer-region min size **9.75pt**
  (180 spans, 1,524 words) — meets the ≥ 9.75pt floor.
- `pdftotext`: raw print/web 45,150 bytes each; `-layout` 104,138 bytes
  each, **diff 0 lines**.
- Render: lock acquired 05:56:12 UTC (965 MB available at grab, ≥500 MB
  gate); render.py rc 0, webpdf rc 0; lock released immediately after
  webpdf (rm owner.txt, then rmdir — verified: lock dir gone).
  Wait history: ~20 min first wait (lock cycled zh-cn-keyfix → fix-en-it
  → fanout-zh-cn-keyfix2), then a race at 05:26:35Z (see FIX-LOG §5 for
  the owner.txt incident + 24-min orphaned-lock wait), then a second
  4-min wait (zh-tw-fanout-builder → fix-en-nl).
- Visual inspection of all 8 cards (fix-round render, 2026-11-17 ~05:59
  UTC): contact sheet + P7 lower-half crop — no overflow, no collision,
  no missing image; P7 gold quote 2 reads "The official answer key came
  out on Wednesday the 18th. (Página 1)", readers' corner box complete
  with disclosure, preview bar clear of the quotes, footer "Page 7 of 8".

### 2026-11-16 records (pre-fix build, superseded)

- `transform.py`: CJK 0 in all build sources.
- `run.py`: exit 0, TOTAL 150, 0 FLOW OVERFLOW, 0 HEAD TOO WIDE
  (head_check.py PASS, 0 defects).
- `gates.py`: **16/16 PASS**, FAILURES: none.
- `boxtitle_check.py` (standing gate): **0 DEFECT, 0 OBSERVE**
  (26 titles, 260 body lines).
- `occlusion_audit.py`: selftest OK, **0 flags**.
- `p8.py extract --total 150`: noted set = **150 of 150**.
  `p8.py compare` vs core: **CLEAN**, missing=[] extra=0,
  keydiff=[137, 138] — the E translation answers, verified:
  137 "Friday 27 November is Black Friday. — See the page 1 headline";
  138 "Brazil lost 2–3 to Japan. — perder para = to lose to".
- `freeze.py baseline`: **8/8 SVGs byte-identical**; core integrity OK.
- `textmd.py`: 536 lines, remaining CJK 0, changed 51 of 536,
  question numbers 1–150 present, missing [].
- `check_final.py`: pages print=8 web=8, words print=8501 web=8501,
  **multiset-diff 0**; P8 answer-region min size **9.75pt**
  (180 spans, 1,524 words) — meets the ≥ 9.75pt floor.
- §1.1 scan: paper #fbfaf6 ×8 (1 per page); gold/brick-red/
  near-black 0; "double" 0; badge colours all three present
  (A2 #5c6e30 ×45 / B1 #46581f ×500 / B2 #37402f ×37); VOL.5 ×9,
  VOL.4 ×2 (both inside the P7 disclosure, allowed); fullwidth-space
  U+3000 ×122. The 3 CJK chars in the SVGs are the moth logo's
  `<title>Lucerna 三色蛾</title>` metadata on P1 — inherited from the
  core (core P1 has the identical title), not rendered text.
- SVG-text scan: CJK 0, no US-order dates, no colon-no-space,
  no double spaces, no English residue.
- Render: lock acquired on try 17 of the restarted wait round
  (23:11:06 UTC, **1,060 MB available** — new ≥500 MB gate,
  coordinator rule 2026-11-16 22:21 UTC); render.py rc 0 at 23:11:35;
  lock released 23:11:35 immediately after render via the new
  two-step release (rm owner.txt, then rmdir — verified: lock dir
  gone). webpdf rc 0 at 23:11:53. (Earlier wait rounds: the first
  wait script ran under the old 1.2 GB gate and was killed by
  SIGTERM twice; restarted 22:26 with the 500 MB gate + 2-min poll,
  then restarted again 22:39 with the owner.txt release fix.)
- Visual inspection of all 8 cards (re-rendered pages, 2026-11-16
  ~23:15 UTC): no overflow, no collision, no missing image, no CJK
  residue. P1 numbers-box title "In numbers" inside its cream box;
  POUCAS "In brief" fits; P7 "Common mistakes" fits; P7 quotes all
  clear of the preview box; P2 day-box labels clear of the Atenção
  note. SVG hashes vs the first build: only p1 + p7 changed (the
  title fixes); p2–p6 + p8 byte-identical.
- 150 keys checked one by one from the P8 SVG
  (`scratch-fanout-pt/en/` — first build; P8 byte-identical after
  the rebuild); full `.text.md` read (536 lines) — zero problems.

## §9 — Build fixes (all layout-driven, meaning-preserving)

### Fix round 2 2026-11-17 (independent proofread round 2, PROOF-REPORT.md D1+D2)
- **D1 (Q84.B tense):** `content56.py:202` + tables OVR
  `官方答案在第 3 个工作日公布`: "The official answer key comes out
  on the 3rd working day" → "**came out** on the 3rd working day"
  (the Portuguese stem is past tense "saiu").
- **D2 (Q115.B tense):** `content8.py:20` + tables OVR
  `官方答案 11 月 18 日周三公布`: "The official answer key comes out
  on Wednesday 18 November" → "**came out** on Wednesday 18 November"
  (same sentence as P7 gold quote 2, already past tense — P8 must match).
  Both edits applied to the edition tables file and the scratch
  tables file. text.md untouched (neither sentence occurs in it).
  NOT changed (ruled legal): Q2/Q8/Q65 (stems themselves present-tense
  "sai"), the 2027-01-18 items, and the "(" no-space artifact (13 places,
  deferred to a post-family unified re-export; textmd.py not touched).
  Gates re-run after the fix: run.py TOTAL 150 / 0 warnings, gates.py
  16/16, freeze 8/8, p8 150/150 + compare CLEAN keydiff=[137, 138],
  occlusion 0 flags, boxtitle 0 DEFECT, check_final 8/8 +
  multiset-diff 0 + P8 min 9.75pt, pdftotext print/web identical.
  Work log: `hidden_files/w48/scratch-fanout-pt-fix2/FIX-LOG.md`.

### Fix round 2026-11-17 (independent proofread, PROOF-REPORT.md D1)
- **D1 (P7 gold quote 2 tense):** `content7.py:121` + tables OVR
  `官方答案周三 18 日公布。`: "The official answer key comes out on
  Wednesday the 18th." → "**came out** on Wednesday the 18th."
  (past tense — the gabarito was published Wed 18 Nov; clinic row and
  quote 3 in the same table are already past tense). text.md line 437
  same change (1 line; `.(Página 1)` no-space artifact preserved —
  out of scope, pt-es agent's item). Gates re-run after the fix:
  run.py TOTAL 150 / 0 warnings, gates.py 16/16 (quotes still 2×),
  freeze 8/8, p8 150/150 + compare CLEAN keydiff=[137, 138],
  occlusion 0 flags, check_final 8/8 + multiset-diff 0 + P8 min 9.75pt,
  pdftotext print/web identical. Work log:
  `hidden_files/w48/scratch-fanout-pt-fix/FIX-LOG.md`.

Shared mechanism (transform.py, carries to the other 9 languages):
- Step 5b head-fit: any `f.head` whose advance exceeds CW steps
  down by 2 until it fits (floor 20).
- Step 5c box-title fit: numbers box takes the per-language proven
  `tsize` from furniture.py (W47 values; en 19); every other
  `f.box` title steps `tsize` down from 23 until its advance fits
  the box (CW − 18); the three `p.text` section titles (NESTA
  EDIÇÃO / EM POUCAS PALAVRAS / ERROS COMUNS) step down until the
  advance fits with a 12-unit margin (W47 precedents).
- Fullwidth-colon spacing: `：` → `': '` in the shared Latin
  punctuation map (verified 0 occurrences of `:` followed directly
  by a letter, clock times excepted).
- UK-order dates: the W47 key "Black Friday is on November 27"
  overridden via NEW_OVR → "Black Friday is on 27 November"
  (30 UK-order date strings, 0 US-order after fix).

English tables (gen_tables_en.py → tables_en.py, SEG 274 / OVR 148):
- Numbers box: long gloss reverted to the W47 short gloss —
  "The week in numbers" → "In numbers" (the long gloss spilled
  +175.5px past the cream box; boxtitle DEFECT).
- POUCAS "In brief" size 24→22; P7 "Common mistakes" size 23→20
  (W47 used 21 — 1pt safer).

Resulting title sizes (all verified in the render): numbers box
tsize=19; POUCAS "In brief" 22pt; P7 "Common mistakes" 20pt.

## Accepted findings (not defects)

- Option flow wrapping is not a defect (whole-week ruling).
- No first-character drop cap is not a defect (whole-week ruling).
- P8 question font follows the core value, do not "align" it
  (whole-week ruling).
- Text.md §P7 header "A2 · A black friday" (lowercase) is verbatim
  from the core text.md — not a defect.
- P6 head gloss joins follow the core's text.md format.

## Reproduction

```sh
cd ~/workspace/weekly-git/production/2026-w48/2026-w48-pt-en
~/workspace/weekly-git/tools/venv/bin/python transform.py "$PWD" en
~/workspace/weekly-git/tools/venv/bin/python make_gates.py "$PWD" en
~/workspace/weekly-git/tools/venv/bin/python run.py          # TOTAL 150
~/workspace/weekly-git/tools/venv/bin/python gates.py         # expect 16/16
~/workspace/weekly-git/tools/venv/bin/python ~/workspace/weekly-git/tools/head_check.py <run.log>
cd ~/workspace/weekly-git && tools/venv/bin/python tools/boxtitle_check.py production/2026-w48/2026-w48-pt-en
tools/venv/bin/python tools/p8.py extract --p8 production/2026-w48/2026-w48-pt-en/svg/p8-avaliacao.svg --total 150
tools/venv/bin/python tools/p8.py compare --core-p8 production/2026-w48/core-pt/svg/p8-avaliacao.svg --edition-p8 production/2026-w48/2026-w48-pt-en/svg/p8-avaliacao.svg --total 150
tools/venv/bin/python tools/occlusion_audit.py production/2026-w48/2026-w48-pt-en/svg
tools/venv/bin/python tools/freeze.py baseline --build production/2026-w48/2026-w48-pt-en --core-svg production/2026-w48/2026-w48-pt-en/svg --out <scratch>/en/freeze-en
# render (lock + ≥500 MB available first — see scratch-fanout-pt/en/wait_render_en.sh):
cd production/2026-w48/2026-w48-pt-en && ~/workspace/weekly-git/tools/venv/bin/python render.py
~/workspace/weekly-git/tools/venv/bin/python tools/webpdf.py svg 2026-w48-pt-en.web.pdf
```
