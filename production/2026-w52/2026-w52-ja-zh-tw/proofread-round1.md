# proofread-round1 — 2026-w52-ja-zh-tw (builder self-proofread)

Builder self-proofread only. **Not FINAL; independent proofread required.**

## Checked

- All 150 answer keys re-derived via run registry + p8 extract/compare
  vs core: note-set 150/150 equal, keydiff=[137,138,139,140]
  (translation keys, all four differ from core by design).
- Q31 key A = 42組 （紅組21＋白組21，特別企劃2另計） in note.
- Golden phrases 8 × exactly 1 occurrence; TC translations keep
  qualifiers （全日本花式滑冰錦標賽在12月24日開始 etc.).
- TO-FILL 5 verbatim with expiry dates (P1×1, P3×1, P4×3).
- Facts vs core KIT: M-1 champion TO-FILL (Dec 20), 年度漢字「嵐」
  45,473票， 紅白 21+21+2, 167品目， 男女各58所學校， 優勝=冠軍
  (not the event), 風物詩=季節性的風物， 冬至， 品目 kept.
- Deadline semantics: までに includes the day — 賀年卡最遲12月27日
  （含當日）寄出， P7 clinic 表示期限（含當日）要用「までに」,
  frame 請在……之前完成（含期限當日）.
- P7 letter complete: disclosure 這是編輯部的範例信，不是真實來信；
  VOL.10 carry-over + new theme 《我的今年漢字》.
- Weekdays verified `TZ=Asia/Tokyo date -d` (Dec 14 Mon … Jan 10 Sun).
- text.md read P1–P2, P6-tail–P8 in full; diff vs core text.md shows
  only explanation-layer changes + title/slug; box titles present.
- Cards P1/P4/P7/P8 visually inspected (badge, footer, notes, answers).
- Mechanical gates: occlusion 0, boxtitle 0, spill 0, kinsoku [],
  freeze diff adjudicated (added CJK 956 TC layer, Latin 1 VOL.10),
  kana P1–P7 identical to core, P8 +20 adjudicated （りくりゅう×4).
- PDF gates: 8+8 pages, JP+TC fonts no SC, pdftotext print==web
  51,759 B, web q80 render diff max 0.000187.

## Findings (found and fixed during build)

1. Simplified leak: content56 P6 note `贺年卡1枚85日元` →
   `賀年卡1枚85日圓` (count-verified; pair added to map).
2. text.md box-title loss: textmd.py dropped seg_title/mark_reader/
   _join_marked-wrapped titles — fixed `strings_from` to unwrap call
   args; 527 items, titles verified present.
3. `_join_marked` not exported by `import *` — explicit import added
   in content12 (first run.py NameError, fixed before any output).

## Residual observations for independent proofread

- P7 TC letter note wraps inside "VOL.10" (line break VOL.1/0);
  typographic only, text correct.
- Print render diff vs raw max 0.005535 from 150ppi photo downscale
  (by-design print pipeline); text identical.

Verdict: clean after fixes, ready for independent proofread.
