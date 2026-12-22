# NOT FINAL — proofread round 2 (independent) — 2026-w53-ru-zh-tw (俄語×繁體 VOL.10)

Independent proofread, suspicion view, on the rendered product (8 cards
viewed in full + amplified crops P1 gloss / P7 clinic / P8 stems+answers;
full .text.md read against core-ru). No files changed except this report;
not published.

## Finding (1)

1. **P8 Q121 answer note — wrong measure word.**
   - Stem: «Сколько часовых поясов в стране? A. Одиннадцать · B. Десять ·
     C. Четыре», key A. Printed note (P8 answers, .text.md Q121 line and
     Answers/Page 8 line 121): 「十一次」.
   - 「次」 counts occurrences (correct for Q1/Q7, midnight arriving eleven
     times); Q121 counts time zones, so the note must be 「十一個時區」
     (at minimum 「十一個」). Evidence: P7 golden-phrase gloss already
     writes 「十一個時區，十個小時」 for the same fact; core note is bare
     «одиннадцать», so the measure word is this edition's addition.
   - Source: `content8.py:33` (`f.ex("A2", "選擇題", "A", "十一次", …)`).
   - Adjudication (how to fix): change that one note string to
     「十一個時區」, rebuild, re-export .text.md, re-render print/web,
     recompute the four SHA, then a fresh full independent proofread
     round (SOP §8.4). Do not hand-edit .text.md/PDF.

No other findings. Everything below passed.

## Gates re-run independently

- Four SHA recomputed, all match KIT/task: text
  `35dfed271b167cea872c134839ea40431bc2cab05895e546eaef6760a154ed30`
  68,731 B; print
  `4fa97ab29af05815e29d92f866652dd56cd1dbb725186a8170ce2a76d155b9f8`
  859,935 B; web
  `c0f821972588adce10a052a8581eb13ff96ec84d9afe18e6bd92b24fed9fc512`
  1,034,876 B; ABSTRACT
  `6977be7c6ef96bcae2e3e4dcd699a6d3ad26d2df36637b2a613be75764a823ff`
  533 B. Both PDFs 8 pages, 1462.5×2025 pt.
- Russian frozen verbatim: source Cyrillic-word diff core→edition adds
  no new Russian text (only headword repeats забег/дистанция/финиш/
  перерыв/полдень inside notes); removals are the Russian explanation
  layer. freeze.py diff: added CJK 2,260 chars, added Latin 124 strings
  (run fragments at CJK boundaries + P8 rewrap), as KIT states.
- Explanation layer all Traditional Chinese, Taiwan usage （公尺， 捷運-style
  furniture, 譯注｜, 第N版／共8版）: simplified-only probe over .text.md +
  ABSTRACT = 0 (CJK inventory 417 unique chars, all Traditional forms;
  shared-form chars only). pdffonts print+web: CJK faces are
  NotoSerifCJKtc / NotoSansCJKtc (web: Lucerna…CJKTC) only — no SC/JP/KR.
  No Russian explanation residue （Пояснение/Страница/Фото：/Образец = 0).
- Cyrillic seam geometry, both PDFs (PyMuPDF char boxes): 1,809 lines,
  21,217 Cyrillic chars; 235 CJK↔Cyrillic/Latin script transitions,
  0 negative gaps, 0 overlaps, 0 double spaces, 0 space-after-opening,
  0 punctuation-without-space (swallowed period). Space-before-period
  flags = 3, identical to core (letter-spaced VOL.10 masthead + two
  frozen cloze stems «___ .» Q91/Q93) — adjudicated frozen, not defects.
  P8 stem spaces measure ≥2.3 pt (core P8 min 2.26 pt); the tight look
  in crops is the core font's narrow space, identical in core-ru —
  adjudicated not a collapse. Amplified crops viewed: no glued words,
  bracket spacing or swallowed periods.
- Kinsoku: 0 visual lines starting with closing punctuation or ending
  with an opening bracket (P8 «— 第N版 —» separators are intentional
  furniture, not line-start禁字）.
- Matching left items stay Russian in all five groups (Q25–28 dates,
  Q39–42 titles, Q57–60, Q75–78 dates, Q141–144); only notes translated.
- Qualifiers kept: 約520萬 (Q65/ABSTRACT), P6 「聯邦數字，依法訂定；
  退休金1月不變」, P7 no-real-letters disclosure + VOL.11 promise,
  約6.8/6.1億 box office in Russian core untouched. Image credits in PDF:
  照片：Retired electrician — CC0 (Wikimedia Commons) ×2;
  插圖：伊凡・比利賓 — 公共領域 (Wikimedia Commons) ×2; captions match images.
- .text.md internal-semantics grep = 0 for: standalone serif/sans, hex
  colours, font names, build-log fragments (saved,/exercises so far/
  TOTAL/MODEL/FLOW OVERFLOW), flow labels (P*-col* etc.), SOP/proofread/
  lint/scratch/2026-w53/W53/TODO. Exercise stems 1–150 present and
  continuous, golden phrases with 第1–7版 sources, TOC Стр. 2–8 present.
- ABSTRACT: Traditional Chinese, single line, 0 ASCII double quotes,
  framework 「以本週話題為素材的150道練習」 present, thousands separators
  correct (2,027公尺 / 28,935盧布）.
- p8.py compare --total 150: CLEAN, noted 150/150 both, missing=[],
  extra_count=0, uncertain=[], keydiff=[] (note-set equal to core).
  All 150 keys rechecked against stems/text; arithmetic verified
  (28,935−27,093=1,842; 6.8%; Q83 4 holiday days Dec 31–Jan 3;
  Q84 3 working days; model essay 89 words as labelled).
- occlusion_audit.py (selftest OK): 0 flags, 0 NEW vs core.
  boxtitle_check.py: 81 titles, 881 body lines, 0 DEFECT / 0 OBSERVE.
- pdftotext print vs web byte-identical: 63,552 B each.
- TO-FILL: 10 in .text.md, 10 in print pdftotext, 10 in web pdftotext,
  carried verbatim from core, none pre-filled.
- Dates/weekdays verified `TZ='Europe/Moscow' date -d`: 2026-12-28 Mon,
  29 Tue, 30 Wed, 31 Thu; 2027-01-01 Fri, 02 Sat, 03 Sun, 04 Mon,
  07 Thu, 09 Sat, 10 Sun, 11 Mon, 14 Thu — all match print (incl. P6
  calendar strip пн/вт/ср/чт/пт/сб/вс and P4 КХЛ Пн/Ср/Вс rows).
- 8 cards viewed in full: no overflow, overlap, footer intrusion or
  clipped boxes; TC glyph forms correct; badge/footer pairing
  （俄語正文 繁體中文講解 / 第N版／共8版） visible every page.

## Verdict

NOT FINAL — 1 finding (Q121 note measure word). Fix as adjudicated
above, rebuild, and re-proofread a full round before insert.
