# SYNC-LOG — W53 zh-tw-ko (VOL.10, 2026-12-28–2027-01-03)

Fan-out from core-zh-tw (independent round 4 FINAL). Core layer frozen;
explanation layer natively in Korean (해요체 glosses; short noun-phrase
answer notes as W52 zh-tw-ko). No Simplified↔Traditional conversion;
zh-cn edition not consulted.

## Core four SHA (verified against core KIT / round-4 report)

- `2026-w53-zh-tw-en.text.md` c9fc505a4c7303d3599d828a5f2ef2307297a435b465e65ce39e65f1a599fea8, 48,810 B
- `Lucerna-VOL10.pdf` ff50ce7906e163a23c01415dcf8ee6d4ae875179d2c8eba3bcc2e2ff564f680a, 1,193,368 B
- `Lucerna-VOL10-web.pdf` 778530007bce05ddeaee061ce3b11fdbb491359927cae93bbc1d1a3304fcb43e, 957,561 B
- `ABSTRACT.txt` c087605bec285e5a7542188d95471aba0b1f78a67ef43cc9d9c52422285f691b, 494 B

Insert seed (from published sibling 2026-w53-zh-tw-de frontmatter):
exercises=150; excerpt verbatim 「12月31日星期四午夜，台北101放360秒煙火，香港維港放15分鐘。一個午夜，兩座城市用兩種煙火迎接2027年；倒數結束，台灣和香港一起放三天連假。」

## Sync decisions

- Only explanation layer translated: glosses (해설｜), band/section
  furniture, instruction labels (빈칸 채우기 / 짝 맞추기), captions and
  photo credits, footers (제N면 / 총 8면), P7 expl/clinic/frame/readers'
  notes, golden-quote translations (1면…6면), P8 heads and all 150
  answer notes, ABSTRACT. Core articles, stems, options, keys, charts,
  images untouched (source diff audited; Noto Serif CJK TC SVG nodes
  identical to core page by page).
- Dual CJK layering (Method C markers, W52 zh-tw-ko mechanism):
  svglib.py copied verbatim from W52 zh-tw-ko (core TC face TTC index 3,
  reader KR face TTC index 1, _D5_READER="cjk", D2 trailing-space fix);
  bslib4.py mark_reader/seg_title ported. Badge visible: P1 subline
  繁體中文正文　한국어 해설 and every footer 繁體中文正文　한국어 해설.
  Only Han on the KR face is the quoted term 「倒數」 in the word box;
  no Hangul on TC faces.
- Korean conventions (W52 zh-tw-ko + W53 de-ko precedent): dates
  12월 31일, times 저녁 8시 27분 / 오전 6시 28분, NT$ as 대만달러,
  4.745퍼센트, pinyin kept in word notes (다오수 etc. as Korean
  reading), proper names Taipei 101 / GSAT / TPBL / WinterFest kept.
  기본공자/최저임금: 本薪 = 기본급, 基本工資 = 기본임금 (former name),
  最低工資 = 최저임금.
- TO-FILL markers copied literally from core (24, same pages/dates:
  P1×2 P2×2 P3×1 P4×13 P5×6); none pre-filled.
- Applied via scratch map.json (315 literal rules, count-verified
  two-phase apply_map.py; build sources edited only via exec Python).
  Scratch: `hidden_files/w53/scratch-zh-tw-ko/`.
- PDF names Lucerna-VOL10-zh-tw-ko.pdf / Lucerna-VOL10-zh-tw-ko-web.pdf.
  Stale core-copy PDFs/text moved to scratch stale-core/, not deleted.
- Not inserted, not committed, not pushed; index.json untouched.
