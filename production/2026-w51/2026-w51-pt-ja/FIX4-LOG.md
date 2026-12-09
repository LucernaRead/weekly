# FIX4-LOG — W51 2026-w51-pt-ja (FINAL-edition fix, 2026-12-09)

Agent: fix-pt-ja-final4-dec08. Basis: parent decision 2026-12-09 00:35 UTC
(recorded in run-log + brief
`hidden_files/w51/brief-fix-pt-final8-strip-q98-dec08.md`) — CORRECT
in-map per edition, core-pt NOT touched. This edition is FINAL but
UNPUBLISHED (no pt edition under `weekly-direct/issues/2026-w51/`), so
the fix lands before its push; no correction commit is needed for it.
Nothing else was altered. No commit, push or publication (out of scope);
no other edition touched; nothing deleted; no git operations; no
index.json edits.

## 0. Pre-fix verification (SHAs on disk, coordinator-verified 00:30 UTC)

All 4 matched the brief table before any edit:

| file | bytes | sha256 |
|---|---|---|
| `2026-w51-pt-ja.text.md` | 51,953 | `078e3009c337dda266bfa055397f513f51e86ab6b491d757bb205c83c70ad4ee` |
| `Lucerna-VOL8.pdf` | 12,758,682 | `f62bfb1dc402dbfcb78640ddb28c07f427ff2900d702d4875c8846d96b626a0a` |
| `Lucerna-VOL8.web.pdf` | 1,368,022 | `e2e8ef883151aa7aa2d4e49e9d979deb991af6e62eb8fe5e4fa587d4e7ad8874` |
| `ABSTRACT.txt` | 493 | `f9c45c0ea598d99c7e5b9bb4cc8d9deed673758c6cd701fcf211350ec1b527ab` |

Q98 :1229 confirmed SINGULAR on disk before the fix:
`98. [B2] 文の完成 — internação (internação＝治療のための入院)` —
the parent premise that pt-ja already carried the plural was wrong;
disk verification corrected it (per the brief).

## 1. Defect 1 — Q98 key singular → plural

- Stem (P6 D): "As ___ por covid-19 estão crescendo em dez estados."
  The article itself says "as internações … estão crescendo"; the key
  must be plural to agree with "As ___ … estão crescendo".
- Fix IN-MAP, `content56.py:234` only:
  key `internação` → `internações`,
  note `internação＝治療のための入院` → `internações＝治療のための入院`
  (Japanese gloss kept, mass-noun form unchanged).
- NOT changed, per the brief: word-bank gloss (`content56.py:126`,
  `internação — 治療のための入院 · …`) and D-section bridge
  (`content56.py:231`, `枠の言葉を使いましょう：internação · …`) stay
  singular citation form — verified still singular in the new text.md
  (:669, :773).
- Core-pt NOT touched. The same wrong singular key is in core-pt and
  all 11 pt editions (noted, not touched — sibling fix agents handle
  their own editions).

## 2. Defect 2 — P4 strip dates (both verified independently on the web BEFORE changing)

- **Benfica 4 × 0 Nacional**, strip said "Dom 06.12" → **"Sáb 05.12"**.
  Verified: CD Nacional site ("saiu derrotada, este sábado, frente ao
  SL Benfica, por 0-4, em encontro da 13.ª jornada", published
  2026-12-05T18:42:40Z); 24horas.pt ("este sábado, dia 5, … 13.ª
  jornada"); LiveScore ("Sat Dec 05 2026", kick-off 2026-12-05T15:30Z);
  sportmetrics.org ("Saturday 5 December 2026, 15:30 UTC", matchday 13).
  Calendar check: 2026-12-05 is a Saturday.
- **Grêmio 1 × 0 Mirassol**, strip said "Dom 06.12" → **"Qua 02.12"**.
  Verified: Sportradar ("Wednesday, 2 December 2026", "Matchday 38",
  1–0); OneFootball ("GRÊMIO 1 x 0 MIRASSOL, Campeonato Brasileiro –
  38ª rodada, Data e horário: 02/12/2026 (quarta-feira), às 21h30");
  VAVEL ("Na noite desta quarta-feira (2), o Grêmio venceu o Mirassol
  … por 1 a 0 … pela última rodada"). Calendar check: 2026-12-02 is a
  Wednesday.
- Fix IN-MAP, `content34.py:153–159` only: the two rows were listed
  separately (not merged into the existing same-date rows) and the strip
  re-ordered chronologically, still 7 rows, same layout (row height and
  count unchanged, so nothing below the strip moves):

  ```
  Sáb 21.11  Brasileirão  Palmeiras 1 × 1 Flamengo — o título é decidido
  Qua 02.12  Brasileirão  Flamengo 0 × 0 Chapecoense — a festa da taça no Maracanã
  Qua 02.12  Brasileirão  Grêmio 1 × 0 Mirassol — o Grêmio se salva; Botafogo e Inter caem
  Sáb 05.12  Portugal     Braga vence; Porto 2 × 2 Santa Clara
  Sáb 05.12  Portugal     Benfica 4 × 0 Nacional
  Dom 06.12  Copa do Brasil  Palmeiras 2 × 1 Grêmio — o penta, no Mané Garrincha
  Dom 24.01  Supercopa 2027  Flamengo × Palmeiras — o primeiro título do ano (prévia)
  ```
- NOT changed: the other 5 strip rows (verified correct by pt-fr R4);
  the P4 article body ("Na jornada do fim de semana de 5 e 6 de
  dezembro, o Braga venceu…, o Porto empatou…, e o Benfica goleou o
  Nacional por 4 a 0" — correct as written, weekend of 5–6 Dec) and
  "o Grêmio se salvou ao vencer o Mirassol por 1 a 0" (no date stated).
- Core-pt NOT touched. Both wrong strip dates are also wrong in core-pt
  and all 11 pt editions (noted, not touched).

## 3. Source changes (2 lines, 2 files — in-map only)

| # | Location | Old → New |
|---|---|---|
| 1 | `content56.py:234` Q98 key + note | `internação` / `internação＝治療のための入院` → `internações` / `internações＝治療のための入院` |
| 2 | `content34.py:153–159` P4 strip | Benfica row "Dom 06.12" → "Sáb 05.12"; Grêmio row "Dom 06.12" → "Qua 02.12"; rows re-ordered chronologically (7 rows, layout unchanged) |

## 4. Re-export + re-render

- text.md re-exported with the fix3 export script
  (`scratch-fix-pt-ja-r3-dec08/export_text_fanout_fix3.py`, copied to
  this scratch as `export_text_fanout_fix4.py`): diff OLD × new is
  exactly the strip reorder (Grêmio block moved under "Qua 02.12",
  Benfica date "Dom 06.12" → "Sáb 05.12") + the Q98 :1229 line;
  150 exercises; registry keydiff vs core **[98]** (deliberate).
  New size 51,956 B (was 51,953; +3 = plural key/note + "Sáb" accent).
  Line count unchanged at 1,333.
- Render under the shared lock (`tools/render.lock.d/owner.txt`):
  holder `fanout-nl-it-dec08` (pid 33902, started 00:14:41Z) was dead
  and 2,017 s old — the driver removed it as stale per protocol, claimed
  as `fix-pt-ja-final4-dec08` 00:33:37Z, released 00:36:07Z. Memory
  available 1,465 MB (≥500 MB required). Driver:
  `render_driver_fix4.sh` (run.py → render.py → webpdf.py, all under
  the one lock hold).
- `run.py`: rc=0, **0 FLOW OVERFLOW / 0 HEAD TOO WIDE**, TOTAL 150
  (A2 48 / B1 71 / B2 31), model words 100. Log: `run-fix4.log`.
- SVGs: only `p4-esporte` and `p8-avaliacao` changed hash; P1/P2/P3/
  P5/P6/P7 byte-identical. (P6 is unchanged by design: the Q98 key and
  note print only on P8; P6 shows the stem with a blank plus the
  unchanged singular word-bank — same as the fix3 Q127/Q92 note change,
  which also left P6 identical. The P6 article body already contains
  the plural "internações".)

## 5. Verification of the fix spots (mechanical + visual)

- Rendered P4 strip viewed on the new card crop (`qc-p4-strip-fix4.png`):
  all 7 rows in chronological order — "Qua 02.12 … Grêmio 1 × 0
  Mirassol", "Sáb 05.12 … Benfica 4 × 0 Nacional" — no overflow, note
  intact below the table.
- Rendered P8 viewed on the new card crop (`qc-p8-q98-fix4.png`):
  `98. internações — internações＝治療のための入院`, neighbours 97/99/
  100 unchanged.
- Kinsoku sweep over the NEW shipped SVGs (`kinsoku_sweep_fix4.py`,
  same v6 method as fix3, targets re-pointed at the two fixes):
  **1,507 visual lines on 8 pages: 0 violations** — no line starts with
  closing punctuation, none ends with an opening bracket. All fix spots
  located on clean lines (Benfica row y=1341 with "Sáb 05.12" at the
  same y; Grêmio row y=1253 with "Qua 02.12" at the same y; Q98 on P8
  y=1893.5). Old Q98 singular line absent from text.md.
  Log: `kinsoku_sweep_fix4.log`. The R4 kinsoku result (0 violations)
  still stands — no regression.

## 6. Gates (re-run after the fix, on the new artifacts)

- `freeze.py baseline` (edition, from its own sources): **8/8 SVGs
  byte-identical**, rc=0. Log: `freeze-fix4.log`.
- `freeze.py diff` (core → edition, non-strict): rc=0; added CJK
  **3865** (unchanged from fix3), added Latin strings 286 (was 284 —
  the +2 is exactly the P4 strip now carrying "Sáb 05.12" and
  "Qua 02.12" twice each; P4 +62/−36 vs fix3 +60/−34, all other pages
  identical to fix3). Log: `freeze-diff-fix4.log`.
- `p8.py extract --total 150`: **150/150**. `p8.py compare` vs the
  rebuilt core p8 (`freeze-true/svg/`): **CLEAN, missing=[] extra_count=0
  keydiff=[98]** (deliberate, §1), rc=0. Logs: `p8-extract-fix4.log`,
  `p8-compare-fix4.log`.
- `occlusion_audit.py`: selftest OK (all 6 planted classes fired),
  **0 flags**, rc=0. Logs: `occlusion-selftest-fix4.log`,
  `occlusion-fix4.log`.
- pdftotext print vs web: **byte-identical** (plain 50,806 B; `-layout`
  107,481 B). Both PDFs 8 pages, 1462.5×2025 pt.
- P8 (PyMuPDF, both PDFs): min font **10.125 pt** (above the 9.75 pt
  floor), true last baseline (max span origin y) **1968.0 / 2025 pt**
  (57 pt spare) — unchanged from fix3.
- Q150 regression (both PDFs): `150. ✓ モデル文は下（100語）` 1×,
  `Texto modelo abaixo` 0×. Q98 in print text: `98. internações` 1×,
  singular `98. internação ` 0×. Untouched.
- `WEEKLY-KIT.md`: Deliverables SHAs/sizes updated to the new files;
  freeze-diff totals, p8 compare keydiff, export/pdftotext numbers
  updated to the re-measured values; fix4 history entry added. No stale
  SHA or size remains in the KIT (grep-verified).
- Core-pt untouched: shipped `core-pt/svg/p8-avaliacao.svg` still
  `aba91276bff825bb831611f54aad4929fd25d943b347f75c31d325ea6ffaa985`
  (fix3-verified value); core file mtimes all pre-date this fix
  (2026-12-07).

## 7. SHAs (4 files)

| file | bytes | sha256 |
|---|---|---|
| `2026-w51-pt-ja.text.md` (NEW) | 51,956 | `e82f0b32452883db0fe77df43e8bb1376b64062a1fdf898a046bc4154f877caa` |
| `Lucerna-VOL8.pdf` (NEW) | 12,758,685 | `04d46fc67a40b6ed33989cab8c63c3c7fbc24b839968fe2fb9124d15c61a9bb7` |
| `Lucerna-VOL8.web.pdf` (NEW) | 1,368,020 | `217df9bd45ede17ef3c7bfbd2503b092c6b0b7d7eb5450f3ea8a18a91279a377` |
| `ABSTRACT.txt` (UNCHANGED) | 493 | `f9c45c0ea598d99c7e5b9bb4cc8d9deed673758c6cd701fcf211350ec1b527ab` |

Previous (pre-fix4): text.md `078e3009…` (51,953 B); print
`f62bfb1d…` (12,758,682 B); web `e2e8ef88…` (1,368,022 B).

## 8. Next step

After this fix, a NEW full independent proofreading round (round 5,
SOP §8.4) is required on the new render — this log is not a FINAL.

Scratch for this fix:
`hidden_files/w51/scratch-fix-pt-ja-final-dec08/` (export script +
log, render driver + logs, sweep script + log, gate logs, SHA
snapshots, QC crops, OLD text.md copy).
