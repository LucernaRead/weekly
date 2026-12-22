# WEEKLY-KIT — 2026-w53-pt-de (VOL.10)

Status: built + builder self-checked 2026-12-22; proofread round 2 (independent) NOT FINAL with 6 German-layer problems, all fixed; proofread round 3 (independent) NOT FINAL with 1 German-layer problem (P1 réveillon gloss night shifted by one day), fixed + fixer self-checked 2026-12-22, P3/P8 empfängt ambiguity adjudicated accepted as German personification, not changed (see FIX-LOG.md). NOT published (no insert/commit/push, index.json untouched). Awaiting fresh independent proofread; not FINAL.

Edition: Portuguese text × German explanations, 2026-12-28–2027-01-03, 8 pages, 150 exercises (A2 47 / B1 72 / B2 31; per page 10/18/18/18/18/18/12/38; model text 90 words). exercises=150.
excerpt (donor pt-en frontmatter, verbatim): Na quinta, 31, o Brasil vira o ano de branco, na areia. Em Copacabana, no Rio, são 13 palcos e mais de 70 shows gratuitos pela cidade.

Core (read-only, core-pt, round-6 FINAL 2026-12-21):
- text 52,161 B 2a171e7997822e59ec742ca0adf1e23e86430944f2145cd4ff1094a517ddaa91
- print 880,475 B e76e468194caca20554f454a088aa3859e19c84e320eac86629447c1166b5780
- web 382,043 B 008da2f65459a74bfb7a369ba1682163b584de6a8f222e0573d8e7c93b9dbf4e
- ABSTRACT 448 B 244e9be1cb7442987d0c938e9ffae1dac9b8f21c18a2cbd97a76548c47eb3c40

Scope: Portuguese core body, headlines, stems, options, answer keys, facts, model text and TO-FILL frozen verbatim; explanation layer (furniture, gloss boxes, bridges, captions, answer notes, matching right-hand definitions) written natively in German. Matching/cloze stems stay Portuguese. Qualifiers kept: city administration expects about 2.5 million; Mega prize estimated over R$ 1 billion; travel figures are searches, not bookings. German number formats: 2,5 Millionen, R$ 1.743, R$ 15,80, 51,79 %, 50.063.860.

Build: copied core assets/svg/cards/*.py; translation map 193 entries / 421 replacements (scratch gen_map.py + apply_map.py, reproducible from core sources); render under shared lock (atomic mkdir + owner.txt self-check, own lock only released), MemAvailable ≥500MB at claim and before render; flate_to_jpeg q80 on both PDFs.

Outputs:
- 2026-w53-pt-de.text.md 52,032 B 4b3dc3e1758b4027433f9aee422859ef072a92eab43c5178e38603469d7c5826
- A-Lucerna-VOL10.pdf 882,297 B 1fa3ca156ab2b716ae08801b8279c65f50137e49889208db2c5012a22ff9eb51
- 2026-w53-pt-de.web.pdf 383,887 B e8c1b7ab359b5148beca23cae88951b3a8fc1db123c3482903631077fbb9ffcf
- ABSTRACT.txt 613 B 2c81b2411a4cd518f825e37291ec42df7815e39b0e6a0476eda400a8770c4fb0 (German, single line, no ASCII double quotes, contains "150 Übungen zu den Themen dieser Woche")

Gates (2026-12-22): run.py zero FLOW OVERFLOW / HEAD TOO WIDE / BOX TITLE TOO WIDE; TOTAL 150. freeze baseline rc=0 (8 SVGs re-hashed, core integrity OK); freeze diff added CJK 7 (all U+3000 ideographic spaces in furniture), added Latin strings 424 (German explanation layer). p8 compare CLEAN, note-set 150/150, keydiff []. occlusion 0 flags (NEW vs core 0). boxtitle 0 DEFECT/OBSERVE. spill 0 SPILL. three-way AST check: keydiff 0, stemdiff 0, TO-FILL 14/14, badge pairing 8/8, "Seite n von 8" 8/8, Portuguese explanation residue 0 (Página 9 = core Portuguese quotes/TOC retained). pdftotext print vs web byte-identical (53,088 B; -layout 112,002 B). pdffonts all embedded/subset/unicode; 8 pages both PDFs. .text.md internal-semantics grep 0 (standalone serif/sans, colour values, font names, build-log fragments); TOC Pág. 2–8 present; quote sources (Página 1–7) present. P8 answers min font 10.12pt, last answer baseline y=1968.0/2025. All 8 cards visually inspected.

TO-FILL: 14 markers / 13 items carried verbatim from core (P1×1, P2×1, P3×2, P4×6, P5×1, P6×3); no results pre-written.
