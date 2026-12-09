# FIX5-LOG — 2026-w51-pt-ko (P4 strip dates + Q98 key singular → plural)

Date: 2026-12-09. Fix agent: scratch-fix-pt-ko-final-dec08.
Status: In-map fix of two defects found after round-3 FINAL (per parent
decision 2026-12-09 00:35 UTC, recorded in the run-log + brief
`brief-fix-pt-final8-strip-q98-dec08.md`). Core-pt NOT touched. The
edition is FINAL but UNPUBLISHED — fix before push; no correction
commit needed. Next round: R4 (fresh full proofread).

## Defect 1 — Q98 key singular, stem demands plural

Stem (P6 D): "As ___ por covid-19 estão crescendo em dez estados."
Key 98 was singular "internação"; the article itself says "as
internações … estão crescendo".

## Defect 2 — P4 day-strip dates wrong for two rows

"O FIM DA TEMPORADA, DIA A DIA" listed both Benfica 4 × 0 Nacional and
Grêmio 1 × 0 Mirassol as "Dom 06.12". Both were played on other days.
Article bodies are correct; strip-only. The other 5 strip rows were
verified correct (pt-fr R4) and are untouched.

## Independent web verification (before any change)

- Benfica 4 × 0 Nacional — **Saturday 5 December 2026**, Primeira Liga
  matchday 13, kick-off 15:30 UTC, Estádio da Madeira. Sources:
  sportmetrics.org ("Benfica won 4–0 away at Nacional in Primeira Liga
  on Saturday 5 December 2026"), sportinglife.com (05/12/26,
  2026-12-05T15:30:00Z), OneFootball (published 2026-12-05T17:41:12Z),
  Sky Sports live commentary 05.12.2026.
- Grêmio 1 × 0 Mirassol — **Wednesday 2 December 2026**, Brasileirão
  round 38, Arena do Grêmio, Gustavo Martins 67'. Sources:
  sportradar.com ("Matchday 38 on Wednesday, 2 December 2026 …
  Winner: Gremio … 1-0"), fifa.com ("Regular Season ● 02 Dec 2026"),
  flashscore (02.12.2026 19:30), OneFootball (published
  2026-12-03T02:32:12Z, "beat Mirassol 1-0 on Wednesday").

## Fix applied (in-map, core-pt untouched)

- `content56.py:234` only: key `"internação"` → `"internações"`, note
  `"internação = 치료를 위해 병원에 입원하기"` →
  `"internações = 치료를 위해 병원에 입원하기"` (Korean gloss kept in
  its mass-noun form). Word-bank stays singular citation form:
  `content56.py:126` gloss and `:231` bridge untouched.
- `2026-w51-pt-ko.text.md:1229`: `98. [B2] 문장 완성 — internação
  (internação = …)` → `… — internações (internações = …)`.
- `content34.py:153-158` strip rows: Benfica row `Dom 06.12` →
  `Sáb 05.12`; Grêmio row `Dom 06.12` → `Qua 02.12`; rows reordered
  so the strip stays chronological (Qua 02.12 Flamengo, Qua 02.12
  Grêmio, Sáb 05.12 Braga/Porto, Sáb 05.12 Benfica, Dom 06.12
  Palmeiras, Dom 24.01 Supercopa). Same reorder applied to the strip
  block in `text.md:443-471`. No other line touched.
- `content8.py` untouched — Q150 condition still `== "글쓰기"`
  (`:139`), in sync with `:111`; no regression (see gates §7/§10).
- Re-ran `run.py` (registry 150, levels A2 48 / B1 71 / B2 31, types
  문장 완성 74 / 객관식 49 / 단어 연결하기 12 / 문장 만들기 7 /
  참/거짓 3 / 다시 쓰기 4 / 글쓰기 1 — identical to FIX4).
  SVG hash check vs pre-fix: exactly 2 SVGs changed, p4 + p8
  (p6 unchanged: the P6 exercise shows only the blank stem, the key
  lives in P8 answers). Re-rendered under the render lock (waiter
  protocol, atomic noclobber claim, released my own lock; waited
  behind fix-pt-ja-final4-dec08 then fix-pt-de-final4-dec08):
  `render.py` (exit 0) + `tools/webpdf.py` (exit 0, 51,297 text bytes).

## New SHAs (verified after render)

| File | sha256 | Bytes |
|---|---|---|
| `2026-w51-pt-ko.text.md` | `237e575de1d6f446ba35d11c06c2bc369a6cf54a992c63d052c04170b83153e5` | 52,814 — NEW (+3: `ões` ×2 in Q98 line, strip reorder is length-neutral) |
| `Lucerna-VOL8.pdf` (print) | `9515ed455676feb1298f31111a08b577fcf4c93e007fc1406cdd09d6e37fcd68` | 13,158,607 — NEW |
| `Lucerna-VOL8.web.pdf` | `e069572e4baff2c44d1a1241d46e787bd99a39b4757ed5daae158765cf6da4bf` | 1,312,751 — NEW |
| `ABSTRACT.txt` | `b9be4fcfa2da951f0173eef92f80218913e4dacb9316babefb86643d55381fec` | 403 — UNCHANGED |

## Verification (all gates re-run on the new render; logs in scratch-fix-pt-ko-final-dec08)

- Rendered P4 strip **visually confirmed** on `cards/p4-esporte.png`
  (crop `p4-strip-crop.png` in scratch): `Qua 02.12 — Grêmio 1 × 0
  Mirassol`, `Sáb 05.12 — Benfica 4 × 0 Nacional`, chronological
  order, other 5 rows unchanged.
- Print pdftotext strip check: `Sáb 05.12` ×2, `Qua 02.12` ×2,
  `Dom 06.12` ×1 (Palmeiras row only); row-date lookup confirms
  Benfica → Sáb 05.12, Grêmio → Qua 02.12.
- `freeze.py baseline` (edition): **8/8 SVGs byte-identical**
  (repointed files: dump_reg.py only).
- `freeze.py diff` core-vs-edition: added CJK **3,540** (same as
  FIX4), added Latin 284, removed 368. Delta vs the FIX4 diff,
  computed entry-by-entry: **P4 only** added `Qua 02.12` + `Sáb 05.12`
  and removed 2× `Dom 06.12`; **P8 only** `98. internação — …` →
  `98. internações — …`; P1–P3, P5–P7 zero change.
- `p8.py compare` core-p8 vs edition-p8: **CLEAN**, core 150 noted,
  edition 150 noted, missing=[], extra_count=0, **keydiff=[98]**
  (deliberate, this fix — the only key difference). Independent
  `p8.py extract` on the edition P8: noted set **150/150**.
- `occlusion_audit.py`: selftest OK (all 6 planted classes fired),
  **0 flags**.
- `boxtitle_check.py`: 20 titles, 467 body lines, **0 DEFECT,
  0 OBSERVE, 0 marginal** (same as FIX4).
- `spill_sweep.py`: 31 boxes, 94 candidates, **0 SPILL, 94 OBSERVE**
  (same adjudication as FIX4).
- `pdftotext` print vs web: **byte-identical** raw (51,297 bytes)
  and `-layout` (108,436 bytes). Both PDFs 8 pages, 1462.5 × 2025 pts.
  Q98 plural line `98. [B2] 문장 완성 — internações` occurs in print
  pdftotext; Q150 line `150. ✓ 아래 모범 글 (100단어)` still present;
  raw key `Texto modelo abaixo` occurs **0** times.
- P8 true last baseline: SVG max non-footer text y **2537.09**
  (22.91 inside the 2560 guide; identical to FIX4), PDF last content
  span origin 1902.82 pt; P8 min font **10.125 pt** (same as core;
  above the §1.1 concession floor 9.75 pt).
- D2 junctions re-measured on the final render cards: **163
  junctions, 0 at ≤1 px, 0 unmeasured; min gap 4 px** (same as FIX4).
- Registry re-dumped in a separate process: 150 entries, key
  mismatches vs core **only Q98** (`internação` vs `internações`);
  Q98 `{n: 98, page: 6, level: B2, type: 문장 완성, key: internações,
  note: internações = 치료를 위해 병원에 입원하기}`; Q150 unchanged
  `{n: 150, page: 8, level: B1, type: 글쓰기, key: Texto modelo
  abaixo, note: 아래 모범 글 (100단어)}`; all 150 notes contain
  Hangul. The dump re-saved the SVGs byte-identical (hashes verified
  before/after).

## Notes

- Both defects are wrong in **core-pt and all 11 pt editions** (the
  strip rows and the Q98 singular key come from the core). This fix is
  in-map for pt-ko only, per the parent decision; sibling editions are
  being fixed by their own agents under the same brief.
- First gates run failed on a script bug (SVG "after" hashes carried a
  `svg/` path prefix, so all 8 lines diffed); the content was correct
  — fixed the path prefix, re-ran, gates exit 0. The freeze-diff delta
  helper in the gates script also hit `TypeError: unhashable dict`
  (added_strings are dicts); the delta was recomputed separately with
  JSON-keyed counters and is reported above.
- No git operations, no publish, no weekly-direct contact, nothing
  deleted. Only `content56.py` (1 line), `content34.py` (strip rows),
  `text.md` (Q98 line + strip block), the 2 changed SVGs (p4, p8),
  the 8 PNG cards and the 2 PDFs changed in the edition dir.
