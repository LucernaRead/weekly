# Proofread round 1 (builder self-proofread) — 2026-w52-de-zh-tw

Not self-certified FINAL; independent proofread to be assigned.

## Scope checked
- All 8 cards visually inspected (P1–P8): masthead badge
  德語正文　繁體中文講解 visible on P1; footer pairing
  正文德語　講解繁體中文 + 第N版／共8版 on all 8 pages; band subtitles
  in Traditional Chinese; column/box heads match core content
  (LEBEN/KULTUR/SPORT/JUGEND/VERTIEFUNG/SPRACHE, DIE WOCHE IN ZAHLEN,
  FRAGEN DER WOCHE, FESTWÖRTER, JUGENDWÖRTER, DIE ZAHLEN,
  DER WERKZEUGKASTEN, LESERBRIEFE, NOCH EIN WORT, BEISPIELE etc.).
- German core text frozen: freeze baseline 8/8 byte-identical;
  freeze diff added CJK 2,175 chars (reader layer), no core article
  string altered. Registry page/level/key identical 150/150 vs core;
  92 answer notes translated, pure-fact notes kept.
- Explanation layer authored natively in Traditional Chinese (Taiwan
  usage) directly from the German core — not converted from any
  Simplified source. Map: 195 entries / 410 literal replacements
  (scratch map.json, exact-count two-phase apply).
- Defect-class checks: Pfand gloss = cup deposit refundable on return
  (separate from the 5-Euro Glühwein price); Adventskranz caption/photo
  three violet + one rose candle, all four lit; Sternsinger chalk
  20*C+M+B+27 with 20/27 = year 2027 in the frozen core text;
  Grundform glossed 原形 in both bridges (P4 comparatives, P6 grammar);
  geheim gloss: 誰投了什麼票，沒有人可以知道 (secret ballot, who voted
  how is unknowable; at-least-five votes from other factions stays in
  the frozen core). Number formats in the reader layer use reader
  conventions (4.60歐元, 36.5%, 3,539歐元, 5560億歐元); core German
  formats untouched.
- TO-FILL: 10 literal markers carried verbatim (1–10), nothing invented.
- Dates/weekdays verified with date -d (Europe/Berlin): 21 Mon …
  27 Sun Dec 2026; 29 Tue; 31 Thu; 1 Jan 2027 Fri; 8 Jan 2027 Fri.
- Simplified-only probe over text.md: clean (答/案 are shared chars).
- CJK↔Latin seams on cards: no ink overlap; byline spacing fixed
  (Lucerna 編輯部). Box-title right edges clear (boxtitle 0 DEFECT).

## Defect found and fixed in this round
1. P6 DIE ZAHLEN first row label "44 von 83" had been replaced by the
   answer-note translation 83票中的44票 (same literal). Restored to
   "44 von 83"; the three answer notes keep 83票中的44票.
2. Byline "Lucerna編輯部" lacked a space at the Latin–CJK seam;
   now "Lucerna 編輯部" / "Lucerna 體育編輯部".
Rebuilt after fixes; gates re-run (see WEEKLY-KIT.md).

## Remaining known items
- P8 answer font 9.75pt floor (as core). P1 headline flow end 1841 vs
  nominal 1828, visually clear of the rule (as core).
- Results behind the 10 TO-FILL markers pending by press date.
