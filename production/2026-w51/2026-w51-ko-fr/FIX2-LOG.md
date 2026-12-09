# FIX2-LOG — W51 ko-fr, round-2 fixes (VOL.8)

Date: 2026-12-08/09 UTC. Fix agent: fix-ko-fr-r2-dec08. Source: `proofread-round2-independent.md`
(Verdict: NOT FINAL — 3 issues). All fixes are in-map in this edition only; core-ko untouched
(verified: core-ko `content12.py` still carries `11월 23~29일`, 1 occurrence). No git ops, no
publish, no other edition touched, nothing deleted. Scratch:
`hidden_files/w51/scratch-fix-ko-fr-r2-dec08/` (run/fix2, render, gates, crops, diffs).
Build rule followed: sources edited in the edition dir (exec Python replacements only, never
`muse.write`/`muse.edit` on `.py`), rebuilt in a scratch build copy, products copied back.
No content module was ever imported directly (R2 procedural-note lesson); only `run.py` /
`dump_reg.py` / `textmd.py` drove the sources.

## Pre-fix baseline (verified on arrival, all four match the task spec)

| File | Bytes | SHA-256 |
|---|---|---|
| `2026-w51-ko-fr.text.md` | 42,990 | `399dfd86428e5ea8ea773abf1e3a5225010ce966d96ec8ece48b95af0a21ca5d` |
| `Lucerna-VOL8.pdf` (print) | 54,064,103 | `ec105b3ef80f41b0ca939f8202dbbdd084c75385dfebb152e00f7f136dc198ad` |
| `Lucerna-VOL8.web.pdf` | 2,286,145 | `97abf32538c2147ef28d214681f8bacba20c3aee463370e3cadd154c1ee9a4af` |
| `ABSTRACT.txt` | 419 | `0731ea01f6a78c30794217f58e828f74b7fe379b953841373b1dded9040ee63f` |

## Fix 1 — Flu-week dates (fact error)

- Root cause: KDCA surveillance weeks run Sunday–Saturday; week 48 of 2026 is 11월 22~28일.
  The shipped text used the ISO-week dates 11월 23~29일 (Mon–Sun). Verified with `date -d`
  (Asia/Seoul): 2026-11-22 Sunday, 2026-11-28 Saturday; 2026-11-23 Monday, 2026-11-29 Sunday.
- Change: `content12.py:172` (1 occurrence, asserted count 1) `48주(11월 23~29일)` →
  `48주(11월 22~28일)`. Only this edition; core-ko not touched. Flu numbers unchanged
  (48.2, 1,356, 110.4, 12.9, 3.7× — all re-verified by R2 against KDCA).
- Rendered P2 re-checked by eye (full card + 2× crop of the flu paragraph): `48주(11월 22~28일)`
  reads cleanly, no overflow, no reflow damage.

## Fix 2 — text.md title doubled `#`

- Root cause: `textmd.py main()` emits `f"# {title}"` — it prepends `# ` itself. The builder
  invoked it with a title that already started with `# ` (recorded in WEEKLY-KIT.md lines 53
  and 128 as `# VOL.8 · Korean text · French explanations`), so the emitted line 1 was
  `# # VOL.8 · Korean text · French explanations`. The script was correct by design; the
  invocation argument was wrong.
- Fix, two parts:
  1. Re-exported with the bare title `VOL.8 · Korean text · French explanations`
     (`textmd.py` + `append_answers.py` with label template `"Page {}"`), and corrected the
     two KIT lines that recorded the wrong title, so a future re-export cannot repeat it.
  2. Hardened the edition-local `textmd.py` (`main()`: strip a leading `"# "` from the title
     argument before emitting) so the script can never double the `#` again. Verified:
     re-exporting with the OLD `# …` title into a temp file yields a byte-identical text.md
     to the installed one.
- Diff vs pre-fix text.md: exactly 2 lines changed — line 1 (single `#`) and line 181
  (flu dates, Fix 1). Answers appendix byte-identical (P8 key notes are not in text.md;
  only the letters are listed there).

## Fix 3 — P8 matching-key headwords left in Chinese (7 strings)

- Change: `content34.py:112` (keys 44–46) and `:232` (keys 61–64), each old string asserted
  count 1 before replacement; wording reuses this edition's own phrasing as prescribed:
  - 44: `《第二个信号》` → `« Deuxième signal »`
  - 45: `两部电影` → `Les deux films`
  - 46: `冬至` → `Le solstice`
  - 61: `FC首尔` → `Le FC Séoul`
  - 62: `李东炅` → `Lee Dong-gyeong`
  - 63: `金泰君` → `Kim Tae-gun`
  - 64: `升降级附加赛次回合` → `Le barrage retour`
- `registry.json` regenerated (`dump_reg.py`): exactly 7 note diffs (the same 7 keys),
  all 150 keys byte-identical. text.md Answers appendix unchanged (letters only).
- Rendered P8 re-checked by eye (full card + 2× crops of keys 44–46 and 61–64): all seven
  French headwords present, each note intact and unclipped; keys 44 and 64 wrap their
  trailing letter to a second line exactly as the inherited core format does for long
  notes (cf. old key 43). No overflow; P8 keys still end at y=2529 (bottom 2540).
- CJK inventory of the rendered edition is now exactly one character: the deliberate
  P7 clinic note `「中」` (unchanged). No other Chinese residue.

## Deliberate keeps — NOT touched

- P8 Q130 option A `AAA를 봐요` (standing adjudication: deliberate distractor). Verified
  still present (1 occurrence in the P8 SVG text nodes, same as pre-fix).
- P7 clinic note `「中」` (deliberate keep). Verified still present (text.md:919, P7 SVG).

## Rebuild

- `run.py` (scratch build copy): exit 0, **0 FLOW OVERFLOW / 0 HEAD TOO WIDE**, TOTAL 150
  (by page 10/18/18/18/18/18/12/38; model chars 151), P8-keys ends y=2529.
- Render under the shared lock (`render.lock.d`, agent `fix-ko-fr-r2-dec08`): lock claimed
  attempt 1 at 23:51:01Z, `render.py` exit 0, `webpdf.py` exit 0, copy exit 0, lock released
  23:56:36Z by trap. (The lock had briefly been held by `fix-pt-ko-q150-pdf-dec08`; waited,
  never touched another holder's lock.)
- SVG text-node diff vs pre-fix build: P1/P3/P4/P5/P6/P7 byte-identical; P2 differs only in
  `23~29` → `22~28`; P8 differs only in the 7 headword notes.

## Gates (re-run post-fix, logs in scratch dir)

| Gate | Result |
|---|---|
| `freeze.py baseline` (core re-render) | exit 0, **8/8 SVGs byte-identical**; core integrity: shipped core SVGs unchanged |
| `freeze.py diff` (core-svg vs edition-svg) | exit 0; **added CJK = 0 on every page (TOTAL 0)**; p2 +64/−82, p8 +199/−781 (date + headword reflow, expected) |
| `p8.py extract` (P8, total 150) | exit 0, **noted set 150/150** |
| `p8.py compare` (core vs edition P8) | exit 0, status **CLEAN**, missing=[] extra_count=0 uncertain=[] keydiff=[137, 138, 139] (expected French model translations) |
| `occlusion_audit.py` (build svg) | exit 0; selftest OK (all 6 planted classes fired once; clean controls silent); **0 flags** |
| `boxtitle_check.py` | exit 0; 109 titles, 1065 body lines, **0 DEFECT, 0 OBSERVE** |
| `spill_sweep.py` | exit 0; **0 SPILL, 410 OBSERVE** (proximity notes only) |
| `pdftotext -layout` print vs web | **byte-identical, 110,563 bytes each** |
| Pages | print 8, web 8 (`pdfinfo`) |
| `check_core.py` / `check_gloss.py` | exit 0 / exit 0; gloss fails 15 (same 15 run-split false positives as R2) |
| P8 last-line baseline (PyMuPDF on print PDF) | last content baseline y_svg=**2533.7** (Q111 note), ≤ bottom 2540 (6.3 clearance); footer at y_svg=2624.0; min font on P8 **9.975 pt** ≥ 9.75 pt floor |

## Post-fix SHAs (new deliverables)

| File | Bytes | SHA-256 |
|---|---|---|
| `2026-w51-ko-fr.text.md` | 42,988 | `573d03a7272dc135822c70e0b6a96cda45bd5e3f06c7c84882095940c8b55b40` |
| `Lucerna-VOL8.pdf` (print) | 53,666,203 | `59b8aba0310e9e8037ee7e0bc00eaba4b899ae7a87fb7cc63e9bf0ee00170b64` |
| `Lucerna-VOL8.web.pdf` | 2,268,725 | `f8b297ffcdb4336fedf7c25b22145dc49edd9f03c3dc3ae1e231f1979b9bd036` |
| `ABSTRACT.txt` | 419 | `0731ea01f6a78c30794217f58e828f74b7fe379b953841373b1dded9040ee63f` (unchanged) |

Note on the print-PDF size change (54,064,103 → 53,666,203 B, −397,900): the embedded
images are byte-identical (`pdfimages -list` diff empty) and every other embedded font
stream is byte-identical; exactly one font stream shrank — a `NotoSerifCJKkr-Regular`
subset (1,292,061 → 784,387 B) — because the removed Chinese headwords no longer need
that CJK coverage on P8. The web PDF shrank only 17,420 B, consistent with the same text
change. Content change is confined to the two SVG diffs above; this is a font-subset
rendering artifact of the intended fix, not an extra content change.

## Files changed in the edition dir

`content12.py`, `content34.py` (the 3 fixes); `registry.json` (regenerated, 7 notes);
`textmd.py` (defensive `# ` guard); `WEEKLY-KIT.md` (2 title lines corrected);
`2026-w51-ko-fr.text.md`, `svg/`, `cards/`, `Lucerna-VOL8.pdf`, `Lucerna-VOL8.web.pdf`
(rebuilt); this `FIX2-LOG.md` (new). `FIX-LOG.md`, proofread reports, `ABSTRACT.txt`,
`__pycache__` untouched.
