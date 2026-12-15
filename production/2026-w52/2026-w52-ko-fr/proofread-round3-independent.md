FINAL — 2026-w52-ko-fr (ko target, fr reader, VOL.9), fresh full independent proofread after round-3 fix. Zero findings.

Scope done personally: SOP, weekly-git AGENTS.md and W52 proofreader brief read in full; edition WEEKLY-KIT.md, FIX-round3.md, PROOFREAD-round2.md and core-ko KIT read; text.md (1,135 lines) read P1–P8 line by line against the frozen Korean core (line diff vs core text.md: every differing line is French explanation layer/furniture); all 150 stems/options and all 150 P8 keys with French notes checked against prose, chart and core; 8 cards viewed individually; dates verified with date -d (2026-12-21 Mon … 12-27 Sun, 12-09 Wed, 12-12 Sat, 12-11 Fri, 12-18 Fri, 12-23 Wed, 12-16 Wed, 12-31 Thu, 2027-01-01 Fri); arithmetic rechecked (1,738−441=1,297; 1,188/1,738=68.4%; 1,738>2×708; 86≈2×47; Dec 11–Jan 31=52 days; episodes 16–22=7; model 158 chars).

French-layer checks (dispatch focus):
- 연휴 throughout = « jours de congé qui se suivent / de suite » (P1 gloss + word box, P2 « dernier jour de congé », P7 quote, Q140 stem, notes 23/106/117/141/149, ABSTRACT « trois jours de congé »); print text contains exactly one « férié », the 공휴일 gloss « jour férié officiel ». No 연휴/공휴일 collapse remains.
- First-time scope correct: notes 74/112 « Jisoo présente un gala de fin d'année pour la 1re fois »; notes 69/128 « An Yu-jin présente le Gayo Daejeon pour la 5e année »; Gayo Daejeon first-time always scoped to two days/evenings (P7 quote, notes 31/43/109/143, ABSTRACT).
- 의사환자 분율 named « Cas suspects … pour 1 000 » (notes 89/90/95/96/127, incl. 7–12 ans 125,9 le plus élevé, hausse 7 semaines); 접종률 = « taux de vaccination » / note 92 « Vaccination 65 ans et + : 77,3 % », note 100 children 65,6 % < 77,3 % — rates not conflated. Flu hospitalisation scope preserved in prose/chart (223 sentinel hospitals, official KDCA figures, not practice data); French shorthand notes do not widen it.
- 연장 전반 = « 3e min de la 1re mi-temps de la prolongation » (notes 48/62); 새벽 1시 = « jusqu'à 1 h du matin » ×3 (notes 51/56/64); 풍경 = « paysage » (P4), 무대 = « scène » kept distinct.
- Deadlines/modality/hedging preserved: liste d'attente limite 23 déc. (note 15), jusqu'à 2 jours avant (28), films « prévus » (41), TO-FILL items keep reported/expected wording, no unconfirmed fact asserted in French.
- French number format in the French layer: thousands with space (1 738, 1 000, 1 361, 1 956, 1 297), decimal comma (54,1 / 125,9 / 68,4 % / 77,3 % / 65,6 %), « 21 h 20 », « 1 h du matin ». Comma-thousands forms occur only inside the frozen Korean core/keys.
- Section headers match core content (Vie quotidienne, Culture / Les galas de fin d'année, Sport / Sports d'hiver, Gwangju se maintient, Jeunesse, Lecture approfondie / Grippe : record depuis 7 ans, Langue, Test et réponses); pairing badge P1 and footer pairing on all 8 pages.
- ABSTRACT.txt: French, single line, no ASCII double quote, VOL.9, dates, real topics, 150 exercices, A2 à B2, explications en français, réponses page 8.
- No Chinese residue: Han ideographs 0 and U+FFFD 0 in print text and text.md; no VOL.8 / 2026-w51 / ko-zh-cn leakage.

Mechanical gates rerun personally:
- freeze.py diff: added CJK 38 (P7 10, P8 28, all Korean quoted inside French notes/gloss headwords — legitimate), added Latin strings 471, all French layer.
- p8.py compare: CLEAN, core 150 noted = edition 150 noted, missing=[], extra=0, keydiff=[137, 138, 139] (French translation keys, expected); note-set equal.
- occlusion_audit.py: 0 flags (positive-control selftest fired). boxtitle_check.py: 102 titles, 0 DEFECT / 0 OBSERVE / 0 marginal. spill_sweep.py: 52 boxes, 0 SPILL (365 OBSERVE).
- check_core.py: gloss fails 0, P7 quotes 8/8 verbatim, orphan 0, dates verified. check_gloss.py: 11 misses, all false positives (8 exercise instruction strings + -부터/-까지/-이래 attached in prose).
- pdftotext print = web byte-identical, 51,543 B (>0). pdfinfo: 8 pages both, 1462.5×2025 pt. pdffonts print+web: Newsreader + Noto Serif/Sans CJK KR + UnifrakturMaguntia only — KR face, no SC face, no tofu; CJK↔Latin junctions clean on cards (광주FC, K리그1 etc. are legitimate no-space compounds).
- TO-FILL exactly 7 in text.md and print PDF (2026-12-18, 12-20, 12-25×4, 12-26), unchanged from core. Exercises 150, numbering continuous.
- Cards P1–P8 viewed: no overflow, overlap, truncation, footer intrusion or wrong image; chart bars 441/460/930/1,361/1,738 correct; cards/PDF carry the round-3 fixes (not stale). KIT is this edition's (ko-fr, round3 measurements).

Four SHA recomputed personally, all match dispatch and KIT:
- Edition text 40,667 B da2d0b590e7a48a3cf570ec8fa8b88388881e5db8006d6189e1ba741dd21c428
- Edition print 595,237 B f8ca03c0f0707ba82a22402b8eef6eb2778ab040e7997364a4f32c0659eb64c4
- Edition web 1,197,920 B 581a91d243b0bdb9ed14f7a7b5a5b167f17ca1dc21e8670bfe53636217d8c349
- Edition ABSTRACT 613 B 9d4aa3d8a66b2f0455c093c20c6cad4e80d2d9e59c2f80d0a75775ffc907e246
- Core text 39,888 B cd5d874757e20fedde99efbab9fa42847d0923f518ef88490987cc37b962f1ef
- Core print 725,160 B 13fff154091eda55fbbd9ada58011da399c8a573bb76b862c12d28349d8db958
- Core web 1,494,217 B ac66fdc60cffc3306ece7fa757b86e25b67e755af794c26f333e48b7c02f68e6
- Core ABSTRACT 320 B 491789d0e15820131185c8e086c2ac6e005faadc0554f2aa454f3810d5565dd1

Verdict: FINAL (one full round, zero findings).
