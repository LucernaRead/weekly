# WEEKLY-KIT — A Lucerna VOL.6 · PT fan-out, reader JA · 2026-W49

Edition: `2026-w49-pt-ja` (target pt, reader native ja).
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
the core — only the explanation layer is rewritten in Japanese, natively
(never translated from Simplified Chinese, never machine-translated).
Build: `hidden_files/w49/scratch-pt-fanout/` (transform.py +
tables_ja.py + furniture.py + make_gates.py + textmd49.py +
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

- Print PDF: `A-Lucerna-VOL6.pdf`, 19,124,774 bytes, 8 pages,
  sha256 `e278ca317a0d0056039e024bf482ba489e592d6eb6c7a13e4d9ba34084d78f04`.
- Web PDF: `2026-w49-pt-ja.web.pdf`, 1,510,551 bytes, 8 pages,
  47,463 text bytes, sha256
  `36a945fbe2e901ce01142919d6cdcec82ff70cc00408db4cd452887526a959a5`.
- Text: `2026-w49-pt-ja.text.md`, 37,570 bytes, 538 lines,
  sha256 `010c062ef41ffdef1ec1a8328be0639d5af0b742d2ee5b3ce6a749ea71b463a5`.
- Cards: `cards/` p1–p8 PNG, 1950×2700.
- ABSTRACT.txt: Japanese one-liner, no ASCII double quotes, 751 bytes,
  sha256 `c4a187150b432e1d62408dfeee3366ed47023467402af0c542e5a9fef7d6ec3a`.
- TO-FILL slots ×5 (P1×1, P4×4) passed through unchanged; fill round is
  2026-11-29, not this task.

## Gate records

- `run.py`: exit 0, TOTAL 150, by level A2 48 / B1 71 / B2 31, by page
  10/18/18/18/18/18/12/38, model words 90, 0 FLOW OVERFLOW.
- `gates.py`: **17/17 PASS**, FAILURES: none (P7-quote gate: all 8 quotes
  count 2×; gloss headwords survive in render: 0 missing; P1 masthead
  fits 1820: {330: 319.2, 372: 160.0}; same-baseline collisions 0).
- `boxtitle_check.py`: **0 DEFECT, 0 OBSERVE** (30 titles, 385 body lines
  — matches the W48 shipped pt-ja count of 30/384).
- `occlusion_audit.py`: selftest OK (6 planted classes fired, clean
  controls silent); **0 flags**.
- `p8.py extract --total 150`: noted set = **150 of 150**.
  `p8.py compare` vs core: **CLEAN**, missing=[] extra=0,
  keydiff=[137, 138] (expected — the E translation answers).
- `freeze.py baseline` (self-reproduction): **8/8 SVGs byte-identical**;
  core integrity OK (shipped core SVGs unchanged).
- `freeze.py diff` core vs edition: added CJK characters 3385 (the
  Japanese translation, incl. 1 U+3000 furniture separator per page);
  added Latin strings 92 (PT words quoted in Japanese explanations).
- PT-freeze source-level check (string-literal multiset diff core vs
  edition build sources, via `ast`): every non-CJK literal in the core
  is byte-identical in the edition except the P1 y=372 tagline,
  replaced whole-line by the JA badge372 furniture by design. (The 4 P4
  comparison literals keep their fullwidth `：` in ja — the transform
  does not convert punctuation for ja, so no exception arises there.)
- `text.md` (textmd49.py from the core text.md): 50 lines changed of 539,
  remaining CJK 434 (legitimate Japanese kanji), question numbers 1–150
  all present, 0 PT-only lines changed except header/masthead. A
  Simplified-only-character scan of the .text.md finds only 与 and 写,
  both standard Japanese shinjitai, not Simplified leftovers.
  textmd_extra (3 entries, in furniture.py): band line, day-box
  pre-text, `150. ✓ … H 区（90 词）`.
- `check_final49.py`: pages print=8 web=8, words print=6922 web=6922,
  **multiset-diff 0**; P8 answer-region min size **10.125pt** (633 spans,
  764 words) — above the ≥ 9.75pt floor.
- `pdftotext`: raw print/web 47,463 bytes each, **byte-identical**.
- Residual-language scan of the edition SVGs: CJK characters are the
  Japanese translation (1442 ideographs) plus U+3000 furniture
  separators (121 total); zero Simplified-only characters (moth logo
  `<title>` excluded — asset metadata, not text content).
- Render (weekday-fix round, 2026-11-24): lock claimed at attempt 1 of
  foreground 2 min polling (pid 2207, 02:23:12Z, 1,723 MB available at
  grab, ≥1.5 GB gate); render.py rc 0, webpdf.py rc 0; lock released
  immediately after webpdf (rm owner.txt only). Other W49 lines were
  also waiting on the same lock at the time. (First render 2026-11-23:
  pid 16328, 2,312 MB; superseded — see fix record below.)
- Visual inspection of all 8 cards (2026-11-23 ~18:40 UTC): no overflow,
  no collision, no missing image; P2 day-box glosses fit on 2 lines with
  the Atenção line clear; P7 quotes + readers' corner disclosure
  complete; P8 answer key legible, 150 answers present.

## Translation mapping

- `tables_ja.py`: SEG 324 (base W48 275 + 49 new), OVR 273 (base 156 +
  117 new); sources `new_tables_ja.py` + `gen_tables49.py` in scratch.
  Simulation residual 234/247 literals (Japanese kanji count as CJK);
  OUT-line Simplified-only scan: only the 2 FURN-handled lines
  (model_bridge, model_note). Composed output reviewed in full.
- Conventions: Japanese dates ("11月28日"), polite です/ます体, scores
  ("7対0"), R$ with decimal comma ("R$ 449,90"), "13か月目の給与",
  "サンバの日", "コパ・ド・ブラジル決勝", "赤い12月が始まる" (PT name
  kept), "雄鶏" for 公鸡 (Atlético-MG's Galo), "フラメンゴの10度目の優勝、
  80ポイント". Japanese keeps fullwidth punctuation （）：、。 as-is;
  the two fullwidth ； in the W49 gloss lines are replaced by whole-line
  OVRs with ASCII ';' (Japanese does not use ；).
- Furniture (`furniture.py`, W49): VOL.6; sub330
  `ポルトガル語週刊　VOL.6　FLAMENGO CAMPEÃO　A LIBERTADORES　A FINAL
  DA COPA`; sub330_size 34; disc VOL.5 promised / VOL.7 carry;
  p8_keys_small False; model_bridge/note in です/ます体; gloss `解説 — `;
  badge372 JA edition line.

## Accepted findings (not defects)

- P8 minimum font 10.125pt in the core build (SOP floor 9.75pt); this
  edition's P8 answer-region minimum is 10.125pt (above the floor).
- C-01 observation (P2/P3/P5/P6 middle-column systematic whitespace)
  is a core-layout observation, non-blocking, untouched.
- Independent proofread round 2 (SOP §8.4) still required before
  shipping; this KIT records the fan-out build only and does not declare
  the edition finalised.

## Reproduction

```
# transform (once, on a fresh copy of core-pt):
tools/venv/bin/python transform.py . ja
tools/venv/bin/python make_gates.py . ja
tools/venv/bin/python run.py
tools/venv/bin/python gates.py
tools/venv/bin/python tools/boxtitle_check.py .
tools/venv/bin/python tools/occlusion_audit.py --selftest
tools/venv/bin/python tools/occlusion_audit.py <edition>/svg
tools/venv/bin/python tools/p8.py extract --p8 <edition>/svg/p8-avaliacao.svg --total 150
tools/venv/bin/python tools/p8.py compare --core-p8 core-pt/svg/p8-avaliacao.svg --edition-p8 <edition>/svg/p8-avaliacao.svg --total 150
tools/venv/bin/python tools/freeze.py baseline --build <edition> --core-svg <edition>/svg --out <scratch>/freeze-ja-self
tools/venv/bin/python tools/freeze.py diff --core-svg core-pt/svg --edition-svg <edition>/svg
# text.md (from scratch-pt-fanout):
tools/venv/bin/python textmd49.py core-pt/2026-w49-pt-zh-cn.text.md <edition> ja
# render (lock + ≥500 MB available first):
tools/venv/bin/python render.py   # in the edition dir
tools/venv/bin/python tools/webpdf.py <edition>/svg <edition>/2026-w49-pt-ja.web.pdf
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
run.py TOTAL 150, 0 overflow (`run-ja-fix.log`); gates.py 17/17 PASS
(`gates-ja-fix.log`); boxtitle 0 DEFECT 0 OBSERVE (30 titles, 385 body
lines); occlusion selftest OK, 0 flags; p8 extract 150/150, compare vs
core CLEAN, keydiff=[137, 138]; freeze baseline 8/8 byte-identical,
freeze diff added CJK 3385 (the Japanese translation), added Latin 92;
SVG p3 `cb2ae8f5…`, p4 `6a191437…` (only p3/p4 changed vs pre-fix).
Render 2026-11-24 02:23–02:24 UTC (lock 2min#1, pid 2207, 1,723 MB):
print 19,124,774 B, sha256
`e278ca317a0d0056039e024bf482ba489e592d6eb6c7a13e4d9ba34084d78f04`
(pre-fix 19,124,768 B `2febe116…`); web 1,510,551 B, sha256
`36a945fbe2e901ce01142919d6cdcec82ff70cc00408db4cd452887526a959a5`
(pre-fix 1,510,555 B `5c2d1cdf…`); pdftotext 47,463/47,463 bytes,
diff 0; check_final49 pages 8/8, words 6922/6922, multiset-diff 0,
P8 min 10.125pt; text.md 37,570 B, sha256
`010c062ef41ffdef1ec1a8328be0639d5af0b742d2ee5b3ce6a749ea71b463a5`.
Fix check in rendered output: old strings `quarta, 26` / `qua 26` /
`sábado, 20` = 0 in print + web (plain and `-layout`); new `qui 26`,
`domingo, 20` present; `quinta, 26` wraps across two lines in the
article column (`na quinta,` + `26.`, SVG consecutive lines — single-line
grep 0 is the wrap, not a miss). TO-FILL ×5 unchanged. No visual
re-inspection of this edition's cards this round (change is 3 words on
P3/P4; core P3/P4 cards visually checked, no overflow); focused
re-proofread of all 11 editions pending (coordinator to dispatch).
