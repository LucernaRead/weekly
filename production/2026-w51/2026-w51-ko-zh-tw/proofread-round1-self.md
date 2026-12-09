# Proofread — round 1 (self), W51 Korean / Traditional-Chinese reader (VOL.8)

Date: 2026-12-08. Proofreader: fanout builder (self-check). **Verdict: 0 findings
— CLEAN.** This is a self-check only; it is NOT FINAL. An independent
proofread round follows (per brief; the builder never self-certifies FINAL).

Scope: the full `.text.md` (1,129 lines, read in full) and all 8 rendered
cards (read in full), plus the gate outputs listed in `WEEKLY-KIT.md`. The
Korean core layer is core-certified FINAL (round 3, 2026-12-07); this round
focused on the translated explanation layer (Traditional forms, Taiwan usage,
gloss accuracy, type/instruction names, P7 disclosure, P8 notes) and on the
rendered pages (overflow, overlap, truncation, orphan, wrong image, footer
intrusion).

## What was checked

- **Text read (full, 1,129 lines):** every page's articles (Korean, byte-identical
  to the core — verified by the freeze diff), glosses, boxes, calendars, date
  strips, exercise stems and options, P7 error clinic / frame / reader letter /
  disclosure / golden sentences, P8 mini-reading / writing prompt / model text.
  All numbers re-checked against the core KIT figures (48.2, 110.4, 1,356, 708,
  65%, 75%, 15/7/8, 74, 825조, 1,216억, 2.7%, 0.8, 23/30年, 44팀, 30주년,
  52日, 150分, 300人, 27,477, 13/13, 17球, 25億, 56億) — all match.
  Dates/weekdays re-checked (12/14 Mon … 12/20 Sun, 12/22 Tue, 12/24 Thu,
  12/25 Fri, 12/9 Wed, 12/12 Sat, 12/6 Sun, 12/7 Mon) — all correct.
- **Traditional forms:** no Simplified leftovers — verified by script (0 map
  old sides remain in the `.text.md` or in the print text layer) and by the
  freeze adjudication (added CJK 838, all in map new sides; added Latin
  strings 0). Taiwan forms throughout: 頭條, 重新開工, 數字看本週, 即學即練,
  本期目錄, 本週詞語, 快訊, 閃電問答, 讀頭頁，選出正確答案, 流感與年末結算,
  燈光節與兩部電影, 足球，十年首冠, 演唱會與新歌, 電池停了，什麼會停？,
  三個級別，三個主題, 易錯診所, 本週句式, 讀者園地, 本週金句, 下期預告,
  測驗與答案, 參考答案, 頁 (not 版) in all page senses, 裡 / 平台 / 為 / 吃 / 秘 / 峰.
- **Glosses:** every gloss box read; the P6 fix `通過 · 유예 延期、暫緩`
  (core typo `猝期` corrected — see FIX-LOG.md) is present and correct.
- **P7:** 8 golden sentences verbatim from this issue's own articles
  (checked by `checks_ko_en.py`: **8/8 verbatim**), each with its page
  attribution in-column and tight to the quote on the card; error clinic
  4 items correct (incl. 「中」要留空格); reader-letter disclosure present in
  Korean and Traditional Chinese ("編輯部示例信，非真實來信。" +
  "鄭重說明：截稿前未收到真實來信與8頁優秀作文，仍刊示例，順延至 VOL.9。");
  VOL.9 preview box present.
- **P8:** exercises 113–150 all present; answer key 1–150 all present and
  readable; Q150 prints as `150. ✓ 範文見本頁 H 區（151字）`; Q140 note
  "照第8頁C區130題" present; model text 151 chars.
- **Visual sweep (all 8 cards):** no overflow, no overlap, no truncation, no
  orphan, no wrong image, no footer intrusion. P1 masthead + footer
  ("Lucerna 韓語週報 VOL.8 … 正文韓語 講解繁體中文", "第1頁／共8頁")
  clean; P2 date strip + exercises 11–28 clean; P3 Christmas photo + calendar
  + exercises 29–46 clean; P4 fixtures diagram (4 boxes) + placeholder line
  "승강 플레이오프 결과는 인쇄 시점에 채워요" + exercises 47–64 clean; P5 SBS
  preview box + exercises 65–82 clean; P6 LG table + glosses + exercises
  83–100 clean; P7 columns end 1145 (35 px above the rink photo top 1180) +
  exercises 101–112 clean; P8 key block ends 65.08 px above the footer rule
  (true last baseline y=2514.92).
- **D2:** the two true D2 sites verified in SVG and visually at 3× (P3
  `보신각` after "DDP,", P5 `김지웅의` after "'Afterglow',") — clear spaces,
  matching the core FIX-LOG values exactly. The D2 scan's gap≤2 rows
  adjudicated as artifacts (dark bands, footer separators, by-design
  no-space punctuation) — 0 real defects.

## Findings

None. 0 findings.

## Observations (not findings — inherited from the core, recorded for the
## independent proofreader)

1. **Spaced "12 月" in a few translated sentences** (P5 question "你呢？12 月
   最想聽哪首新歌？"; P7 golden-sentence translations "預覽服務 12 月 18 日結束。"
   etc.) — this spacing is in the core's own text (map old sides), i.e. the
   core's established rendering for those translated sentences, not something
   this fan-out introduced. Left as is.
2. **Q130 option A "AAA를 봐요"** — looks like a placeholder but is a
   deliberate distractor (AAA = Asia Artist Awards, the W50 P5 topic),
   documented in the core's `proofread-round2.md`. Not an issue.
3. **Q42 three-way (c) miss** — check artifact (key `1000` vs article
   `1,000원` with comma); the identical check on the core gives the identical
   miss. See FIX-LOG.md. Not a content defect.
4. **Core scratch registry mojibake** — the core's `scratch-core-ko-dec07/
   reg.json` shows Q100's note as `��审23年，一审30年` (U+FFFD); this
   edition's registry has `二審23年，一審30年`. The core's printed key is
   unaffected. Mentioned, not "fixed" (the core's scratch file is not mine
   to touch).
5. **P4 table wording "국내외"** under 상태 — the core's wording, noted by the
   core's round 3 as non-issue. Inherited as is.
6. **Core typo `猝期`** — fixed in this edition's translation (FIX-LOG.md
   Fix 2); the core's source still carries it. Flagged for the coordinator.
