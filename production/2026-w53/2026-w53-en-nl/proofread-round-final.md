NOT FINAL

# Proofread round final (independent) — 2026-w53-en-nl, VOL.10

Date: 2026-12-22. Independent proofreader, sceptical full round on the
rendered artefacts (8 cards viewed, print/web PDF text, .text.md read
P1–P8 + 150-answer appendix). No source edited, no git, no publish.
Problems found: 4 groups, all in the .text.md export layer except
item 4 (P8 answer note, also in PDF). Print layout itself is clean.

## Problems (with adjudication — how to fix)

1. **Internal flow tags remain in .text.md (5).** Standalone lines
   `P3-col3` (L765), `P4-col3` (L1021), `P5-col3` (L1273),
   `P6-col3` (L1527), `P7-col3` (L1821). The two fix rounds removed
   `P1-headline`-style tags but the exporter's flow-tag filter
   (`^P\d+-[a-z-]+$`) does not match the digit in `col3`, so these
   survived; FIX-LOG's rescan pattern has the same blind spot.
   Adjudication: extend the exporter filter to `^P\d+-[a-z0-9-]+$`
   (or drop these five literals by AST context), re-export, delete
   each tag line with its blank separator; no other line may change.
   Internal-semantics grep must then be 0 for this class too.

2. **Golden-sentence attribution fragment in .text.md.** After the
   eight golden sentences (each followed by its source `P1`…`P3`,
   all correct) there are two orphan lines L1663/L1665:
   `—— Van pagina` / `van dit nummer.` — the page number is missing,
   so the attribution reads as a broken sentence. The PDF is correct
   (each sentence carries `—— Van pagina N van dit nummer.`).
   Adjudication: either delete the two orphan lines (sources already
   given as P1–P6/P1/P3), or expand each source to the full Dutch
   form `—— Van pagina N van dit nummer.` and delete the orphans.
   Do not leave the fragment.

3. **Cloze/dialogue export fragments in .text.md.** (a) L1943 is a
   standalone `. [` line after the cloze options — delete it.
   (b) L2183 `Niveaus:` is followed only by `[A2]` (L2185); the PDF
   reads `Niveaus: 145–149 [A2]`. Adjudication: restore the range,
   `Niveaus: 145–149 [A2]`. Cloze (112–119) and dialogue (145–149)
   stems and options are otherwise complete and in order.

4. **Q150 answer note is English explanation.** P8 printed answers
   and .text.md L2513: `150. … — open question — see the writing
   box; model text in the box (beoordeeld op inhoudspunten)`. This
   is explanation layer, not frozen English body/key material, and
   the Dutch-layer adjudication for an open answer is
   `geen eenduidig antwoord`. Adjudication: replace with Dutch,
   e.g. `geen eenduidig antwoord — zie het schrijfblok;
   voorbeeldtekst in het blok`, keep the note
   `(beoordeeld op inhoudspunten)`, re-render P8 and re-run
   p8 compare (noted set must stay 73/150 = core) + occlusion.
   If the coordinator instead rules this string core-frozen, record
   that ruling in the KIT; as printed it contradicts the
   fully-Dutch explanation layer.

## Four SHA (recomputed, match dispatch/KIT)

- text 62,527 B
  b185378c21d34d45c3f266ac5eece966d1df2648872660f31ce0ef7fba5437e6
- print 810,072 B
  98921692f7941f16bf4e2fd75373a7bc561c3730f968a7595e321ae947ebe422
- web 360,114 B
  727f0cf928c5a1fa1442091be39cf943baa85d229c5559174e6f151ac1aae8ab
- ABSTRACT 497 B
  1602c2f84a5dfd10d11fa13990792f1068e92be280d9eddd58b58778f3f394b3

## Mechanical gates (self-run)

- occlusion_audit: selftest OK, **0 flags**.
- p8.py compare vs core: CLEAN, noted set **73/150 = core 73**
  (not 150/150 — 73 answers carry printed notes, by design and
  stated on P8; all 150 keys present), missing=[], extra_count=0,
  uncertain=[], keydiff=[].
- freeze.py diff: added Latin 339 strings, all Dutch explanation
  layer; added CJK 16, all U+3000; no article text/stem/headline/key
  removed — English body frozen.
- boxtitle 29 titles 0 DEFECT/0 OBSERVE; spill 45 boxes 0 SPILL;
  style_check rc=0, 8 pages, P8 min font 11.25pt, badges 121
  (A2 42/B1 57/B2 22), no mismatches; pdf_edge_scan 0 TOUCH/0 NEAR.
- pdftotext print vs web byte-identical, 51,565 B each; pdfinfo
  both 8 pages 1462.5×2025pt; pdffonts all embedded/subset/unicode.
- .text.md internal grep = 0 for: `saved,`, `exercises so far`,
  `TOTAL exercises`, `MODEL words`, standalone serif/sans/middle/
  end/key/note/type, hex colours, font names, registry/export/
  manuscript/proofread/lint/scratch/content*.py/build source/
  2026-w53/Edition/Target:/SOP. **Not 0** for flow tags — see
  problem 1 (`P3-col3`…`P7-col3`).

## Content (full, not sampled)

- English body/stems/keys identical to FINAL core (freeze + p8
  keydiff=[]); all 150 answers rechecked against stems/articles/
  chart, numbering 1–150 continuous, levels A2 60/B1 68/B2 22,
  arithmetic rechecked (31 days, 60 hours, £5m/£1m, 1,157 honours
  nearly nine in ten BEM/MBE/OBE, 107th swim, 18 United Cup
  countries, 628 nm, searches labelled practice data in Dutch).
  No answer depends on a TO-FILL result. Model text 94 words.
- Dutch explanation layer fully Dutch apart from problem 4:
  glosses (every glossed term occurs in the body), instructions,
  captions, answer notes, Readers' Corner promise + disclosure,
  CHECK YOURSELF, EN JIJ?/YOUR TURN. `Koppel de woorden` used
  throughout (20 matching items). `geen eenduidig antwoord`,
  `oefeningen bij de onderwerpen`, `uiterlijk op` do not occur —
  the en core has no source phrase for the latter two; the first
  is the required form for Q150 (problem 4). Dutch date/time forms
  correct (oudejaarsavond, Nieuwjaarsdag, 21.00/13.00/5.46 uur,
  1.157, do./vr./zo.).
- Dates/weekdays verified with `date -d` Europe/London: Dec 21 Mon,
  Dec 25 Fri, Dec 26 Sat, Dec 28 Mon, Dec 29 Tue, Dec 30 Wed,
  Dec 31 Thu, Jan 1 Fri, Jan 2 Sat, Jan 3 Sun, Jan 4 Mon, Jan 5 Tue
  — all as printed.
- TO-FILL verbatim, sequence identical to core: T1/T2, T7, T2, T1,
  T6/T7, T3/T4, T5, T8; no result pre-written; press-time line
  (Monday, December 21, 2026) kept; example-letter disclosure in
  Dutch, no name/city, promise rolled to VOL.11.
- Golden sentences: all 8 from this issue's own articles, each
  exactly twice in .text.md, PDF attributions `Van pagina N` all
  correct (P1,P2,P3,P4,P5,P6,P1,P3); .text.md fragment = problem 2.
- TOC (IN THIS ISSUE) p.2–p.8 with level badges A2/A2→B1/B1/B1/B2/
  A2→B2/all, matching page bands; masthead pairing badge visible.
- ABSTRACT Dutch, single line, no ASCII double quote, VOL.10,
  A2–B2, 150 exercises, real topics named.
- Visual: all 8 cards opened and looked at — no overflow, overlap,
  footer intrusion; captions match images (Sky Tower, English Bay
  postcard, Edinburgh Castle, Alexandra Palace, Sydney sky/bridge
  at edge, Samuel Johnson), credits verbatim via Wikimedia Commons.

## Verdict

NOT FINAL — 4 problem groups above. Fix 1–3 in the exporter/
.text.md only (no re-render), fix 4 in P8 source + re-render, then
a fresh full independent round is required (SOP §8.4).
