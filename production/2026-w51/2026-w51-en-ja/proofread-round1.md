# Proofread round 1 — 2026-w51-en-ja (builder self-pass, 2026-12-07)

Edition: `2026-w51-en-ja` (target en, reader ja), VOL.8, week 14–20 Dec 2026.
Core: `production/2026-w51/core-en/` build 4, FINAL (round-2 fixes F1/F2 applied).
Method: full read of `2026-w51-en-ja.text.md` (1,343 lines, exported from build
sources) + visual check of all 8 cards (1950×2700) at half scale, plus
full-scale crops of the P1 masthead/kicker and the P8 keys bottom.

## Findings

**Zero findings. No changes made to sources, map, or artifacts in this round.**

## What was checked (and verified correct)

- **Target content byte-identical to core**: articles, headlines, stems, keys,
  numbers, dates, model text — verified by `freeze.py diff` (removed strings
  all explanation-layer only) and by the registry keydiff `[]` (page/level/key
  identical for all 150 exercises). Core round-2 fixes F1 ("THREE FINALS,
  TWELVE DAYS") and F2 (Q80 key "Young people are going online.") present.
- **Japanese explanation layer**: all glosses (`注 — ` prefix), section
  instructions, answer notes (76 noted of 150), type names (文を完成させる /
  選択問題 / 書きかえる / 言葉を合わせる / グラフを読む / 金の文を完成させる /
  条件法 / 受動態 / まちがいを直す / 空欄補充 / 言いかえ / 会話 / ライティング),
  furniture (footer `The Lucerna　英語週刊 VOL.8　英語テキスト　日本語解説`,
  `n / 8 ページ`, `— n ページ —`, kicker `英語週刊 · VOL.8 · CITY · SPOTY ·
  THE JUNGLE`, sub-kicker `英語テキスト・日本語解説 — 日本語話者向けエディション`).
  Spot-checked every answer note against its English key for factual agreement
  (dates/weekdays: Dec 6 Sun, Dec 7 Mon, Dec 13 Sun, Dec 18 Fri, Dec 19 Sat,
  Dec 21 Mon, Dec 25 Fri; figures: 114/115, 958 pages, 1,536,000 accounts,
  81%, $3.79bn = 37.9億ドル, 14 million = 約1,400万件, 4%, 64 of 65, £2,166).
  No mistranslations found.
- **Shinjitai**: standard Japanese shinjitai throughout (国/学/売/読 etc.) —
  not defects, not flagged, per the W50 en-ja precedent.
- **TO-FILL T1–T6**: all 6 present verbatim and boxed, unfilled (jungle winner,
  SPOTY winner, Strictly winner, Ashes 3rd Test result, PL Matchweek 16
  results, Bank of England decision). No winner/result/decision invented.
- **F-MAIL (P7 Readers' Corner)**: VOL.7→VOL.8 promise + rollover to VOL.9
  in Japanese framing; editor's example letter (English body, frozen target
  content) + disclosure; no reader letter invented.
- **Ex. 71 key** unchanged (`accounts`); **Q150 key** kept in English
  (`open question — see the writing box; model text in the box`), note only
  translated (`内容点で採点`).
- **P8 keys flow**: flow end 2454/2560 (106 px spare inside the guide); last
  key baseline y=2426.5, footer hline y=2596, footer text y=2624 — clean gap,
  confirmed visually on the full-scale P8 bottom crop. No shortening needed.
- **Cards P1–P8 (visual)**: 8/8 pass — masthead/kicker centred and inside
  margins; no overflow, overlap, collision, or footer intrusion on any page;
  gloss boxes and wrapped Japanese instructions fit their boxes; P8 battery
  (A–H) + MODEL box + ANSWERS keys all legible, keys end well above the
  footer rule.

## Items verified and cleared (not defects)

1. **P8 keys parentheses look faint at display scale**: the thin Newsreader
   `(` / `)` around short Japanese notes (e.g. `（自分の言葉で）`, `（評決 c）`)
   are faint in the half-scale card view. Verified in `svg/p8-test.svg`:
   the parentheses are present in the adjacent Newsreader text runs
   (e.g. `138. We learn the SPOTY winner on Sunday. (自分の言葉で) · 139.`).
   Rendering is correct; no fix.
2. **Three-way check (b) 149/150**: only Q150, a known `detect_note` dash
   artifact — the key itself contains ` — `, so the parser truncates it to
   `open question`. The core's own P8 SVG parses identically; the full key
   is printed verbatim (verified in print.txt); `p8.compare` keydiff=[].
   Not a content defect; the SVG-based result is authoritative. The
   print.txt-based (b) variant is unreliable here (pdftotext emits P8 keys
   column-major with battery options interleaved) — do not chase it.
3. **p8.compare EXTRA_ONLY, extra=[38, 41]**: the two match-set lefts
   (`大ヒット作 b` / `決めぜりふ c`) are ≤12 chars in Japanese, so they print
   where the longer English notes are filtered out. Adjudicated acceptance
   (same as W50 en-ja's 18 extras and zh-cn's 26); no fix.
4. **Fonts in both PDFs** (NotoSansCJKsc / NotoSerifCJKsc + Newsreader +
   UnifrakturMaguntia) are identical in structure to shipped W50 en-ja —
   established pipeline behaviour, not a defect.

## Gates re-confirmed in this round (final artifacts)

- `freeze.py baseline`: 8/8 SVGs byte-identical (core integrity intact).
- `freeze.py diff` core vs edition: rc=0; added CJK 2095 chars, added Latin
  142 (fragments of translated explanation strings); removed strings all
  explanation-layer.
- `p8.py extract`: noted set 76/150 (matches simulation exactly).
- `p8.py compare` vs core: EXTRA_ONLY, missing=[], extra=[38, 41], keydiff=[].
- `occlusion_audit.py`: selftest OK, **0 flags**.
- pdftotext print vs web: byte-identical, 47,730 B each.
- Three-way check: (a) registry keys vs core 150/150; (b) SVG-based key-in-P8
  149/150 (Q150 artifact, see above); (c) key-in-article 150 checked, 0 missing.
- `run.py`: rc=0, zero warnings, TOTAL 150, MODEL 99 words.

## Status

Round 1 (builder self-pass): **CLEAN, 0 findings.** Ready for independent
proofread. No commit, no push in this round.
