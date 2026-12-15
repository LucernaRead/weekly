# Self-proofread round 1 (builder, takeover) — 2026-w52-pt-nl, 2026-12-14

**Conclusion: CLEAN after fixes. This is not a FINAL certification** —
an independent full proofreading round must follow (SOP §8.4).

## Scope checked

- Core FINAL four SHA recomputed read-only and matched the dispatch
  (text 9becced3…, print ee624410…, web 19e2a549…, ABSTRACT
  76ad746e…); TO-FILL = 2, carried verbatim.
- Full Dutch explanation layer read against the Portuguese core
  (source diff core-pt vs edition, every changed line): masthead
  furniture, P1 vocabulary bridge, gloss boxes (25 headwords, all
  present in SVG text), exercise bridges/labels/type names, P7
  teaching bridges, word of the week, `En jij?` prompts, captions,
  reader-letter label + disclosure, P8 head, all 150 answer notes,
  ABSTRACT (Dutch, single line, no ASCII double quotes).
- Portuguese core layer frozen: registry keys 150/150 identical to
  core; p8 compare CLEAN (missing=[], extra=0, uncertain=[],
  keydiff=[]), noted set 150 = 150; freeze diff removed strings are
  Portuguese explanation originals only; same-string collisions
  (Q134 key, P5 fact-box line) verified still Portuguese.
- Dutch conventions: `feriado prolongado` = `een lang weekend`
  (P1 bridge, P8 note); inclusive deadlines `tot en met 2 maart` /
  `tot en met februari`; one string per tense/modal form
  (`tegenwoordige tijd`, `verleden tijd (pretérito perfeito)`,
  `ir + infinitief`, `futuro do subjuntivo`); Dutch numbers
  (44,6%, 0,4%, `55 duizend`, `R$ 103,7 miljard`, `1 op 50.063.860`,
  `R$ 6,00`).
- Dates/weekdays verified with `date -d`: 21 Dec 2026 Monday,
  25 Dec Friday, 27 Dec Sunday, 1 Jan 2027 Friday — as printed
  (maandag 21, vrijdag 25, zondag 27, vrijdag 1 januari).
- Gates: run TOTAL 150 zero warnings (A2 48 / B1 71 / B2 31; by page
  10/18/18/18/18/18/12/38); freeze baseline 8/8 byte-identical;
  freeze diff added CJK = 1 × U+3000 (masthead furniture only);
  occlusion 0 flags (selftest OK, NEW vs core 0); boxtitle 20 titles,
  0 DEFECT / 0 OBSERVE / 0 marginal; spill 0 SPILL, 62 OBSERVE
  (= core); model text 86 words (80–100 asked).

## Findings and fixes

1. P1 bridge glossed `feriado prolongado` as `een feestdag die aan
   het weekend vastzit`; changed to `een lang weekend`, matching the
   P8 answer note (`Lang weekend: vrijdag, zaterdag en zondag`).
2. Attempted to unify the P2 `varejo` gloss (`winkels voor het
   publiek`) with the fuller form used on P6
   (`winkels die aan het publiek verkopen`); the longer gloss
   overflowed P2-feature (`FLOW OVERFLOW col 2`), so it was reverted.
   Retained short form is correct Dutch; recorded here, not a defect.

After fixes: rebuilt (TOTAL 150, zero warnings), text re-exported,
all SVG gates re-run green, then rendered under the shared lock;
8 cards viewed; pdftotext print vs web byte-identical (see KIT).

## Retained as in core/reference (not defects)

- Section/box heads, band subtitles, bylines, fact boxes, error
  clinic, quotes and next-week preview stay Portuguese (core layer).
- TO-FILL ×2 are registered pending items (results after the
  14 Dec press time), not defects of this round.

## Takeover-2 addendum (2026-12-14, second drain takeover)

3. Card visual check found the P4 matching label
   `Verbind woord en betekenis` touching Q58's `menos)` in the next
   column (P8 label likewise tight against `Texto modelo`). Changed
   all three occurrences to `Verbind woord–betekenis` (same meaning,
   no qualifier dropped), rebuilt (TOTAL 150, zero warnings),
   re-exported text, re-ran all SVG gates green (freeze baseline 8/8,
   p8 CLEAN keydiff=[], occlusion 0, boxtitle 0, spill 0 SPILL),
   rendered under the shared lock (claimed 22:18:42Z, 631 MB
   available; released by owner 22:24:14Z), re-viewed all 8 cards
   (P4 gap now clear). pdftotext print vs web byte-identical
   (53,072 B plain, 108,982 B layout). Web q80 render diff max
   0.000370 ≤ 0.0005. Defect-class spot checks: `feriado prolongado`
   = `een lang weekend`, `ano letivo` = `het schooljaar`, `gratuito`
   = `zonder entreekaartje te betalen`, `aposta simples` =
   `een enkelvoudige inzet` (qualifier retained). Still NOT FINAL.
