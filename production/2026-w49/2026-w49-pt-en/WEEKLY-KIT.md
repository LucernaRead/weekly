# WEEKLY-KIT — A Lucerna VOL.6 · PT fan-out, reader EN · 2026-W49

Edition: `2026-w49-pt-en` (target pt, reader native en).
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
the core — only the explanation layer is rewritten in English, natively
(never translated from Simplified Chinese, never machine-translated).
Build: `hidden_files/w49/scratch-pt-fanout/` (transform.py +
tables_en.py + furniture.py + make_gates.py + textmd49.py +
check_final49.py, W48 PT fan-out machinery adapted for W49).

Core `2026-w49-pt-zh-cn.text.md` did not exist at fan-out start; it was
generated during this fan-out from the core build sources with
`make_textmd_pt_w49.py` (W48 exporter adapted: VOL.6, 30 Nov–6 Dec 2026,
new handlers for `A SEMANA DAS FINAIS!`, `A SEMANA DO DINHEIRO, DIA A
DIA`, `PALAVRAS DO SAMBA`, `O CAMINHO ATÉ O ESTUDO`,
`A DESIGUALDADE EM NÚMEROS`): 36,304 bytes, sha256
`fc82438334546e1140a89f983d703901103db37e2355ced1f9fd098b68b00592`
(weekday-fix re-export 2026-11-24, core KIT §11; pre-fix
`88ffafe706b0f27af587eadf1e94d7ce6fcaadf9f5d7f45a8703ebdb0c90229a`),
150 exercises, 8 page markers, 8 quotes, respostas appendix, model text
90 words. SHA + bytes recorded in the core KIT §8.

## Deliverables

- Print PDF: `A-Lucerna-VOL6.pdf`, 12,757,973 bytes, 8 pages,
  sha256 `006ed300102b810d47644d1d65e8d6177bde931bf5fea3ab2a169c93d1c6a6cb`.
- Web PDF: `2026-w49-pt-en.web.pdf`, 1,084,747 bytes, 8 pages,
  44,849 text bytes, sha256
  `45b6656c00521cbbf3c16a6688f39bde71c9d48dcfcf0cd8cb980b38585123ed`.
- Text: `2026-w49-pt-en.text.md`, 36,604 bytes, 538 lines,
  sha256 `1b42ffe5a1d3ff2392fd69b3ae6184d3f7f6065a7bf4227b51d217b5bc6442a4`.
- Cards: `cards/` p1–p8 PNG, 1950×2700.
- ABSTRACT.txt: English one-liner, no ASCII double quotes, 612 bytes,
  sha256 `ff9c3ebb2b29f9319fadeeb55926b920aeb2cd7e51bbcdc81afa1de8c7c06eb8`.
- TO-FILL slots ×5 (P1×1, P4×4) passed through unchanged; fill round is
  2026-11-29, not this task.

## Gate records

- `run.py`: exit 0, TOTAL 150, by level A2 48 / B1 71 / B2 31, by page
  10/18/18/18/18/18/12/38, model words 90, 0 FLOW OVERFLOW.
- `gates.py`: **17/17 PASS**, FAILURES: none (P7-quote gate: all 8 quotes
  count 2×; gloss headwords survive in render: 0 missing; P1 masthead
  fits 1820: {330: 300.4, 372: 654.8}; same-baseline collisions 0).
- `boxtitle_check.py`: **0 DEFECT, 0 OBSERVE** (26 titles, 252 body lines).
- `occlusion_audit.py`: selftest OK (6 planted classes fired, clean
  controls silent); first run 1 TEXTX flag on P2 (see §9 fix), re-run
  after the fix **0 flags**.
- `p8.py extract --total 150`: noted set = **150 of 150**.
  `p8.py compare` vs core: **CLEAN**, missing=[] extra=0,
  keydiff=[137, 138] (expected — the E translation answers).
- `freeze.py baseline` (self-reproduction): **8/8 SVGs byte-identical**;
  core integrity OK (shipped core SVGs unchanged).
- `freeze.py diff` core vs edition: added CJK characters 8, all U+3000
  (furniture separators, 1 per page); added Latin strings 438 (the
  English translation); no CJK ideograph added.
- PT-freeze source-level check (string-literal multiset diff core vs
  edition build sources): every non-CJK literal in the core is
  byte-identical in the edition except (a) the P1 y=372 tagline, replaced
  whole-line by the EN badge372 furniture by design, and (b) 4 P4
  comparison literals (`18 > 10：mais`, `2 > 1：mais`, `30 < 80：menos`,
  `7 > 3：mais`) whose fullwidth `：` becomes ASCII `:` via the standard
  PUNCT normalisation — the same handling W48 applied to the identical
  pattern via OVR.
- `text.md` (textmd49.py from the core text.md): 50 lines changed of 539,
  remaining CJK 0, question numbers 1–150 all present, 0 PT-only lines
  changed except header/masthead. textmd_extra (3 entries, in
  furniture.py): band line, day-box pre-text, `150. ✓ … H 区（90 词）`.
- `check_final49.py`: pages print=8 web=8, words print=8404 web=8404,
  **multiset-diff 0**; P8 answer-region min size **9.75pt** (173 spans,
  1,487 words) — meets the ≥ 9.75pt floor.
- `pdftotext`: raw print/web 44,849 bytes each, **byte-identical**.
- Residual-language scan of the edition SVGs: CJK characters are only
  U+3000 furniture separators (121 total); zero CJK ideographs (moth
  logo `<title>` excluded — asset metadata, not text content).
- Render (weekday-fix round, 2026-11-24): lock claimed at attempt 5 of
  foreground 2 min polling (pid 2207, 01:27:36Z, 1,517 MB available at
  grab, ≥1.5 GB gate); render.py rc 0, webpdf.py rc 0; lock released
  immediately after webpdf (rm owner.txt only). Other W49 lines were
  also waiting on the same lock at the time. (First render 2026-11-23:
  pid 2846, 3,489 MB; superseded — see fix record below.)
- Visual inspection of all 8 cards (2026-11-23 ~15:20 UTC): no overflow,
  no collision, no missing image; P2 day-box gloss fits on 2 lines with
  the Atenção line clear; P7 quotes + readers' corner disclosure
  complete; P8 answer key legible, 150 answers present.

## Translation mapping

- `tables_en.py`: SEG 312 (base W48 274 + 39 new), OVR 264 (base 148 +
  116 new); sources `new_tables_en.py` + `gen_tables49.py` in scratch.
  Simulation residual 3/247 literals, all FURN-handled (model
  bridge/note, page_line). Composed output reviewed in full.
- W48 bug carried in the base and fixed here: en SEG mapped `冠军` →
  `title`; overridden to `champion` (`冠军头衔` → `title` still wins
  where it applies). Other languages were already correct.
- Conventions: UK dates ("30 November"), en-dash scores ("7–0"), R$
  with decimal point ("R$449.90"), "13th-month salary", "Samba Day",
  "the Copa final", "Dezembro Vermelho begins" (PT name kept), "the
  Rooster" for 公鸡 (Atlético-MG's Galo), "champion Flamengo, 80 points".
- Furniture (`furniture.py`, W49): VOL.6; sub330
  `FLAMENGO CAMPEÃO　A LIBERTADORES　A FINAL DA COPA`; sub330_size 32;
  disc VOL.5 promised / VOL.7 carry; p8_keys_small True;
  numbers_tsize 19; gloss `Note | `; badge372 EN edition line.

## §9 — Build fixes (all layout-driven, meaning-preserving)

### P2 day-box gloss overflow (occlusion TEXTX, 2026-11-23)

First occlusion run flagged 1 TEXTX on P2: the SEG 30 gloss
`Monday: Cyber Monday and the 13th-month salary` wrapped to 3 lines in
the fixed 150px day box (width 230.5px at 19pt) and its last line
(`salary`, baseline dy+219.9) overlapped the `Atenção` line by 5.4px.
Measured with `svglib.wrap`: lab para is 2 lines for all 4 boxes, so a
gloss must be ≤ 2 lines to end at baseline dy+195.2 like the other three.
Fix: shorten that one gloss to `Monday: Cyber Monday, 13th-month salary`
(2 lines, last baseline 195.18; term `13th-month salary` kept). Applied
in `new_tables_en.py` (OVR), regenerated `tables_en.py`, edited the
already-transformed `content12.py` times list in the edition dir the
same way, re-ran run.py + gates.py + occlusion (0 flags). The text.md
was generated after this fix, so it carries the shortened gloss too.
Lesson for the other 9 languages: check every day-box gloss with
`wrap()` at build time — any gloss taking 3 lines overflows the same box.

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
tools/venv/bin/python transform.py . en
tools/venv/bin/python make_gates.py . en
tools/venv/bin/python run.py
tools/venv/bin/python gates.py
tools/venv/bin/python tools/boxtitle_check.py .
tools/venv/bin/python tools/occlusion_audit.py --selftest
tools/venv/bin/python tools/occlusion_audit.py <edition>/svg
tools/venv/bin/python tools/p8.py extract --p8 <edition>/svg/p8-avaliacao.svg --total 150
tools/venv/bin/python tools/p8.py compare --core-p8 core-pt/svg/p8-avaliacao.svg --edition-p8 <edition>/svg/p8-avaliacao.svg --total 150
tools/venv/bin/python tools/freeze.py baseline --build <edition> --core-svg <edition>/svg --out <scratch>/freeze-en-self
tools/venv/bin/python tools/freeze.py diff --core-svg core-pt/svg --edition-svg <edition>/svg
# text.md (from scratch-pt-fanout):
tools/venv/bin/python textmd49.py core-pt/2026-w49-pt-zh-cn.text.md <edition> en
# render (lock + ≥500 MB available first):
tools/venv/bin/python render.py   # in the edition dir
tools/venv/bin/python tools/webpdf.py <edition>/svg <edition>/2026-w49-pt-en.web.pdf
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
run.py TOTAL 150, 0 overflow (`run-en-fix.log`); gates.py 17/17 PASS
(`gates-en-fix.log`); boxtitle 0 DEFECT 0 OBSERVE (26 titles, 252 body
lines); occlusion selftest OK, 0 flags; p8 extract 150/150, compare vs
core CLEAN, keydiff=[137, 138]; freeze baseline 8/8 byte-identical,
freeze diff added CJK 8 (all U+3000), added Latin 438; SVG p3
`664357c6…`, p4 `e61faef6…` (only p3/p4 changed vs pre-fix).
Render 2026-11-24 01:27–01:28 UTC (lock 2min#5, pid 2207, 1,517 MB):
print 12,757,973 B, sha256
`006ed300102b810d47644d1d65e8d6177bde931bf5fea3ab2a169c93d1c6a6cb`
(pre-fix 12,757,967 B `f1e871a0…`); web 1,084,747 B, sha256
`45b6656c00521cbbf3c16a6688f39bde71c9d48dcfcf0cd8cb980b38585123ed`
(pre-fix 1,084,735 B `21b4a2f4…`); pdftotext 44,849/44,849 bytes,
diff 0; check_final49 pages 8/8, words 8404/8404, multiset-diff 0,
P8 min 9.75pt; text.md 36,604 B, sha256
`1b42ffe5a1d3ff2392fd69b3ae6184d3f7f6065a7bf4227b51d217b5bc6442a4`.
Fix check in rendered output: old strings `quarta, 26` / `qua 26` /
`sábado, 20` = 0 in print + web (plain and `-layout`); new `qui 26`,
`domingo, 20` present; `quinta, 26` wraps across two lines in the
article column (`na quinta,` + `26.`, SVG consecutive lines — single-line
grep 0 is the wrap, not a miss). TO-FILL ×5 unchanged. No visual
re-inspection of this edition's cards this round (change is 3 words on
P3/P4; core P3/P4 cards visually checked, no overflow); focused
re-proofread of all 11 editions pending (coordinator to dispatch).
