# WEEKLY-KIT — 2026-W48 ja-it (Italian explanations)

## 1. Identity

- Slug: `2026-w48-ja-it` — Japanese target text, Italian explanation layer.
- Issue: 2026-11-23..2026-11-29, VOL.5, 8 pages, 150 exercises.
- Levels: A2 48 / B1 73 / B2 29. Pages: 10/18/18/18/18/18/12/38.
- Types: fill-in 50, multiple choice 51, matching 12, sentence building 8,
  true/false 11, cloze 13, translation 4, writing 1. Model text 172 chars.
- Source: `production/2026-w48/core-ja/` (proofread-final, second independent
  round zero findings). Target-language text frozen; only the explanation
  layer rewritten in Italian. Core PDFs verified by SHA before starting
  (print `0b70bd49…`, web `bd44f1cf…`, manuscript `66b7bd89…`).

## 2. Build

- Mechanism: `scratch-fanout-ja/classify48.py` + `apply48.py` + `map-it.json`
  (222 keys: 85 reused from W47 map-it, 137 fresh) + `gates_ja.py` (11 gates).
  Map built with the generic `build_map.py`; `fresh_it.py` holds the 132
  fresh translations + META_IT + INSTR_IT + OVERRIDE_IT (4 entries — see §4).
- `run.py` exit 0, zero FLOW OVERFLOW / HEAD TOO WIDE, TOTAL 150, P8-keys
  ends y=2456 (first build, no shortening round needed — the P8 notes were
  written compact from the start and 4 long reuse values were pre-shortened
  via OVERRIDE_IT).
- Render: `render.py` (print PDF) + `tools/webpdf.py` (web PDF), under the
  W48 render lock; lock released immediately after. Two renders (second
  after the 提名 fix). They started with 769 MB / 967 MB available (below
  the 1.2 GB rule) but completed rc=0 with no OOM; PDFs verified by the
  full 11-gate run afterwards.
- Fix render (2026-11-17, proof D1, §4 item 5): 3rd render under the
  lock (grabbed 00:36:33Z, 991 MB available; it pre-render 1131 MB),
  render.py + webpdf.py rc=0; lock released 00:41Z after all four
  editions rendered.
- Reproduction: copy `core-ja` whole, run `apply48.py it`, run `run.py`,
  render under the lock, export `export_textmd48.py`.
- NOTE: re-running `apply48.py` re-copies core-ja over the edition dir and
  deletes `WEEKLY-KIT.md` — rewrite the KIT after the final apply.

## 3. Contents (same as core-ja)

- P1 lead: Labour Thanksgiving Day + Black Friday; sumo 4 at 8–1 after day 9;
  leaves moving to Tokyo. P2 Labour Thanksgiving + long weekend. P3 Black
  Friday + harvest. P4 sumo through day 9. P5 30 buzzwords + autumn leaves.
  P6 deep read: leaf season moves to Tokyo (chart 4/6/7/13/21 days).
  P7 language focus (3 levels, 3 themes) + error clinic + readers' corner
  (editor's sample + merged Italian disclosure, VOL.6 promise). P8 test +
  answers, writing topic 『私の11月の3連休』.
- Trend sources, images, captions: unchanged from core-ja (see core KIT §3, §6).

## 4. Findings fixed during this build (self-check)

1. Pre-shortened P8 notes (before the first build, de/es-style): 4 W47 reuse
   values are full sentences that would wrap to 2 lines on P8, shortened
   via OVERRIDE_IT (all measured 1 line with `svglib.wrap`):
   `流行语提名在11月5日（周四）发表` → `Nomination: giovedì 5 novembre`;
   `流行语提名在11月5日发表。` (E key 139) → `Nomination: 5 novembre.`;
   `到11月8日，岚山两成开始变色` → `20 % di Arashiyama in colore l'8
   nov.`; `反映今年社会的话语选出了30个` → `30 parole rispecchiano la
   società di quest'anno`. E key 140 stays a full sentence at 2 lines, no
   collision.
2. P1 word-box gloss and P2 strip gloss written short from the start (es
   lesson): `勤劳感谢＝ 11月23日，向劳动者说谢谢的节日。` →
   `Festa del ringraziamento = 23 novembre.` (1 line); `感恩节次日的大减价`
   → `i saldi dopo il Ringraziamento` (1 line in the strip, verified on a
   2× crop).
3. Classifier-miss keys (shared, found 2026-11-16): the P7 clinic note
   `「ました」后面不要再加「です」。` → `Dopo 「ました」 non si aggiunge
   「です」.` (fresh) and the P8 answers header → `答え　Risposte —
   raggruppate per pagina; trova solo il tuo numero` (reused from W47
   map-it). Both re-verified visually on the P7 and P8 cards.
4. One leftover Chinese gloss found later, during the pt self-read
   (2026-11-16): P7 B1 word list `b.bridge("ノミネート 提名")` shipped
   untranslated in this edition too. Root cause: 提/名 are script-neutral
   (identical in simplified/traditional), so neither the OpenCC marker set
   nor the `leftover_zh` gate catches them; differential check of all 628
   literals proved it the ONLY such miss. Fixed to `ノミネート nomina`
   via a new OVERRIDE_IT entry — the W47 map-it value for this key is the
   WRONG English word `nomination`, so reuse would have kept the error
   (and W47's issued ja-it P7 does carry `nomination` — out of scope, W47
   not touched). The key was added to `build_map.py` MISSES (map 221 →
   222 keys). Re-rendered, re-gated, re-verified visually (P7 B1 crop);
   `grep -c 提名` on the final text.md = 0.
5. Independent-proof D1 (2026-11-16, PROOF-REPORT.md §2): P7 error
   clinic note 2 wrapped to 2 lines, the 2nd line only `す」.`
   (`Dopo 「ました」 non si aggiunge 「で` / `す」.`). Fixed by
   shortening the note to `Dopo 「ました」, niente 「です」.`
   (content7.py:67; pre-verified 1 line with `svglib.wrap`). Re-rendered,
   re-gated 11/11, re-viewed P7: the note is now a single line, no
   orphan, no other change on the page. SVG line-group check: y=600.5
   single line; `^す」.$` 0 in text.md; new print-PDF text layer line
   1620 carries the full note.

## 5. Gates (final run, fix-gates-final-it.log, 2026-11-17) — ALL OK

- occlusion 0 flags, selftest True.
- p8 extract 150/150; p8 compare CLEAN, keydiff exactly [137, 138, 139, 140].
- freeze repro 8/8 (direct sha256); freeze diff CJK added 13
  (8× U+3000 footer-separator artifact + ノミネート quoted in a note),
  unexplained 0.
- ja checks: golden phrases BARE 2× each (8/8), kinsoku 0, chart rects
  1544/160, 1594/240, 1644/280, 1694/520, 1744/840.
- text layers print/web: 8/8 pages, 3892/3892 words, multiset-diff 0.
- P8 answer-zone min font 9.975pt (spans 270).
- P8 chips core = edition {A2 9, B1 22, B2 4}.
- §1.1 audit: paper #fbfaf6 8×, VOL.5, no old gold/brick, no `·` in footer;
  VOL.4 occurs once, only as the frozen P4 body reference 前号（VOL.4）.
- leftover_zh: 0 marker chars in build sources + text.md.
- Visual: all 8 cards re-viewed from the NEW print PDF after the fix;
  P7 clinic note 2 single line, no orphan; no new overflow/overlap/
  truncation/orphan on any page. Zero findings.
- Self-read: full `2026-w48-ja-it.text.md` (3595 lines) re-exported after
  the fix; zero remaining findings. All 150 answers present, keys 113–150
  re-verified against the registry via p8 compare CLEAN.
- Residual Chinese sweep: 0 simplified-only markers in text.md and in all
  content files (OpenCC-derived gate set).

## 6. Artifacts

- Print PDF `Lucerna-VOL5-JA-IT.pdf`: 21,911,995 bytes,
  SHA-256 `f7ca5aa32fe31e9e36b482ebf347afbbb73bfdb09df09ec18fd1dd94a62f4f30`.
- Web PDF `Lucerna-VOL5-JA-IT-web.pdf`: 3,195,394 bytes,
  SHA-256 `4fe815d367bf7389d84202910660512ab63acddfa3a6a8388e888662956cbab7`.
- Text `2026-w48-ja-it.text.md`: 49,943 bytes,
  SHA-256 `5ff07eba8f24842a2906fb99096c698698c0a05807ecb4b89970d48213d2a88e`.
- ABSTRACT.txt (Italian, one line): see file in edition dir.

## 7. Proofread record

- Core-ja: second independent round, zero findings (PROOF-NOTES.md).
- This edition: builder self-check zero findings after fixes 1–5 above.
- Independent proofread (PROOF-REPORT.md, 2026-11-16): 1 D — P7 clinic
  note 2 orphan line, fixed 2026-11-17 (see §4 item 5), re-gated 11/11,
  re-viewed 8/8, zero remaining findings.
- Independent proofread, second round: pending coordinator assignment.
