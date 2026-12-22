# FINAL — proofread round 3 (independent, post-fix full re-proof) — 2026-w53-ru-zh-tw (俄語×繁體 VOL.10, 2026-12-28–2027-01-03)

Independent proofread, suspicion view, whole round from scratch (SOP §8.4),
on the rendered product: 8 cards viewed in full, amplified crops
(P1 masthead top line, P7 VOL.11 preview, P8 stems/answers), full
.text.md read page by page against core-ru. No files changed except
this report; not published.

## Verdict

FINAL — zero findings in this full round. The round-2 finding is fixed
and no other defect was found.

## Round-2 fix verified

- Q121 prints 「121. A — 十一個時區」 on the P8 card; source
  `content8.py:33`, .text.md Q121 stem line and Answers/Page 8 line 121,
  and pdftotext of both PDFs all read 「十一個時區」 — three-way consistent.
- Q1 「十一次午夜」 and Q7 「十一次」 (midnight arriving eleven times)
  unchanged and correct in source, .text.md, card and PDF text.

## Four SHA recomputed (all match KIT / FIX-LOG / task)

- text `2026-w53-ru-zh-tw.text.md` 68,743 B
  `8c28b63ff2cbad00d28e41f8a9bcc0f82f2045b63ac8ef55f93587b0c358cc6d`
- print `Lucerna-VOL10-ru-zh-tw.pdf` 860,648 B
  `49abf3cf31f8c93d961b8382f0de02085f58c2dd40334b3e7834da6bf1fa7529`
- web `Lucerna-VOL10-ru-zh-tw.web.pdf` 1,035,085 B
  `ea9e31dc583574faa36d9f9725ef16ab72800e7b5b0577f3543f28a4fc059007`
- ABSTRACT `ABSTRACT.txt` 533 B
  `6977be7c6ef96bcae2e3e4dcd699a6d3ad26d2df36637b2a613be75764a823ff` (unchanged)
- Both PDFs 8 pages, 1462.5×2025 pt every page.

## Full-round checks

- Russian core frozen verbatim: source Cyrillic-word diff core→edition
  adds no new Russian text (only headword repeats забег/дистанция/
  финиш/перерыв/полдень inside notes); removals are the Russian
  explanation layer. Full visible-text read: no spelling/case/agreement/
  punctuation errors, no repeated or glued words, no truncated sentences
  beyond the frozen core text.
- Explanation layer all Traditional Chinese, Taiwan usage （公尺，
  譯注｜, 第N版／共8版）: simplified-only probe over .text.md + ABSTRACT
  = 0 (417 unique CJK chars, all Traditional/shared forms); no Russian
  explanation residue （Пояснение/Фото：/Образец = 0; страница hits are
  frozen core body text). Gloss headwords all occur in the body
  (check_core gloss fails 0, golden 8 ×2, BAD 0).
- Cyrillic seam geometry, both PDFs (PyMuPDF char boxes): 1,809 lines,
  21,217 Cyrillic chars; 0 negative seams, 0 overlaps, 0 double spaces,
  0 space-after-opening, 0 swallowed periods (sole punct-nospace hit is
  the domain mos.ru, frozen). Space-before-closing = 3, byte-identical
  set in core (letter-spaced VOL.10 masthead + two frozen cloze stems
  «___ .» Q91/Q93) — adjudicated frozen, not defects. P1 masthead top
  line / badge / date string crop: no text-text collision; P7 VOL.11
  preview line not broken.
- All 150 answers rechecked against stems/text/charts: numbering
  continuous 1–150 in stems and Answers; matching/cloze stems stay
  frozen Russian in all five matching groups (Q25–28, 39–42, 57–60,
  75–78, 141–144), left-item dates not translated; arithmetic verified
  (28,935−27,093=1,842, +6.8%; Q83 4 holiday days 31 Dec–3 Jan; Q84
  3 working days; model essay 89 words as labelled). TOC Стр. 2–8,
  cross-references, page numbers and level badges all match.
- Facts/dates re-verified against fresh sources, not KIT self-report:
  МРОТ 28,935 ₽ / прожиточный минимум 20,227 ₽ (22,047 / 17,395 /
  19,620) from 1 Jan 2027; four 6+ family films 1 Jan; Ded Moroz train
  Yaroslavl 31 Dec, Moscow Kievsky 2–3 Jan — all confirmed in current
  reporting. Weekdays `TZ='Europe/Moscow' date -d`: 28 Dec Mon, 29 Tue,
  30 Wed, 31 Thu; 1 Jan Fri, 2 Sat, 3 Sun, 4 Mon, 7 Thu, 9 Sat,
  10 Sun, 11 Mon, 14 Thu, 27 Jun Sun — all match print (incl. P6
  calendar strip пн–вс and P4 КХЛ Пн/Ср/Вс rows). Qualifiers kept at
  every occurrence （約520萬 Q65/ABSTRACT; P6 聯邦數字，依法訂定；
  退休金1月不變； P7 目前還沒有真正的來信 disclosure + VOL.11 promise;
  около 6,8/6,1 in frozen Russian).
- 8 cards viewed in full: no overflow, overlap, footer intrusion or
  clipped boxes; images match captions; credits 照片：Retired
  electrician — CC0 (Wikimedia Commons) ×2, 插圖：伊凡・比利賓 —
  公共領域 (Wikimedia Commons) ×2; badge/footer pairing
  （俄語正文 繁體中文講解 / 第N版／共8版） visible every page.
- CJK: pdffonts print+web CJK faces are NotoSerifCJKtc / NotoSansCJKtc
  (web Lucerna…CJKTC) only — no SC/JP/KR; TC glyph forms correct on
  cards. Kinsoku visual-line scan: 0 lines starting with closing
  punctuation or ending with an opening bracket (P8 «— 第N版 —»
  separators are intentional furniture); no pure-punctuation lines;
  check_core orphan line-starts are Cyrillic→CJK run boundaries
  mid-line, visually adjudicated clean. One same-baseline measurement
  collision p1 'полночь' vs '»' as in core; card viewed clean.
- .text.md internal-semantics grep = 0 for: standalone serif/sans, hex
  colours, font names, saved,/exercises so far/TOTAL/MODEL/FLOW,
  flow labels (P*-col* etc.), wrap literal duplicate lines,
  SOP/proofread/lint/scratch/2026-w53/W53/TODO. Cloze/dialogue stems,
  golden-phrase sources （第1–7版）, TOC page numbers present.
- ABSTRACT: Traditional Chinese single line, 0 ASCII double quotes,
  framework 「以本週話題為素材的150道練習」, qualifiers kept, thousands
  separators converted (2,027公尺 / 28,935盧布）. Excerpt matches donor
  ru-en frontmatter verbatim; exercises=150.
- TO-FILL: 10 in .text.md, 10 in print pdftotext, 10 in web pdftotext,
  verbatim against the KIT list, none pre-filled.

## Mechanical gates re-run independently

- freeze.py baseline (core): 8/8 SVGs byte-identical, core integrity
  unchanged. freeze.py diff core→edition: added CJK 2,262 chars
  (= Traditional Chinese explanation layer), added Latin 124 strings
  (run fragments at CJK boundaries + P8 rewrap; source diff proves no
  new Russian core text).
- p8.py compare --total 150: CLEAN, noted 150/150 both, missing=[],
  extra_count=0, uncertain=[], keydiff=[].
- occlusion_audit.py (selftest OK, all 6 planted classes fired):
  0 flags, 0 NEW vs core. boxtitle_check.py: 81 titles, 881 body
  lines, 0 DEFECT / 0 OBSERVE / 0 marginal.
- run.py re-run in a scratch copy (never in the edition dir): TOTAL
  150, zero warnings, by page 10/18/18/18/18/18/12/38, A2 41 / B1 84 /
  B2 25, model 89 words.
- pdftotext print vs web byte-identical: 63,558 B each (cmp clean).

## Retained frozen items (not findings)

- Q46 answer note 「主詞＋動詞＋時間」 faithfully translates the frozen
  core note «подлежащее + глагол + время» although «Песню года» is a
  fronted object; core-identical, fan-out may not diverge.
- Space-before-closing 3 and p1 'полночь'/»' measurement collision:
  identical in core, adjudicated above.

Scratch (logs, qc/ crops, no f-prefixed frames):
/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w53/scratch-proof3-ru-zh-tw/
