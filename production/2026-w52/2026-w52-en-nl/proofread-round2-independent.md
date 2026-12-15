# FINAL — Proofread round 2 (independent) — 2026-w52-en-nl

Verdict: FINAL. One full independent round, zero findings.
Target en, reader nl, VOL.9, 2026-12-21 to 2026-12-27. Read-only
except this report; no file modified, no insert/commit/push.

## Four SHA (recomputed, match dispatch and KIT)
- 2026-w52-en-nl.text.md — 55,142 B — ec6a27c7655e1dfc532a6b878f448efc5fad28f6787cfc77cf99a7c2d6d68c80
- The-Lucerna-VOL9-en-nl.pdf — 805,815 B — 85edef41092664370bc62ed358df741797c6358ba01002ef36caf928396baf2b
- The-Lucerna-VOL9-en-nl.web.pdf — 355,903 B — 286348e2239a350b85bc5adbdb84740d0b32c63fcd7a1b85dd87ef7a39e23910
- ABSTRACT.txt — 448 B — 81142678fbc9d3847e10cb2c9074811f4167fcae0a1bfda4c939838f1ce6940a
Core frozen text re-verified: 55,236 B
0702756b7cf4418dfeab9ecb0c56eaefc08895d8bf378987cf8bc659cd68b92b.

## Full round
- Read SOP, weekly-git AGENTS.md, proofreader brief, core-en KIT,
  edition KIT + proofread-round1.md + SYNC-LOG.md in full.
- Core-vs-edition text diff read line by line (all Dutch-layer lines)
  plus source diff for furniture/instr labels. English body frozen:
  150 exercises, levels A2 60 / B1 68 / B2 22 unchanged, registry keys
  identical to core except Q150 Dutch label; Boxing Day lead
  (England/Australia/New Zealand/Canada), no US lead, Ashes only in
  negations (3, same as core).
- TO-FILL 7 markers identical list and order to core:
  T2, T1, T1, T2, T3/T4, T5, T6.
- Takeover 5 fixes verified present, old forms absent:
  de perfecte beurt; als het er niet toe doet wie het doet;
  een persoon of lied met kans om te winnen;
  verkeerd werkwoord x3 / verkeerde tijd; denkbeeldige (x3).
- Dutch layer native throughout: masthead ENGELS WEEKBLAD VOL.9,
  learners line, glosses (Uitleg — / Uitleg:), bridges, captions,
  instr labels Invullen/Herschrijven/Verbeter het, Opties/Niveaus,
  ANSWERS subtitle, Pagina N / Pagina N van 8 footer on all pages,
  badges present. No English explanation residue (Note:/Answers on
  page/Complete the/Options:/Levels:/wrong verb etc. all 0).
- Dutch number/date forms: 24,9 miljoen (Dutch notes; English body
  keeps frozen 24.9), 15.00 uur, 7u49/6u58, 26 december, ma./vr./zo.;
  inclusive ranges WEEK VAN 21 TOT EN MET 27 and 24 t/m 26 dec.
  Weekdays verified with date -d (21 Mon, 22 Tue, 25 Fri, 26 Sat,
  27 Sun, 28 Mon, Jan 3 Sun, Jan 5 Tue).
- ABSTRACT Dutch, single line, no ASCII double quotes, names
  Boxing Day/Premier League/Melbourne Test/Sydney-Hobart/World
  Juniors/solstice/Christmas Number One/Harry Potter, 150
  exercises, A2-B2, page 8 answers.
- text.md box titles complete: all 45 core ALL-CAPS titles present
  (plus Dutch week line); KIT is edition-own, builder self-proof
  present (proofread-round1.md).

## Gates re-run by proofreader
- occlusion_audit.py svg/: 0 flags (selftest fired all 6 classes).
- boxtitle_check.py edition dir: 22 titles, 200 body lines,
  0 DEFECT, 0 OBSERVE, 0 marginal.
- p8.py compare core vs edition, total 150: 75 noted = 75 noted,
  CLEAN, missing=[], extra_count=0, keydiff=[150].
- freeze.py diff: added CJK only U+3000 x10, added Latin strings 321
  (Dutch layer), matching KIT.
- pdfinfo: both PDFs 8 pages, 1462.5x2025 pt. pdftotext print vs
  web byte-identical, 45,724 B each (web text layer present, q80).
  pdffonts web: all embedded/subset/unicode.
- All 8 rendered cards visually inspected page by page: no overflow,
  overlap, footer intrusion or clipped box titles; images match
  Dutch captions with credits (Sydney/Dinkum CC0, Stonehenge,
  Rialto Montreal, Wembley 1923, Alexandra Palace, Johnson);
  P8 answers fit clear of footer.

## Observations (kept, not findings)
- Uitleg: (bridges) vs Uitleg — (gloss boxes): both Dutch,
  predecessor convention, recorded in round 1.
- Section band titles and P8 section heads stay English (target
  content) with Dutch explanation subtitles, per round 1.
