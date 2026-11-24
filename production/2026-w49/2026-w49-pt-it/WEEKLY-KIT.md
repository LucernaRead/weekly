# WEEKLY-KIT — A Lucerna VOL.6 · PT fan-out, reader IT · 2026-W49

Edition: `2026-w49-pt-it` (target pt, reader native it).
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
the core — only the explanation layer is rewritten in Italian, natively
(never translated from Simplified Chinese, never machine-translated).
Build: `hidden_files/w49/scratch-pt-fanout/` (transform.py +
tables_it.py + furniture.py + make_gates.py + textmd49.py +
check_final49.py, W48 PT fan-out machinery adapted for W49).

## Deliverables

- Print PDF: `A-Lucerna-VOL6.pdf`, 12,756,387 bytes, 8 pages,
  sha256 `104f764bc7ae6e76f51a0f5bfcec1aafb471186535eafb4c2aa133549766f0d4`.
- Web PDF: `2026-w49-pt-it.web.pdf`, 1,083,152 bytes, 8 pages,
  45,519 text bytes, sha256
  `3039b2142d61204c558388dbcd5c94bf6e24b61927b9b05d27e65b80a721a8cb`.
- Text: `2026-w49-pt-it.text.md`, 36,640 bytes, 538 lines,
  sha256 `5d0dec56189fcd36d5d4237ad24bab5175c9613ecb33df2aa8d22600111cf484`.
- Cards: `cards/` p1–p8 PNG, 1950×2700.
- ABSTRACT.txt: Italian one-liner, no ASCII double quotes, 681 bytes,
  sha256 `464154be5673d5b9e0b1eeb01e1299eae15298fef154f872bbcf36df72ed304c`.
- TO-FILL slots ×5 (P1×1, P4×4) passed through unchanged; fill round is
  2026-11-29, not this task.

## Gate records

- `run.py`: exit 0, TOTAL 150, by level A2 48 / B1 71 / B2 31, by page
  10/18/18/18/18/18/12/38, model words 90, 0 FLOW OVERFLOW.
- `gates.py`: first run **16/17 PASS** (1 FAIL — see §9 fix), after the
  fix **17/17 PASS**, FAILURES: none (P7-quote gate: all 8 quotes count
  2×; gloss headwords survive in render: 0 missing).
- `boxtitle_check.py`: **0 DEFECT, 0 OBSERVE** (24 titles, 252 body lines).
- `occlusion_audit.py`: selftest OK (6 planted classes fired, clean
  controls silent); first run 1 TEXTX flag on P2 (same collision as the
  gates failure, see §9), re-run after the fix **0 flags**.
- `p8.py extract --total 150`: noted set = **150 of 150**.
  `p8.py compare` vs core: **CLEAN**, missing=[] extra=0,
  keydiff=[137, 138] (expected — the E translation answers; re-verified
  after the fix).
- `freeze.py baseline` (self-reproduction): **8/8 SVGs byte-identical**
  after the fix; core integrity OK.
- `freeze.py diff` core vs edition: added CJK characters 8, all U+3000
  (furniture separators, 1 per page); no CJK ideograph added.
- `text.md` (textmd49.py from the core text.md): 50 lines changed of 539,
  remaining CJK 0, question numbers 1–150 all present, 0 PT-only lines
  changed except header/masthead. textmd_extra (3 entries, in
  furniture.py): band line, day-box pre-text, `150. ✓ … H 区（90 词）`.
- `check_final49.py`: pages print=8 web=8, words print=8380 web=8380,
  **multiset-diff 0**; P8 answer-region min size **9.75pt** (173 spans,
  1,511 words) — meets the ≥ 9.75pt floor.
- `pdftotext`: raw print/web 45,519 bytes each, **byte-identical**.
- Residual-language scan of the edition SVGs: CJK characters are only
  U+3000 furniture separators; zero CJK ideographs (moth logo `<title>`
  excluded — asset metadata, not text content).
- Render (weekday-fix round, 2026-11-24): lock claimed at attempt 1 of
  foreground 2 min polling (pid 2207, 02:20:25Z, 2,060 MB available at
  grab, ≥1.5 GB gate); render.py rc 0, webpdf.py rc 0; lock released
  immediately after webpdf (rm owner.txt only). Other W49 lines were
  also waiting on the same lock at the time. (First render 2026-11-23:
  pid 14978, 3,243 MB; superseded — see fix record below.)
- Visual inspection of all 8 cards (2026-11-23 ~16:20 UTC): no overflow,
  no collision, no missing image; the shortened P2 section title fits
  with clearance from the right pre-text; P7 quotes + readers' corner
  disclosure complete; P8 answer key legible, 150 answers present.

## Translation mapping

- `tables_it.py`: SEG 316 (base W48 275 + 49 new), OVR 275 (base 159 +
  116 new); sources `new_tables_it.py` + `gen_tables49.py` in scratch.
  Simulation residual 3/247 literals, all FURN-handled (model
  bridge/note, page_line). Composed output reviewed in full.
- `冠军` NOT overridden: the it base already maps it to `campione`
  (correct — the W48 en-only `title` bug does not affect it).
- Gloss fixes found in the composed-output review (pre-build): the it
  base carries `失败` → `la sconfitta`, `奖杯` → `il trofeo`,
  `折扣` → `lo sconto` with articles, which read redundantly after the
  PT headword in the gloss lines; overridden to bare `sconfitta` /
  `trofeo` / `sconto` (each occurs only in the gloss lines). `扣款` is
  not in the base at all; added as `trattenuta` (payroll deduction).
- Conventions: Italian dates ("30 novembre", "lunedì 30 novembre"),
  scores with en dash ("7–0"), R$ with decimal comma after the number
  ("449,90 R$"), "la tredicesima" for 第十三薪, "la finale di
  Libertadores" / "la finale di Coppa", "la Giornata del samba", "la
  Sudamericana", "il Gallo" for 公鸡 (Atlético-MG's Galo), informal tu
  in instructions.
- Day-box glosses checked with `svglib.wrap` before building: all 4 fit
  in 2 lines.
- Furniture (`furniture.py`, W49): VOL.6; sub330
  `FLAMENGO CAMPEÃO　A LIBERTADORES　A FINAL DA COPA`; sub330_size 30;
  disc VOL.5 promised / VOL.7 carry; p8_keys_small True;
  numbers_tsize 20; gloss `Nota — `; badge372 IT edition line.

## §9 — Build fixes (all layout-driven, meaning-preserving)

### P2 section-title collision (gates FAIL + occlusion TEXTX, 2026-11-23)

First gates run failed `same-baseline ink collisions = 0` (1 collision:
P2, 30.3px) and occlusion flagged 1 TEXTX on P2: the translated section
title `A SEMANA DO DINHEIRO, DIA A DIA　La settimana dei soldi, giorno
per giorno` (28pt) ran into the right-anchored pre-text `Da Cyber
Monday à final da Copa　Dal Cyber Monday alla finale di Coppa`. No
head-fit rule covers this title (transform step 5c fits only box titles
and the NESTA EDIÇÃO / EM POUCAS PALAVRAS / ERROS COMUNS titles).
Fix: shorten the Italian second half to `La settimana dei soldi` — the
PT `DIA A DIA` already carries "day by day". Applied in
`new_tables_it.py` (OVR), regenerated `tables_it.py`, edited the
already-transformed `content12.py` line 206 in the edition dir the same
way, re-ran run.py + gates.py (17/17) + occlusion (0 flags) + p8
compare (CLEAN) + freeze baseline (8/8). The text.md was generated
after this fix; section titles are PT-only in text.md, so it is
unaffected. Lesson for the remaining languages: check long translated
section titles against their right-anchored pre-texts, not only the
day-box glosses.

## Accepted findings (not defects)

- P8 minimum font 10.125pt in the core build (SOP floor 9.75pt); this
  edition's P8 answer-region minimum is 9.75pt (floor value, accepted).
- C-01 observation (P2/P3/P5/P6 middle-column systematic whitespace)
  is a core-layout observation, non-blocking, untouched.
- Independent proofread round 2 (SOP §8.4) still required before
  shipping; this KIT records the fan-out build only and does not declare
  the edition finalised.

## Reproduction

Same commands as the pt-en KIT, with `it` in place of `en`
(transform.py / make_gates.py / textmd49.py / check_final49.py /
render.py / webpdf.py; web PDF `2026-w49-pt-it.web.pdf`).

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
run.py TOTAL 150, 0 overflow (`run-it-fix.log`); gates.py 17/17 PASS
(`gates-it-fix.log`); boxtitle 0 DEFECT 0 OBSERVE (24 titles, 252 body
lines); occlusion selftest OK, 0 flags; p8 extract 150/150, compare vs
core CLEAN, keydiff=[137, 138]; freeze baseline 8/8 byte-identical,
freeze diff added CJK 8 (all U+3000), added Latin 447; SVG p3
`1ed89a41…`, p4 `7d096f7e…` (only p3/p4 changed vs pre-fix).
Render 2026-11-24 02:20–02:21 UTC (lock 2min#1, pid 2207, 2,060 MB):
print 12,756,387 B, sha256
`104f764bc7ae6e76f51a0f5bfcec1aafb471186535eafb4c2aa133549766f0d4`
(pre-fix 12,756,382 B `985267e5…`); web 1,083,152 B, sha256
`3039b2142d61204c558388dbcd5c94bf6e24b61927b9b05d27e65b80a721a8cb`
(pre-fix 1,083,149 B `4b050f20…`); pdftotext 45,519/45,519 bytes,
diff 0; check_final49 pages 8/8, words 8380/8380, multiset-diff 0,
P8 min 9.75pt; text.md 36,640 B, sha256
`5d0dec56189fcd36d5d4237ad24bab5175c9613ecb33df2aa8d22600111cf484`.
Fix check in rendered output: old strings `quarta, 26` / `qua 26` /
`sábado, 20` = 0 in print + web (plain and `-layout`); new `qui 26`,
`domingo, 20` present; `quinta, 26` wraps across two lines in the
article column (`na quinta,` + `26.`, SVG consecutive lines — single-line
grep 0 is the wrap, not a miss). TO-FILL ×5 unchanged. No visual
re-inspection of this edition's cards this round (change is 3 words on
P3/P4; core P3/P4 cards visually checked, no overflow); focused
re-proofread of all 11 editions pending (coordinator to dispatch).
