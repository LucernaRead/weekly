# Proofread round 1 (builder self-proofread) — W52 ja-de VOL.9

Resumed builder, 2026-12-14. Not FINAL; independent round required.

## Scope covered

- Core four SHA re-computed, match dispatch (text 38,325 B,
  print 916,947 B, web 1,732,763 B, ABSTRACT 357 B).
- Existing first-builder state audited before continuing:
  translation complete, 8 SVGs built, gates logged, no PDFs.
  Re-ran `run.py`: TOTAL 150 (A2 48 / B1 75 / B2 27), zero
  overflow warnings, 8/8 SVGs byte-identical to first build.
- Full German layer read: text.md diff vs core (50 changed lines,
  all explanation/furniture) + freeze-diff added-string inventory
  (415 Latin strings incl. all P8 answer notes) + 8 rendered cards.
- All 150 answer keys via p8.py compare: CLEAN, 150/150 noted,
  keydiff [137–140] = P8 E translation stems (expected).
- Dates/weekdays verified with `date -d` Asia/Tokyo: Dec 20 Sun,
  22 Tue, 23 Wed, 24 Thu, 25 Fri, 26 Sat, 27 Sun, 31 Thu — all
  match German notes (113–120) and Japanese text.
- TO-FILL 5 lines byte-identical to core (P1, P3, P4×3).
- No Simplified-Chinese residue in SVG text; pdffonts JP faces
  only + Newsreader, no SC face.
- Gates re-run: occlusion 0 flags, boxtitle 0 DEFECT, spill
  0 SPILL, ja-core-checks clean (kinsoku 0, TO-FILL 5, VOL.8 0).
- print/web pdftotext byte-identical (51,692 B); web q80 render
  diff max 0.000187 ≤ 0.0005.

## Findings

- Zero defects requiring a source change.
- Retained as-is, with reason:
  - Band titles スポーツ　体育 / 若者・エンタメ　青年: Japanese
    section names, identical in core and W51 ja-de precedent.
  - freeze --strict-cjk added CJK = 5 × U+3000 only: ideographic
    spaces inside German furniture strings, no new Japanese
    content (same class as W51 ja-de ×8).
  - Terse German note style (e.g. Q58 „Sieger bevorzugt zur
    WM 2027", P7 clinic fragments): accurate against the Japanese
    stems, consistent with W51 ja-de note register.
  - German decimal commas in notes (45.473 Stimmen, 21,0975 km)
    while frozen Japanese keys keep core formats — intended.

## Verdict

Self-proofread round 1 clean. NOT FINAL — independent full round
still required (SOP §8).
