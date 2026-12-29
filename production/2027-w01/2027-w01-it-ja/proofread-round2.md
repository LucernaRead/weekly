FINAL — 0 problems (independent proofread round 2, 2027-w01-it-ja, VOL.11)

Scope: SOP + proofreader brief read in full; entire visible text read page by
page (P1–P8) against core-it; all 150 answers re-derived from stems/text/chart;
8 cards viewed in full; mechanical gates re-run by proofreader in
hidden_files/w01/scratch-proof-it-ja-r2 (no run.py in edition dir).

SHA (recomputed, all match dispatch + KIT):
- core it text 575fa8f75f267a6ce8988241d8f33d84426c72351a03288a77dac60560ce266b
- text b0503df72361f9fdbe8f294c034fbb0190c38b3c5d4d1706c03a4bde481d2331 (52,762 B)
- print 76c43db4aa0eb2f02961ba555c8c0ce16845d572be3f6348ea6a81240abb8831 (714,997 B)
- web fbcdf005bdd9d68dd06beae2a661406a6d99e94432fdf1469dcea672485e1236 (834,864 B)
- ABSTRACT 555df673af2b7b9fa855b537247f8d34152d6d81093207babc691ad6b74eba2a (455 B, single line, no ASCII quotes, Japanese, VOL.11/A2–B2/150)

Content checks:
- Italian core layer unchanged vs frozen core (freeze diff = Japanese
  explanation layer + rewrap fragments only); explanation layer fully
  Japanese, no residual other-language explanation; gloss headwords all
  occur in the Italian text (calza/capricci, cartellino/taglia/saldi/cambio/
  garanzia, custode/cimitero/trincea/anteprima, derby/classifica/discesa/
  prove, appello/sessione/ateneo/direttore artistico/Campione,
  aliquota/scaglione/imponibile/forfettario, futuro/condizionale notes).
- Masthead pairing イタリア語週刊 VOL.11 on P1; footer 本文はイタリア語
  解説は日本語 on all 8 pages; contents page refs and levels match pages.
- Answers 1–150 continuous, each re-checked (incl. chart arithmetic
  0/250/500, bonus mamme 100×12=1,200, 500+1,200=1,700; percentages
  30%→70, 50%→50; comparatives più lunga/meno/più attesa/meglio;
  futuro/condizionale/congiuntivo forms; match keys 25–28, 52–55, 141–144;
  model text counted 89 words, within 80–100). Answer notes in Japanese;
  translation-type keys in reader language per adjudication.
- Dates/weekdays re-verified date -d Europe/Rome: 4 Mon – 10 Sun Jan 2027
  (5 Tue saldi, 6 Wed Epifania, 7 Thu scuola, 9 Sat/10 Sun sci/Serie A);
  facts consistent with trend-it.md, no new facts in fan-out; promises for
  it (Epifania 6 Jan, saldi 5 Jan, Lotteria, Serie A 5–7 Jan, reader
  letters/editor example + disclosure, best P8 deferred) fulfilled.
- TO-FILL: 8 literal markers / 6 groups in text, print and web (grep 8/8/8),
  matching KIT list; by design, no answer depends on them (adjudicated).

Mechanical gates (proofreader re-run):
- freeze.py diff core→edition: added CJK 3,938, added Latin 412 strings
  (rewrap fragments). Note: KIT/dispatch figure 3,945 predates the P4 match
  definition shortening (builder freeze log P4 edition CJK 346 vs current
  339, exactly the 7-char difference); current added CJK is wholly the
  Japanese explanation layer (adjudicated legal). KIT number is stale by
  that layout fix; no reader-facing defect.
- p8.py compare --target it --total 150: CLEAN, 150/150 noted both,
  missing=[] extra=0 uncertain=[] keydiff=[].
- occlusion_audit (with --core): selftest OK, 0 flags, 0 NEW vs core.
- boxtitle_check: 28 titles, 328 body lines, 0 DEFECT / 0 OBSERVE.
- pdftotext -layout print vs web: byte-identical, 112,135 B each;
  both PDFs 8 pages, 1462.5×2025 pt.
- pdffonts print/web: Newsreader + UnifrakturMaguntia + Noto Sans/Serif
  CJK JP only (jp/JP faces), no SC/TC/KR face, emb=yes. No tofu, no
  kinsoku violation or CJK↔Latin space-eating seen on the 8 cards;
  images match captions with credits (Duomo CC0, Trieste PD, Pinelli CC0,
  Sailer PD, Mina PD, Manzoni/Hayez PD, Vermeer PD).

Verdict: FINAL, zero findings. Not inserted/published by proofreader.
