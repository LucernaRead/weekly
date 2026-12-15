FINAL — 2026-w52-ko-it, full independent proofread round 3 (post-fix re-proof), zero findings.

Korean core frozen; Italian explanation layer checked line by line against
the Korean core (text.md diff vs core-ko, all 150 P8 answer notes in the
print PDF, ABSTRACT, furniture, glosses, P7 clinic/quotes, et-vous lines).
No source changed by this proofread except the process note at the end;
no insert/commit/push; weekly-direct untouched.

## Round-2 fixes verified in place

- 연휴 = giorni di riposo consecutivi at all 15 source occurrences
  (P1 gloss + word box, P2 et-vous calc/print, P2 date card shortened to
  "ultimo giorno di riposo", Q23, P5 et-vous calc/print, Q106, P7 quotes
  x2, Q117, Q140 stem, Q141, Q149) + ABSTRACT. "giorni di festa" = 0 in
  source, SVG, print PDF and ABSTRACT; the only festivo is 공휴일 =
  giorno festivo ufficiale (correct, and contrasted on the same P1 line).
- Q74/Q112: "prima conduzione di un festival musicale di fine anno"
  (both) — 연말 가요 축제 scope restored.
- P6 banner "Ricoveri per influenza al massimo dal 2020" and ABSTRACT
  "ricoveri per influenza a 1.738, il livello più alto dalla seconda
  settimana di gennaio 2020" — subject is ricoveri, 1.738, highest since
  Jan 2020 week 2 (1.956 still higher), not a record; matches Q110/Q97.
- Q90/Q96 denominator restored: "ogni 1.000 pazienti ambulatoriali"
  (also Q89/Q95/Q127, 4 occurrences in print text); 의사환자 분율 kept
  as a rate, 접종률 = copertura vaccinale with % (Q92/Q100).
- Q48/Q62: "al 3° minuto del primo tempo supplementare" (both) —
  연장 전반 restored, idiomatic.
- ABSTRACT "Natale cade di venerdì"; 고위험군 = gruppo ad alto rischio.

## Full-round checks (all clean)

- Italian layer vs Korean core: deadlines inclusive (entro il 23
  dicembre for the 25 Dec departure waitlist; entro due giorni prima /
  entro 30 giorni prima), tense/modality/weakening correct (usciti /
  in uscita / uscita; Racconteremo le due serate… future, both nights;
  diretta TV for 생방송; per la prima volta for 처음/처음으로, 안유진
  5° anno ordinal distinct), prepositions and partitives clean (no
  con dei-type forms), Italian number format in notes (1.738, 54,1,
  68,4%, 1.000 won), box titles complete (In cifre / La struttura
  shortenings keep the Korean titles).
- ABSTRACT: Italian, single line, no ASCII double quotes, 494 B; every
  fact matches the issue (VOL.9, 21–27 Dec 2026, A2–B2, 150 esercizi,
  Natale venerdì + tre giorni di riposo consecutivi, SBS Gayo Daejeon
  first two evenings / 30°, solstizio + zuppa di fagioli rossi, mercatini
  di Seul, salvezza Gwangju FC, ricoveri 1.738 highest since Jan 2020
  week 2).
- 150 questions, numbering continuous, A2 50 / B1 73 / B2 27, pages
  10/18/18/18/18/18/12/38; keys frozen vs core except Q137–139 Italian
  translation keys (full sentences, correct) and Q140 Italian stem /
  Korean key; model 158 chars. Arithmetic spot-verified (1.738−441=
  1.297; 1.188/1.738=68,4%; 1.738 > 2×708 and < 1.956).
- TO-FILL exactly 7, same order/wording as core, in text.md and print
  PDF; KIT list matches.
- 8 pages print and web; pdftotext print = web byte-identical (raw
  53,246 B and layout); pdffonts KR faces only (Newsreader +
  Noto Serif/Sans CJK KR + UnifrakturMaguntia), no SC face, no tofu;
  Han ideographs 0, U+FFFD 0 in print text and text.md; leakage scan 0
  (译注 / VOL.8 / 2026-w51 / ko-zh-cn / 简体中文).
- CJK↔Latin junctions: only core-legitimate attached forms (광주FC,
  K리그, KBS홀/와/의, FC가); no eaten spaces, no new negative gap class.
- Dates via date -d: 21 Mon … 27 Sun Dec 2026; 9 Wed, 11 Fri, 12 Sat,
  18 Fri, 31 Thu Dec; 1 Jan 2027 Fri — all match print.
- 8 cards viewed individually: no overflow, overlap, truncation, wrong
  image/caption/credit, or footer intrusion; pairing badge + Pagina n
  di 8 on every page; TO-FILL markers sit cleanly in flow. Cards/PDF
  current with the fixed source (fixed phrases present in print text;
  scratch rebuild below).
- KIT is this edition's own; its measurements reproduce.

## Gates rerun personally

- freeze.py baseline (core-ko): 8/8 SVGs byte-identical, core integrity
  re-hashed unchanged.
- freeze.py diff: added CJK 75 (P7 11, P8 64), all Hangul quoted inside
  Italian notes/clinic or split gloss headwords, added Han 0; added
  Latin strings 466, all Italian explanation layer.
- p8.py compare: CLEAN, note-set 150 = 150, missing=[], extra=0,
  keydiff=[137, 138, 139].
- occlusion_audit.py: 0 flags (positive-control selftest fired).
- boxtitle_check.py: 102 titles, 0 DEFECT / 0 OBSERVE / 0 marginal.
- spill_sweep.py: 52 boxes, 0 SPILL (376 OBSERVE).
- check_core.py: gloss fails 0, P7 quotes 8/8 verbatim, orphan 0,
  dates verified. check_gloss.py: 11 false positives (8 instruction
  strings + 3 hyphen headwords -부터/-까지/-이래, same class as core).
- Scratch rebuild (OUT repointed): TOTAL 150, zero warnings, 8 SVGs
  byte-identical to shipped.

## Four SHA recomputed (match dispatch and KIT)

Edition: text 40,929 B
69a96ab1145bf564921e60578ba8364862e5e4426c80c9da968c9f8706b1a4ce;
print 587,886 B
9bdb15834daad05e01740d165a103c8a73f522238c42cf2eac958c111877ede6;
web 1,194,128 B
69a49f26921b92edab49de850e2bff9559b39a2452050f44135b114053acf2ed;
ABSTRACT 494 B
848a370497f240e3c111ab3aa53d543ad34d769081843d48dfd71ebe21e0f9a7.
Core: text 39,888 B
cd5d874757e20fedde99efbab9fa42847d0923f518ef88490987cc37b962f1ef;
print 725,160 B
13fff154091eda55fbbd9ada58011da399c8a573bb76b862c12d28349d8db958;
web 1,494,217 B
ac66fdc60cffc3306ece7fa757b86e25b67e755af794c26f333e48b7c02f68e6;
ABSTRACT 320 B
491789d0e15820131185c8e086c2ac6e005faadc0554f2aa454f3810d5565dd1.

## Process note (transparency, not an edition finding)

My first scratch rebuild copied the sources without repointing the
absolute OUT path, so it rewrote the edition svg/ in place. All 8 SVG
byte sizes were identical to the pre-run listing, the four SHA above
were unchanged, and a second, correctly repointed scratch rebuild
produced 8/8 SVGs byte-identical to the shipped ones; occlusion, p8
and boxtitle were rerun on the current SVGs (0 flags / CLEAN / 0
DEFECT). A __pycache__ created by that run was removed. No edition
content changed.
