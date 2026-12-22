# Proofread round 1 — W53 en-ja (builder self-pass)

Status: builder self-check complete. This is NOT a FINAL certification;
the verdict belongs to the independent proofreader.

## Scope checked
- Core-en independent proofread round 6 verdict FINAL and core four
  SHAs recomputed before fan-out.
- Japanese explanation layer read against the frozen English core:
  furniture, kickers, glosses, captions, exercise type/instruction
  labels, answer notes, P7 language explanations, Readers' Corner,
  example-letter disclosure, CHECK YOURSELF, writing prompt and
  ABSTRACT.
- All 150 registry answers checked by number against page, level,
  type, key and note; P8 printed-note set compared mechanically with
  core (73/73, keydiff=[]). Q150 remains the frozen English open-
  question key with a Japanese scoring note.
- Dates and weekdays checked with `date -d` (Europe/London); Japanese
  dates/times use Japanese forms such as 2026年12月28日–2027年1月3日,
  午後9時 and 1月3日（日）.
- Gloss headwords checked present in the text export; all 8 golden
  sentences occur exactly twice.
- TO-FILL boxes checked equivalent to core and in the same order:
  T1/T2, T7, T2, T1, T6/T7, T3/T4, T5, T8. No result pre-written and
  no exercise answer depends on a TO-FILL result.
- Reader surface checked for internal production semantics: no SOP,
  proofread, geometry, freeze or scratch wording; inherited TO-FILL
  markers only.
- Japanese person/style kept consistent (あなた / 〜しましょう; no 君).
  Writing prompt uses 「正解は一つではありません。モデル文は下記。」
  inherited from the W52 *-ja published form.
- All 8 final cards visually inspected. Japanese-to-Latin and
  Latin-to-Japanese junctions zoom-checked, with full P8 printed-note
  coverage in the answer block.

## Defects found and fixed during builder QC
1. P4 Alexandra Palace caption could wrap with ・ at the start of a
   line. Reworded to
   「ロンドンのアレクサンドラ・パレス（アリー・パリー）。…」.
2. P1 Sky Tower caption split ライトアップ across lines. Caption
   shortened/reworded; final card wrap is clean.
3. P8 Latin-to-CJK overstrike: CairoSVG draws Newsreader wider than
   the PIL run advance, so Japanese notes initially overstruck the
   final Latin glyph in entries such as matches+は and
   Thursday.+大晦日. Fixed in svglib.py by kern-off run measurement
   and a 2.5% pad at non-space Latin->CJK boundaries. Rebuilt,
   re-ran gates, re-rendered and zoom-checked clean.

## Mechanical gates on final build
- run.py: TOTAL 150, MODEL 94, zero FLOW OVERFLOW / HEAD TOO WIDE /
  BOX TITLE TOO WIDE; P8-keys y2552/2560.
- freeze baseline 8/8 byte-identical; freeze diff rc=0 with added CJK
  3,406 chars and 309 Latin run/rewrap fragments adjudicated as
  explanation-layer boundary fragments; removed strings inspected and
  found explanation/furniture/note or rewrap fragments only.
- p8 compare CLEAN: noted 73/73, missing=[], extra_count=0,
  uncertain=[], keydiff=[].
- occlusion_audit 0 flags, selftest positive controls fired;
  boxtitle_check 29 titles / 320 body lines / 0 DEFECT / 0 OBSERVE /
  0 marginal; spill_sweep 45 boxes / 221 candidates / 0 SPILL /
  221 OBSERVE.
- SVG/PDF fonts JP only for CJK (Noto Sans/Serif CJK JP), no SC/TC/KR;
  PDF fonts embedded/subset/unicode.
- pdftotext print/web/print-raw byte-identical (53,658 B); TO-FILL
  count 8 in print and web text layers.
- Render diff raw vs final: print worst 0.000102, web worst 0.000293.
- P8 last non-footer baseline 1919.09 pt / 2025 pt; minimum P8 font
  11.25 pt.

## Builder conclusion
No remaining builder-found defect after the fixes above. Ready for
independent proofreading. Not FINAL by builder authority.
