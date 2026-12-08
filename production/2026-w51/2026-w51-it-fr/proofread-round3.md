# Proofread round 3 — 2026-w51-it-fr (self-proofread after round-2 fix, 2026-12-07)

Self-proofread on the rendered product (build 4, final) after fixing the
2 round-2 issues. All 4 SHAs/sizes re-hashed from disk, P8 last baseline
re-measured with PyMuPDF span origins, D2 junctions re-measured, all 8
cards visually inspected, print/web PDFs compared page by page with
`pdftotext`, and the whole edition source + rendered text re-grepped for
French month names in date contexts.

## 1. The 2 round-2 fixes — landed and verified

- Key 50 (P8 RISPOSTE, print + web PDF text layer, card, text.md):
  «50. B — Le derby est dimanche 13 dicembre à 12 h 30» — `dicembre`,
  matching key 51 on the very next line and the P1 IN BREVE fix.
- Key 91 (P8 RISPOSTE, print + web PDF text layer, card, text.md):
  «91. A — Le DPB a été envoyé à Bruxelles le 15 ottobre» — `ottobre`.
- Key 51 unchanged: «51. A — Roma–Juventus, c'est samedi 19 dicembre».
- P1 IN BREVE unchanged: «Il derby est dimanche 13 dicembre ;
  Roma–Juventus samedi 19. (Pagina 4)».
- text.md diff vs build 3 is exactly those 2 lines (47,122 → 47,121 B:
  `décembre` → `dicembre` is −1 byte, `octobre` → `ottobre` is 0).
  SVG diff vs build 3 is exactly one file (`p8-valutazione.svg`,
  `b72240c3…`), with exactly those 2 string changes.

## 2. No remaining French month in a date context

Grepped the whole edition source (`.py`), the rendered SVGs, the
re-exported text.md, and both PDF text layers for French month names
attached to a day number (`décembre`/`octobre`/`janvier`/`février`/…):
0 hits. The only hits the grep returns are Italian strings — «dal 24 al
28 novembre», «il 23 novembre» (Italian exercise options; `novembre` is
spelled the same in French and Italian) — and a base64 blob fragment
inside a P3 image. The two generic French month mentions with no day
number («Les deux films sortent en décembre», key 4; «la mensualité en
plus qui arrive en décembre», P2 bridge) are French prose, not specific
dates, and are unchanged per the edition's convention (round 2 did not
flag them).

## 3. SHAs / sizes — build 4

| File | Size | SHA-256 |
|---|---|---|
| `Lucerna-VOL8-it-fr.pdf` (print) | 290,767 B | `2cbe03fedce39de4aad27a7129680a79578d67858cc5c3237678676e7110fd1a` |
| `Lucerna-VOL8-it-fr.web.pdf` (web) | 961,360 B | `9d1ba203d53c482c9050679ea26750c4e8b9d63755729ee671ed42d88484ba58` |
| `2026-w51-it-fr.text.md` | 47,121 B | `c927a06ff26acff0c2469f1d8049a9d70756e9c71a7796e75d2e19e23748de0d` |
| `ABSTRACT.txt` | 229 B | `25b2b10c13c2e4c59faf5457f75e42650f69a2136b687001dcd7186497b1387c` |

Print PDF 290,767 B < 1 MB. ABSTRACT.txt unchanged from build 3
(same SHA). Cards P1–P8 PNG 1950×2700, total 7,077,176 B (build 3:
7,077,302 B; only the P8 card changed).

## 4. Gates — all re-run on build 4, all rc=0

- `run.py`: TOTAL 150, 0 FLOW OVERFLOW / 0 HEAD TOO WIDE.
  P8-keys flow ends y=2546 (bottom 2552), unchanged from build 3.
- `tools/freeze.py baseline` (edition sources → shipped SVGs): **8/8
  byte-identical** (incl. new p8 `b72240c3…`).
- `tools/freeze.py diff` (core build-4 vs this edition): rc=0; added CJK
  45 (all U+3000 furniture), added Latin 369 — same counts as build 3.
- Freeze adjudication: **PASS** (0 uncovered removed, 0 uncovered added).
- `tools/p8.py extract --total 150`: noted set **150/150**.
- `tools/p8.py compare` (core P8): **CLEAN**, missing=[] extra=[],
  keydiff=[150] (same informational key as build 3).
- `tools/occlusion_audit.py`: **0 flags** (core 0, NEW 0).
- `tools/boxtitle_check.py`: **0 DEFECT**, 24 titles, 210 body lines.
- `tools/spill_sweep.py`: **0 SPILL**, 29 boxes, 72 candidates.
- Print/web text layers: 8 pages each, PyMuPDF position-sorted
  identical; `pdftotext` plain **47,831 B each, byte-identical**;
  `pdftotext -layout` **104,839 B each, byte-identical**. (−1 B vs
  build 3 on both, exactly the `é` → `e` byte.)
- P8 min font size (PyMuPDF): print and web **9.75pt**.
- P8 last baseline (PyMuPDF span origins): lowest answer-key span is
  key 37, **1902.30pt = 2536.40px**, inside the 2560 guide — identical
  to build 3. (The only lower spans are the footer furniture at
  1968.00pt.) Key 150 baseline 1886.71pt = 2515.62px.
- D2 junctions (`d2_junctions.py`): 119 junctions, paper min gap
  **13px**, photo min nominal gap **18.0px**, **0 zero-width gaps** —
  identical to build 3.
- `.text.md` answers: distinct 150, missing [] extra [].

## 5. Cards — visual inspection, all 8

- P1: masthead, Dunesday article, LA SETTIMANA box, IN QUESTO NUMERO,
  LA PAROLA, dune image, IL CINEMA DEL 17, IN BREVE (fix in place:
  «dimanche 13 dicembre»), QUIZ LAMPO 7–10. Clean.
- P2: Caro Natale article, LA FRASE PER RICORDARE, gloss, mercatino
  image, LO SAPEVI?, E TU?/ET TOI?, E LA SETTIMANA SCORSA?, LA TREGUA
  box, ESERCIZI 11–28. Clean.
- P3: Sanremo article, TO-FILL box unfilled, Mina image, IL PROGRAMMA,
  E TU?, ESERCIZI 29–46. Clean.
- P4: Serie A article, stadio image, LA CLASSIFICA box, E TU?, 15ª
  GIORNATA table, ESERCIZI 47–64. Clean.
- P5: Alex Fontana article, concerto image, IL PIANO DELLA SETTIMANA,
  I GIOVANI IN NUMERI, E TU?, ESERCIZI 65–82. Clean (mid-page white
  space is layout, not a defect).
- P6: manovra article, press-time Note in French, gloss, LA STRADA
  DELLA MANOVRA, LEGGERE I NUMERI, chart 36/33/33/33/29/24/24,
  I NUMERI DELLA MANOVRA, ESERCIZI 83–100. Clean.
- P7: grammar clinics with French notes, ERRORI TIPICI/ERREURS with
  French corrections, LA PAROLA, LETTERE DEI LETTORI, Manzoni image,
  FRASI DELLA SETTIMANA (8 phrases + French), LA PROSSIMA SETTIMANA
  band. Clean.
- P8: exercises 113–150, RISPOSTE 1–150 in 4 columns (keys 50/91 fixed
  as §1, key 51 still `19 dicembre`), model text, Vermeer image. Last
  key baseline 2536.40px, clear space to footer. Clean.
- No overlap, truncation, orphan, wrong image, or text running off any
  card. Nothing else changed vs build 3: SVG diff = 1 file / 2 strings,
  text.md diff = 2 lines, gate counts identical to build 3 throughout.

## 6. Reader-facing surface

- No week numbers, language codes, or process language on any card.
- ABSTRACT.txt unchanged (French, single line, 229 B).
- Print/web text layers byte-identical (see §4).

## Issues found (0)

None. Both round-2 issues are fixed at the source, reproduced through
a full rebuild, and verified in the rendered cards and in both PDF text
layers, with every gate re-run green and no other change anywhere.

**Verdict: FINAL — 0 issues.**
