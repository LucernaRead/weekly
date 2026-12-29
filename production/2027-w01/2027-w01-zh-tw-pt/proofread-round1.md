# Builder self-proofread round 1 — 2027-w01 zh-tw-pt (VOL.11)

Scope: continuation of the interrupted build. Verified the existing
tree before touching anything: sources, 7 assets, 8 SVG, 8 cards,
print PDF, text export and ABSTRACT present; proofread-round1.md and
SYNC-LOG.md missing; WEEKLY-KIT.md still the core copy; web PDF still
byte-identical to the core English web PDF (83148c52…), i.e. the
previous builder stopped inside webpdf. Fixed by rebuilding the web
PDF from this edition's SVG (webpdf → flate q80 → font_dedup, under
render lock + memory gate) and rewriting the KIT for this edition.
One source comment still said "Explanation layer in English" —
corrected to European Portuguese (comment only, SVG unchanged).

Full round on the final artifacts:
- Portuguese explanation layer read in full (255 map entries / 355
  replacements: furniture, band subtitles, Notas boxes, captions,
  P7 clinic/pattern/letters/golden phrases, all 150 answer notes)
  against the Traditional Chinese core. European Portuguese
  throughout (comboio, bilhetes, desporto, equipa, alinhamento,
  Taipé); Brazilianism scan (trem/ônibus/celular/tela/você/esporte…)
  zero hits; English-remnant scan zero hits in the text export.
- Badge pairing visible on P1: 繁體中文版 / 台灣　香港 /
  TAIWAN E HONG KONG, masthead line 繁體中文正文 + "Texto em chinês
  tradicional, notas em português", footer "Notas em português".
- Core layer untouched: freeze baseline 8/8 core SVG byte-identical,
  freeze diff --strict-cjk added CJK 0 (CJK −4/page furniture label,
  P1 −9); scratch-copy re-run of run.py reproduces all 8 edition SVG
  byte-identically, TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE.
- checks.py PASS (quotes 2× each, SIMP_ONLY_HITS [], chart exact);
  dump_reg total 150.
- p8.py compare CLEAN 150/150 missing=[] extra=0 keydiff=[];
  occlusion_audit 0 flags (positive control fired), NEW vs core 0;
  boxtitle_check 46 titles, 0 DEFECT/0 OBSERVE/0 marginal;
  spill_sweep 46 boxes, 0 SPILL (153 OBSERVE, same class as core).
- All 8 cards viewed full-size: no overflow, overlap, footer
  intrusion or clipped box titles; images with file-photo captions
  and credits; answers 1–150 complete on P8, last baseline
  y=2542.16, min answer font 13.0, footer 2624.
- Dates/weekdays re-verified with date -d Asia/Taipei (2027-01-04
  Mon, 01-05 Tue, 01-10 Sun, 01-23 Sat).
- pdftotext -layout print vs web byte-identical; pdffonts TC faces
  only (Noto Serif/Sans CJK TC + Newsreader), no SC face.
- TO-FILL 31 markers preserved verbatim by design.

Final round: no new findings. Not self-certified FINAL: independent
proofread required (SOP §8), and the 31 TO-FILL markers must be
filled after their events with a full re-proofread before
publication.
