FINAL — 2026-w52-en-pt (target en, reader pt, VOL.9), independent proofread round 2, 2026-12-14. One complete round, zero findings.

## Scope performed (full, no sampling)
- Read SOP /home/hatch/workspace/weekly-direct/SOP.md and brief /home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w52/brief-proofreader.md in full; edition WEEKLY-KIT.md, SYNC-LOG.md and builder proofread-round1.md treated as claims to verify, not evidence.
- P1–P8 full text read line by line (2026-w52-en-pt.text.md) against core-en text.md: the complete core↔edition diff (1,044 diff lines) inspected hunk by hunk. Every difference is Portuguese explanation layer (masthead kicker/week line/badge/footer, THE BIG STORY Manchete, practice-data lines, word-of-the-week gloss, captions, Nota bridges/glosses, E TU? box, phrase-panel subs, word-list glosses, exercise bridges/instructions, instr labels Preencher/Reescrever/Corrigir/Ligar as palavras, type names, golden-sentence attributions, Readers' Corner promise + example-letter disclosure, P8 Opções/Níveis, ANSWERS header, — Página {n} — separators, printed answer notes and registry notes) or the edition header lines. No article text, headline, byline, contents entry, exercise stem, matching option, chart label, TO-FILL box, example letter, model text or writing prompt changed; band/box/section heads and P7 teaching paragraphs stay English target content per KIT precedent.
- Freeze removed-string set audited item by item per page (P1 21, P2 39, P3 27, P4 27, P5 26, P6 22, P7 58, P8 92 strings): furniture, glosses, captions, instructions/instr labels, Readers' Corner, P8 note fragments and wrapped-line artifacts only; no article text, stem, headline or key removed. Frozen English byte-identical.
- Portuguese layer checked for the known defect classes: English headwords/examples inside glosses and notes kept in English (fixture, will, past simple, present perfect, the passive, second conditional, treble 20, "Seven fixtures fill Boxing Day.", "The score is 1–0." / "Who scored?") and no gloss contradicts its correction/key; no ambiguous até deadline (contagem termina a 24 de dez.; vencedor anunciado a 25 de dez.; campeonato termina a 5 de jan.; pausa dos dardos 24–26 dez.; até ao fecho da edição / a partir do VOL.9 / a partir do VOL.10 order and press-time semantics preserved); first-vs-order preserved (primeiro: Canadá–Suíça; primeiro nascer do sol depois do solstício, Tue 22 Dec; primeiro grande dicionário inglês); no same-string mapping error in keys or fact boxes (chart labels frozen English; keys below); modality/qualifier strength preserved (sem comboios, sem futebol em direto, depois das 18 h, só se os deres). European Portuguese tu forms consistent (Lê, escolhe, Completa, Reescreve, Preenche, aprende-as, o teu país, com as tuas próprias palavras); accents and agreement clean; no residual non-Portuguese explanation.
- 150 exercises: numbering continuous 1–150 (registry section parsed: 150 entries, 1–150 in order), by page 10/17/18/18/18/18/12/39, levels A2 60 / B1 68 / B2 22, matching KIT. Every answer rechecked against stem/article/chart (incl. match mappings 24–27, 38–41, 56–59, 74–77, 141–144; chart 82–87; golden drills 100–107; error clinic 108–111; P8 cloze/MCQ/reading 112–132; dialogue 145–149): all correct. Registry keys/levels vs core 149/150 identical; only Q150's translated label differs (Redação — pergunta aberta …), keydiff=[150].
- TO-FILL: 7 markers verbatim, identical strings and positions to core (T2 P1+P4, T1 P1+P3, T3/T4 P4, T5 P5, T6 P5); no answer depends on a TO-FILL result. Golden sentences occur in article + P7 list as in core, attributions Da página 1/2/3/3/4/5/6/1 deste número correct.
- Dates/weekdays verified with date -d (Europe/London): 2026-12-21 Monday, 12-22 Tuesday, 12-25 Friday, 12-26 Saturday, 12-27 Sunday, 12-28 Monday, 12-31 Thursday, 2027-01-03 Sunday, 2027-01-05 Tuesday — all as printed.
- All 8 cards visually inspected (p1-front … p8-test): masthead badge TEXTOS EM INGLÊS / EXPLICAÇÕES EM PORTUGUÊS and footer pairing visible, Portuguese accents render correctly (SEMANÁRIO INGLÊS, EXPLICAÇÕES, página, críquete, solstício), no overflow, overlap, footer intrusion or wrong glyphs; images match captions and credits (Sydney Harbour/bridge Dinkum CC0, Stonehenge Tristan J. Wilson CC0, Rialto Montreal Shawn in Montreal public domain, Wembley 1923 unknown author public domain, Alexandra Palace Robert-brook CC0, Samuel Johnson Sir Joshua Reynolds public domain); P8 answers end above the footer rule.
- ABSTRACT.txt: Portuguese, single line (one trailing newline), no ASCII double quote, 525 B; content matches the issue (Boxing Day four countries, seven Premier League matches, Australia v New Zealand Melbourne Test, Sydney–Hobart regatta, Canada World Junior hockey, winter solstice, Christmas Number One race, Harry Potter Christmas morning, 150 exercises, A2–B2, explicações em português, respostas na página 8).

## Mechanical gates (rerun independently)
- freeze.py diff (core-en/svg vs edition svg): added Latin strings 324 (all Portuguese explanation layer), added CJK 8, all U+3000 furniture separators; removed strings audited as above. Frozen English byte-identical.
- p8.py compare --total 150: CLEAN, core noted 75, edition noted 75/150 = core, sets equal, missing=[], extra_count=0, uncertain=[], keydiff=[150] (translated Q150 label only).
- occlusion_audit.py: selftest OK (6 planted classes fired), 0 flags.
- boxtitle_check.py: 22 titles, 200 body lines, 0 DEFECT, 0 OBSERVE, 0 marginal.
- spill_sweep.py: 36 boxes, 152 candidates, 0 SPILL, 152 OBSERVE (adjacent-column observations only, visually confirmed clean).
- pdftotext print vs web: byte-identical, 45,692 B each (cmp clean; text layer present, TO-FILL 7 in extracted text). pdfinfo both 8 pages, 1462.5 x 2025 pts.

## Four SHA (recomputed, match dispatch and KIT)
Core en (FINAL):
- text 0702756b7cf4418dfeab9ecb0c56eaefc08895d8bf378987cf8bc659cd68b92b, 55,236 B
- print cdeebdc794403d52300f8b0656f23dc3b3ef601694216250f323bf26bd1196de, 802,322 B
- web 90f8080cc02392cb4fd13b3d2f36fd5057a5e6d59241170b0b2a6353d803af8c, 352,405 B
- ABSTRACT 73979a9c80d230695a3e69ac2bb3b2b5415763cab523e45122f11e238a434ff3, 439 B

Edition en-pt:
- text 6e88767d620745814246aefe481e24657e618a766e080ddf5afc252550b0db8d, 55,797 B
- print 62d842039b6e143db01aadbdfdc270b879f75c58d5b2833c1385ec3e5656ede3, 813,692 B
- web 335a54a3c5393613a53261bcac08f914d1d5a1b3668f552136291782378b327e, 363,744 B
- ABSTRACT 1a7e82abd418dfa7f9e35261259b6e45aebb095216b941202aec20da74c34a38, 525 B

Verdict: FINAL. No file other than this report was written.
