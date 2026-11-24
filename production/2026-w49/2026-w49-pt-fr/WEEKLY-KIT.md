# WEEKLY-KIT — A Lucerna VOL.6 · PT fan-out, reader FR · 2026-W49

Edition: `2026-w49-pt-fr` (target pt, reader native fr).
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
the core — only the explanation layer is rewritten in French, natively
(never translated from Simplified Chinese, never machine-translated).
Build: `hidden_files/w49/scratch-pt-fanout/` (transform.py +
tables_fr.py + furniture.py + make_gates.py + textmd49.py +
check_final49.py, W48 PT fan-out machinery adapted for W49).

## Deliverables

- Print PDF: `A-Lucerna-VOL6.pdf`, 12,767,457 bytes, 8 pages,
  sha256 `08efb35bfdeea3b305506c0165df4e9a774ab4b174016d38faf19776a053f722`.
- Web PDF: `2026-w49-pt-fr.web.pdf`, 1,094,190 bytes, 8 pages,
  46,294 text bytes, sha256
  `0aa59acd5fd558d6cf2b3b71d197984f6dc6f81543bb013cf5855fbd4ec8786a`.
- Text: `2026-w49-pt-fr.text.md`, 36,873 bytes, 538 lines,
  sha256 `22042ff091cc787b6a2a94aa8ee341144c9e440f24c40f543d48550f79f56b25`.
- Cards: `cards/` p1–p8 PNG, 1950×2700.
- ABSTRACT.txt: French one-liner, no ASCII double quotes, 721 bytes,
  sha256 `4d1aae30231341336ef520e81f8d1a71c98203fd792ca9320f13c6f5f872770b`.
- TO-FILL slots ×5 (P1×1, P4×4) passed through unchanged; fill round is
  2026-11-29, not this task.

## Gate records

- `run.py`: exit 0, TOTAL 150, by level A2 48 / B1 71 / B2 31, by page
  10/18/18/18/18/18/12/38, model words 90, 0 FLOW OVERFLOW.
- `gates.py`: **17/17 PASS**, FAILURES: none (P7-quote gate: all 8 quotes
  count 2×; gloss headwords survive in render: 0 missing).
- `boxtitle_check.py`: **0 DEFECT, 0 OBSERVE** (26 titles, 257 body lines).
- `occlusion_audit.py`: selftest OK (6 planted classes fired, clean
  controls silent), **0 flags** on first run.
- `p8.py extract --total 150`: noted set = **150 of 150**.
  `p8.py compare` vs core: **CLEAN**, missing=[] extra=0,
  keydiff=[137, 138] (expected — the E translation answers).
- `freeze.py baseline` (self-reproduction): **8/8 SVGs byte-identical**;
  core integrity OK.
- `freeze.py diff` core vs edition: added CJK characters 8, all U+3000
  (furniture separators, 1 per page); no CJK ideograph added.
- `text.md` (textmd49.py from the core text.md): 50 lines changed of 539,
  remaining CJK 0, question numbers 1–150 all present, 0 PT-only lines
  changed except header/masthead. textmd_extra (3 entries, in
  furniture.py): band line, day-box pre-text, `150. ✓ … H 区（90 词）`.
- `check_final49.py`: pages print=8 web=8, words print=8509 web=8509,
  **multiset-diff 0**; P8 answer-region min size **9.75pt** (181 spans,
  1,564 words) — meets the ≥ 9.75pt floor.
- `pdftotext`: raw print/web 46,294 bytes each, **byte-identical**.
- Residual-language scan of the edition SVGs: CJK characters are only
  U+3000 furniture separators; zero CJK ideographs (moth logo `<title>`
  excluded — asset metadata, not text content).
- Render (weekday-fix round, 2026-11-24): lock claimed at attempt 69 of
  foreground 5 s tight polling (pid 2207, 02:18:14Z; memory gate passed
  at 2,479 MB before polling, 1,371 MB at claim — other lines rendering
  concurrently); render.py rc 0, webpdf.py rc 0 (webpdf logged DejaVu
  Sans + "FFTM NOT subset" notes while subsetting the extra font pulled
  in by the `ᵉ` superscript in "10ᵉ" — output verified byte-identical
  text layer, see above); lock released immediately after webpdf
  (rm owner.txt only). Other W49 lines were also waiting on the same
  lock at the time. (First render 2026-11-23: pid 12533, 969 MB;
  superseded — see fix record below.)
- Visual inspection of all 8 cards (2026-11-23 ~16:05 UTC): no overflow,
  no collision, no missing image; P2 day-box glosses fit on 2 lines with
  the Atenção line clear; P7 quotes + readers' corner disclosure
  complete; P8 answer key legible, 150 answers present.

## Translation mapping

- `tables_fr.py`: SEG 315 (base W48 274 + 50 new), OVR 270 (base 154 +
  116 new); sources `new_tables_fr.py` + `gen_tables49.py` in scratch.
  Simulation residual 3/247 literals, all FURN-handled (model
  bridge/note, page_line). Composed output reviewed in full.
- `冠军` NOT overridden: the fr base already maps it to `champion`
  (correct — the W48 en-only `title` bug does not affect fr).
- Gloss fixes found in the composed-output review (pre-build): the fr
  base carries `失败` → `la défaite`, `奖杯` → `le trophée`,
  `折扣` → `la réduction`, `冠军头衔` → `le titre` with articles, which
  read redundantly after the PT headword in the gloss lines; overridden
  to bare `défaite` / `trophée` / `réduction` / `titre` (each occurs only
  in the gloss lines). `扣款` is not in the base at all; added as
  `retenue` (payroll deduction).
- Conventions: French dates ("30 novembre", "lundi 30 novembre"),
  scores with en dash ("7–0"), R$ with decimal comma after the number
  ("449,90 R$"), "le treizième mois" for 第十三薪, "la finale de la
  Libertadores" / "la finale de la Coupe", "la Journée de la samba",
  "la Sudamericana", "le Coq" for 公鸡 (Atlético-MG's Galo), formal
  vous in instructions.
- Day-box glosses checked with `svglib.wrap` before building: all 4 fit
  in 2 lines — no occlusion fix round needed.
- Furniture (`furniture.py`, W49): VOL.6; sub330
  `FLAMENGO CAMPEÃO　A LIBERTADORES　A FINAL DA COPA`; sub330_size 30;
  disc VOL.5 promised / VOL.7 carry; p8_keys_small True;
  numbers_tsize 20; gloss `Note — `; badge372 FR edition line.

## Accepted findings (not defects)

- P8 minimum font 10.125pt in the core build (SOP floor 9.75pt); this
  edition's P8 answer-region minimum is 9.75pt (floor value, accepted).
- C-01 observation (P2/P3/P5/P6 middle-column systematic whitespace)
  is a core-layout observation, non-blocking, untouched.
- Independent proofread round 2 (SOP §8.4) still required before
  shipping; this KIT records the fan-out build only and does not declare
  the edition finalised.

## Reproduction

Same commands as the pt-en KIT, with `fr` in place of `en`
(transform.py / make_gates.py / textmd49.py / check_final49.py /
render.py / webpdf.py; web PDF `2026-w49-pt-fr.web.pdf`).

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
run.py TOTAL 150, 0 overflow (`run-fr-fix.log`); gates.py 17/17 PASS
(`gates-fr-fix.log`); boxtitle 0 DEFECT 0 OBSERVE (26 titles, 257 body
lines); occlusion selftest OK, 0 flags; p8 extract 150/150, compare vs
core CLEAN, keydiff=[137, 138]; freeze baseline 8/8 byte-identical,
freeze diff added CJK 8 (all U+3000), added Latin 460; SVG p3
`c3e9178e…`, p4 `17993e89…` (only p3/p4 changed vs pre-fix).
Render 2026-11-24 02:18–02:20 UTC (lock 5s#69, pid 2207; memory gate
2,479 MB, 1,371 MB at claim): print 12,767,457 B, sha256
`08efb35bfdeea3b305506c0165df4e9a774ab4b174016d38faf19776a053f722`
(pre-fix 12,767,455 B `535834b4…`); web 1,094,190 B, sha256
`0aa59acd5fd558d6cf2b3b71d197984f6dc6f81543bb013cf5855fbd4ec8786a`
(pre-fix 1,094,168 B `d3be1e2d…`); pdftotext 46,294/46,294 bytes,
diff 0; check_final49 pages 8/8, words 8509/8509, multiset-diff 0,
P8 min 9.75pt; text.md 36,873 B, sha256
`22042ff091cc787b6a2a94aa8ee341144c9e440f24c40f543d48550f79f56b25`.
Fix check in rendered output: old strings `quarta, 26` / `qua 26` /
`sábado, 20` = 0 in print + web (plain and `-layout`); new `qui 26`,
`domingo, 20` present; `quinta, 26` wraps across two lines in the
article column (`na quinta,` + `26.`, SVG consecutive lines — single-line
grep 0 is the wrap, not a miss). TO-FILL ×5 unchanged. No visual
re-inspection of this edition's cards this round (change is 3 words on
P3/P4; core P3/P4 cards visually checked, no overflow); focused
re-proofread of all 11 editions pending (coordinator to dispatch).
