# Proofread round 1 (builder self-check) — 2026-w52-fr-ko

Not a FINAL certification. Full self-check on the rendered product,
2026-12-14.

## Checked
- All 8 cards viewed full-page: masthead/badge (프랑스어 텍스트　한국어
  해설 — 한국어 독자를 위한 판) visible P1; footer pairing + 제 n 면 /
  총 8 면 on all 8 pages; no overflow, overlap, covered text, or
  line-start orphan punctuation seen.
- Explanation layer read against core French: glosses (g1–g6), word
  lists, bridges, grammar points gp1–gp8, clinic notes, P8 notes.
  Defect-class checks:
  - French examples not mistranslated: gp notes keep the French verb
    (tombe/prévoient/commence/ferme/a été élue/se jouent/
    commenceront/étaient) with Korean grammar label; stem_e1–e5
    frozen French byte-identical.
  - Deadline/closure semantics: marché ferme le 24 à 18h rendered as
    closing (24일 18시에 닫습니다), not a deadline; dernier jour
    annoncé stays in frozen French core text.
  - First vs order: premier tour = 1차 투표, second tour = 최종
    투표, 결선; première dauphine = 1위 준우승; moyenne (합계를
    개수로 나눈 값) vs médiane (가운데 값) kept distinct everywhere
    including matching options m_censure/m_sondage and Q85–88 notes.
  - Same-string mapping: answer keys identical to core 149/150
    (registry diff; #150 label only); matching letters (a)–(e)
    preserved in m_* notes; fact boxes (dates, chiffres, chart)
    numbers unchanged.
  - Modality/scope: prévu = 예정된 일정, 아직 실현되지 않음 vs décidé
    = 결과가 알려진 것; peut bouger / susceptible de changer =
    바뀔 수 있습니다 (not weakened to certainty); seulement scope
    kept (26일: 알자스-모젤에서만; 어디서나 vs 에서만).
  - Latin↔Hangul junctions: 542 no-space junctions scanned with
    edition bearings, min ink gap 0.829pt ≥ 0.5pt, 0 negative
    (D2d guard). Spaced junctions visually clear on cards.
  - Dates/weekdays: `TZ='Europe/Paris' date -d` — 21 Mon, 22 Tue,
    23 Wed, 24 Thu, 25 Fri, 26 Sat, 27 Sun, 2026-12-12 Sat,
    2027-01-06 Wed, 2027-04-18 Sun; all Korean date strings match.
- 150 keys rechecked against registry (keys identical to core except
  #150 label); P8 note-set 121 = core (p8.py CLEAN).
- TO-FILL 10 markers verbatim in text.md/SVG/pdftotext.

## Fixes made during build (see KIT §6)
6 heads Korean-only; 3 heads shortened (occlusion); 5 box titles
shortened (boxtitle); bridge_dates reworded (wrap orphan ");" alone);
web PDF q85 after q80 render diff 0.000524 > 0.0005.

## Observations (not defects)
- Korean syllable-break wraps inside words (e.g. 동/지, 1차/투표) are
  normal Korean typesetting.
- P1-headline flow ends y=1825/1812, P6-ex 2555/2560, P1-quiz
  2557/2560 — core margins, visually clear; fill round must not add
  lines there.
- text.md run-split lines (제/9/호) are the family exporter method
  (verified byte-exact on core), not print defects.

## Verdict
Builder self-check complete; awaiting independent proofread round.
