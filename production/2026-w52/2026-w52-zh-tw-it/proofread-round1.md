# Proofread round 1 (builder self-proofread) — W52 zh-tw-it, VOL.9

Builder self-check only. NOT FINAL; an independent full proofread
round is still required (SOP §8). Verdict: READY FOR INDEPENDENT
PROOFREAD.

## Scope checked

- Core FINAL round 4 four SHA re-verified before and after building;
  all match dispatch; core untouched.
- Every Italian explanation string read against the Traditional
  Chinese text it glosses (glosses, word lists, instruction labels,
  answer notes, captions, masthead/footer, furniture): glossed words
  occur in the article, numbers/dates/names agree, answer notes agree
  with the printed keys (p8 compare keydiff=[]).
- Numbers in Italian strings machine-compared per translation entry
  against the English core strings: only differences are 5 p.m. ->
  17:00 and early-1900s -> primi del Novecento.
- Weekdays verified with `date -d` (Asia/Taipei): 2026-12-20 Sun,
  21 Mon, 22 Tue, 24 Thu, 25 Fri, 26 Sat, 27 Sun, 28 Mon, 31 Thu;
  2027-01-01 Fri, 01-03 Sun. All match the text.
- Known defect classes checked one by one: explanation mistranslating
  a target example or contradicting the error clinic (clinic notes
  agree with corrections); deadline semantics (entro = inclusive);
  first vs sequence (primo solista, quarto titolo, ultima tappa,
  prima quelle in chiusura); same-string mapping hitting answer keys
  or fact boxes (identical strings translated identically, keys
  unchanged); modality strength (potrebbe / può comunque kept);
  Italian preposition + partitive (no con dei/delle misuse found).
- All 8 cards viewed: no overflow, overlap, footer collision, lone
  punctuation, or broken Italian wraps; captions match images.
- Gates: run TOTAL 150 zero warnings; checks PASS; occlusion 0;
  boxtitle 0 DEFECT; spill 0 SPILL; freeze baseline 8/8; freeze diff
  added CJK only 義大利語 furniture; p8 CLEAN 150/150; TO-FILL 19
  verbatim; print/web text byte-identical; render diff q80 within
  0.0005; TC fonts only; CJK↔Latin junction min gap 0.30 pt,
  no negatives.

## Fixes made during self-proofread

1. P3 glosses shortened (Italian line counts restored; P3 flow
   2573 -> 2324 of 2560). P7 B1 head `Viaggi, esami`
   (was HEAD TOO WIDE).
2. Answer note 83: `La barra delle ferrovie a Capodanno è la più
   lunga.` (was ungrammatical word order).
3. Palace Museum gloss: exhibitions close 27 Dec
   (`le mostre del Palazzo chiudono`), not the museum itself.
4. Marathon gloss: `Vincitori e numero di arrivati` (finishers
   count, matching 完賽人數）.

After fixes: sources rebuilt, gates re-run, PDFs re-rendered fresh
under render lock; final four SHA in WEEKLY-KIT.md.
