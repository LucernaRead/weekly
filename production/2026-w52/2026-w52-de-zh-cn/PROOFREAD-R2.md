# PROOFREAD R2 (independent) — 2026-w52-de-zh-cn

FINAL — complete round, zero findings.

Scope: SOP, weekly-git AGENTS.md, W52 proofreader brief and builder
proofread-round1.md read in full. Full text export read P1–P8 (all 150
exercises and answers), Simplified Chinese explanation layer checked
sentence by sentence against the frozen German core (core text diff),
8 cards viewed individually, mechanical gates re-run by this proofreader.
No files modified except this report; no insert/commit/push.

## Four SHA re-verified (match builder report and KIT)

- text 2026-w52-de-zh-cn.text.md — 44,421 B —
  c4f739e643894b2b84c9bcd44ccc24597409231a44c67ae3bc8407dbb9fae58d
- print Die-Lucerna-VOL9-de-zh-cn.pdf — 779,774 B —
  37190c533caaaf5632f89dc4a212a572b1a928087ca6061902abc31cf2606370
- web q80 Die-Lucerna-VOL9-de-zh-cn.web.pdf — 657,789 B —
  fcdab7635601e7a3b03279fff7a6151773c745b1d48127ab0eb8e25d1f7fe5d9
- ABSTRACT.txt — 379 B —
  46c26948f828cb8faf03cc75f2db129618dad09a21b8b313464a63b1d11c3a85
  (single Simplified Chinese line, no ASCII double quote)

## Explanation layer vs core

- Shorten qualifiers kept: P7 quote gloss "2026年热红酒平均约4,60欧元。"
  (2026 / im Durchschnitt / etwa all present); Pflege gloss
  "须在12月31日前申领最高3.539欧元的年度余额，不申领就会失效。"
  (bis zu 3.539 Euro / bis zum 31. Dezember deadline day / verfallen all
  present); Q41 note "约1.000" (etwa 1.000 Sternsinger); Q80 note "约100万"
  (etwa eine Million); Q31 "近20次" (fast zwanzigmal). Ranges, denominators
  (83票中得44票, 百分之36,5/71), modality, totals and tense anchors checked
  across glosses, UND SIE prompts, captions, quote glosses, Fehlerklinik
  notes and all 84 Chinese answer notes — no dropped qualifier found.
- de-family defect classes: Euro clinic correct (Euro（欧元）在数字后不加-s:
  ein Euro、fünf Euro；但口语中说 die Euros); Pfand gloss
  "杯子押金，退杯时退还，不是酒价的一部分" (deposit returned on cup return,
  not part of the wine price; FESTWÖRTER and Q36 consistent); Sternsinger
  chalk 20*C+M+B+27 = 2027 with stars = Star of Bethlehem in core text, no
  Chinese gloss contradicts it (星歌者，戴王冠的孩子）; Adventskranz caption
  "三支紫色蜡烛和一支粉色蜡烛——四支都已点燃" matches the P1 card crop
  (three violet, one pink, four flames viewed); Grundform bridges read
  "括号中是原形" on both P4 (comparative) and P6 (verb forms), not 原级；
  geheim gloss "秘密投票，谁投了什么票不得公开" (secret-ballot scope).
- Quote / UND SIE / preview short strings retain their qualifiers
  (起初只有89人；14时关门；休赛至1月8日；圣诞歌称霸排行榜；
  本年度悬而未决的问题； preview VOL.10 items unchanged German).
- No Traditional Chinese residue: verify.py Traditional-only probe {},
  SC glyph forms viewed on all 8 cards.
- Section bands LEBEN/KULTUR/SPORT/JUGEND/VERTIEFUNG/SPRACHE and subtitles
  identical to core; P8 band adds 练习与答案/期末测验/全部答案见本页下方.
  Badge/footer pairing （正文德语　讲解简体中文 + 第N版／共8版） visible
  every page; band right edges and instruction right ends clear on cards.

## Counts, registry, TO-FILL, KIT

- 150 exercises, numbering continuous; by page {1:10, 2:18, 3:18, 4:18,
  5:18, 6:18, 7:12, 8:38}, by level A2 69 / B1 68 / B2 13, by type
  完形填空 55 / 选择题 52 / 造句 13 / 词语配对 12 / 判断对错 8 / 对话 5 /
  改写 4 / 写作 1 — all re-measured from reg.json, matching KIT.
- Registry vs core: n/page/level/key identical 150/150, keydiff=[];
  84 answer notes carry Chinese, as KIT states. KIT is this edition's own;
  its measured counts (flow ends, P8 9.75 pt floor, MUSTER 100 words,
  freeze +2,026 CJK / +206 Latin strings) reproduced.
- TO-FILL 10 markers verbatim: text.md 10, pdftotext print 10, web 10.
- Dates/weekdays re-verified with TZ='Europe/Berlin' date -d
  (21 Dec Mon, 23 Dec Wed, 24 Dec Thu, 25 Dec Fri, 27 Dec Sun,
  29 Dec Tue, 31 Dec Thu, 1 Jan 2027 Fri, 8 Jan 2027 Fri) — match print.

## Mechanical gates (re-run by this proofreader)

- occlusion_audit.py (venv python, --core core-de, no --selftest flag):
  0 flags, NEW vs core 0.
- p8.py compare --target de --total 150: CLEAN, noted 150/150 both,
  missing=[] extra_count=0 uncertain=[] keydiff=[].
- freeze.py diff core→edition: rc=0, added CJK 2,026, added Latin 206.
- boxtitle_check.py: 30 titles, 296 body lines, 0 DEFECT / 0 OBSERVE.
- spill_sweep.py: 32 boxes, 97 candidates, 0 SPILL / 97 OBSERVE.
- verify.py rc=0: TOTAL 150, SVGs byte-identical, style audit True,
  P7 verbatim ≥2 each, forbidden terms none, CJK on all 8 pages.
- pdffonts print/web: Newsreader + UnifrakturMaguntia + Noto Sans/Serif
  CJK SC only — no TC/JP/KR faces. CJK↔Latin junctions viewed clean on
  all 8 cards (no overlap/tofu; fullwidth punctuation tight by design).
- pdftotext print vs web byte-identical 45,066 B (cmp clean); both PDFs
  8 pages, 1462.5×2025 pt. Web PDF text layer present.
- Cards: no overflow, overlap, footer intrusion, box-title or band-edge
  defect on any of the 8 pages. P1 headline flow end 1841 vs nominal 1828
  is visually clear of the rule (inherited from core, as KIT records).

Zero findings in this complete round. FINAL.
