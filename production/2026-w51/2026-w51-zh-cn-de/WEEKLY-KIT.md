# WEEKLY-KIT — 2026-w51-zh-cn-de

Target **zh-cn** (Simplified Chinese) × reader **de** (German).
VOL.8, issue **Dec 14–20, 2026**. Slug: `2026-w51-zh-cn-de`.
Fan-out of core `core-zh-cn` (round-3 FINAL, 0 issues).

## Spec

- 8 pages, 1950×2700 px each. 150 exercises: by page 10/18/18/18/18/18/12/38;
  levels A2 60 / B1 64 / B2 26; types 完成句子 69 / 单选 49 / 词汇配对 20 /
  完形单选 11 / 写作 1.
- Print PDF `Lucerna-VOL8.pdf`, 21,621,049 bytes,
  sha256 `614fcd144123be7724870c51680ca99d3b648185005fe030086773562b83fe85`.
- Web PDF `Lucerna-VOL8.web.pdf`, 2,707,607 bytes,
  sha256 `a4cbd39ce3a393b713856ee9bc2dfe00f9874c3e359f415c5063d097caa19c64`.
- `.text.md` `2026-w51-zh-cn-de.text.md`, 49,171 bytes,
  sha256 `9ca9f72ac08ea87e2e2396c6c9e56138f45a7336a49057fe351a1f0674ccdf99`.
- `ABSTRACT.txt` (German), 427 bytes,
  sha256 `08aff7e33c3e32353991a628416acf4bdab0e956be9f8e597f798d8d86a1c9f7`.

## Contents

- P1 Front: Avengers 5 opens in China (lead); week calendar; contents; word of
  the week 预售; briefs; flash quiz (113–120 are on P8; P1 quiz is 7–10).
- P2 Life (A2→B1): Harbin Ice and Snow World opening; AI phones.
- P3 Culture (A2→B1): Chinese food UNESCO listing; Star Awards Dec 20.
- P4 Sport (B1): Luge World Cup; CBA week of seven matchdays; PMGC/PGC finals.
- P5 Youth (B1): Postgraduate exam weekend Dec 19–20 (3.47 million applicants).
- P6 Deep read (B2): Reading the applicant numbers (347万, first rise after
  three falls); bar chart 2023–2027.
- P7 Language focus (A2/B1/B2): 2026 buzzwords (词元, 手搓, 夯爆了, ××友好型,
  新大众, 一人公司, 中式DNA觉醒, 快照); error clinic; sentence frame
  不是 … 而是 …; readers' corner (editor example letter — see TO-FILL);
  quotes of the week; VOL.9 preview.
- P8 Test and keys: test 113–150 + writing model (132 characters) + full
  answer keys with a German note on every answer (150/150 noted).

## TO-FILL (carried verbatim from the core; all three are press-time fills)

1. P3 Star Awards Dec 20: results + red-carpet highlights.
   German line: "TO-FILL: Ergebnisse der Star Awards, vor Drucklegung
   einzutragen. Nicht erfinden."
2. P4 PMGC/PGC finals Dec 13: champions + final standings + Chinese teams'
   final placings. German line: "TO-FILL: PMGC-/PGC-Sieger, vor
   Drucklegung einzutragen." — note: the core's P4 line omits "Do not
   invent." and the German line omits it too (core round-3 note).
3. P5 post-exam reactions Dec 20: first reactions + arrangements.
   German line: "TO-FILL: Reaktionen nach der Prüfung, vor Drucklegung
   einzutragen. Nicht erfinden."
4. Harbin Ice and Snow World opening date: still TBC at press time
   (official line: expected mid-December). P1 press-time note and P2 text
   carry the TBC wording; the P8 key 148 note reads "Voraussichtlich Mitte
   Dezember."

## W50 promises (zh-cn family) — all four covered in the core, unchanged here

1. 考研初试考完了 (exam Dec 19–20) — P5 lead.
2. 冰雪大世界开园了吗？ — P2 lead.
3. 冬至快到了 — teaser only (Dec 22 is VOL.9); VOL.9 preview on P7 mentions
   冬至.
4. 你们的来信和第 8 版最佳作文 — no genuine letters arrived by Dec 7;
   P7 prints the editor example letter + disclosure, carried forward to
   VOL.9 (German editor's note included).

## Translation scope

- Only the explanation layer was translated (English → German): badge,
  footer, section heads, glosses ("Notes｜" → "Hinweise｜"), teaching
  paragraphs, exercise instructions, P7 error clinic / sentence frame,
  quotes' German glosses + page refs ("p. n" → "S. n"), P8 keys heading /
  separators ("— Seite n —") / all 150 registry notes, TO-FILL lines,
  photo captions' gloss parts, chart note's gloss part, readers'-corner
  disclosure sentence, P1 press-time note.
- Core layer byte-identical: all Chinese articles, stems, captions, fact
  boxes, letters, chart labels, model answer, exercise keys. Photo credit
  lines verbatim.
- Conventions (zh-tw-de / en-de precedent): footer
  `Lucerna　简体中文周报 VOL.8　简体中文正文　德语讲解` + right
  `Seite {n} von {total}`; badge
  `简体中文正文　德语讲解 — VEREINFACHTER CHINESISCHER TEXT　ERKLÄRUNGEN AUF DEUTSCH`;
  "说说你自己　Und du?"; "易错诊所　Fehlerklinik";
  "本周句式　Satzmuster"; "读者园地　Leserecke";
  instr `Lücke ausfüllen` / `Ausfüllen` / `Wörter zuordnen` / `Schreiben`.
- "Level" kept as-is in section headers (core loanword label, e.g.
  "Level A2→B1"); bylines use "Lesestufe".
- 5 registry notes are unchanged because they are language-neutral:
  n92 "474 − 347 = 127.", n125 "46.", n134 "In Haikou.", n141/n145 "Harbin."
- Note 119's "347万" became "3,47 Mio." inside the German note text only;
  the stem's 347万 is intact on P6.

## Build / repro commands

All with `/home/hatch/workspace/weekly-git/tools/venv/bin/python`,
run from the edition dir
`/home/hatch/workspace/weekly-git/production/2026-w51/2026-w51-zh-cn-de/`:

```
python run.py            # build SVGs (TOTAL 150, no overflow)
python dump_reg.py       # registry -> scratch registry.json
python render.py         # print PDF (render lock required, see below)
python /home/hatch/workspace/weekly-git/tools/webpdf.py svg Lucerna-VOL8.web.pdf
```

Render lock: shared `tools/render.lock.d`, claimed atomically with `mkdir`,
owner.txt written, released by trap only if created by this agent. Memory
gate: `free -m` available ≥ 500 MB before rendering. Serial rendering, one
page at a time. Render driver (waits, claims, renders, releases):
`.../hidden_files/w51/scratch-fanout-zh-cn-de-dec08/render_driver.sh`.

Translation was applied by a 298-entry literal map
(`.../scratch-fanout-zh-cn-de-dec08/map.json`, applied by `apply_map.py`,
verify-first: aborts without writing on any count mismatch), plus the D2
fix ported into `svglib.py` (see FIX-LOG.md). `.text.md` exported from the
SVGs by `export_text_fanout.py` (never from a PDF).

## Measurements

Build 2 (final) flow ends vs core (build 1 identical except P1 press-time
line, fixed after build 1 — see FIX-LOG.md):

| flow | edition | core |
|---|---|---|
| P1-headline | col 2 y=1626 | 1626 |
| P1-week | col 0 y=2094 | 2094 |
| P1-quiz | col 3 y=2491 | 2491 |
| P2-feature / col3 | col 1 y=1008 / 1255.9 | 1008 / 1226.9 |
| P2-ex | col 3 y=2309 | 2309 |
| P3-feature / col3 | col 1 y=1081 / 1449.9 | 1081 / 1420.9 |
| P3-ex | col 2 y=2233 | 2146* |
| P4-feature / col3 | col 1 y=1110 / 1702.9 | 1073 / 1733.4 |
| P4-ex | col 3 y=2222 | 2222 |
| P5-feature / col3 | col 1 y=911 / 1535.6 | 881 / 1535.6 |
| P5-ex | col 2 y=2200 | 2113* |
| P6-feature / col3 | col 1 y=971 / 1067.5 | 971 / 1067.5 |
| P6-ex | col 2 y=2113 | 2113 |
| P7-a2 / b1 / b2 | 1180 / 1209 / 1147 | 1115 / 1177 / 1114 |
| P7 col3 / image / teaser | 1627.8 / 1841.6 / 2527.6 | 1598.8 / 1812.6 / 2498.6 |
| P8 test | col 3 y=828.2 | 798.5 |
| P8 keys | col 3 y=2475.7 | 2506.4 |

\* P3-ex / P5-ex end in the same column as the core (col 2), +87 px each
(German longer there); all flows end inside their bottoms, no overflow.

- P8 keys: measured font size 13.3 pt (13.3px in SVG at 96 dpi = 9.98 pt
  print; 298 occurrences of font-size 13.3 in the P8 SVG). Model answer
  Q150 = 132 characters.
- P8 true last line (measured, not flow cursor): last keys baseline
  y=2523.7 (key 37, col 1, "37. 艺人 — Über 140 Künstler auf der ersten
  Liste."); lowest ink 2527.5 px (from print-PDF span origins); footer rule
  y=2596; clearance 68.5 px. Core comparison: last keys baseline 2537.1,
  clearance 58.9 px. Flow cursor 2475.7 is the end position in the last
  column (col 3), not the page's lowest ink.
- P7 teaser ends 2527.6, footer rule 2596, clearance 68.4 px.

## Proofread record

- Core round 3: FINAL, 0 issues (core's own record).
- This edition, self-proofread round 1: `proofread-round1-self.md`
  (full read of all 8 cards + gates; 1 issue found and fixed — P1
  press-time spill; see FIX-LOG.md). NOT certified FINAL — independent
  proofreading still to come.

## Files

- `WEEKLY-KIT.md` (this file), `ABSTRACT.txt`, `2026-w51-zh-cn-de.text.md`,
  `Lucerna-VOL8.pdf`, `Lucerna-VOL8.web.pdf`, `FIX-LOG.md`,
  `proofread-round1-self.md`
- Build sources: `content12.py`, `content34.py`, `content56.py`,
  `content7.py`, `content8.py`, `bslib4.py`, `render.py`, `render_pdf.py`,
  `run.py`, `svglib.py` (with D2 fix), `dump_reg.py`
- Working renders: `svg/` (8 SVGs), `cards/` (8 PNGs)
- Assets: `assets/` (photos, unchanged from core)

## Core SHAs (for reference)

- Core print `Lucerna-VOL8.pdf`: 21,614,646 B,
  sha256 `937a40407b33cde86aef6f725150940f8a963c721f0356c600bf68b5faa6fd90`
- Core web `Lucerna-VOL8-web.pdf`: 2,698,510 B,
  sha256 `630ff065d38a42d22e7e3b74f3f19c4d19b1b381b71e68c3e3da52294558a273`
- Core `.text.md`: 46,462 B,
  sha256 `c0b80c3e19b4aeb04d1791ec073f1b947522eedc8978834dca55102ca86ee52b`
- Core `ABSTRACT.txt`: 295 B,
  sha256 `87f9567f32706ba6311a7d4efaacb1d53fab42051382afb71d1b0b8e1cc9c6f1`
