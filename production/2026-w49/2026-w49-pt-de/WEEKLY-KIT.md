# WEEKLY-KIT — A Lucerna VOL.6 · PT fan-out, reader DE · 2026-W49

Edition: `2026-w49-pt-de` (target pt, reader native de).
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
the core — only the explanation layer is rewritten in German, natively
(never translated from Simplified Chinese, never machine-translated).
Build: `hidden_files/w49/scratch-pt-fanout/` (transform.py +
tables_de.py + furniture.py + make_gates.py + textmd49.py +
check_final49.py, W48 PT fan-out machinery adapted for W49).

## Deliverables

- Print PDF: `A-Lucerna-VOL6.pdf`, 12,762,817 bytes, 8 pages,
  sha256 `35126533d0e7ebc4a3c50b8ca24d4105a68724976dab8aeb2ee99aa9e5f4d568`.
- Web PDF: `2026-w49-pt-de.web.pdf`, 1,089,593 bytes, 8 pages,
  46,341 text bytes, sha256
  `f284292487d5e001ba7e09a3b0dd6c5b2db3a9812205479ccdd677d342175a54`.
- Text: `2026-w49-pt-de.text.md`, 36,819 bytes, 538 lines,
  sha256 `76ce9cd18e1a681aa1592800566f23e567089177bd853420af5b80f1d88e10ec`.
- Cards: `cards/` p1–p8 PNG, 1950×2700.
- ABSTRACT.txt: German one-liner, no ASCII double quotes, 720 bytes,
  sha256 `bcf191cae209accb744ab34358a13f774e0f1a9ec859d7c139ab3603da2c93ae`.
- TO-FILL slots ×5 (P1×1, P4×4) passed through unchanged; fill round is
  2026-11-29, not this task.

## Gate records

- `run.py`: exit 0, TOTAL 150, by level A2 48 / B1 71 / B2 31, by page
  10/18/18/18/18/18/12/38, model words 90, 0 FLOW OVERFLOW.
- `gates.py`: **17/17 PASS**, FAILURES: none (P7-quote gate: all 8 quotes
  count 2×; gloss headwords survive in render: 0 missing; P1 masthead
  fits 1820).
- `boxtitle_check.py`: **0 DEFECT, 0 OBSERVE** (26 titles, 255 body lines).
- `occlusion_audit.py`: selftest OK (6 planted classes fired, clean
  controls silent), **0 flags** on first run.
- `p8.py extract --total 150`: noted set = **150 of 150**.
  `p8.py compare` vs core: **CLEAN**, missing=[] extra=0,
  keydiff=[137, 138] (expected — the E translation answers).
- `freeze.py baseline` (self-reproduction): **8/8 SVGs byte-identical**;
  core integrity OK.
- `freeze.py diff` core vs edition: added CJK characters 8, all U+3000
  (furniture separators, 1 per page); added Latin strings 456 (the
  German translation); no CJK ideograph added.
- `text.md` (textmd49.py from the core text.md): 50 lines changed of 539,
  remaining CJK 0, question numbers 1–150 all present, 0 PT-only lines
  changed except header/masthead. textmd_extra (3 entries, in
  furniture.py): band line, day-box pre-text, `150. ✓ … H 区（90 词）`.
- `check_final49.py`: pages print=8 web=8, words print=8323 web=8323,
  **multiset-diff 0**; P8 answer-region min size **9.75pt** (177 spans,
  1,414 words) — meets the ≥ 9.75pt floor.
- `pdftotext`: raw print/web 46,341 bytes each, **byte-identical**.
- Residual-language scan of the edition SVGs: CJK characters are only
  U+3000 furniture separators (121 total); zero CJK ideographs (moth
  logo `<title>` excluded — asset metadata, not text content).
- Render (weekday-fix round, 2026-11-24): lock claimed at attempt 42 of
  foreground 5 s tight polling (pid 2348, 00:49:36Z, 1,501 MB available
  at grab, ≥1.5 GB gate); render.py rc 0, webpdf.py rc 0; lock released
  immediately after webpdf (rm owner.txt only). Other W49 lines were
  also waiting on the same lock at the time. (First render 2026-11-23:
  pid 7216, 1,992 MB; superseded — see fix record below.)
- Visual inspection of all 8 cards (2026-11-23 ~15:45 UTC): no overflow,
  no collision, no missing image; P2 day-box glosses fit on 2 lines with
  the Atenção line clear; gloss prefix renders `HINWEIS · ` as in the
  shipped W48 edition; P7 quotes + readers' corner disclosure complete;
  P8 answer key legible, 150 answers present.

## Translation mapping

- `tables_de.py`: SEG 315 (base W48 274 + 47 new), OVR 277 (base 161 +
  116 new); sources `new_tables_de.py` + `gen_tables49.py` in scratch.
  Simulation residual 3/247 literals, all FURN-handled (model
  bridge/note, page_line). Composed output reviewed in full.
- `冠军` NOT overridden: the de base already maps it to `Meister`
  (correct — the W48 en-only `title` bug does not affect de).
- Conventions: German dates ("30. November", "Montag, 30. November"),
  scores with colon ("7:0"), R$ with decimal comma ("R$ 449,90"),
  "13. Monatsgehalt" for 第十三薪, "das Libertadores-Finale" /
  "das Copa-Finale", "Samba-Tag", "die Sudamericana", "der Hahn" for
  公鸡 (Atlético-MG's Galo), formal Sie in instructions.
- Day-box gloss fit checked with `svglib.wrap` before building: the
  SÁB gloss first drafted as `Samstag: Der Ibirapuera-Baum leuchtet auf`
  wrapped to 3 lines and was shortened to `Samstag: Der Ibirapuera-Baum
  leuchtet` (2 lines) before the build — no occlusion fix round needed.
- Furniture (`furniture.py`, W49): VOL.6; sub330
  `FLAMENGO CAMPEÃO　A LIBERTADORES　A FINAL DA COPA`; sub330_size 28;
  disc VOL.5 promised / VOL.7 carry; p8_keys_small True;
  numbers_tsize 20; gloss `HINWEIS · `; badge372 DE edition line.
  The de gloss `HINWEIS · ` follows the shipped W48 render, not the
  `tables.py furniture` output (`HINWEIS　`).

## Accepted findings (not defects)

- P8 minimum font 10.125pt in the core build (SOP floor 9.75pt); this
  edition's P8 answer-region minimum is 9.75pt (floor value, accepted).
- C-01 observation (P2/P3/P5/P6 middle-column systematic whitespace)
  is a core-layout observation, non-blocking, untouched.
- Independent proofread round 2 (SOP §8.4) still required before
  shipping; this KIT records the fan-out build only and does not declare
  the edition finalised.

## Reproduction

Same commands as the pt-en KIT, with `de` in place of `en`
(transform.py / make_gates.py / textmd49.py / check_final49.py /
render.py / webpdf.py; web PDF `2026-w49-pt-de.web.pdf`).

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
run.py TOTAL 150, 0 overflow (`run-de-fix.log`); gates.py 17/17 PASS
(`gates-de-fix.log`); boxtitle 0 DEFECT 0 OBSERVE (26 titles, 255 body
lines); occlusion selftest OK, 0 flags; p8 extract 150/150, compare vs
core CLEAN, keydiff=[137, 138]; freeze baseline 8/8 byte-identical,
freeze diff added CJK 8 (all U+3000), added Latin 456; SVG p3
`f82379fb…`, p4 `ed3078f5…` (only p3/p4 changed vs pre-fix).
Render 2026-11-24 00:49–00:51 UTC (lock 5s#42, pid 2348, 1,501 MB):
print 12,762,817 B, sha256
`35126533d0e7ebc4a3c50b8ca24d4105a68724976dab8aeb2ee99aa9e5f4d568`
(pre-fix 12,762,813 B `08c784d6…`); web 1,089,593 B, sha256
`f284292487d5e001ba7e09a3b0dd6c5b2db3a9812205479ccdd677d342175a54`
(pre-fix 1,089,595 B `4cbf3061…`); pdftotext 46,341/46,341 bytes,
diff 0; check_final49 pages 8/8, words 8323/8323, multiset-diff 0,
P8 min 9.75pt; text.md 36,819 B, sha256
`76ce9cd18e1a681aa1592800566f23e567089177bd853420af5b80f1d88e10ec`.
Fix check in rendered output: old strings `quarta, 26` / `qua 26` /
`sábado, 20` = 0 in print + web (plain and `-layout`); new `qui 26`,
`domingo, 20` present; `quinta, 26` wraps across two lines in the
article column (`na quinta,` + `26.`, SVG consecutive lines — single-line
grep 0 is the wrap, not a miss). TO-FILL ×5 unchanged. No visual
re-inspection of this edition's cards this round (change is 3 words on
P3/P4; core P3/P4 cards visually checked, no overflow); focused
re-proofread of all 11 editions pending (coordinator to dispatch).
