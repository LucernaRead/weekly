# WEEKLY-KIT — 2026-W48 ja-es (Spanish explanations)

## 1. Identity

- Slug: `2026-w48-ja-es` — Japanese target text, Spanish explanation layer.
- Issue: 2026-11-23..2026-11-29, VOL.5, 8 pages, 150 exercises.
- Levels: A2 48 / B1 73 / B2 29. Pages: 10/18/18/18/18/18/12/38.
- Types: fill-in 50, multiple choice 51, matching 12, sentence building 8,
  true/false 11, cloze 13, translation 4, writing 1. Model text 172 chars.
- Source: `production/2026-w48/core-ja/` (proofread-final, second independent
  round zero findings). Target-language text frozen; only the explanation
  layer rewritten in Spanish. Core PDFs verified by SHA before starting
  (print `0b70bd49…`, web `bd44f1cf…`, manuscript `66b7bd89…`).

## 2. Build

- Mechanism: `scratch-fanout-ja/classify48.py` + `apply48.py` + `map-es.json`
  (222 keys: 90 reused from W47 map-es, 132 fresh) + `gates_ja.py` (11 gates).
  Map built with the generic `build_map.py`; `fresh_es.py` holds the 132
  fresh translations + META_ES + INSTR_ES + OVERRIDE_ES (empty — P8 notes
  were written compact from the start, de/fr-style).
- `run.py` exit 0, zero FLOW OVERFLOW / HEAD TOO WIDE, TOTAL 150, P8-keys
  ends y=2471 after the P8 shortening round (first build y=2569, 1 warning).
- Render: `render.py` (print PDF) + `tools/webpdf.py` (web PDF), under the
  W48 render lock; lock released immediately after each render. Three renders
  (second after the P2-strip fix below, third after the 提名 fix). Renders
  started with 639 MB / 470 MB / 855 MB available (below the 1.2 GB rule)
  but completed rc=0 with no OOM;
  PDFs verified by the full 11-gate run afterwards.
- Fix render (2026-11-17, proof D1, §4 item 6): 4th render under the
  lock (grabbed 00:36:33Z, 991 MB available; es pre-render 895 MB),
  render.py + webpdf.py rc=0; lock released 00:41Z after all four
  editions rendered.
- Reproduction: copy `core-ja` whole, run `apply48.py es`, run `run.py`,
  render under the lock, export `export_textmd48.py`.
- NOTE: re-running `apply48.py` re-copies core-ja over the edition dir and
  deletes `WEEKLY-KIT.md` — rewrite the KIT after the final apply.

## 3. Contents (same as core-ja)

- P1 lead: Labour Thanksgiving Day + Black Friday; sumo 4 at 8–1 after day 9;
  leaves moving to Tokyo. P2 Labour Thanksgiving + long weekend. P3 Black
  Friday + harvest. P4 sumo through day 9. P5 30 buzzwords + autumn leaves.
  P6 deep read: leaf season moves to Tokyo (chart 4/6/7/13/21 days).
  P7 language focus (3 levels, 3 themes) + error clinic + readers' corner
  (editor's sample + merged Spanish disclosure, VOL.6 promise). P8 test +
  answers, writing topic 『私の11月の3連休』.
- Trend sources, images, captions: unchanged from core-ja (see core KIT §3, §6).

## 4. Findings fixed during this build (self-check)

1. P8-keys overflow (first build): 14 entries wrapped to 2 lines, P8-keys
   ended y=2569 (bottom 2540). Shortened 4 notes, all measured 1 line with
   `svglib.wrap` before applying: `劳动感谢日在11月23日（周一）` →
   `Día de Acción de Gracias: 23 de noviembre (lun.)` (4 entries);
   `劳动感谢日在11月23日` → `Día de Acción de Gracias: 23 de noviembre`
   (2 entries); `黑色星期五大减价约从2016年起在日本流行` → `Las rebajas
   del Black Friday llegaron a Japón hacia 2016`; `勤労感謝の日＝向劳动者
   说谢谢的日子 c` → `勤労感謝の日 = día para dar las gracias a los
   trabajadores c`. E key 139 kept as `Nominaciones: 5 de noviembre.`
   (already short); E key 140 stays a full sentence at 2 lines, no
   collision. Second build: zero warnings, P8-keys ends y=2471.
2. Occlusion (first gates run): 1 LINEX flag — P1 word-box gloss
   `Día de Acción de Gracias por el Trabajo = 23 de noviembre, un día
   para dar las gracias a los trabajadores.` wrapped to 3 lines and the
   last line `trabajadores.` crossed the caption ink below. Shortened to
   `Día de Acción de Gracias por el Trabajo = 23 de noviembre.` (2 lines
   at 423px, verified with `svglib.wrap`); occlusion 0 on re-run. The
   full `un día para dar las gracias a los trabajadores` sense is kept in
   the P2 strip gloss and the P7 golden phrase.
3. P2 words-strip box 4 overflow: gloss `las grandes rebajas del día
   después de Acción de Gracias` wrapped to 2 lines and `Acción de
   Gracias` escaped below the fixed 150px box (same defect class as en's
   P2 box 2 and fr's P2 box 4; fixed-height boxes do not warn on
   overflow). Shortened to `las rebajas después de Acción de Gracias`
   (1 line at 380–440px, verified with `svglib.wrap`); the key
   `感恩节次日的大减价` is used only in content12.py:225 (the strip), so
   the P3/P8 match keys with the same phrase were untouched. Re-rendered;
   all four glosses now 1 line inside their boxes (re-verified on a 2×
   crop).
4. Classifier-miss keys (shared, found 2026-11-16): the P7 clinic note
   `「ました」后面不要再加「です」。` → `Después de 「ました」 no se
   añade 「です」.` (fresh) and the P8 answers header → `答え
   Respuestas: agrupadas por página; solo busca tu número` (reused from
   W47 map-es). Both re-verified visually on the P7 and P8 cards.
5. One leftover Chinese gloss found later, during the pt self-read
   (2026-11-16): P7 B1 word list `b.bridge("ノミネート 提名")` shipped
   untranslated in this edition too. Root cause: 提/名 are script-neutral
   (identical in simplified/traditional), so neither the OpenCC marker set
   nor the `leftover_zh` gate catches them; differential check of all 628
   literals proved it the ONLY such miss. Fixed to
   `ノミネート nominación` (W47 reuse value, verified correct); the key
   was added to `build_map.py` MISSES (map 221 → 222 keys). Re-rendered,
   re-gated, re-verified visually (P7 B1 crop); `grep -c 提名` on the
   final text.md = 0.
6. Independent-proof D1 (2026-11-16, PROOF-REPORT.md §2): P7 error
   clinic note 2 wrapped to 2 lines, the 2nd line only `す」.`
   (`Después de 「ました」 no se añade 「で` / `す」.`). Fixed by
   shortening the note to `Tras 「ました」 no se añade 「です」.`
   (content7.py:67; pre-verified 1 line with `svglib.wrap`). Re-rendered,
   re-gated 11/11, re-viewed P7: the note is now a single line, no
   orphan, no other change on the page. SVG line-group check: y=600.5
   single line; `^す」.$` 0 in text.md; new print-PDF text layer line
   1619 carries the full note.

## 5. Gates (final run, fix-gates-final-es.log, 2026-11-17) — ALL OK

- occlusion 0 flags, selftest True.
- p8 extract 150/150; p8 compare CLEAN, keydiff exactly [137, 138, 139, 140].
- freeze repro 8/8 (direct sha256); freeze diff CJK added 13
  (8× U+3000 footer-separator artifact + ノミネート quoted in a note),
  unexplained 0.
- ja checks: golden phrases BARE 2× each (8/8), kinsoku 0, chart rects
  1544/160, 1594/240, 1644/280, 1694/520, 1744/840.
- text layers print/web: 8/8 pages, 4083/4083 words, multiset-diff 0.
- P8 answer-zone min font 9.975pt (spans 271).
- P8 chips core = edition {A2 9, B1 22, B2 4}.
- §1.1 audit: paper #fbfaf6 8×, VOL.5, no old gold/brick, no `·` in footer;
  VOL.4 occurs once, only as the frozen P4 body reference 前号（VOL.4）.
- leftover_zh: 0 marker chars in build sources + text.md.
- Visual: all 8 cards re-viewed from the NEW print PDF after the fix;
  P7 clinic note 2 single line, no orphan; no new overflow/overlap/
  truncation/orphan on any page. Zero findings.
- Self-read: full `2026-w48-ja-es.text.md` (3601 lines) re-exported after
  the fix; zero remaining findings. All 150 answers present, keys 113–150
  re-verified against the registry via p8 compare CLEAN.
- Residual Chinese sweep: 0 simplified-only markers in text.md and in all
  content files (OpenCC-derived gate set).

## 6. Artifacts

- Print PDF `Lucerna-VOL5-JA-ES.pdf`: 21,920,121 bytes,
  SHA-256 `b615fd9d382dad73ec6357bbdf90bd1dc26986c8faa31447253d8265ad1ddfc8`.
- Web PDF `Lucerna-VOL5-JA-ES-web.pdf`: 3,202,911 bytes,
  SHA-256 `278305eee114e4525c1fba91f2b54c89dec0b0c79ec910e1e080aec76c38cbf8`.
- Text `2026-w48-ja-es.text.md`: 50,313 bytes,
  SHA-256 `30b87513913d1daabd2b3f4415650e972a34446e6c3c2d7c09c78cffc7e3d536`.
- ABSTRACT.txt (Spanish, one line): see file in edition dir.

## 7. Proofread record

- Core-ja: second independent round, zero findings (PROOF-NOTES.md).
- This edition: builder self-check zero findings after fixes 1–6 above.
- Independent proofread (PROOF-REPORT.md, 2026-11-16): 1 D — P7 clinic
  note 2 orphan line, fixed 2026-11-17 (see §4 item 6), re-gated 11/11,
  re-viewed 8/8, zero remaining findings.
- Independent proofread, second round: pending coordinator assignment.
