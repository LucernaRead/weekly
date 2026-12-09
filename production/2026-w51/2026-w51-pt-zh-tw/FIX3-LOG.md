# FIX3-LOG — 2026-w51-pt-zh-tw (FINAL fix: P4 strip dates, 2026-12-09)

Fix agent scratch:
`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-fix-pt-zh-tw-final-dec08/`
Source: brief `brief-fix-pt-final8-strip-q98-dec08.md` (parent decision 2026-12-09 00:35 UTC:
correct in-map per edition, core-pt NOT touched). Edition was FINAL but UNPUBLISHED
(no pt edition under weekly-direct/issues/2026-w51/), so this is a pre-push fix,
not a correction commit.

## Pre-flight — SHA verification (all 4 match the brief table; work proceeded)

| file | sha256 |
|---|---|
| `2026-w51-pt-zh-tw.text.md` | `effde7701e083da5bf4ea1a0956ffb13db04c1f167f245db9307574f0b8b9532` |
| `Lucerna-VOL8.pdf` (print) | `ef68bdf456274e6aeda4ea33b0ce1145b473c23c6d907c315148c19114fd1aa5` |
| `Lucerna-VOL8.web.pdf` (web) | `a2bde5b5d5b843f6c086352633d6d0277ccd495de5df6191f5984771d8e10823` |
| `ABSTRACT.txt` | `df19859a1d7caa25c414105f986f26c567e2dab4b1ef6129e09426056cfac840` |

Q98 :1229 verified already plural on disk before starting:
`98. [B2] 完成句子 — internações (internações = 住院治療)` — NOT touched.
Q150 :1333 verified `150. ✓ 範文在下方（100 個單字）` — NOT touched.

## Fix — P4 strip dates (only item; strip-only, article bodies already correct)

### Independent web verification (BEFORE changing; fresh searches this run)

- **Benfica 4 × 0 Nacional — Sat 5 Dec 2026, NOT Sun 6 Dec.**
  Sky Sports live commentary dated 05.12.2026, final Nacional 0–4 Benfica;
  sportmetrics.org: "Primeira Liga 2026/27 · matchday 13 · Kick-off Saturday
  5 December 2026, 15:30 UTC · Finished, Nacional 0–4 Benfica";
  stadiro.com: "Saturday 5 December 2026, 15:30 Portuguese time";
  OneFootball reports published 2026-12-05T17:27–17:32Z.
  Weekday re-checked: `date -d 2026-12-05` = Saturday.
- **Grêmio 1 × 0 Mirassol — Wed 2 Dec 2026, NOT Sun 6 Dec.**
  Sportradar: "Brasileiro Serie A 2026 — Regular Season, Matchday 38 on
  Wednesday, 2 December 2026", winner Grêmio 1-0; OneFootball: "beat Mirassol
  1-0 on Wednesday" (published 2026-12-03T02:32:12Z, Gustavo Martins 67');
  FIFA match centre: "Regular Season · 02 Dec 2026, Grêmio 1 · 0 Mirassol";
  Flashscore: 02.12.2026 19:30, 1-0 FT.
  Weekday re-checked: `date -d 2026-12-02` = Wednesday.

### Change (in-map only, `content34.py` fixture rows; row count stays 7)

Merged each misdated row into the existing row of its correct date (brief
allows merge-or-separate; merge chosen so no new row is added and nothing
below the strip moves — the strip goes from 7 rows to 5, exercises start
unchanged at y=1640, note unchanged).
Widths measured with the build's own `svglib.text_w` (serif 21pt) before
editing: merged Qua row 1220.5 px of 1367 px available; merged Sáb row
580.1 px — both fit with slack, no overflow risk.

- `("Qua 02.12", "Brasileirão", "Flamengo 0 × 0 Chapecoense — a festa da taça no Maracanã")`
  → `"Flamengo 0 × 0 Chapecoense — a festa da taça no Maracanã · Grêmio 1 × 0 Mirassol — o Grêmio se salva; Botafogo e Inter caem"`
  (Grêmio row moved here; full clause kept, nothing dropped.)
- `("Sáb 05.12", "Portugal", "Braga vence; Porto 2 × 2 Santa Clara")`
  → `"Braga vence; Porto 2 × 2 Santa Clara · Benfica 4 × 0 Nacional"`
  (Benfica row moved here.)
- Deleted: `("Dom 06.12", "Portugal", "Benfica 4 × 0 Nacional")` and
  `("Dom 06.12", "Brasileirão", "Grêmio 1 × 0 Mirassol — o Grêmio se salva; Botafogo e Inter caem")`.
- Unchanged: `("Dom 06.12", "Copa do Brasil", "Palmeiras 2 × 1 Grêmio — o penta, no Mané Garrincha")`
  (verified correct: the Copa final was Sun 6 Dec — article body :417 and
  strip note both say so) and the other 4 rows (21.11, 24.01, plus the two
  above). The strip note ("…os jogos de novembro e de 2 de dezembro já
  tinham acontecido…") is now consistent with the rows and was left as-is.
- Article bodies NOT touched: P4 :419 (Grêmio saved by beating Mirassol,
  no date given) and :423 ("Na jornada do fim de semana de 5 e 6 de
  dezembro, … o Benfica goleou o Nacional por 4 a 0") are both correct as
  written — the error was strip-only.

### Wrong in core-pt + all 11 pt editions (note, per brief)

`core-pt/content34.py:156,158` still carry the same two `Dom 06.12` rows.
Core NOT touched (FINAL, parent decision). The same wrong dates therefore
stand in core-pt and, by inheritance, in all 11 pt editions of W51; each
sibling fix agent corrects its own edition in-map under the same brief.
This edition's fix does not depend on, and does not change, the core.

### Q98 — deliberately NOT touched

:1229 was already `internações (internações = 住院治療)` (fixed in FIX2).
No change to `content56.py`, no map sync needed (the strip rows do not
appear in `map.json` — 0 hits for all four strip strings), Q98 stays the
already-accepted deliberate deviation: p8 compare keydiff=[98].

## text.md diff (before → after, exact)

3 strip lines changed, everything else byte-identical:
- :447 Qua row: `Flamengo 0 × 0 Chapecoense — a festa da taça no Maracanã`
  → `… · Grêmio 1 × 0 Mirassol — o Grêmio se salva; Botafogo e Inter caem`
- :453 Sáb row: `Braga vence; Porto 2 × 2 Santa Clara`
  → `Braga vence; Porto 2 × 2 Santa Clara · Benfica 4 × 0 Nacional`
- :455–:459 the old `Dom 06.12 / Portugal / Benfica 4 × 0 Nacional` block: deleted
- :466–:471 the old `Dom 06.12 / Brasileirão / Grêmio 1 × 0 Mirassol …` block: deleted
- `Dom 06.12` occurrences in text.md: 3 → 1 (only the Palmeiras Copa-final row).
- `Sáb 05.12` and `Qua 02.12` each still 1× (merged rows, same date labels).

## SVG change

run.py re-run: rc=0, TOTAL 150 (A2 48 / B1 71 / B2 31; by page
10/18/18/18/18/18/12/38), 0 FLOW OVERFLOW / 0 HEAD TOO WIDE.
Only `svg/p4-esporte.svg` changed (48248ae3… → a6a61b89…); p1–p3, p5–p8
byte-identical to before. Export re-run (same `export_text_fanout.py` as
FIX2) left all 8 SVGs unchanged (hash-diff verified).

## Gates (all re-run after the fix; logs in this scratch)

- freeze baseline (core rebuild): 8/8 SVGs byte-identical; shipped core SVGs
  unchanged by the run.
- freeze diff (core → edition): p1 +60/−30, p2 +61/−33, p3 +76/−42,
  **p4 +60/−42**, p5 +70/−38, p6 +44/−27, p7 +99/−43, p8 +829/−204;
  total added CJK 2838 (identical to FIX2), added Latin 318.
  Adjudication: every page except P4 is byte-identical in counts to FIX2.
  P4 moved +58/−34 → +60/−42; the delta is exactly the strip fix and
  nothing else — added: the 2 merged match strings; removed: the 4
  superseded match strings + `Dom 06.12` ×2 + `Brasileirão` ×1 +
  `Portugal` ×1 (= 8). All other P4 added/removed strings are the
  pre-existing reader-layer strings from FIX2.
- p8.py extract: 150/150 noted. compare vs core: **CLEAN, missing=[],
  extra_count=0, keydiff=[98]** (the pre-existing deliberate Q98 deviation,
  unchanged).
- occlusion_audit.py: selftest OK (all 6 planted classes fired, clean
  controls silent); edition SVGs **0 flags**.
- pdftotext print vs web: plain AND -layout both byte-identical, 48,368 B
each. Both PDFs 8 pages, 1462.5 x 2025 pt. Print text layer: `Dom 06.12`
occurs 1x (only the Palmeiras Copa-final row); `Qua 02.12` and
`Sáb 05.12` each 1x, each followed by its merged row (print.txt :996 and
:1002).
- Q150 unchanged: `150. ✓ 範文在下方（100 個單字）` — the line moved
  from :1333 to :1321 only because the 12 deleted strip lines sit above
  it; content byte-identical;
  content8.py:139 untouched; registry TOTAL still 150, keydiff vs core
  still exactly [98] (export cross-check).

## Render

Render lock: waiter protocol via `tools/render.lock.d/owner.txt`
(queued behind fix-pt-ja-final4-dec08, then fix-pt-de-final4-dec08;
claimed 00:37:38Z at attempt 36, released cleanly 00:38:58Z after webpdf;
never ran run.py while holding the lock; never touched another holder's
lock). render.py rc=0 (00:38:08Z), webpdf.py rc=0 (00:38:58Z).

## SHA (after fix)

| file | bytes | sha256 |
|---|---|---|
| `2026-w51-pt-zh-tw.text.md` | 50,414 | `ba97c3c8d38992d2b12a3b903baecac9742948b01f52e1972f57a6b899b8f8b4` |
| `Lucerna-VOL8.pdf` (print) | 11,121,964 | `baa31a9248be67e35144d07e952f4543756ae65e8c58feb8cc4db6dd0376b4c9` |
| `Lucerna-VOL8.web.pdf` (web) | 1,426,719 | `28ba11ad495b0ddf86b1a6ccb2224c176fb202a3aa93a2edc98e1062dba2763c` |
| `ABSTRACT.txt` | 490 | `df19859a1d7caa25c414105f986f26c567e2dab4b1ef6129e09426056cfac840` (unchanged) |

Before-fix baseline (for the record): text.md 50,456 B `effde770…`;
print 11,122,006 B `ef68bdf4…`; web 1,426,760 B `a2bde5b5…`.

## Visual check (P4 strip, rendered card — actually viewed)

Crop `crop-p4-strip.png` (cards/p4-esporte.png, y 1090–1580) read in full:
5 rows, all dates and scores legible, no truncation, no overlap with the
note below:
- Sáb 21.11 — Brasileirão — Palmeiras 1 × 1 Flamengo — o título é decidido
- Qua 02.12 — Brasileirão — Flamengo 0 × 0 Chapecoense — a festa da taça
  no Maracanã · Grêmio 1 × 0 Mirassol — o Grêmio se salva; Botafogo e
  Inter caem
- Sáb 05.12 — Portugal — Braga vence; Porto 2 × 2 Santa Clara ·
  Benfica 4 × 0 Nacional
- Dom 06.12 — Copa do Brasil — Palmeiras 2 × 1 Grêmio — o penta, no
  Mané Garrincha
- Dom 24.01 — Supercopa 2027 — Flamengo × Palmeiras — o primeiro título
  do ano (prévia)
Lower-half crop `crop-p4-lower-half.png` (y 1090–2700, half scale): strip,
note, whitespace gap, EXERCÍCIOS sections A–D and footer all clean; no
overflow, no overlap, no footer intrusion. The merged Qua row fits on one
line with room to spare (measured 1220.5 px of 1367 px before editing).

## Not done

No git operations; no index.json edits; no publish; core-pt untouched
(SHA `f5433aca…` before and after); no other edition touched; nothing
deleted. NOT self-certified FINAL — per SOP §8 a fresh independent
proofread round (R4) still follows.
