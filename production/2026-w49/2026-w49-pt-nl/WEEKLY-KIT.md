# WEEKLY-KIT — A Lucerna VOL.6 · PT fan-out, reader NL · 2026-W49

Edition: `2026-w49-pt-nl` (target pt, reader native nl).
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
the core — only the explanation layer is rewritten in Dutch, natively
(never translated from Simplified Chinese, never machine-translated).
Build: `hidden_files/w49/scratch-pt-fanout/` (transform.py +
tables_nl.py + furniture.py + make_gates.py + textmd49.py +
check_final49.py, W48 PT fan-out machinery adapted for W49).

Core `2026-w49-pt-zh-cn.text.md` did not exist at fan-out start; it was
generated during this fan-out from the core build sources with
`make_textmd_pt_w49.py` (W48 exporter adapted: VOL.6, 30 Nov–6 Dec 2026,
new handlers for `A SEMANA DAS FINAIS!`, `A SEMANA DO DINHEIRO, DIA A
DIA`, `PALAVRAS DO SAMBA`, `O CAMINHO ATÉ O ESTUDO`,
`A DESIGUALDADE EM NÚMEROS`): 36,304 bytes, sha256
`88ffafe706b0f27af587eadf1e94d7ce6fcaadf9f5d7f45a8703ebdb0c90229a`,
150 exercises, 8 page markers, 8 quotes, respostas appendix, model text
90 words. SHA + bytes recorded in the core KIT §8.

## Deliverables

- Print PDF: `A-Lucerna-VOL6.pdf`, 12,759,923 bytes, 8 pages,
  sha256 `f73f7bec7f55d79ac9fc43eba7b92b20300cc613ae0df9fd4819b7f0aaf07481`.
- Web PDF: `2026-w49-pt-nl.web.pdf`, 1,086,708 bytes, 8 pages,
  45,729 text bytes, sha256
  `b09e267e45beb29a6ffb510f6db06ad657d3ecf5017d47de95091a6d294655a0`.
- Text: `2026-w49-pt-nl.text.md`, 36,699 bytes, 538 lines,
  sha256 `c5c6d63f451890cadefcbcb5b016c43bc728a09ba5637002c43d99c3ed4f7ff8`.
  (Pre-fix KIT said 539 lines; the file has 538 lines by `awk NR` and
  ends with a newline — the old count was a miscount, corrected here.)
- Cards: `cards/` p1–p8 PNG, 1950×2700.
- ABSTRACT.txt: Dutch one-liner, no ASCII double quotes, 723 bytes,
  sha256 `9d6096b80230eb98a55ec903e0877b549f01cea4b49f12335e41906e869dbba9`.
- TO-FILL slots ×5 (P1×1, P4×4) passed through unchanged; fill round is
  2026-11-29, not this task.

## Gate records

- `run.py`: exit 0, TOTAL 150, by level A2 48 / B1 71 / B2 31, by page
  10/18/18/18/18/18/12/38, model words 90, 0 FLOW OVERFLOW.
- `gates.py`: **17/17 PASS**, FAILURES: none (P7-quote gate: all 8 quotes
  count 2×; gloss headwords survive in render: 0 missing; P1 masthead
  fits 1820: {330: 300.4, 372: 649.2}; same-baseline collisions 0).
- `boxtitle_check.py`: **0 DEFECT, 0 OBSERVE** (26 titles, 253 body lines).
- `occlusion_audit.py`: selftest OK (6 planted classes fired, clean
  controls silent); **0 flags**.
- `p8.py extract --total 150`: noted set = **150 of 150**.
  `p8.py compare` vs core: **CLEAN**, missing=[] extra=0,
  keydiff=[137, 138] (expected — the E translation answers).
- `freeze.py baseline` (self-reproduction): **8/8 SVGs byte-identical**;
  core integrity OK (shipped core SVGs unchanged).
- `freeze.py diff` core vs edition: added CJK characters 8, all U+3000
  (furniture separators, 1 per page); added Latin strings 461 (the
  Dutch translation); no CJK ideograph added.
- PT-freeze source-level check (string-literal multiset diff core vs
  edition build sources): every non-CJK literal in the core is
  byte-identical in the edition except (a) the P1 y=372 tagline
  (`O JORNAL SEMANAL PARA APRENDER — O BRASIL DE VERDADE, EM
  PORTUGUÊS, DO BRASIL`), replaced whole-line by the NL badge372
  furniture by design, and (b) 4 P4 comparison literals
  (`18 > 10：mais`, `2 > 1：mais`, `30 < 80：menos`, `7 > 3：mais`)
  whose fullwidth `：` becomes ASCII `:` via the standard PUNCT
  normalisation — the same handling W48 applied to the identical
  pattern via OVR.
- `text.md` (textmd49.py from the core text.md): 50 lines changed of 539,
  remaining CJK 0, question numbers 1–150 all present, 0 PT-only lines
  changed except header/masthead. textmd_extra (3 entries, in
  furniture.py): band line, day-box pre-text, `150. ✓ … H 区（90 词）`.
  See §9: the first .text.md was generated before textmd_extra was
  filled and kept 3 Chinese lines; it was regenerated after the fill.
- `check_final49.py`: pages print=8 web=8, words print=8472 web=8472,
  **multiset-diff 0**; P8 answer-region min size **9.75pt** (184 spans,
  1,511 words) — meets the ≥ 9.75pt floor.
- `pdftotext`: raw print/web 45,729 bytes each, **byte-identical**.
- Residual-language scan of the edition SVGs: CJK characters are only
  U+3000 furniture separators (121 total); zero CJK ideographs (moth
  logo `<title>` excluded — asset metadata, not text content).
- Render (weekday-fix round, 2026-11-24): lock claimed at attempt 3 of
  foreground 2 min polling (pid 2207, 02:49:42Z; memory gate passed at
  1,795 MB before polling, 1,329 MB at claim — other lines rendering
  concurrently); render.py rc 0, webpdf.py rc 0; lock released
  immediately after webpdf (rm owner.txt only). Other W49 lines were
  also waiting on the same lock at the time. (First render 2026-11-23:
  pid 20269, 2,580 MB; superseded — see fix record below.)
- Visual inspection of all 8 cards (2026-11-23 ~17:20 UTC): no overflow,
  no collision, no missing image; P2 day-box glosses fit on 2 lines with
  the Atenção line clear; P7 quotes + readers' corner disclosure
  complete; P8 answer key legible, 150 answers present.

## Translation mapping

- `tables_nl.py`: SEG 316 (base W48 268 + 48 new), OVR 270 (base 154 +
  116 new); sources `new_tables_nl.py` + `gen_tables49.py` in scratch.
  Simulation residual 3/247 literals, all FURN-handled (model
  bridge/note, page_line). Composed output reviewed in full.
- Conventions: Dutch dates ("maandag 30 november"), en-dash scores
  ("7–0"), R$ with decimal comma ("R$ 449,90"), "dertiende maand",
  "Dag van de Samba", "de finale van de Copa", "Dezember Vermelho
  begint" (PT name kept), "de Haan" for 公鸡 (Atlético-MG's Galo),
  "kampioen Flamengo, 80 punten".
- Furniture (`furniture.py`, W49): VOL.6; sub330
  `PORTUGEES WEEKBLAD　VOL.6　FLAMENGO CAMPEÃO　A LIBERTADORES　A FINAL
  DA COPA`; sub330_size 32; disc VOL.5 promised / VOL.7 carry;
  p8_keys_small True; numbers_tsize 19; gloss `Uitleg — `; badge372 NL
  edition line.

## §9 — Build fixes (all layout-driven, meaning-preserving)

### .text.md kept 3 Chinese lines (2026-11-23)

The first `2026-w49-pt-nl.text.md` kept 13 CJK characters on 3 lines
(L17 finals-week line, L118 day-box pre-text, L538 Q150 model note).
Cause: it was generated while `furniture.py`'s `textmd_extra` was still
EMPTY for nl, so the 3 full-line replacements never fired and only SEG
fragments translated. Fix: fill `textmd_extra` for nl (3 entries) and
re-run textmd49.py — regenerated .text.md has 539 lines, remaining CJK
0, 50 lines changed, Q1–150 all present, no PT-only lines changed.
Lesson: the other 4 new languages (ja/ko/ru/zh-tw) got their
textmd_extra filled BEFORE their .text.md was generated.

## Accepted findings (not defects)

- P8 minimum font 10.125pt in the core build (SOP floor 9.75pt); this
  edition's P8 answer-region minimum is 9.75pt (floor value, accepted).
- C-01 observation (P2/P3/P5/P6 middle-column systematic whitespace)
  is a core-layout observation, non-blocking, untouched.
- Independent proofread round 2 (SOP §8.4) still required before
  shipping; this KIT records the fan-out build only and does not declare
  the edition finalised.

## Reproduction

```
# transform (once, on a fresh copy of core-pt):
tools/venv/bin/python transform.py . nl
tools/venv/bin/python make_gates.py . nl
tools/venv/bin/python run.py
tools/venv/bin/python gates.py
tools/venv/bin/python tools/boxtitle_check.py .
tools/venv/bin/python tools/occlusion_audit.py --selftest
tools/venv/bin/python tools/occlusion_audit.py <edition>/svg
tools/venv/bin/python tools/p8.py extract --p8 <edition>/svg/p8-avaliacao.svg --total 150
tools/venv/bin/python tools/p8.py compare --core-p8 core-pt/svg/p8-avaliacao.svg --edition-p8 <edition>/svg/p8-avaliacao.svg --total 150
tools/venv/bin/python tools/freeze.py baseline --build <edition> --core-svg <edition>/svg --out <scratch>/freeze-nl-self
tools/venv/bin/python tools/freeze.py diff --core-svg core-pt/svg --edition-svg <edition>/svg
# text.md (from scratch-pt-fanout):
tools/venv/bin/python textmd49.py core-pt/2026-w49-pt-zh-cn.text.md <edition> nl
# render (lock + ≥500 MB available first):
tools/venv/bin/python render.py   # in the edition dir
tools/venv/bin/python tools/webpdf.py <edition>/svg <edition>/2026-w49-pt-nl.web.pdf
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
run.py TOTAL 150, 0 overflow (`run-nl-fix.log`); gates.py 17/17 PASS
(`gates-nl-fix.log`); boxtitle 0 DEFECT 0 OBSERVE (26 titles, 253 body
lines); occlusion selftest OK, 0 flags; p8 extract 150/150, compare vs
core CLEAN, keydiff=[137, 138]; freeze baseline 8/8 byte-identical,
freeze diff added CJK 8 (all U+3000), added Latin 461; SVG p3
`afd5770c…`, p4 `afb382db…` (only p3/p4 changed vs pre-fix).
Render 2026-11-24 02:49–02:50 UTC (lock 2min#3, pid 2207; memory gate
passed at 1,795 MB, 1,329 MB at claim — other lines rendering
concurrently): print 12,759,923 B, sha256
`f73f7bec7f55d79ac9fc43eba7b92b20300cc613ae0df9fd4819b7f0aaf07481`
(pre-fix 12,759,919 B `e0295620…`); web 1,086,708 B, sha256
`b09e267e45beb29a6ffb510f6db06ad657d3ecf5017d47de95091a6d294655a0`
(pre-fix 1,086,696 B `5cb82723…`); pdftotext 45,729/45,729 bytes,
diff 0; check_final49 pages 8/8, words 8472/8472, multiset-diff 0,
P8 min 9.75pt; text.md 36,699 B, sha256
`c5c6d63f451890cadefcbcb5b016c43bc728a09ba5637002c43d99c3ed4f7ff8`.
Fix check in rendered output: old strings `quarta, 26` / `qua 26` /
`sábado, 20` = 0 in print + web (plain and `-layout`); new `qui 26`,
`domingo, 20` present; `quinta, 26` wraps across two lines in the
article column (`na quinta,` + `26.`, SVG consecutive lines — single-line
grep 0 is the wrap, not a miss). TO-FILL ×5 unchanged. KIT-only
correction found in this round: pre-fix KIT said the .text.md had 539
lines; the file has 538 lines by `awk NR` — count corrected in the
deliverables above. No visual re-inspection of this edition's cards
this round (change is 3 words on P3/P4; core P3/P4 cards visually
checked, no overflow); focused re-proofread of all 11 editions pending
(coordinator to dispatch).
