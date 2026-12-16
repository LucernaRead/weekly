# FIX-LOG — W52 zh-tw-it takeover (2026-12-15)

Independent proofread round 2 (`proofread-round2.md`) found 18 defect
groups, NOT FINAL. The previous fixer edited the build sources,
ABSTRACT, SVG and text.md (2026-12-14 17:44-17:49) and started
rendering (cards p1-p3 18:46, p3 PNG incomplete/corrupt) but left no
report; print/web PDFs were still the pre-fix build. Takeover
verified every group in the sources (count-checked old-string
absence / new-string presence), swept the same classes, rebuilt
SVG/text.md, re-rendered print + web + 8 cards clean under the
render lock, and re-ran all gates. No source text change was needed
in takeover: all 18 groups were already fixed in the sources.

## The 18 groups, as fixed in the sources

1. ABSTRACT Hong Kong: Natale e la prima domenica dopo Natale,
   27 dicembre (was giorno dopo Natale).
2. P1 tre giorni di riposo consecutivi; P7 Parole di riposo /
   Quattro parole dei giorni liberi (was festa).
3. P2 gift deadline: o entro le 17:00 del 22 dicembre con 7-ELEVEN.
4. dollari taiwanesi throughout (P2/P5 examples, answers 15/23/25/77;
   Hong Kong dollars stay dollari di Hong Kong).
5. Museo del Palazzo Nazionale (P3 notes x2, answer 34).
6. aperto fino all'1:30 della notte di Natale.
7. Le otto squadre maschili qualificate ai quarti.
8. dalla maratona alla chiusura dell'HBL.
9. Gli esami finali vanno dal 21 al 25 / dal 21 al 24 dicembre;
   si da l'esame anche il giorno del solstizio e la vigilia di Natale.
10. Answer 66: primo cantante solista giapponese a tenere un
    concerto da solista al Taipei Dome.
11. Chi allunga il ponte affronta due ondate: andata a Natale,
    ritorno a Capodanno.
12. Treni aggiuntivi dei giorni di riposo (consecutivi); trasporto
    dei giorni di riposo = shuyun (answers 97/105/135); 28 treni
    aggiuntivi per il rientro di Capodanno (answer 99). No extra,
    no feste, no notturni left in the explanation layer.
13. ferrovie convenzionali (di Taiwan) consistently vs alta
    velocita (chart gloss, Tre domande, answers 83/94/96/128/138).
14. P7 B1 head Biglietti, esami (fits, no HEAD TOO WIDE).
15. giorno festivo ufficiale (P7 B2 list, clinic, answer 109).
16. Answer 111: I posti senza posto assegnato non sono numerati.
17. Answer 88 alle 00:00 del 26 novembre; 91 potrebbero scendere
    fino a 14 gradi; 90 media da normale a piu calda (P6 gloss
    likewise; the P2 weather box keeps media piu calda because its
    Chinese says average warmer, rain normal-to-more); 87 Alta
    velocita nel periodo di Natale: 907 treni in cinque giorni.
18. Golden phrase poi organizza il programma dei giorni liberi
    (also P6 gloss, answers 92/149); P2 il grande pasto di Natale;
    P5 titles cambiano tra Taiwan e Hong Kong, Shaqiu: Parte tre /
    Shaqiu Hanzhan: Capitolo tre; carte regalo e bustine fortunate;
    maratona intera / Posti maratona intera: 9.000 (answers 48/54,
    P4 gloss Posti: 9.000 maratona intera, 19.000 mezza).

Same-class sweep: no con dei/delle/degli partitive misuse, no
unfused di/a/da/in/su + article; no bare dollari, ferrovie, Palazzo,
feste/extra/notturni, giorno dopo Natale, mezzanotte left.
Traditional Chinese core text untouched (freeze diff below).

## Rebuild and gates (takeover, 2026-12-15)

- run.py TOTAL 150 (A2 44 / B1 74 / B2 32; pages 10/18/18/18/18/18/
  12/38), zero FLOW OVERFLOW / HEAD TOO WIDE. Flow ends: P1-lead
  1784/1935, P1-quiz 2130/2560, P2 2540/2560, P3 2573/2560 (last
  content baseline 2520.6, footer baseline 2624, occlusion FOOTER
  clean, card visually clear), P4-main 881/1020, P4-ex 1919/2560,
  P5 2507/2560, P6-main 837/860, P6-ex 2364/2560, P7 1277/1376/
  1378 of 1560, P8-ex 856/1050, P8-keys 2330/2560.
- checks.py PASS (8 golden quotes 2x, SIMP_ONLY_HITS [], chart
  geometry exact).
- occlusion_audit.py svg (positive control fired): 0 flags.
- boxtitle_check: 46 titles, 613 body lines, 0 DEFECT / 0 OBSERVE.
- spill_sweep: 0 SPILL, 159 OBSERVE (neighbouring column/box text).
- freeze.py diff --strict-cjk rc=1 adjudicated pass: added CJK 36 =
  furniture only; added Latin strings 463 = Italian layer.
- p8.py compare --total 150: CLEAN, missing=[], extra=0,
  uncertain=[], keydiff=[].
- TO-FILL 19 in SVG, text.md and PDF text, none filled.
- Render lock claimed 2026-12-15T02:53:51Z (avail 837 MB), own lock
  released after print + web raw. 8 cards + print raw 7,974,888 B,
  web raw 2,144,127 B.
- Slimming q80 + font_dedup: print final 1,135,237 B, web final
  903,368 B. Render diff raw->final (100 dpi, mean abs/255): print
  max 0.000045, web max 0.000205, both <= 0.0005 at q80, no q85.
- pdftotext -layout print == web byte-identical, 116,376 B each;
  raw == final text both. 8 pages, 1462.5 x 2025 pts both.
- pdffonts: Noto Serif/Sans CJK TC only (no SC/JP/KR), Newsreader,
  DejaVu Sans, UnifrakturMaguntia.
- Font minima pt: P1 12.0, P2-P5/P7 11.62, P6 12.75, P8 9.75.
  P8 lowest key origin 1917.96 pt, footer origin 1968.0 pt.
- All 8 cards visually inspected: no overflow, overlap, footer
  collision or broken Italian wrap. Observe: P6 title touches the
  gloss box edge (pre-existing layout, occlusion 0).

## Four SHA (supersede KIT values above the takeover section)

- 2026-w52-zh-tw-it.text.md
  5a9cf4f614dfcb65a2ed2ceeb6a1d6dfadc398b80a3ae8ed62a01b5e01e37833
  52,630 B
- Lucerna-VOL9-zh-tw-it.pdf
  64203054bb05290a0f1dd53ea274a803ccc3ced8fb0d3c9a8cbdf9532d6d4e96
  1,135,237 B
- Lucerna-VOL9-zh-tw-it-web.pdf
  13f37ee8942b2b6be2a1b32db3828556a166b9d7d7bef6a8bec784dd80570e14
  903,368 B
- ABSTRACT.txt
  6bb740ec931daaa3449a57cf2ecee233e00d4fa2ca71edc167ccfaf0c685e9aa
  659 B

Not FINAL (fixer does not self-certify). Ready for a full
independent proofread round. No insert / commit / push.
