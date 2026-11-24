# WEEKLY-KIT — A Lucerna VOL.6 · PT fan-out, reader ES · 2026-W49

Edition: `2026-w49-pt-es` (target pt, reader native es).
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
the core — only the explanation layer is rewritten in Spanish, natively
(never translated from Simplified Chinese, never machine-translated).
Build: `hidden_files/w49/scratch-pt-fanout/` (transform.py +
tables_es.py + furniture.py + make_gates.py + textmd49.py +
check_final49.py, W48 PT fan-out machinery adapted for W49).

## Deliverables

- Print PDF: `A-Lucerna-VOL6.pdf`, 12,758,164 bytes, 8 pages,
  sha256 `db16bc816dd73e89ae39f47b63a246e99e4f93d1239d7848d0fb8d113508e8d7`.
- Web PDF: `2026-w49-pt-es.web.pdf`, 1,084,911 bytes, 8 pages,
  46,044 text bytes, sha256
  `9f788cbf5b1778dce64b81783c6e71c4a5e0e9fa07ac4ca540d7e6382c5c8e4c`.
- Text: `2026-w49-pt-es.text.md`, 36,737 bytes, 538 lines,
  sha256 `7ced90e0f0184f9124ad39ff7f8597458e9a547d7a47294e3e23d2a14f60c559`.
- Cards: `cards/` p1–p8 PNG, 1950×2700.
- ABSTRACT.txt: Spanish one-liner, no ASCII double quotes, 724 bytes,
  sha256 `97d1aa0dac037c35aeb8f834d38591dd220f6eea7e8464e6774a8dad88efb22a`.
- TO-FILL slots ×5 (P1×1, P4×4) passed through unchanged; fill round is
  2026-11-29, not this task.

## Gate records

- `run.py`: exit 0, TOTAL 150, by level A2 48 / B1 71 / B2 31, by page
  10/18/18/18/18/18/12/38, model words 90, 0 FLOW OVERFLOW.
- `gates.py`: **17/17 PASS**, FAILURES: none (P7-quote gate: all 8 quotes
  count 2×; gloss headwords survive in render: 0 missing).
- `boxtitle_check.py`: **0 DEFECT, 0 OBSERVE** (26 titles, 253 body lines).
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
- `check_final49.py`: pages print=8 web=8, words print=8504 web=8504,
  **multiset-diff 0**; P8 answer-region min size **9.75pt** (175 spans,
  1,571 words) — meets the ≥ 9.75pt floor.
- `pdftotext`: raw print/web 46,044 bytes each, **byte-identical**.
- Residual-language scan of the edition SVGs: CJK characters are only
  U+3000 furniture separators; zero CJK ideographs (moth logo `<title>`
  excluded — asset metadata, not text content).
- Render (weekday-fix round, 2026-11-24): lock claimed at attempt 195 of
  foreground 5 s tight polling (pid 2207, 01:58:52Z, 1,619 MB available
  at grab, ≥1.5 GB gate); render.py rc 0, webpdf.py rc 0; lock released
  immediately after webpdf (rm owner.txt only). Other W49 lines were
  also waiting on the same lock at the time. (First render 2026-11-23:
  pid 10150, 2,774 MB; superseded — see fix record below.)
- Visual inspection of all 8 cards (2026-11-23 ~16:00 UTC): no overflow,
  no collision, no missing image; P2 day-box glosses fit on 2 lines with
  the Atenção line clear; P7 quotes + readers' corner disclosure
  complete; P8 answer key legible, 150 answers present.

## Translation mapping

- `tables_es.py`: SEG 316 (base W48 275 + 49 new), OVR 275 (base 159 +
  116 new); sources `new_tables_es.py` + `gen_tables49.py` in scratch.
  Simulation residual 3/247 literals, all FURN-handled (model
  bridge/note, page_line). Composed output reviewed in full.
- `冠军` NOT overridden: the es base already maps it to `campeón`
  (correct — the W48 en-only `title` bug does not affect es).
- Gloss fixes found in the composed-output review (pre-build): the es
  base carries `失败` → `la derrota` and `奖杯` → `el trofeo` with
  articles, which read redundantly after the PT headword in the gloss
  lines (`a derrota la derrota`); overridden to bare `derrota` /
  `trofeo` (both occur only in the gloss lines). `扣款` is not in the
  base at all; added as `retención` (payroll deduction) so it does not
  collide with `折扣` → `descuento` (`o desconto descuento; retención`).
- Conventions: Spanish dates ("30 de noviembre", "lunes 30 de
  noviembre"), scores with en dash ("7–0"), R$ with decimal comma
  ("R$ 449,90"), "el decimotercer sueldo" for 第十三薪, "la final de la
  Libertadores" / "la final de la Copa", "Día del Samba", "la
  Sudamericana", "el Gallo" for 公鸡 (Atlético-MG's Galo), informal tú
  in instructions.
- Day-box glosses checked with `svglib.wrap` before building: all 4 fit
  in 2 lines — no occlusion fix round needed.
- Furniture (`furniture.py`, W49): VOL.6; sub330
  `FLAMENGO CAMPEÃO　A LIBERTADORES　A FINAL DA COPA`; sub330_size 30;
  disc VOL.5 promised / VOL.7 carry; p8_keys_small True;
  numbers_tsize 20; gloss `Nota — `; badge372 ES edition line.

## Accepted findings (not defects)

- P8 minimum font 10.125pt in the core build (SOP floor 9.75pt); this
  edition's P8 answer-region minimum is 9.75pt (floor value, accepted).
- C-01 observation (P2/P3/P5/P6 middle-column systematic whitespace)
  is a core-layout observation, non-blocking, untouched.
- Independent proofread round 2 (SOP §8.4) still required before
  shipping; this KIT records the fan-out build only and does not declare
  the edition finalised.

## Reproduction

Same commands as the pt-en KIT, with `es` in place of `en`
(transform.py / make_gates.py / textmd49.py / check_final49.py /
render.py / webpdf.py; web PDF `2026-w49-pt-es.web.pdf`).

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
run.py TOTAL 150, 0 overflow (`run-es-fix.log`); gates.py 17/17 PASS
(`gates-es-fix.log`); boxtitle 0 DEFECT 0 OBSERVE (26 titles, 253 body
lines); occlusion selftest OK, 0 flags; p8 extract 150/150, compare vs
core CLEAN, keydiff=[137, 138]; freeze baseline 8/8 byte-identical,
freeze diff added CJK 8 (all U+3000), added Latin 454; SVG p3
`31a15597…`, p4 `7582b99c…` (only p3/p4 changed vs pre-fix).
Render 2026-11-24 01:58–02:00 UTC (lock 5s#195, pid 2207, 1,619 MB):
print 12,758,164 B, sha256
`db16bc816dd73e89ae39f47b63a246e99e4f93d1239d7848d0fb8d113508e8d7`
(pre-fix 12,758,159 B `f8533e92…`); web 1,084,911 B, sha256
`9f788cbf5b1778dce64b81783c6e71c4a5e0e9fa07ac4ca540d7e6382c5c8e4c`
(pre-fix 1,084,913 B `56221a41…`); pdftotext 46,044/46,044 bytes,
diff 0; check_final49 pages 8/8, words 8504/8504, multiset-diff 0,
P8 min 9.75pt; text.md 36,737 B, sha256
`7ced90e0f0184f9124ad39ff7f8597458e9a547d7a47294e3e23d2a14f60c559`.
Fix check in rendered output: old strings `quarta, 26` / `qua 26` /
`sábado, 20` = 0 in print + web (plain and `-layout`); new `qui 26`,
`domingo, 20` present; `quinta, 26` wraps across two lines in the
article column (`na quinta,` + `26.`, SVG consecutive lines — single-line
grep 0 is the wrap, not a miss). TO-FILL ×5 unchanged. No visual
re-inspection of this edition's cards this round (change is 3 words on
P3/P4; core P3/P4 cards visually checked, no overflow); focused
re-proofread of all 11 editions pending (coordinator to dispatch).
Note: this edition's core-level H-01/H-02 items (ledger) belong to the
11-29 fill round, not this fix — only the 3 weekday lines changed here.
