# Builder self-proofread round 1 — 2027-w01-zh-tw-ru, VOL.11

2026-12-28. Not FINAL; independent proofread pending.

## Scope checked in full
- All 8 cards viewed page by page: no overflow, overlap, footer
  intrusion, glued Russian words or split words; captions match
  images, CC0 credits present; masthead badge visible
  (繁體中文正文　Текст на традиционном китайском, пояснения
  по-русски), footer and Страница {n} из 8 on every page.
- Russian layer read in full against the core English layer:
  glosses, vocabulary definitions (P7 A2/B1/B2 lists carry
  pinyin + Russian meaning), exercise notes, P8 answer notes,
  heads, bands, rails, furniture, ABSTRACT. Latin leftovers in
  text.md are only proper names (YOASOBI, WinterFest, Victoria
  Park, Taipei Dome, Central, Tsim Sha Tsui, Causeway Bay,
  World Trade), abbreviations (TRA, HSR, GSAT, ATP, TPBL, HBL),
  pinyin citations and TO-FILL markers.
- Core layer: freeze diff --strict-cjk added CJK = 0; checks.py
  SIMP_ONLY_HITS [] (no Simplified-only glyphs); Taiwan usage
  retained from core verbatim. P6 「比連假前多兩天、後多一天，
  共多三天」 present verbatim in source, SVG and text.md.
- Answers: p8 compare CLEAN, 150/150 noted, keydiff=[];
  registry TOTAL 150 (A2 44/B1 74/B2 32; pages
  10/18/18/18/18/18/12/38); P8 last answer baseline 2542.16,
  footer 2624; min answer font 13.0.
- Dates/weekdays: date -d Asia/Taipei — Jan 4 Mon, 5 Tue,
  9 Sat, 10 Sun, 17 Sun, 20 Wed, 21 Thu, 22 Fri, 23 Sat,
  31 Sun, Feb 4 Thu, 5 Fri, 6 Sat, 10 Wed; all printed
  weekdays agree. Arithmetic notes rechecked (7/10/11/21 days,
  13 days Jan 23–Feb 4, 15 days Minor→Major Cold, 18 days
  Jan 4–22, 3 hours doors→show, 5 hours lights).
- TO-FILL: 31 visible markers in source and text.md, verbatim,
  none filled; no exercise answer depends on them.
- Geometry: occlusion_audit 0 flags (NEW vs core 0),
  boxtitle 46/582 0/0/0, spill 0 SPILL; run zero FLOW
  OVERFLOW / HEAD TOO WIDE after trims.
- Fonts: pdffonts print+web — CJK TC faces only, no SC/JP/KR;
  Russian in Noto Sans. pdftotext print = web, 106,107 B.

## Findings during build (fixed, re-rendered, rechecked)
1. P6-main FLOW OVERFLOW: three Russian glosses shortened.
2. HEAD TOO WIDE P7 B1 head and P8 D head: shortened to
   Про экзамен / Чтение и ответы.
After fixes: full rebuild zero warnings, all gates green,
8 cards re-viewed. Zero remaining findings in this round.

## Retained as-is
- Date ranges in abbreviated form (23 янв.–4 фев.) in notes.
- Proper names kept in Latin (WinterFest, Victoria Park etc.),
  matching core/nl precedent; pinyin kept for cited terms.
- Print/web PDFs 1,067,459 / 1,072,383 B (over 1 MB from added
  Noto Sans Cyrillic subsets; images already compressed).
