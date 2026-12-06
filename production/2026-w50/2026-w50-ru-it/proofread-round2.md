# Proofread Round 2 — 2026-w50-ru-it (Russian target, Italian reader)

- **Edition:** 2026-w50-ru-it, VOL.7, issue week 2026-12-07 – 2026-12-13
- **Round date:** 2026-12-05 (UTC)
- **Proofreader:** independent round-2 agent (no source edits made in this round)
- **Scope:** full independent re-proofread after fix1 (round-1 finding F-1, ex 69 rewrite), SOP §8
- **Artifacts checked (SHA-verified against the fix1 brief before work started):**
  - print `Lucerna-VOL7-ru-it.pdf` — 20,536,351 B, 8 pages, SHA256 `ad4c8837ed681e0822c26f54e2bce486d1df1c5f0b8657fd63fc2c3565fed7cf`
  - web `Lucerna-VOL7-ru-it-web.pdf` — 2,824,541 B, 8 pages, SHA256 `d8014126a249576499b016dcba9440aee4d4b958f3b552040b7e4455332c2d8f`
  - `2026-w50-ru-it.text.md` — 64,670 B, 284 blocks, 150 exercises, SHA256 `67989f0b86720094370e265d45fe6fbf25c24ad80e47f7697921aa4f6e168449`
  - cards/ — 8 PNG, 8,736,141 B total

## Conclusion: FINALIZED — zero findings

This whole full round found **zero findings**. Round-1 finding F-1 (ex 69) is fixed and verified at every layer (see below). Per SOP §8, the edition is ready for finalization. TO-FILL 8 items remain as expected placeholders for the 2026-12-07 fill.

## Fix verification — ex 69 (round-1 F-1, now fixed)

- **New question (text.md:432, content56.py:84):** «Кто исполняет песню „Зима в сердце"? A. „Дискотека Авария" · B. „Моя Мишель" · C. Гагарина и MIRAVI» — key B, note «Moya Mishel».
- **Source confirms:** `e.ex("A2", "Scelta multipla", "B", "«Moya Mishel»", ...)`; appendix line 785: `69. B — «Moya Mishel»`.
- **Derivable from P5 itself, twice:** article paragraph («„Зима в сердце" „Моей Мишель"») and the «ПЕСНИ ДЕКАБРЯ» box («„Зима в сердце" — „Моя Мишель".»). Both distractors are the other two songs' performers from the same box («Новогодняя» — «Дискотека Авария»; «Опять метель» — Гагарина и MIRAVI).
- **Facts independently re-verified with fresh public sources (2026-12-05):** «Зима в сердце» by «Моя Мишель» — Apple Music single «Зима в сердце — Single by Moya Mishel»; Qobuz discography, released 30 Jul 2021 (a cover of the 2000 «Гости из будущего» original). «Новогодняя» — «Дискотека Авария» (Wikipedia, Apple Music single, 1999). «Опять метель» — Полина Гагарина и MIRAVI, 2024 duet (UpSound; Радио Романтика playlist).
- **Nothing else changed:** text.md differs from round 1 by exactly 21 bytes = the ex-69 question line (240 → 225 B) + answer 69 (17 → 11 B). Old question string «Какая песня была» and old note «Inverno nel cuore» occur 0 times in all sources, text.md, SVGs, and both PDFs. Article text untouched.
- **Rendering:** new ex 69 renders cleanly at the bottom of P5 col 1 (card viewed); P8 answers show «69. B — „Moya Mishel"» under СТРАНИЦА 5.

## 150-exercise audit — PASS

- Numbers 1–150 continuous, in order, no duplicates; all 150 keys consistent between exercise lines and the Answers appendix (ex 150 is the open essay pointing to the model text — fine).
- Model essay recounted = 89 words (range 80–100). Chart percentages sum to 100 (32+28+22+18).
- TO-FILL markers = 8 (P1 3, P4 4, P6 1).
- P8 answers cross-checked against the SVG text layer: all 150 present, keys match text.md (p8.py CLEAN, see gates).

## Dates / weekdays — PASS (re-verified with `date -d`, Europe/Moscow)

28.11 Sat, 29.11 Sun, 30.11 Mon, 04.12 Fri, 05.12 Sat, 06.12 Sun, 07.12 Mon, 10.12 Thu, 12.12 Sat, 13.12 Sun — all match the text's claims.

## SVG-level checks — PASS

- **P7 golden quotes:** all 8 quotes appear exactly 2× (source page + P7) with Italian note + `(Страница N)` tag. Verified with the manual script (`check_p7_quotes.py`, exit 0); `gates.py`'s P7-quotes line reports `0 quotes; []` — vacuous as known (its regex doesn't match the quotes-tuple format), not relied on.
- **content7.py:94 disc:** in Italian on P7 («Non sono arrivate lettere vere… La promessa passa al VOL.8.») — in place.
- **P1 gloss:** `Dall'inglese derby — squadre di una città.` renders on one line with the rule clear below it — no line through the text (card viewed).
- Footer `Lucerna SETTIMANALE RUSSO VOL.7 TESTI IN RUSSO SPIEGAZIONI IN ITALIANO` on 8/8 pages; `Pagina N di 8` on all pages.
- No visible-text leaks of `2026-w50` / `ru-it` / `W50` / `SOP` / `proofread` in SVG `<text>` elements or either PDF text layer. (Raw grep hits for SOP/W50 are random substrings inside base64-embedded image data, not visible text.)
- CJK chars in P1 SVG are only the moth `<title>Lucerna 三色蛾</title>` metadata + U+3000 spaces — no visible CJK.

## Italian layer — PASS (no spelling errors found)

- All Italian strings in text.md and the 8 SVGs read through. No Italian spelling/accent errors found.
- Weak-but-not-wrong glosses (observations, not defects, carried from round 1): ex 17/answer 17 «коньки — stivali con lama» (standard word is «pattini»; the edition itself uses «pattini» in answer 128), «чудо — qualcosa di difficile da spiegare», «напрокат — per un po'».

## Mechanical gates — all independently re-run, PASS

Logged in `goals/lucernaread-social-media-operations/hidden_files/w50/scratch-ru-it-round2/round2-gates.log` (script `run_gates.sh` there).

1. `.text.md` re-export byte-identical (SHA matches delivered).
2. `freeze.py baseline` 8/8 SVGs byte-identical; core SVGs re-hashed unchanged.
3. `freeze.py diff` rc=0 + adjudicator rc=1 — see adjudicate note below.
4. `p8.py compare` CLEAN, 150/150, missing=[] extra=0 keydiff=[].
5. `occlusion_audit.py` **0 flags**.
6. `boxtitle_check.py` 0 DEFECT, 1 OBSERVE — P1 [BODY] over +16.7px, inherited from core (same as round 1).
7. Text layer print=web=57,943 B, plain and layout identical, TO-FILL 8 in both.
8. P8 min font 9.75pt (999 spans), max text y 1971.4pt on all 8 pages.
9. `pdf_edge_scan.py` 8 pages, 0 TOUCH, 0 NEAR (min distances ≥44.6pt).
10. `spill_sweep.py` 0 SPILL, 197 OBSERVE (35 boxes). Note: the copied `run_gates.sh` step 10 passed `$ED/svg` where the tool expects the edition dir (same arg bug as in fix1's copy); re-ran manually with correct args, rc=0, and fixed the line in this round's script copy.
11. `gates.py` 17/17 PASS (P7-quotes line vacuous — see SVG section).
12. `verify_map.py` rc=0 (153 keys).

## Adjudicate rc=1 — NOT blocking: the intended fix itself

`adjudicate_diff.py` reports removed=668 added=320, bad_removed=11, bad_added=0. The 11 bad_removed fragments are exactly the words of the OLD ex 69 question («Какая», «песня», «была», «чарте», «Яндекс», «Музыки», «Новогодняя», «Опять», «метель», '»? A. «', '» · C. «') — Russian body text removed vs the frozen core, because the fix rewrites the question in the edition only (core-ru untouched per brief, and freeze baseline confirms the core is byte-identical). The new question's words add nothing unaccounted for (bad_added=0): every new word already occurs elsewhere in the edition (article paragraph + «ПЕСНИ ДЕКАБРЯ» box). Round 1 had adjudicate rc=0; the only change since is this fix. This rc=1 is the expected, sole, and intended divergence — it does not block finalization.

## Card visual QA — all 8 cards viewed, clean

`cards/p1-pervaya.png` … `p8-test.png`: no overflow/overlap/blank page. P5 new ex 69 clean at bottom of col 1; P8 answers 1–150 + Morozko image present. P3 has a large mid-page white band (feature ends, exercises start lower) — inherited core layout, not an error.

## Fact verification — PASS (regression spot-check; round-1 table stands)

Round-1 fact checks were re-confirmed for the changed item (ex 69, above) and spot-checked for unchanged content (RPL results/table, Fakel–Spartak 0:0 TO-FILL, GP Final, «Ёлки 13», GTA VI dates, rinks, «Московские сезоны»). No new discrepancies found. Carried-over observations from round 1 (not defects, no exercise key depends on them): «Домики добра» count 32, GTA VI Yandex top searches, and Tarasova/Morozov in the «Щелкунчик» cast were not independently confirmed.

## Minor observations (not defects; record, don't block)

- P1 «В ЭТОМ НОМЕРЕ»: «Стр. 8 Тест и все ответы все» — trailing «все» is the level label (P8 = all levels). Confirmed inherited from core: ru-en `content12.py:93` has `("Стр. 8", "Тест и все ответы", "все")`. Not a defect.
- Italian glosses weak but not wrong (see Italian layer section).
- `gates.py` P7-quotes check is vacuous in all ru fan-out editions; quotes must be checked manually — done this round, all 8 verified 2×.

## TO-FILL — 8 items, verbatim placeholders (fill on 2026-12-07, never invent)

1. Fakel–Spartak 30.11 score — now known **0:0**; the fill must also update Spartak's points at three spots (P1 para, P4 para, P4 table row «30 очков (15 игр)» → 31 / 16 игр).
2. 17th-tour results + table after 17 tours. (Note: Dynamo Mkh–Krylia already played 4 Dec, 1:2.)
3. GP Final results → VOL.8.
4. «Ёлки 13» + «Щелкунчик» 10.12 box office/reviews → VOL.8.
5. «Московские сезоны» 35 venues from 12.12 — recheck date on mos.ru on production day (conflicting secondary sources; wording kept).
6. KHL table recheck in full.
7. Moscow weather 7–13.12.
8. «Город неравнодушных» outcome 5–6.12 — confirm 7.12.
9. (Core proofread round 1, M4) When item 2 is filled, four future-tense spots must switch to past — P1 subtitle, ex 4, ex 55, ex 64 (keys unchanged except ex 64 «начнётся» → «начался»).

## Next steps

1. Finalize 2026-w50-ru-it (this round: zero findings).
2. TO-FILL items 1–8 filled on 2026-12-07 (item 9 tense switches with item 2).
