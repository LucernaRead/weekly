# FIX-LOG — 2026-w51-zh-cn-nl (fan-out resume builder)

## Build F1 (2026-12-08, resume build — the only build in this file)

The batch-1 builder died in the ~22:03 UTC runtime restart drain,
mid-render (cards p1–p2 re-rendered 22:02–22:03, p3–p8 and both PDFs
stale from the pre-map-v2 build; no KIT/FIX-LOG/self-proofread). The
resume builder re-exported text.md, re-dumped the registry (SVG
byte-identical on re-dump), ran the full self-proofread, found defect
F1 below, fixed it in-map, and re-rendered everything.

### F1 — 77 furniture labels had been translated into Dutch, dropping the Chinese (systematic)

- Found by: the token-aware key-in-article check (Q110 key 快照
  missing from the P1–P7 body) + a CJK-loss scan of all 5 content
  files against the core (every line where the core has CJK and the
  edition has none).
- Cause: the fan-out map translated core Chinese labels into Dutch
  and KEPT the English gloss, e.g. core "头条　Top story" became
  "Het hoofdverhaal　Top story". All 8 finished zh-cn siblings do
  the opposite: keep the Chinese label (target language) and
  translate the English gloss into the reader language, e.g. fr
  "头条　À la une", ja "头条　トップストーリー", fr band
  "生活　Vie quotidienne" / "Level A2→B1　冰雪大世界开园在即　AI手机
  Glace et téléphones IA" ("Level" kept verbatim, Chinese titles
  kept, English gloss translated). The nl edition was the outlier
  on all 77 labels: section heads, box titles, band titles/subs,
  exercise heads, P8 section heads.
- Harm (concrete, not cosmetic): the P7 B2 head
  "十个词，一张快照" had become "Tien woorden", so Q110's key 快照
  survived only in the P8 answers and was no longer derivable from
  the article prose. The other 76 labels removed Chinese the reader
  is meant to see, with no compensating benefit.
- Fix (in-map, `scratch/fix_f1_labels.py`, 83 occurrences across
  content12/34/56/7/8.py; map.json entries updated to match): for
  each label, restore the core Chinese segment(s) and translate the
  English gloss into Dutch, e.g. "头条　Het hoofdverhaal",
  "数字看本周　Deze week in cijfers",
  "生活　Leven" / "Level A2→B1　冰雪大世界开园在即　AI手机
  IJs & AI-telefoons". "Level A2→B1" reverted to verbatim (fr/de
  keep it). The masthead badge (fully Dutch, required by
  checks.py) and the footer were NOT touched.
- Three heads were too wide after the restore (HEAD TOO WIDE at
  24pt in the 422.5px column; `head()` draws without wrapping, so
  this is a real overflow): the Dutch glosses were shortened the
  way the predecessor's fix_titles.py and the siblings do it —
  "A2　流行语里的新词　Nieuwe woorden" (446.8px) →
  "A2　流行语里的新词　Buzzwoorden" (410.6px);
  "B2　十个词，一张快照　Tien woorden" (435.0px) →
  "B2　十个词，一张快照　Een beeld" (387.6px, mirrors de
  "Ein Bild"); "D　读一读，答一答　Lees en antwoord" (441.8px) →
  "D　读一读，答一答　Lees, antwoord" (413.6px, mirrors it
  "Leggi, rispondi" / es "Leer, responder"). Measured with the
  edition's own `text_w` (sans bold 24pt).
- Verification after the fix (final build, 2026-12-08 22:30 UTC):
  run.py 0 HEAD TOO WIDE / FLOW OVERFLOW; flows identical to the
  pre-fix build; checks.py PASS; p8 compare CLEAN 150/150;
  key-in-article 148/149 (only Q112, adjudicated non-blocking —
  absent from the CORE body too); Q110 快照 derivable again;
  occlusion 0 flags; boxtitle 0 DEFECT (was 14 DEFECT on the
  pre-fix build — F1 cleared all of them); spill 0 SPILL (was 1);
  edge scan 0 TOUCH 0 NEAR; D2 scan 0 SPACE verdicts; all 8 cards
  visually checked, clean.

### Not defects (recorded, no action)

- Q39 / Q111 / Q112 keys not derivable from article prose: standing
  coordinator adjudication (brief-resume-drain-dec08.md) — NON-BLOCKING
  observations, same class as zh-cn-en round-2 O3 (FINAL). Q112 is
  absent from the core body too; answers are in the printed P8 notes.
- P4 luge photo's right edge crops the banner text ("var…"): the
  core's own image frame, unchanged by translation (same observation
  as zh-cn-en round 1).
