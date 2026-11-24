# WEEKLY-KIT — A Lucerna VOL.6 · PT fan-out, reader KO · 2026-W49

Edition: `2026-w49-pt-ko` (target pt, reader native ko).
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
the core — only the explanation layer is rewritten in Korean, natively
(never translated from Simplified Chinese, never machine-translated).
Build: `hidden_files/w49/scratch-pt-fanout/` (transform.py +
tables_ko.py + furniture.py + make_gates.py + textmd49.py +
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

- Print PDF: `A-Lucerna-VOL6.pdf`, 14,071,697 bytes, 8 pages,
  sha256 `9411799599656a05a792153c18c54b4463c9876f3fda681cf690760811848a87`.
- Web PDF: `2026-w49-pt-ko.web.pdf`, 1,319,645 bytes, 8 pages,
  46,894 text bytes, sha256
  `3347c02afcd0796bb6fb7f93e70a4594ce4926ccd821bab3b8b1d9dbbd518b9a`.
- Text: `2026-w49-pt-ko.text.md`, 37,326 bytes, 538 lines,
  sha256 `0d79985deff15cfb3df649abc7ce0a75f97d1180d72c1c803f318239b775901c`.
- Cards: `cards/` p1–p8 PNG, 1950×2700.
- ABSTRACT.txt: Korean one-liner, no ASCII double quotes, 733 bytes,
  sha256 `8dd5bf6f6b92c34f89074c03df38afe7bb977953af4061c93561accf255c0b81`.
- TO-FILL slots ×5 (P1×1, P4×4) passed through unchanged; fill round is
  2026-11-29, not this task.

## Gate records

- `run.py` (re-run 2026-11-23, `run-ko-fix.log`): exit 0, TOTAL 150,
  by level A2 48 / B1 71 / B2 31, by page 10/18/18/18/18/18/12/38,
  model words 90, 0 FLOW OVERFLOW. P7 col3 ends 1928.0.
- `gates.py` (re-run 2026-11-23, `gates-ko-fix.log`): **17/17 PASS**,
  FAILURES: none (P7-quote gate: all 8 quotes count 2×; gloss headwords
  survive in render: 0 missing; P1 masthead fits 1820: {330: 300.4,
  372: 14.7}; same-baseline collisions 0; P1 top-strip PIL gap 443.1px;
  page-frame ink crossings 0, min margins L/R/T/B =
  [47.0, 47.2, 36.0, 34.0]).
- `boxtitle_check.py`: **0 DEFECT, 0 OBSERVE** (48 titles, 535 body lines
  — the per-word `<text>` split of space-separated Korean inflates the
  counts vs Latin-script editions; W48 shipped pt-ko measured 48/541).
- `occlusion_audit.py` (re-run 2026-11-23): selftest OK (6 planted
  classes fired, clean controls silent); **0 flags**.
- `p8.py extract --total 150` (re-run): noted set = **150 of 150**.
  `p8.py compare` vs core: **CLEAN**, missing=[] extra=0,
  keydiff=[137, 138] (expected — the E translation answers).
- `freeze.py baseline` (re-run 2026-11-23, `freeze-ko-fix`):
  **8/8 SVGs byte-identical**; core integrity OK (shipped core SVGs
  unchanged). SVG SHA-256 (first 16 hex): p1 `008937693afeb62b`,
  p2 `c7562376938557d9`, p3 `a5fa488bb104d5e4`, p4 `f3d9cd216ef493fd`,
  p5 `f586162e77935b7c`, p6 `2309e46d402e805f`, p7 `096fd9c9e527791a`,
  p8 `131feff64b746c4e`.
- `freeze.py diff` core vs edition: added CJK characters 3403 (the
  Korean translation, incl. 1 U+3000 furniture separator per page);
  added Latin strings 128 (PT words quoted in Korean explanations).
- PT-freeze source-level check (string-literal multiset diff core vs
  edition build sources, via `ast`): every non-CJK literal in the core
  is byte-identical in the edition except (a) the P1 y=372 tagline,
  replaced whole-line by the KO badge372 furniture by design, and (b) 4
  P4 comparison literals (`18 > 10：mais`, `2 > 1：mais`, `30 < 80：menos`,
  `7 > 3：mais`) whose fullwidth `：` becomes ASCII `:` via the standard
  PUNCT normalisation — the same handling W48 applied to the identical
  pattern via OVR.
- `text.md` (textmd49.py from the core text.md): 50 lines changed of 539,
  remaining CJK 0, question numbers 1–150 all present, 0 PT-only lines
  changed except header/masthead. The changed lines vs the pre-fix
  export are exactly the §10 fix lines (L397, L439–446, L497); the
  rest of the file is byte-identical to the proofreader-verified
  export. textmd_extra (3 entries, in furniture.py): band line,
  day-box pre-text, `150. ✓ … H 区（90 词）`.
- `check_final49.py` (2026-11-23, post-fix render): pages print=8
  web=8, words print=7065 web=7065, **multiset-diff 0**; P8
  answer-region min size **10.125pt** (626 spans, 832 words) — above
  the ≥ 9.75pt floor. (Words 7064 → 7065 vs the pre-fix build: the
  §10(b) `tiver (` space splits one token into two; expected.)
- `pdftotext`: raw print/web 46,894 bytes each, **byte-identical**.
- Residual-language scan of the edition SVGs: CJK characters are only
  U+3000 furniture separators (121 total); zero CJK ideographs (moth
  logo `<title>` excluded — asset metadata, not text content).
- Render: first render locked at 5s-tight-poll attempt #118 (pid 3959,
  1,301 MB available at grab, ≥500 MB gate); render.py rc 0,
  webpdf.py rc 0; lock released immediately after webpdf (rm owner.txt
  only, lock dir left in place). Re-rendered after the §9 P7 fix (see
  below): lock claimed at 5s-tight-poll attempt #132 (pid 12710,
  987 MB available); render.py rc 0, webpdf.py rc 0; lock released
  2026-11-23T18:27:20Z. Re-rendered after the §10 proofread fixes:
  `locked_render_ko_fix.sh` (session pid 23718); lock claimed
  2026-11-23 22:46:55Z at 5s-tight-poll attempt #126 (2,163 MB
  available); render.py rc 0 (print PDF 14,071,691 bytes), webpdf.py
  rc 0 (`WROTE 2026-w49-pt-ko.web.pdf: 1319639 bytes, 46894 text
  bytes`); lock released 22:47:54Z after verifying owner.txt was our
  own pid. Re-rendered after the weekday fix (2026-11-24, see fix record
  below): lock claimed 02:44:34Z at 5s-tight-poll attempt #12 (pid
  2207, 1,605 MB available, ≥1.5 GB gate); render.py rc 0 (print PDF
  14,071,697 bytes), webpdf.py rc 0; lock released immediately after
  webpdf (rm owner.txt only). The hashes above are from this latest
  render.
- Visual inspection of all 8 cards (2026-11-23 ~17:20 UTC, p7
  re-inspected after the §9 fix ~18:30 UTC): no overflow, no collision,
  no missing image; P2 day-box glosses fit on 2 lines with the Atenção
  line clear; P7 quotes + readers' corner disclosure complete; P8
  answer key legible, 150 answers present. P7 re-inspected after the
  §10 fix (2026-11-23 ~22:50 UTC): the B2 bridge now reads
  "…for, tiver (결승에 대한 가정)." with the space, still fitting on
  2 lines; no reflow, no new overflow; the §9 "0대7로" line is
  unchanged.

## Translation mapping

- `tables_ko.py`: SEG 324 (base W48 275 + 49 new), OVR 272 (base 155 +
  118 new — the 118th is the §10(a) override of the W48 base OVR);
  sources `new_tables_ko.py` + `gen_tables49.py` in scratch.
  Simulation residual 3/247 literals, all FURN-handled (model
  bridge/note, page_line). Composed output reviewed in full.
- Conventions: Korean dates ("11월 30일 월요일"), polite 해요체,
  scores ("7대 0"), R$ with decimal comma ("R$ 449,90"), "13월 급여",
  "삼바의 날", "코파 두 브라지우 결승", "붉은 12월 시작" (PT name
  kept), "수탉" for 公鸡 (Atlético-MG's Galo), "플라멩구 10번째 우승,
  80점". Fullwidth （） are NOT converted by the transform for ko, so
  parenthetical literals use OVRs with ASCII parens; '；' is NOT
  converted either (whole-line OVR for the P2 gloss line).
- Furniture (`furniture.py`, W49): VOL.6; sub330
  `포르투갈어 주간지　VOL.6　FLAMENGO CAMPEÃO　A LIBERTADORES　A FINAL
  DA COPA`; sub330_size 32; disc VOL.5 promised / VOL.7 carry;
  p8_keys_small False; model_bridge/note in 해요체; gloss `해설 — `;
  badge372 KO edition line.

## §9 — Build fixes (all layout-driven, meaning-preserving)

### P7 orphan period (visual inspection, 2026-11-23)

Visual inspection of the rendered P7 card found the ERROS COMUNS gloss
「브라질이 이겼어요. 싱가포르는 0대 7로 졌어요.」 spilling its final
period onto a line of its own (the only true orphan period in the whole
edition — a scan of all 8 SVGs found every other lone `.` element
sharing its line with neighbouring words, i.e. wrapper tokenisation).
Cause: the sentence exactly fills its 19.5pt/378.5px line, so the
trailing `.` wraps to a third line. Fix: drop the space in the score,
「브라질이 이겼어요. 싱가포르는 0대7로 졌어요.」 (1 line; `0대7` is
normal Korean score writing). Applied in `new_tables_ko.py` (OVR),
regenerated `tables_ko.py`, edited the already-transformed
`content7.py` the same way, re-ran run.py + gates.py (17/17) +
occlusion (0 flags) + freeze baseline (8/8) + boxtitle (48/535) +
p8 compare (CLEAN), regenerated the .text.md (L404 updated, CJK 0),
re-rendered both PDFs and re-verified (check_final49 multiset-diff 0,
P8 min 10.125pt) and re-inspected p7: the sentence now fits on one
line, no orphan period. Lesson: check lone-`.` elements per visual
line, not per `<text>` element — the wrapper splits Korean into
per-word elements, so a lone `.` element is normal unless it is alone
on its line.

## §10 — Proofread fix round: three small defects (2026-11-23)

Independent proofread found three defects in this edition (print was
clean for (a) and (c); only (b) touched print):

- (a) `.text.md` L497, Q140 double period: `…있어요..”`. Cause
  (verified by simulating the exporter): the W48 base OVR
  `'将临期有四个主日' -> '대림절에는 주일이 네 번 있어요。'` ends in
  `。`, but its key matches WITHOUT the core line's trailing `。` —
  so the value's `。` plus the core's own `。` gave `。。`, and the ko
  PUNCT map (`。` → `.`) turned both into periods. In print the longer
  OVR `'“将临期有四个主日。” → ___'` wins, so print was already
  correct and is unchanged. Fix: added a NEW_OVR override in
  `new_tables_ko.py` with no trailing `。`
  (`'将临期有四个主日': '대림절에는 주일이 네 번 있어요'`), which wins
  over the base on merge. The bare key fires nowhere else (its only
  other occurrence is the content8.py stem, where the longer OVR wins
  first) — verified by fresh-copy transform diff: content8.py
  byte-identical.
- (b) Print P7 B2 gloss missing space: `tiver(결승에 대한 가정)` →
  `tiver (결승에 대한 가정)`. Fix: corrected the OVR value in
  `new_tables_ko.py`, regenerated `tables_ko.py`, re-ran transform on
  a fresh core copy — diff vs the shipped edition is exactly
  content7.py L52, all other files byte-identical. Re-rendered under
  the lock; P7 visually re-inspected (see above).
- (c) `.text.md` missing space before `(Página N)`, 8× (L439–446,
  all eight Frases lines, e.g. `…들어와요.(Página 3)`). Cause: the
  gold-quote lines carry `。(Página N)` in the core `.text.md`; the ko
  PUNCT map converts `。` → `.` but the space-before-`(` pass in
  `textmd49.py` only ran for Latin-script editions. Fix: added a
  ko-scoped pass in `textmd49.py`
  (`re.sub(r'(?<=\S)\(Página', ' (Página', t)`). Scoped to `(Página`
  deliberately: other no-space `(` in ko glosses (e.g.
  `수탉(아틀레치쿠 미네이루)`, `날짜(em 30 de novembro)`) match the
  print rendering as-is and are standard Korean usage — the
  proofreader did not flag them, and changing them in the `.text.md`
  alone would make the export drift from print.
- Re-export: diff vs the proofreader's pre-fix `.text.md` copy shows
  exactly the intended lines (L397, L439–446, L497) and nothing else.
  Verification after re-render: print `tiver(결승` = 0,
  `tiver (결승` = 1; `있어요..` = 0 in print, web and `.text.md`;
  word-char directly before `(Página` = 0 (12 `(Página` occurrences,
  all now spaced). All gates re-run post-fix (see Gate records above):
  run.py 0 overflow, gates 17/17, occlusion 0, p8 150/150 CLEAN,
  freeze 8/8, check_final49 diff 0, P8 min 10.125pt. The TO-FILL ×5
  items are untouched by this fix (still pending the 11-29 fill round).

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
tools/venv/bin/python transform.py . ko
tools/venv/bin/python make_gates.py . ko
tools/venv/bin/python run.py
tools/venv/bin/python gates.py
tools/venv/bin/python tools/boxtitle_check.py .
tools/venv/bin/python tools/occlusion_audit.py --selftest
tools/venv/bin/python tools/occlusion_audit.py <edition>/svg
tools/venv/bin/python tools/p8.py extract --p8 <edition>/svg/p8-avaliacao.svg --total 150
tools/venv/bin/python tools/p8.py compare --core-p8 core-pt/svg/p8-avaliacao.svg --edition-p8 <edition>/svg/p8-avaliacao.svg --total 150
tools/venv/bin/python tools/freeze.py baseline --build <edition> --core-svg <edition>/svg --out <scratch>/freeze-ko-self
tools/venv/bin/python tools/freeze.py diff --core-svg core-pt/svg --edition-svg <edition>/svg
# text.md (from scratch-pt-fanout):
tools/venv/bin/python textmd49.py core-pt/2026-w49-pt-zh-cn.text.md <edition> ko
# render (lock + ≥1500 MB available first):
tools/venv/bin/python render.py   # in the edition dir
tools/venv/bin/python tools/webpdf.py <edition>/svg <edition>/2026-w49-pt-ko.web.pdf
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
run.py TOTAL 150, 0 overflow (`run-ko-fix.log`); gates.py 17/17 PASS
(`gates-ko-fix.log`); boxtitle 0 DEFECT 0 OBSERVE (48 titles, 535 body
lines); occlusion selftest OK, 0 flags; p8 extract 150/150, compare vs
core CLEAN, keydiff=[137, 138]; freeze baseline 8/8 byte-identical,
freeze diff added CJK 3403 (the Korean translation), added Latin 128;
SVG p3 `a6be6b54…`, p4 `aee62108…` (only p3/p4 changed vs pre-fix).
Render 2026-11-24 02:44–02:45 UTC (lock 5s#12, pid 2207, 1,605 MB):
print 14,071,697 B, sha256
`9411799599656a05a792153c18c54b4463c9876f3fda681cf690760811848a87`
(pre-fix 14,071,691 B `1de6f45f…`); web 1,319,645 B, sha256
`3347c02afcd0796bb6fb7f93e70a4594ce4926ccd821bab3b8b1d9dbbd518b9a`
(pre-fix 1,319,639 B `936242f2…`); pdftotext 46,894/46,894 bytes,
diff 0; check_final49 pages 8/8, words 7065/7065, multiset-diff 0,
P8 min 10.125pt; text.md 37,326 B, sha256
`0d79985deff15cfb3df649abc7ce0a75f97d1180d72c1c803f318239b775901c`.
Fix check in rendered output: old strings `quarta, 26` / `qua 26` /
`sábado, 20` = 0 in print + web (plain and `-layout`); new `qui 26`,
`domingo, 20` present; `quinta, 26` wraps across two lines in the
article column (`na quinta,` + `26.`, SVG consecutive lines — single-line
grep 0 is the wrap, not a miss). TO-FILL ×5 unchanged. No visual
re-inspection of this edition's cards this round (change is 3 words on
P3/P4; core P3/P4 cards visually checked, no overflow); focused
re-proofread of all 11 editions pending (coordinator to dispatch).
