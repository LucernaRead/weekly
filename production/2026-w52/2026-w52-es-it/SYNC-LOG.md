# SYNC-LOG — 2026-W52 es-it (VOL.9)

Fan-out build from the frozen Spanish core; explanation layer translated to native
Italian. No insert, commit, or push; `weekly-direct` not touched; core not modified.

## Core identity (rehashed before build, all matched the assignment)

- core text `2026-w52-es-es.text.md`
  `57d9c792bc17a8eaffed6ba498c9e71b91292115230386fb1b37d2d1b20ede5f` 53,052 B
- core print `La-Lucerna-VOL9.pdf`
  `b0b9ba23aa110bccb6ee51c4ec0d2f7c37c8cfc45970235587d2abbd894a9c57` 2,429,198 B
- core web `La-Lucerna-VOL9-web.pdf`
  `be76b5d67fc5e7172164686d1b8d77dd6e0e96989926e2cd90f0a84ef2927e86` 711,879 B
- core `ABSTRACT.txt`
  `4d55d5eb1ba4064da3cf2415c33486a6e30af5c0bc7538f3248f7e995a1ae988` 244 B
- `freeze.py baseline` on core: 8/8 SVGs byte-identical.
- `freeze.py diff` core vs edition (final): added CJK 14 (all U+3000);
  added Latin strings 470 (Italian explanation layer / rewraps);
  0 CJK ideographs in visible text.

## Method

- Edition sources copied from core true sources + `assets/`; baseline copy built
  green before translation (TOTAL 150, no overflow/head warnings).
- CJK-bearing literals extracted (539 occurrences, 320 unique); Italian pairs
  authored; `map.json` 286 entries / 500 replacements, sorted by descending
  old-string length; two-phase `apply_map.py` verified every count in memory
  before writing (abort-without-write on mismatch), compile-checked, no U+FFFD.
- Post-application: 0 CJK ideographs in edition content/bslib/render/run/dump
  sources; `svglib.py` CJK only in comments/docstring (W51 precedent).
- Dates/weekdays verified with `date -d` (Europe/Rome).
- Render under the render lock (atomic `mkdir`, `owner.txt`, foreground tight
  polling, only own lock released, available ≥500 MB at claim: 2001 MB).
  Print raw 1,037,971 B → q80 461,082 B; web raw 415,212 B → q80 277,941 B;
  q80 page-weighted render difference ≤0.0005 (print max 0.000219,
  web max approx. 0.000474); no q85 fallback.

## Spanish-frozen exceptions (translation layer only)

- Q137 key `Condividere ci dà la vita.`; Q138 key
  `Mercoledì si costituiscono le nuove Cortes.`; Q137/Q138 note `Cfr. l'originale.`
- Q139 Italian stem `La tavola di Natale sale in media dell'8,6%. → ___`,
  Spanish key unchanged.
- Q140 Italian stem `Senza la maggioranza assoluta bisogna negoziare. → ___`,
  Spanish key unchanged.
- Q150 registry key `Domanda aperta — testo modello sotto in questa pagina`;
  printed note `Vedi il testo modello nella sezione H (89 parole)`.
- Registry vs core: level/page diffs none; key diffs [137, 138, 150] by design.
  `p8.py compare`: CLEAN, keydiff [137, 138].

## Fix passes (edition sources only)

1. Box titles: `…L'estrazione in cifre` → `…In cifre`;
   `…In questo numero` → `…Sommario`; `…Correre a Natale` → `…Si corre`
   (occlusion 2 flags + boxtitle 3 DEFECT → 0/0).
2. Wording: note 14 `Sfilata dei Re Magi il 5 gennaio, pomeriggio`;
   note 80 `Campioni diversi: non si fondono in una media`.
3. Visual: P1 top strip shortened to
   `CADA SEMANA EN ESPAÑOL　LO SPAGNOLO DEGLI SPAGNOLI` (was colliding with the
   date line); P2 bridge one line `Leggi pagina 2 e scegli la risposta giusta.`
   Rebuilt, re-rendered, P1/P2 cards re-inspected clean.

## TO-FILL / 29-N

- 10 TO-FILL spots carried verbatim, unfilled (El Gordo result; king's message;
  OCU third check; Jumanji opening weekend; LaLiga matchday 17 ×3;
  San Silvestre Salmantina; 29-N proclamation; Congreso/Senado presidents).
  Full verbatim list in `WEEKLY-KIT.md`.
- 29-N proclamation not complete at core close (2026-12-14); no party seats
  printed as official results; Spanish wording frozen verbatim.

## Final artifacts

- `2026-w52-es-it.text.md`
  `ef8398c245a45ff696074753ed5e22805918ba7939a3608828151a0ed4d82725` 53,735 B
- `La-Lucerna-VOL9-es-it.pdf` (print)
  `1aa38249d13e49f37aa7424fd18684cc520f5ba8f326727bf79fefe08306cb5f` 461,082 B
- `La-Lucerna-VOL9-es-it-web.pdf` (web)
  `fab909e9a8296f0d59f73c2cee226526feb65108383547efb10e69745145cacd` 277,941 B
- `ABSTRACT.txt`
  `a17a541ffe1f6494189c6624c13568425bc673a5fd6e290886c5859e8754c110` 239 B

Gates and measurements: see `WEEKLY-KIT.md`. Self-proofread: `proofread-round1.md`
(not FINAL; independent proofread still required).

## Round-2 fix pass (see FIX-LOG.md)

6 mandatory findings fixed (note 29 debutto, P7 primo scrutinio, note 79
regalare, note 82 + P5 negozio fisico, note 92 dalla costituzione,
P1 + note 145 décimo = decimo del biglietto intero) plus same-class sweep
(biglietto→décimo ×3, P5 box qualifiers ×4, P2 non nazionale, note 13 scuole,
P4 giornata di campionato). Rebuilt TOTAL 150 zero warnings, re-rendered
under the render lock (available 675 MB), all gates green (occlusion 0,
boxtitle 0, spill 0 SPILL, p8 CLEAN keydiff=[137, 138], freeze added CJK 14
all U+3000 / Latin 472, pdftotext print=web 54,773 B, TO-FILL 10), 8 cards
visually inspected. q85 pre-authorized, not needed (q80 diff ≤0.0005).

Post-fix artifacts:
- `2026-w52-es-it.text.md`
  `a32f37b6d727ce31f3d3f72eeb28da176297eedfdc2f938982bb3d3d60caf3e5` 53,859 B
- `La-Lucerna-VOL9-es-it.pdf` (print)
  `240a1eb1499bc9055dc97f08d5d0a51eedd930d17738c52fcae172ff12ba3a8a` 461,262 B
- `La-Lucerna-VOL9-es-it-web.pdf` (web)
  `cf32af22a964888a16c1886e6ab843fbce94d3bfa772b190b4b33c36402fe09a` 278,121 B
- `ABSTRACT.txt` (unchanged)
  `a17a541ffe1f6494189c6624c13568425bc673a5fd6e290886c5859e8754c110` 239 B
