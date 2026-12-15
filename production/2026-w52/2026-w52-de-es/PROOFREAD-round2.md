# FINAL — 2026-w52-de-es VOL.9 independent proofread round 2

Verdict: **FINAL** (one full round, zero findings; SOP §8.4).
Date: 2026-12-14. Fresh independent proofreader, skeptical pass,
read-only; this report is the only file written. No insert/commit/push.

Edition: German target, Spanish reader explanations, week
21–27 December 2026, 8 pages, 150 exercises. Core:
`/home/hatch/workspace/weekly-git/production/2026-w52/core-de/`
(FINAL, round 4). SOP and W52 proofreader brief read in full;
edition WEEKLY-KIT.md, proofread-round1.md and SYNC-LOG.md read.

## Full-round scope actually performed (P1–P8, line by line)

- Whole visible text read page by page (text export in full + all
  8 cards viewed in full): German spelling/umlauts/gender/number/
  conjugation/punctuation, no repeated words, no truncated
  sentences; Spanish explanation layer checked item by item
  against the German core strings it replaces (core-vs-edition
  text diff reviewed hunk by hunk — every change is
  explanation-layer or furniture; no article, prompt, option,
  matching word, caption, head, box title/item, chart label,
  table row, P7 lesson/example, clinic FALSCH/RICHTIG sentence,
  reader letter, teaser, P8 writing prompt, MUSTER text or answer
  key/note changed). Every glossed headword occurs in its article
  (P1 Weihnachtssingen/Arena/Mitglied/Wintersonnenwende; P2
  Feiertag/Brückentag/Autobahn/je Meter/Tauwetter; P3
  Durchschnitt/Pfand/Ritual/Krone/Segen; P4
  Winterpause/Tabellenführer/Schanze/Eröffnung/erstmals; P5
  Köder/Provokantes/Algorithmus/Aufrufe; P6
  Anpassung/Haushalt/geheim/verfallen). No residual German
  explanation layer; German remains only where frozen by design.
  Spanish diacritics and ¿/¡ render correctly on all cards, no tofu.
- Known defect classes swept explicitly:
  - FEHLERKLINIK Euro note (P7) reads: "Tras un número, Euro no
    lleva plural con -s en alemán: ein Euro, fünf Euro. Pero en
    la lengua coloquial: die Euros." — German forms ein Euro /
    fünf Euro kept verbatim, die Euros only as colloquial; no
    Spanish plural substituted for the German example, consistent
    with the FALSCH/RICHTIG pair. The other three clinic notes
    agree with their frozen sentences (verb-second; sinken =
    bajar / steigen = subir with 14,60 > 13,90 in German decimal
    form; „weil“ quoted verbatim, verb at the end).
  - Deadline semantics inclusive throughout: "Pausa hasta el 8
    de enero" (bis zum 8. Januar), defer "No llegaron cartas
    auténticas hasta el cierre de la edición" (bis
    Redaktionsschluss); "antes de" occurs nowhere. The P7 phrase
    summary for the Pflege quote states no date of its own; the
    frozen quote carries bis zum 31. Dezember.
  - erstmals rendered "por primera vez" (first time, not
    sequence/order); no first-vs-order confusion elsewhere.
  - Same-string mapping checked: no answer key, note or fact-box
    string was caught by the explanation map (registry
    page/level/key/note identical to core 150/150; p8 keydiff=[]).
  - No CJK reader layer; the only added CJK codepoints are
    U+3000 furniture separators (freeze diff, below), so no
    CJK↔Latin join ink overlap/negative-gap class applies.
  - Borderline items checked and retained as printed: P7 intro
    "Todo en esta página está en alemán: lecciones, ejemplos,
    ejercicios y las cartas de los lectores." scopes to the listed
    German content, explanations handled in the next sentence
    (same adjudication as de-en FINAL round 3); P7 phrase summary
    "Glühwein: 4,60 € de media." is a Spanish summary of the
    amount, not a statement of the German form; tú imperatives in
    instr lines with usted in the UND SIE? boxes matches the
    established Spanish-reader convention (W51 de-es, W52 fr-es /
    en-es / it-es instr forms).
- All 150 answers re-verified against prompts/articles/charts:
  numbering continuous 1–150 (by page 10/18/18/18/18/18/12/38;
  A2 69 / B1 68 / B2 13), contents page/level badges and cross-page
  references (Seite 2/4/6/7, word of the week pages 1 and 7,
  answers on page 8) correct. Arithmetic re-checked: 2×25=50,
  2×33=66, 5+5=10, 5 leave days → 11 days off,
  36,5+33,8+29,7=100,0, 30−26=4 points, 14,60−13,90=70 Cent,
  66,80−63=3,80 Euro, 131×3=393, 44 of 83 with 42 needed and 39
  own seats (≥5 from other groups). MUSTER counted at exactly
  100 words.
- Weekdays re-verified with `date -d` (Europe/Berlin): 21 Dec Mon,
  23 Wed, 24 Thu, 25 Fri, 26 Sat, 27 Sun, 29 Tue, 31 Thu,
  1 Jan Fri, 8 Jan Fri — all as printed.
- Images viewed with captions/credits: P1 Advent wreath (three
  violet, one pink candle, all four lit; CC0), P3 Dresden Stallhof
  market (CC0), P4 football header (public domain), P7 Library of
  Congress reading room (public domain), P8 1905 football (public
  domain). No overflow, overlap, or footer intrusion on any card.

## Mechanical gates re-run by this proofreader

- Four SHA recomputed, all match dispatch and KIT (below); core-de
  four SHA also recomputed and unchanged (text e27a13ed… 44,627 B;
  print bd8ed9bc… 602,160 B; web bdc70814… 312,986 B; ABSTRACT
  4ba68580… 295 B).
- Frozen German: core-vs-edition text diff shows explanation-layer
  and furniture changes only; registry page/level/key/note
  identical to core 150/150 (only type labels translated).
- freeze.py diff core→edition: rc=0; added CJK = 5 chars, all
  U+3000 furniture separators, no CJK glyphs; 249 added Latin
  strings, all explanation-layer/furniture.
- p8.py compare vs core: **CLEAN**, noted 150/150 both, missing=[],
  extra_count=0, uncertain=[], **keydiff=[]** (P8 note-set equal).
- occlusion_audit.py: selftest OK (6 planted classes fired),
  **0 flags**.
- boxtitle_check.py: 28 titles, 230 body lines, 0 DEFECT /
  0 OBSERVE / 0 marginal.
- pdftotext print vs web: **byte-identical, 45,679 bytes each**
  (cmp clean); both PDFs 8 pages, 1462.5×2025 pts; web PDF
  carries a text layer.
- TO-FILL: 10 markers, 1–10 once each, marker strings identical
  to core verbatim (incl. #10 inside the Spanish defer line);
  10 in text export, 10 in print pdftotext.
- ABSTRACT.txt: Spanish, single line (355 B incl. trailing
  newline), no ASCII double quote; names the week's real topics
  (Deutschland singt 23 December, Nochebuena/mercados navideños,
  pausa de invierno/Torneo de los Cuatro Trampolines, Ragebait,
  Anpassungskrise), A2–B2, 150 ejercicios.

## Four SHA (this edition, recomputed)

- `2026-w52-de-es.text.md` — 44,615 B —
  `5488238f7b12c491b85cf0489f92d3bb9f190bfc3a44427fa627c5636ab547b9`
- `Die-Lucerna-VOL9-de-es.pdf` (print) — 608,259 B —
  `16664af5edaa7bc3d80bade09fd31b0775073577866fe20823df74d94d507221`
- `Die-Lucerna-VOL9-de-es.web.pdf` (web) — 319,129 B —
  `61db11d827c6bc12e2d6ce0fd6523e8f2f89cea001888ff25bc7b134ed7c6a7f`
- `ABSTRACT.txt` — 355 B —
  `9a5939aa16c2b51686989bce8e1ec83a48b231485f8a71a8113587330e84835d`

**FINAL** — zero findings in this full round.
