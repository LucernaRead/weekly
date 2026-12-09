# FIX3-LOG — 2026-w51-pt-es (round-3 fix, 2026-12-09)

Agent: fix-pt-es-final3-dec08. Scratch:
`goals/lucernaread-social-media-operations/hidden_files/w51/scratch-fix-pt-es-final-dec08/`
(all scripts / logs / intermediates there; nothing in /tmp).

Per parent brief
`hidden_files/w51/brief-fix-pt-final8-strip-q98-dec08.md` (parent decision
2026-12-09 00:35 UTC): correct IN-MAP per edition, core-pt NOT touched.
This edition is FINAL but UNPUBLISHED — fix before its push; no
correction commit needed. Next round: R4.

Pre-fix SHAs verified on disk before starting (all 4 matched the brief
table; the text file is named `2026-w51-pt-es.text.md`):
text.md `b1d94da1…74c3b`, print `d5bbb8d3…0ce25`, web `0f1498d5…81d8`,
ABSTRACT `a14ea964…576b576`.

## 1. Defects (two, both also wrong in core-pt and all 11 pt editions)

### D1 — Q98 key singular, stem demands plural
P6 D stem: "As ___ por covid-19 estão crescendo em dez estados."
Key 98 was singular "internação"; the article itself says "as
internações … estão crescendo" (text.md:661). The singular key cannot
fill a plural stem.

### D2 — P4 day-strip dates wrong for two matches
- "Dom 06.12 — Portugal — Benfica 4 × 0 Nacional": played Sat 5 Dec 2026.
- "Dom 06.12 — Brasileirão — Grêmio 1 × 0 Mirassol": played Wed 2 Dec 2026.
Article bodies are correct (P4 body: "Na jornada do fim de semana de 5
e 6 de dezembro … o Benfica goleou o Nacional por 4 a 0"; Grêmio–Mirassol
mentioned with no date); strip-only. The other 5 strip rows were verified
correct by pt-fr R4 and were NOT changed.

## 2. Independent web verification (before any change)

- Benfica 4–0 Nacional, Sat 5 Dec 2026, Primeira Liga matchday 13:
  Sky Sports live commentary dated 05.12.2026 ("Match ends, CD Nacional
  0, Benfica 4"); Sporting Life "When: 2026-12-05T15:30:00.000Z";
  sportmetrics.org "Kick-off Saturday 5 December 2026, 15:30 UTC …
  Benfica won 4–0 away at Nacional in Primeira Liga on Saturday
  5 December 2026". `date -d 2026-12-05` = Saturday.
- Grêmio 1–0 Mirassol, Wed 2 Dec 2026, Brasileirão round 38:
  Sportradar "Matchday 38 on Wednesday, 2 December 2026 … Winner:
  Gremio … 1-0"; Flashscore "02.12.2026 19:30 … 1-0 Final";
  FIFA match centre "Regular Season ● 02 Dec 2026 … Grêmio 1 · 0
  Mirassol"; OneFootball "beat Mirassol 1-0 on Wednesday …
  With the 38th round complete". `date -d 2026-12-02` = Wednesday.

## 3. Fixes (only these)

1. `content56.py:234` (P6 D, Q98): key `"internação"` →
   `"internações"`; note `"internação = estancia en el hospital para
   tratarse"` → `"internações = estancia en el hospital para tratarse"`
   (plural key + the edition's own Spanish gloss, gloss kept in its
   mass-noun form). Word-bank gloss (:126) and bridge (:231) stay
   singular citation form, per brief.
2. `content34.py:152-160` (P4 fixture table): Benfica row
   `"Dom 06.12"` → `"Sáb 05.12"`; Grêmio–Mirassol row `"Dom 06.12"` →
   `"Qua 02.12"`; rows re-sorted chronologically (Grêmio row moved up
   next to the existing "Qua 02.12 — Flamengo 0 × 0 Chapecoense" row;
   Benfica row next to the existing "Sáb 05.12 — Braga vence" row).
   Row count stays 7; no other row touched. Re-rendered P4 SVG + both
   PDFs (full `run.py` + `render.py` + `webpdf.py`) and re-exported
   `.text.md` via `scratch-fanout-pt-es-dec08/export_text_fanout.py`.
   No other source touched; core-pt untouched; no other edition
   touched; no git operations; no publish.

New P4 strip (rendered, verified in SVG, card PNG, and both PDFs' text
layers — see §5):
Sáb 21.11 Palmeiras 1 × 1 Flamengo; Qua 02.12 Flamengo 0 × 0
Chapecoense; Qua 02.12 Grêmio 1 × 0 Mirassol; Sáb 05.12 Braga vence;
Porto 2 × 2 Santa Clara; Sáb 05.12 Benfica 4 × 0 Nacional; Dom 06.12
Palmeiras 2 × 1 Grêmio (Copa); Dom 24.01 Supercopa 2027 (prévia).

New Q98 lines (verified in SVG, both PDFs' text layers, and text.md):
- P8 answer zone: `98. internações — internações = estancia en el hospital para tratarse`
- text.md:1229: `98. [B2] Completar la frase — internações (internações = estancia en el hospital para tratarse)`

## 4. New SHAs (SHA-256, after FIX3)

| file | SHA-256 | bytes |
|---|---|---|
| `Lucerna-VOL8.pdf` (print) | `41a2d13c2c5a9e9113abe6eee81d76343baa34d8d88a5e33496b2143e31a3095` | 9,429,596 |
| `Lucerna-VOL8.web.pdf` (web) | `4ec7c79caa06c46f3d9efb7b4a36aeba320c36370a1b7824f1abad817c7a2a24` | 937,142 |
| `2026-w51-pt-es.text.md` | `2300de4a5f9b102043d9d4fa1d8d23721238992317d682ff87a1bec0a6154d6e` | 52,990 |
| `ABSTRACT.txt` | `a14ea964edcc00a3cf82acba2405647821675d7c576abbd41ab922f57976b576` | 444 (unchanged) |

Pre-fix SHAs (for the record): print
`d5bbb8d3d3b1c7f7599a12330ba1e5f614202a10a701e2db72dd4efe2b20ce25`
(9,429,592 B); web
`0f1498d553ac02a0da83d63615eea702f753ed728e269cc9c1d4225c7e2471d8`
(937,141 B); text.md
`b1d94da1d493cd1d003ed8e1dbeda6604da6b45514cf32935d45c70a9fe74c3b`
(52,987 B); ABSTRACT unchanged.

Deltas: print +4 B, web +1 B, text +3 B (Q98 key/note +2 chars, strip
rows reordered). SVG hashes changed for p4-esporte only
(`4359bf31…`) and p8-avaliacao only (`994bf44e…`); the other 6 SVGs
are byte-identical to pre-fix.

## 5. Render

- Lock: WAITER protocol only (`tools/render.lock.d/owner.txt`,
  noclobber claim). At start held by `fanout-nl-it-dec08`, then by
  `fix-pt-ja-final4-dec08` (pid 22252), then by `fix-pt-fr-r4-dec08`
  (pid 13489, actively rendering); first 15-min waiter timed out,
  second claimed 00:50:29Z, released 00:51Z (only my own owner.txt
  removed). `run.py` ran before claiming, per "never run run.py while
  holding the lock".
- Memory: 1,135 MB available before render (gate ≥ 500 MB).
- `run.py` exit 0: TOTAL 150; levels A2 48 / B1 71 / B2 31; model words
  100; zero FLOW OVERFLOW / HEAD TOO WIDE / BOX TITLE TOO WIDE.
- `render.py` exit 0; `webpdf.py` exit 0 (937,142 bytes, 50,058 text
  bytes).
- P8 flow end y unchanged (2507); P8 true last baseline unchanged —
  no reflow, no repagination risk (Q98 line is 2 chars longer in the
  key, same line count).
- P4 strip visually confirmed on the rendered card PNG
  (`scratch/.../p4-strip-crop.png`): "Qua 02.12 — Grêmio 1 × 0
  Mirassol" and "Sáb 05.12 — Benfica 4 × 0 Nacional"; "Dom 06.12"
  now only on the Copa do Brasil row. No overflow, rows chronological.

## 6. Gates (all re-run after the fix; logs in this scratch)

- `freeze.py baseline` (edition rebuild): 8/8 SVGs byte-identical, rc=0.
- `freeze.py diff` vs true core (`scratch-fanout-pt-es-dec08/core-rebuild/svg`):
  rc=0; P4 +31/−31 (was +29/−29 — the 2 extra are the two moved rows'
  date strings); P8 +186/−186 (unchanged from FIX2); translation-only;
  added CJK = 1 (the single U+3000, same as round-1/2).
- `p8.py extract` (edition P8): noted set 150/150, rc=0.
- `p8.py compare` vs true core: **CLEAN, missing=[], extra_count=0,
  keydiff=[98]** — the DELIBERATE deviation (Q98 plural key; same
  pattern as ko-fr R2's accepted keydiff=[137,138,139]). rc=0.
- `three_way_check.py`: (a) registry keys vs core 149/150, sole diff
  Q98 (`internações` vs `internação`); (b) registry vs printed keys
  149/150, sole mismatch Q150 printing ✓ by design; (c)
  key-in-article 64 checked, 0 missing. rc=0.
- `occlusion_audit.py`: selftest OK (all 6 classes fired), **0 flags**,
  rc=0.
- `dump_reg.py` (fresh registry): 150 entries; registry keydiff vs
  core [98].
- Text layer: print vs web `pdftotext` **byte-identical, 50,058 bytes**;
  print-text line 2519 is the new Q98 line; line 2633 is Q150 with ✓
  (unchanged); P4 strip lines in print text show Qua 02.12 / Grêmio
  and Sáb 05.12 / Benfica.
- `.text.md` diff vs pre-fix export: **exactly the strip rows
  (reordered + 2 date changes) and line 1229 (Q98)**; 52,987 → 52,990
  bytes. Line 1333 still `150. ✓ Texto modelo abaixo (100 palabras)` —
  Q150 NOT regressed. `content8.py:139` untouched (condition still
  `== "Redacción"`).

### Note on `gates_core.py` (NOT a failure — not applicable to this edition)
Same as FIX2 §6: `gates_core.py` is the PT-CORE gate (hardcoded
Portuguese reader strings). Not run on this pt-es fan-out; the gates
above cover the change. My change touched only `content56.py:234`
(Q98 key/note) and `content34.py:152-160` (strip rows) and cannot
affect P1/P7.

## 7. Scope respected

- Core (`core-pt/`) untouched; no other edition touched.
- Both defects are wrong in core-pt and all 11 pt editions (noted here
  per brief; only this edition's in-map copy was fixed).
- No git operations, no publish, nothing deleted.
- Only files changed in the edition dir: `content56.py` (1 line),
  `content34.py` (strip rows), `svg/p4-esporte.svg` +
  `svg/p8-avaliacao.svg` (+ downstream `cards/`, both PDFs),
  `2026-w51-pt-es.text.md` (strip rows + line 1229), `FIX3-LOG.md`
  (this file). `ABSTRACT.txt` unchanged. Also changed: the fan-out
  scratch copy of `p8-extract.json` (refreshed to the current P8 for
  the three-way check).
