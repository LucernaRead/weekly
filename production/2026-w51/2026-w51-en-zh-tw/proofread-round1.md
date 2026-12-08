# Proofread round 1 — 2026-w51-en-zh-tw (builder self-pass)

Edition: English target × Traditional Chinese reader, VOL.8, week
14–20 December 2026. Slug `2026-w51-en-zh-tw`.
Date: 2026-12-07. Method: full read of `2026-w51-en-zh-tw.text.md`
(1,343 lines, all 8 pages + answers appendix) + visual check of all
8 rendered cards (see below).

## Text read — findings

ZERO findings. Checks performed on the full read:

- Target (English) content byte-identical to the core — verified
  separately by `compare_textmd2.py` (body lines identical except
  map-covered translations; answers keys identical for all 150 except
  Q150's explanation label, same as the published en-zh-cn sibling)
  and by `adjudicate_freeze.py` (freeze diff: 0 unexplained added,
  0 unexplained removed, all added CJK traceable to the map).
- All 150 answers re-read against their exercise stems: keys match
  the stems; translated notes match the English note they replace
  (spot-verified Q3, Q8, Q20, Q46, Q50–51, Q61, Q65–66, Q80, Q82,
  Q88, Q93, Q109, Q111, Q123, Q125, Q129–132, Q150).
- Match-set lefts verified against their rights: P2 (break up c /
  market d / solstice a / frost b), P3 (blockbuster b / preview a /
  race d / catchphrase c), P4 (urn c / draw a / aggregate b /
  rival d), P5 (ban c / account b / comply d / treble a),
  P8-F (verdict c / breach a / draw d / urn b).
- Golden sentences 8/8 present verbatim (P7 list + source article),
  confirmed by checks.py (2x each).
- TO-FILL T1–T6 all present, boxed, unfilled; no temperatures or
  results invented (T1 jungle winner, T2 SPOTY winner, T3 Strictly
  winner, T4 Ashes 3rd Test result, T5 Matchweek 16 results,
  T6 Bank of England decision).
- F-MAIL: editor's example letter + disclosure carried over; no
  reader letter invented. VOL.7→VOL.8→VOL.9 rollover wording matches
  the W50 zh-tw precedent ("VOL.7承諾自VOL.8起刊登讀者來信……
  真正的來信將自VOL.9起刊登").
- Q80 key "Young people are going online." — core round-2 fix F2
  present.
- Headline "THREE FINALS, TWELVE DAYS" — core round-2 fix F1 present.
- Traditional forms verified: 為 (not 爲), 裡 (not 裏), 拿著, 想像,
  洩露, 隱秘, 統計週, 平台, 頁 (page footer, not 版), 譯註｜ gloss
  prefix, 英語週報 masthead, 講解繁體中文 footer.
- ABSTRACT.txt: single line, practice framing, no ASCII double quotes.

## Visual check of all 8 cards

All 8 rendered cards viewed in full (1950×2700 each), 2026-12-07
17:55–18:05 UTC. ZERO findings:

- P1: kicker "英語週報 · VOL.8 · CITY · SPOTY · THE JUNGLE" centred,
  learners' line "英語正文　繁體中文講解 — 為中文讀者編寫的版本";
  TO-FILL T1/T2 boxes boxed with 【TO-FILL T1】/【TO-FILL T2】; gloss
  "提示：a verdict = 法院的裁決；guilty = 法院認定你有罪。";
  footer "第1頁／共8頁". No overflow, no overlap.
- P2: gloss box "譯註｜to break up = 放假；a market = 室外小店鋪聚集
  的地方；the solstice = 一年中最短的一天。"; AND YOU? paragraph in
  Traditional; type names 填空/改寫/詞語配對; footer 第2頁.
- P3: gloss box "譯註｜a blockbuster = 非常賣座的大片；…"; TO-FILL T3
  boxed; "提示：五句話——誰、在哪裡、發生了什麼、意外、結局。";
  footer 第3頁.
- P4: gloss box "譯註｜the urn = 灰燼杯爭奪的小獎盃；…"; TO-FILL
  T4/T5 boxed; "提示：短句就是鮮活的英語——…"; footer 第4頁.
- P5: gloss box "譯註｜a ban = 禁止某事的規定；an account = 你在網站
  上的賬號；to comply = 遵守規定。"; "提示：treble 20 = 60分；三個
  treble 20 = 180分，完美的一輪。"; footer 第5頁.
- P6: gloss box "譯註｜a breach = 入侵計算機系統；a database = 信息庫；
  the dark web = 互聯網的隱秘部分。"; TO-FILL T6 boxed; both 提示：
  lines; footer 第6頁.
- P7: all six gloss boxes with 譯註｜ prefix (verdict / breach /
  present perfect / past simple / passive / second conditional);
  "金句（原句）——學會它們，你也能這樣寫。"; "用下列詞語填空：…";
  Readers' Corner + example letter; 改正它 instr; footer 第7頁.
- P8: cloze + all sections; "選項："; model text 99 words; ANSWERS
  block "全部答案及簡要註釋（第1–8頁）" with "— 第N頁 —" separators;
  last key line "150. 開放題——見寫作框；範文在框內 (按內容要點評分)"
  clear of the footer (last baseline y=2558.8, last ink row 2561,
  footer rule 2596, footer text 2624 — 35px clearance); footer 第8頁.
- D2 watch: 330 Latin↔CJK junctions measured on the cards; 30 read
  0px and 9 read 1px by ink-column scan. All 39 crops viewed at 3×:
  every junction shows distinct, non-touching glyphs with a clear
  visible gap (U+3000 separators, 【TO-FILL T】 brackets, and
  no-space-by-design note strings such as "115項", "verdict用is" —
  the same strings as the published en-zh-cn sibling). The 0px
  readings are measurement artifacts (masthead rule / box borders
  crossing the scan band). NO glyph-touching junction; no fix needed.
  The 59 junctions at 2px (1.5pt) are the normal reduced-gap renderer
  characteristic with a clear visible gap. No source note was edited.

## Verdict

Round 1: CLEAN — 0 findings. No fixes required; no gate re-run needed
(all gates ran on these final artifacts after the render).
