# Proofread round 2 — independent (2026-12-08)

Edition `2026-w51-zh-cn-nl` (target zh-cn, reader nl; VOL.8, Dec 14–20, 2026).
Independent round-2 proofread of the final F1 build. Full read of the exported
text (3,794 lines) + visual check of all 8 rendered cards + all gates re-run
independently (not taken from the builder's logs).

## SHA verification (all four match the dispatch)

- `2026-w51-zh-cn-nl.text.md` (47,480 B):
  `659e487dcef3a02bfdeff3c025fd75af5edfcd03e1f8b8c8bd3b5e40c050d2ef` ✓
- Print PDF `Lucerna-VOL8.pdf` (21,611,766 B, NOT slimmed):
  `e11dffce0f397a988718999bdd9e74941f95d03f29469b14a85458cbfe860e0c` ✓
- Web PDF `Lucerna-VOL8.web.pdf` (2,699,095 B):
  `b36748f81aa96f0d282ec97cb3d2ef65f4a047bb681feca0b328749838ef70ac` ✓
- `WEEKLY-KIT.md`:
  `1b2935879967ce8689d59f16651f9d57b34b05d04c6c73aa518cb8805f926691` ✓
- `ABSTRACT.txt` (525 B, single line, no ASCII double quotes, Dutch):
  `ad83ffb4d29fd0f7d90d161ee1fa2ff58762f0aaa1e6fba6aa86d38fa6da4b3b` ✓
  (matches KIT §12; mentions Lucerna, 150 exercises, A2–B2 — abstract in place.)

## Gates re-run independently (scratch: `hidden_files/w51/scratch-proof-zh-cn-nl-r2-dec08/`)

- `p8.py compare` (core vs edition P8): **CLEAN**, noted 150/150 both,
  `missing=[] extra_count=0 keydiff=[]`, rc=0.
- `p8.py extract` fresh, both PDFs: noted set 150/150 each; edition keys vs
  core keys **150/150 match**.
- `freeze.py diff` core vs edition (non-strict, rc=0): added CJK **86 chars**,
  all footer/badge furniture only (P1 +2 `兰/荷`; P2–P8 +12 each
  `简体中文正文荷兰语讲解`); added Latin strings 515 (the Dutch layer).
  No added article CJK. `--strict-cjk` reports the same 86 as a FAIL by
  design for a fan-out diff (strict mode is for same-slug diffs); the
  per-page added-CJK sets contain only furniture characters.
- `occlusion_audit.py` (real run, selftest OK — all 6 planted classes fired):
  **0 flags**.
- `boxtitle_check.py`: 56 titles, 583 body lines, **0 DEFECT, 0 OBSERVE,
  0 marginal**.
- `spill_sweep.py`: 36 boxes, 102 candidates, **0 SPILL** (102 OBSERVE).
- `pdf_edge_scan.py`: 8 pages, **0 TOUCH, 0 NEAR**.
- `checks.py`: **PASS** (8 golden quotes 2×, 8 Dutch glosses 1×, badge 1,
  footer ×8, TO-FILL 6, no forbidden strings).
- `pdftotext` print vs web: **byte-identical**, 45,635 bytes each,
  sha256 `1a0cdf67571437013b3337c49a17fb2ec8db08a69d22a24b39677a608330af33`;
  TO-FILL 6 in both.
- P8 true last baseline (PyMuPDF span origins, print PDF): Q150 key line
  `150. ✓ …` at **y=1845.18pt** (matches KIT); last content span
  `— Pagina 8 —` at **y=1902.84pt**, footer rule at 1947pt → **44.16pt
  clearance**. Same last-baseline y (1902.84pt) as the core P8 (core's last
  span there is the wrapped tail of the Q112 note) — the header sitting at
  the foot of column 3 with keys 113–150 in column 4 is the template flow,
  identical geometry class to the core, not an intrusion.
- P8 / whole-doc minimum font: **9.98pt** (≥ 9.75pt floor).
- D2 scan (re-run from a copy in my scratch; first attempt was SIGPIPE-killed
  by a `head` pipe and re-run to a file): print **858** / web **858** /
  core-print **892** small-gap Latin–CJK adjacencies, **0 SPACE verdicts**
  (no eaten space). Counts match the KIT exactly.
- Key-in-article, token-aware (builder's method, replicated with fresh
  `p8.py extract` keys, body = P1–P7 only, excl. P8 answers): **148/149
  found; missing only Q112** (`中式DNA觉醒`). Registry-free re-check:
  edition extracted keys vs core extracted keys 150/150.
- Numbering: key lines 1–150 all present, unique, none missing.
  Model answer Q150: **132 characters** (120–180 required).
  8 golden quotes: each exactly **2×**. TO-FILL: 3 boxes, 6 mentions, all
  with Chinese notice + Dutch line, nothing pre-filled.
- Dates/weekdays re-verified with `date -d` (Asia/Shanghai): Dec 14 Mon,
  15 Tue, 16 Wed, 17 Thu, 18 Fri, 19 Sat, 20 Sun, 21 Mon, 22 Tue;
  Dec 1 Tue, Dec 4 Fri, Dec 5 Sat, Dec 6 Sun, Dec 7 Mon, Nov 13 Fri —
  all as printed. Arithmetic re-checked: 474−343=131; 474−347=127;
  347−335=12; 4/343≈1.2%; Dec 14 CBA 6 games; Beijing 4 games/week.

## F1 fix re-verified (the builder's only defect)

The fan-out map had translated 77 furniture labels into Dutch, dropping the
Chinese (e.g. `头条 Top story` → `Het hoofdverhaal Top story`), which broke
Q110 (key 快照 survived only in the P8 answers). Independent re-check:

- Q110 key 快照 **is derivable from the body again**: P7 B2 head
  `十个词，一张快照　Een beeld` (`2026-w51-zh-cn-nl.text.md:2771`), and the
  P8 note at line 3724. Core body also has 快照 1× (same head).
- 28 representative restored labels verified present with Chinese kept and
  the English gloss translated to Dutch, e.g. `头条 Het hoofdverhaal`,
  `数字看本周 Deze week in cijfers`, `生活 Leven`, `文化 Cultuur`,
  `体育 Sport`, `青年 Jongeren`, `深读 Diepgaand lezen`, `词语 Woorden`,
  `贺岁档片单 Binnenkort te zien`, `即学即练 Probeer het nu`,
  `本周词 Woord van de week`, `快讯 Kort nieuws`, `闪电问答 Bliksemquiz`,
  `冰雪词语卡 Woordenkaart ijs en sneeuw`, `文化小日历 Cultuurkalender`,
  `体育小日历 Sportminikalender`, `考试小日历 Examenkalender`,
  `易错诊所 Foutenkliniek`, `本周句式 Zinspatroon`, `读者园地 Lezershoek`,
  `本周金句 Zinnen van de week`, `下期预告 Volgende week`,
  `测验与答案 Toets en antwoorden`, `本周大测验 De grote quiz`,
  `判断对错 Juist of onjuist`.
- The three shortened heads are present and fit (boxtitle 0 DEFECT,
  occlusion 0 flags): `A2 流行语里的新词 Buzzwoorden`,
  `B2 十个词，一张快照 Een beeld`, `D 读一读，答一答 Lees, antwoord`.
- No F1 remnant found: `Het hoofdverhaal Top story` absent,
  `Tien woorden` absent, `Lees en antwoord` absent (only the corrected
  `Lees, antwoord`).
- The F1 fix introduced no new geometry defect: boxtitle was 14 DEFECT
  pre-fix, 0 DEFECT now; occlusion 0; spill 0.

## Full-read notes (checked, no defect)

- P1: masthead/kicker/badge/date, lead, notes box, numbers box, coming-soon
  list, try-it Q1–6, calendar, contents, word of the week, briefs, quick
  quiz Q7–10 — all present; article text matches the core.
- P2: notes box, AI-phones article, practice example, `Wist je dat?`,
  `Vertel over jezelf`, word cards, golden sentence, exercises Q11–28.
- P3: UNESCO + Star Awards articles, culture dates, TO-FILL box (Star Awards
  results), exercises Q29–46.
- P4: luge + CBA + esports articles, fixtures table, sports dates, TO-FILL
  box (PMGC/PGC champions), match-words box, exercises Q47–64.
- P5: exam article, word boxes, checklist, exam dates, TO-FILL box
  (post-exam reactions), exercises Q65–82.
- P6: deep-read article, chart (bars proportional; 2027 bar olive), key
  points, three questions, exercises Q83–100.
- P7: A2/B1/B2 columns, error clinic (4 items), sentence frame, readers'
  corner (editor's example letter + deferral disclosure + Dutch editor's
  note), golden phrases ×8 with Dutch glosses and page refs, VOL.9 teaser,
  exercises Q101–112.
- P8: test sections A–F with Dutch type names, writing prompt, 132-character
  model answer, keys 1–150 with Dutch notes, Q150 prints `✓`.
- No leftover English furniture (`Level A2→B1` kept verbatim, as in the
  fr/de siblings); no `TODO` / `2026-w51` / `W51` strings; footer
  `Pagina N van 8` once per page.

## Visual check — all 8 cards

- P1: clean. Restored labels fit; masthead, badge, quiz row, cinema photo
  + caption, footer all clean.
- P2: clean. Band `生活 Leven` + sub fits; notes box, word cards,
  exercises A–D, footer clean. Mid-page whitespace is the known template
  whitespace (KIT §3).
- P3: clean. Band `文化 Cultuur`, TO-FILL box, culture dates,
  `Vertel over jezelf` clean.
- P4: clean. Band `体育 Sport`, fixtures table, TO-FILL box, match-words
  box clean. (Luge photo observation — see O-4 below.)
- P5: clean. Band `青年 Jongeren`, word boxes, checklist, TO-FILL box,
  exercises clean.
- P6: clean. Chart bars + Dutch note, key points, three questions clean.
- P7: clean. Three column heads fit; error clinic, sentence frame,
  readers' corner, golden phrases, teaser clean; attribution lines inside
  columns, tight to quotes.
- P8: clean. Test sections, keys 1–150, model answer, footer clean;
  last content baseline 44.16pt above the footer rule.

## Non-blocking observations (per standing coordinator adjudication — NOT defects)

- O-1 — Q39 (key `21`): not derivable from the article prose (the P3 article
  says the bid passed UNESCO review but never names the 21st session).
  Answer IS in the printed P8 note (`39. 21 — De 21e zitting van het
  comité.`). Same class as zh-cn-en round-2 O3 / zh-cn-it I-1, adjudicated
  NON-BLOCKING (coordinator-adjudication-round2.md in the zh-cn-it dir;
  core round-2 verified the fact). No action.
- O-2 — Q111 (key `A`, phrase `画地为牢`): occurs 1× in the whole edition =
  the Q111 stem itself; the B2 column never mentions the word or the
  debate. Answer IS in the printed P8 note (`111. A — Afwezigheid leidde
  tot discussie; lijsten niet unaniem.`). Same adjudication class as O-1.
  No action.
- O-3 — Q112 (key `中式DNA觉醒`): occurs 0× in the P1–P7 body (also 0× in
  the CORE body, verified by grep); the B2 column names only 5 of the 10
  buzzwords. Answer IS in the printed P8 note (`112. 中式DNA觉醒 — Het
  tiende buzzwoord …`). Same adjudication class as O-1. No action.
- O-4 — P4 luge photo's right edge crops the banner text (`var…`): the
  core's own image frame, unchanged by translation; the core round-3 FINAL
  passed it (same observation as zh-cn-en round 1). No action.

## Verdict

**Verdict: FINAL — 0 issues.**
