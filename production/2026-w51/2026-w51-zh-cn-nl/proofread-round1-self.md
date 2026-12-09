# Proofread round 1 — self-pass (resume builder), 2026-12-08

Edition `2026-w51-zh-cn-nl` (target=zh-cn, reader=nl), final F1 build.
This is a SELF-pass by the (resume) builder. It is NOT a FINAL
certification. An independent proofread follows; publish is HELD until
it lands FINAL.

## Method

- Resume from the dead batch-1 builder's disk state: map v2 + run3 SVG
  verified byte-identical on re-dump; text.md re-exported from the
  current SVG (47,480 bytes, 3,794 lines); registry re-dumped fresh
  (150 entries).
- Full verification of the exported text `2026-w51-zh-cn-nl.text.md`
  (P1–P8 in order) against the core: every headline, article
  paragraph, box, exercise stem, key and note — via the shared gates
  (see WEEKLY-KIT.md Measurements) plus a targeted full-text scan for
  core-text loss (CJK-loss scan over all 5 content files against the
  core, 77 hits — that scan found defect F1).
- Visual check of all 8 rendered cards (`cards/*.png`, F1 render):
  overflow, overlap, truncation, orphans, wrong image, footer
  intrusion, P7 attribution lines inside columns, tight to quotes.
- Automated gates (all green — see WEEKLY-KIT.md Measurements):
  checks.py PASS, p8 compare CLEAN 150/150 keydiff=[], occlusion
  0 flags, boxtitle 0 DEFECT, spill 0 SPILL, edge scan 0 TOUCH
  0 NEAR, style_check rc=0 (badges 135, 0 mismatches), D2 scan
  0 SPACE verdicts, registry-vs-P8 149/150 (Q150 by design),
  registry-vs-core 150/150, key-in-article token-aware 148/149
  (only Q112, adjudicated non-blocking — see below).

## What was checked in the read

- P1: masthead/kicker/badge ("TEKST IN HET VEREENVOUDIGD CHINEES
  UITLEG IN HET NEDERLANDS")/tagline/date in Dutch; lead article,
  notes box (Notities, 1 of 6), numbers box, coming-soon list, try-it
  (Q1–6), calendar, contents, word of the week (2 lines), briefs,
  quick quiz (Q7–10) — all present, article text byte-identical to
  the core.
- P2: notes box, AI-phones article, practice example ("Oefenvoorbeeld
  练习例子"), "Wist je dat?", "Vertel over jezelf" (Dutch question +
  Chinese call), word cards with Dutch glosses, golden sentence
  「去之前，先看公告。」, exercises A–D (Q11–28) — all present.
- P3: UNESCO article, Star Awards article, culture dates, TO-FILL box
  (Chinese notice + Dutch "TO-FILL: uitslagen van de Star Awards, in
  te vullen vóór de perstijd. Niet verzinnen."), "Vertel over jezelf",
  exercises Q29–46 — all present.
- P4: luge + CBA + esports articles, fixtures table with Dutch note,
  sports dates, TO-FILL box (PMGC/PGC champions), match-words box,
  "Vertel over jezelf", exercises Q47–64 — all present.
- P5: exam article, word boxes with Dutch glosses (headwords kept,
  golden sentence 「先考这一轮」 inline), checklist with Dutch
  glosses, exam dates, TO-FILL box (post-exam reactions),
  "Vertel over jezelf", exercises Q65–82 — all present.
- P6: deep-read article, chart note fully Dutch, key points, three
  questions, "Vertel over jezelf", exercises Q83–100 — all present.
- P7: A2/B1/B2 columns (Dutch teaching sentences, headwords kept),
  error clinic (4 items, Dutch notes), sentence frame, readers'
  corner (example letter in Chinese + deferral disclosure + Dutch
  editor's note), golden phrases ×8 with Dutch glosses, teaser in
  Chinese (VOL.9), exercises Q101–112 — all present.
- P8: test sections A–F with Dutch type names, writing prompt,
  132-character model answer, keys 1–150 with Dutch notes, Q150 key
  frozen in Chinese "（开放题，范文如下）" (P8 prints "✓" — same as
  the core).
- Golden sentences: all 8 occur exactly 2× (article text + P7 phrases
  list), verified by checks.py.
- TO-FILL: 3 boxes, all present with Chinese notice + Dutch line;
  "TO-FILL" count 6 in print and web text.
- No leftover English furniture; no "2026-w51"/"W51"/"TODO" strings;
  footer "Pagina N van 8" ×1 per page; badge present.
- Non-blocking observations (standing coordinator adjudication,
  brief-resume-drain-dec08.md): Q39 (key 21), Q111 (key A, phrase
  「画地为牢」), Q112 (key 中式DNA觉醒) are not derivable from the
  article prose — Q112 is absent from the CORE body too (verified by
  grep). Same class as zh-cn-en round-2 O3 (FINAL). Answers ARE in
  the printed P8 notes. NOT defects; no action.

## Visual check (all 8 cards)

- P1: clean. Restored labels ("头条 Het hoofdverhaal",
  "贺岁档片单 Binnenkort te zien", "即学即练 Probeer het nu",
  "数字看本周 Deze week in cijfers", "本周日历 Deze week",
  "本期目录 Inhoud", "本周词 Woord van de week",
  "快讯 Kort nieuws", "闪电问答 Bliksemquiz") all fit, no rule
  crossing. Masthead, kicker, badge, quiz row, image and captions
  all clean.
- P2: clean. Band "生活 Leven" + sub "Level A2→B1
  冰雪大世界开园在即 AI手机 IJs & AI-telefoons" fits. Notes box,
  word cards, exercises A–D, footer all clean.
- P3: clean. Band "文化 Cultuur", TO-FILL box, culture dates,
  "Vertel over jezelf" all clean.
- P4: clean. Band "体育 Sport", fixtures table, TO-FILL box,
  match-words box all clean. OBSERVATION (not a defect): the luge
  photo's right edge crops the banner text ("var…") — that is the
  core's own image frame, unchanged by translation; the core round-3
  FINAL passed it (same observation as zh-cn-en round 1).
- P5: clean. Band "青年 Jongeren", word boxes, checklist, TO-FILL
  box, exercises all clean.
- P6: clean. Chart bars + Dutch note, key points, three questions
  all clean.
- P7: clean. Three column heads fit ("A2 流行语里的新词
  Buzzwoorden", "B1 流行语的句式 Patronen",
  "B2 十个词，一张快照 Een beeld"); error clinic, sentence frame,
  readers' corner, golden phrases, teaser all clean; attribution
  lines inside columns, tight to quotes.
- P8: clean. Test sections, keys 1–150, model answer, footer all
  clean; entry 150 clear above the footer rule (PDF span origin
  y=1845.18pt; footer rule at 1947pt PDF).

## Verdict

CLEAN — 0 issues found in the full read + visual check of the F1
build. The one defect found during the build (F1, 77 translated
furniture labels incl. the Q110 breakage) was fixed in-map and
re-verified: all gates green on the rebuilt PDFs, 0 HEAD TOO WIDE /
FLOW OVERFLOW, occlusion 0 flags, boxtitle 0 DEFECT (was 14).

Self-pass only. Independent proofread to verify.
