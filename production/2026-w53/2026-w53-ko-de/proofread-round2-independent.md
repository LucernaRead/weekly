NOT FINAL

# Proofread round 2 — independent, 2026-w53-ko-de (VOL.10)

Independent full proofreading (fresh, sceptical) per SOP + W53 proofreader
brief. No source files changed, no git, no publication. One problem found;
therefore NOT FINAL under the zero-problem gate.

## Problem (1)

1. **P5 gloss: 입춘 glossed `Frühling` — misleading.**
   - Location: P5, article 「붉은 양의 해, 알파 쉽」, gloss line
     `띠 Tierzeichen · 입춘 Frühling · 전망 Ausblick · 제시하다 zeigen.`
   - 입춘 is the specific solar term / day the spring begins (the article
     itself dates it: 2027년 입춘은 2월 4일 목요일이에요, and uses it as the
     zodiac-change reference day), not the season "spring" (Frühling).
     A German reader learns 입춘 = Frühling, which is wrong.
   - Evidence inside the same edition: the Q73 answer note already says
     `73. 4 — Frühlingsbeginn, 4. Feb.` The parallel ko-en edition glosses
     `입춘 spring begins`. The builder shortened Frühlingsbeginn →
     Frühling only to keep the gloss at two lines (KIT / round 1); layout
     convenience does not make the gloss correct.
   - Required fix: restore a "beginning of spring" gloss (e.g.
     Frühlingsbeginn) and reflow/shorten elsewhere on P5, then rebuild,
     re-render and re-proofread the whole issue.

## Four SHA — recomputed, all match the builder claim exactly

- text `2026-w53-ko-de.text.md`: 40,561 B,
  sha256 `4dbf3d3c91b7dd06b13cb9220a08790432080078bc8b01b7a4e1cda5e6297132` ✓
- print `Lucerna-VOL10.pdf`: 658,584 B,
  sha256 `7bcc95ff2d3b594456c72226a029ebc6a9dac1172722a87b84fc28477b0afd5a` ✓
- web `Lucerna-VOL10-web.pdf`: 1,233,583 B,
  sha256 `e07184a69d0bda7067a3fc7d212efcd35e001c81b990e234c32ec881bf3f247f` ✓
- `ABSTRACT.txt`: 551 B,
  sha256 `27808ff452cf6eb3f81a5cab199380f68e2f2abf4e10a7173a53458d51f2ed84` ✓

## Mechanical gates — independently re-run

- `freeze.py diff` (core-ko svg vs edition svg): added CJK = **5 chars**,
  all on P7 — 날 / 에 / 기 / 번 / 전 — each adjudicated legitimate:
  Korean words quoted inside the German error-clinic / pattern notes
  (날 nach dem Datum nicht wiederholen; Muster -기 전에; Zwischen
  Zahlwort und 번 steht ein Leerzeichen; -에/-전 teaching quotes).
  Hangul string diff otherwise consists only of gloss-headword
  re-segmentation (｜-prefix removal), chart-caption rewrap and
  bracket-style changes; Korean articles, headlines, stems and keys are
  frozen vs core except the sanctioned Q137–139 German keys and the
  Q140 DE→KO stem (coordinator ruling, parallel to ko-en).
- `p8.py extract`: noted set **150/150**. `p8.py compare`: **CLEAN**,
  missing=[], extra=0, keydiff=[137, 138, 139] exactly.
- `occlusion_audit.py` (with --core): selftest fired, **0 flags**,
  NEW vs core 0.
- `boxtitle_check.py`: 77 titles, 1005 body lines, 0 DEFECT / 0 OBSERVE /
  0 marginal. `spill_sweep.py`: 53 boxes, 0 SPILL (387 OBSERVE,
  non-spill adjacency).
- `check_core.py`: gloss fails 0, P7 quotes 8/8 verbatim, orphan 0.
  `check_gloss.py`: gloss fails 0 (article-level gloss occurrence).
- pdftotext print vs web: byte-identical, 51,539 B each (>0); both
  PDFs 8 pages, 1462.5×2025 pt.
- pdffonts (print + web): Newsreader, Noto Serif/Sans CJK **KR**,
  UnifrakturMaguntia only — **no SC face**; Han ideographs in text
  0, U+FFFD 0. CJK↔Latin boundaries intact in cards + pdftotext
  ((DDP)의, CGV와, BTS 월드, ROI 같은; remaining Latin–Hangul abutment
  is frozen Korean particle attachment, e.g. DDP에서는, V리그).

## Full read — checklist

- All visible text read page by page (text.md 1,143 lines + P8 printed
  answers from the PDF): Korean frozen vs core; German explanation
  layer throughout (glosses, furniture, And-you prompts, P7
  clinic/pattern/letter/quote translations, answer notes), no residual
  Chinese/English explanation layer (English only in event/proper names
  such as Entertainment Awards, Acts, Live-Viewing).
- Badge visible on all 8 pages (cards + pdftotext):
  `Lucerna　KOREANISCHE WOCHENZEITUNG VOL.10　Koreanischer Text　Deutsche Erklärungen`;
  `Seite n von 8`; `Jede Woche` on P1.
- ABSTRACT.txt: German, single line, no ASCII double quotes; facts
  (33 strikes, 7:31 Ganjeolgot, three free days, six shows / 37 acts,
  wage 10,700, pension 10%, 150 exercises A2–B2, VOL.10, dates) all
  match the issue.
- 150 exercises re-checked against stems/articles/chart: numbering
  continuous 1–150 (P1 10, P2–P6 18 each, P7 12, P8 38), level badges
  present, Q137–139 KO→DE German keys, Q140 DE→KO Korean key
  (금요일부터 일요일까지 사흘 연휴예요), Q150 model 161 chars in the
  printed 150–200 range. Arithmetic recomputed: chart 210,000−115,000=
  95,000, 210,000+115,000+105,000=430,000; wage 10,700−10,320=380
  (3.7%), 10,700×209=2,236,300; flu week 50 48.6 / 1,580 / 20.1.
- Weekdays verified `TZ='Asia/Seoul' date -d`: 2026-12-28 Mon …
  12-31 Thu, 2027-01-01 Fri, 01-02 Sat, 01-03 Sun, 01-09 Sat,
  01-10 Sun, 01-15 Fri, 02-04 Thu, 02-07 Sun — all printed weekdays
  agree.
- TO-FILL: exactly 14 markers, dates and wording as in core
  (2026-12-24 ×1, 12-25 ×1, 12-26 ×1, 12-29 ×2, 12-30 ×1,
  12-31 ×7, 2027-01-01 ×1); nothing pre-written.
- Leakage scan: 0 hits for 译注 / VOL.9 / 2026-w52 / ko-zh-cn / TODO /
  FIXME / SOP / proofread / occlusion / core-ko in printed text; no
  internal semantics on reader surfaces.
- All 8 cards viewed: no overflow, overlap, truncation, footer
  intrusion or wrong image; 6 printed photos match captions/credits;
  `assets/flu.jpg` copied, not printed (coordinator ruling: keep).
- Promises: W52 ko promises carried as in core (award nights P1/P3,
  SBS Gayo Daejeon schedule + TO-FILL, New Year three-day break P1/P2,
  disclosed editor's-example letter, real letters carried to VOL.11).

## Verdict

NOT FINAL — 1 problem (P5 입춘 gloss `Frühling` misleading; must read
Frühlingsbeginn or equivalent). Everything else passes. After the fix:
rebuild + re-render + a fresh full independent proofreading round.
