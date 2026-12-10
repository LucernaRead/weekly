# Proofread round 1 — 2026-w51-fr-ko (builder self-review, full round on the rendered product)

- Edition: 2026-w51-fr-ko (French text, Korean explanations), VOL.8, week of 14–20 December 2026.
- Build reviewed: **r5** (final). Print PDF SHA-256 `3331ddb6948c921d19f5dd6f9daa14259ddee8eb51b1bc66db7be3f2e4f712cf`
  (17,079,865 B); web PDF `37dbc5b8f07a0f825822c9d46d91e89a7e2d826742d2329649bc038572b73df1`
  (686,215 B); `.text.md` `f9d3c9813dfe542e3bd97537ce4a975631189c1306e4439e93f19a7e183b0171` (51,714 B).
- Method: all 8 cards viewed at full resolution (1950×2700); P8 keys block viewed at 2×;
  P1 mot_gloss fix site viewed cropped at 2×; all 199 Korean lines of `.text.md` read in order;
  every answer key 1–150 checked against its stem; weekday/date alignment checked
  (Dec 14 Mon – Dec 20 Sun 2026); P8 keys paragraph wraps simulated with the edition's own
  `wrap()` for all 8 page groups (lone-punctuation line-start scan).
- French stems: frozen from core-fr (freeze baseline 8/8 byte-identical SVGs from core;
  freeze diff vs core only the Korean layer). No French text was changed by this edition.

## Issues found and fixed during this round

1. **r2 — P2 ET VOUS box: lone "." on its own line.** The `etvous_note`
   ("…이야기해서 독자 편지란(7면)으로 보내세요.") wrapped to 3 lines with the final
   period alone on line 3. Root cause: the wrap tokenizer emits "." as its own token
   after a CJK syllable, so it can wrap alone. Fix (r3): reworded to "…써서 독자
   편지란(7면)으로 보내세요." — simulation-verified 2 lines, period attached; visually
   confirmed on the re-rendered P2 card. Only p2 changed (SVG diff r2→r3).
2. **r3 — P8 key 28 note: line starting with ")".** The keys paragraph broke
   "28. Vrai (미스 프랑스, 12일)" as "(미스 프랑스, 12일" / ") 29. Faux …" — the
   closing paren is its own wrap token after a CJK syllable. Fix (r4): note
   `n_vf3` reworded to "미스 프랑스 12월 12일" (also matches item 33's note wording);
   simulation-verified clean; visually confirmed at 2×. Only p8 changed (SVG diff r3→r4).
3. **r4 — P8 key 112 note: line starting with ")".** Found by the full 8-group keys
   wrap simulation after the item-28 fix: "112. goûté (Goûter, 문맥에서)" broke as
   "(Goûter, 문맥에서" / ") 113. propose …". Fix (r5): note `n_cloze4` reworded to
   "문맥상 goûter" — ends with the Latin word so ")" attaches to the "goûter)"
   token and can never wrap alone; simulation-verified clean on all 8 groups;
   visually confirmed at 2×. Only p8 changed (SVG diff r4→r5).

## Checks run on the final (r5) product

- `run.py`: exit 0, TOTAL 150 (A2 51 / B1 76 / B2 23; pages 10/15/18/18/17/18/12/42),
  zero FLOW OVERFLOW / HEAD TOO WIDE / NOSPACE.
- `tools/occlusion_audit.py`: **0 flags** (selftest 6 classes all fired).
- `tools/p8.py compare` vs core: **CLEAN** (121/150 noted both sides, missing=[],
  extra_count=0, keydiff=[150] — #150 is the translated writing label, by design).
- `checks.py`: **PASS** (8 golden sentences with core counts, badge 1, footer 8,
  forbidden 0, page lines 1 each).
- Registry three-way check: **PASS** — (a) registry vs core 149/150 (#150 translated
  label only); (b) printed keys 150/150 parsed, 149/150 exact (#150 short label);
  (c) key-in-article 28 checked, 0 missing. Ex. 71 key `Dune` unchanged.
- Freeze diff vs core-fr: added CJK 2,687 / added Latin strings 268 — all added CJK
  are Hangul syllables + U+3000 (0 non-Hangul); the only Hanja-class hit in the
  product is `三色蛾` inside the `<title>` of the inlined moth brand SVG, present
  identically (1×) in core-fr's P1 — not rendered text, false positive (same
  adjudication as W50 fr-ko). `九` appears only in the `expl.py` docstring
  ("KIT §九"), never rendered.
- Korean verification: 0 Hanja in the explanation layer (pure Hangul, 363 distinct
  syllables in `expl.py`); `pdffonts` print **24 CJKkr faces, 0 CJKsc/CJKjp/CJKtc**;
  web PDF the same (24 KR, 0 others).
- Web PDF slimming: `flate_to_jpeg.py --quality 80`, 1,625,105 B → 686,215 B;
  pdfimages 7/7 jpeg, pikepdf 7/7 DCTDecode, 0 Flate; print/web pdftotext
  byte-identical (52,037 bytes); render diff worst MAE 0.000206 (≤ 0.0005);
  P8 minimum font 11.25 pt print and web; 8 pages, 1462.5 × 2025 pts.
- `.text.md`: 550 entries, 150 exercises, answers 1–150 all present, item 150 intact.
- P8 keys wrap scan (all 8 page groups, renderer `wrap()`): **0 lines starting
  with closing punctuation** — clean after the r4/r5 fixes.
- Dates/numbers spot-checked in the Korean layer: Dec 5 Sat / Dec 8 Tue / Dec 11 Fri /
  Dec 12 Sat / Dec 15 Tue / Dec 17 Thu / Dec 19 Sat / Dec 20 Sun all match the French
  stems; Téléthon 83 819 032; PSG 32 points; 21 goals J13; 27 works / 20 venues /
  14 nationalities; 152.45–442.11 €; CMP 7+7; 194–119; 18 April 2027.
- Non-blocking observations (not defects): French quote continuations starting with
  "»" across line breaks (standard French typography, same as core); Korean
  syllable-break wraps inside words (e.g. "정부" split 정/부 — normal Korean
  typesetting, no rule against it); P6-ex only 5 px margin (core design, tight
  but green); P2-ex 2419/2560 likewise tight.

**Verdict: FINAL — 0 issues.**
