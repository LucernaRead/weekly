# Proofread round 4 — 2026-w51-ja-fr (independent, 2026-12-07)

Independent round-4 proofread of the rendered edition (print PDF, web PDF,
8 cards), by an agent who did NOT build, fix, or cascade this edition.
Scope: verify the watermark-only cascade from the fixed core-ja (round-7
FINAL) — the only claimed change vs the round-2 state is the Kiyomizu asset
crop + rebuilt `svg/p3-bunka.svg` — and re-verify the whole edition from
scratch (facts vs the core, dates, keys, French layer, gates, hygiene).

## 1. Artifact SHAs / sizes — all match the claim

| Artifact | Size | SHA-256 (verified by hashing the files) |
|---|---|---|
| `Lucerna-VOL8-ja-fr.pdf` (print) | 804,707 B | `50ad17bca5d9f3984986c2d35ccee6ada5bede563ddfe8accd5fcd5cab13f208` |
| `Lucerna-VOL8-ja-fr.web.pdf` (web) | 2,371,518 B | `a50250bc9fa7eb6f9b67e65b0766cd5a224a6457bfab9e58d3fe5e4bd629b01b` |
| `assets/kiyomizu-red-house.jpg` | 960×668 | `4c0b0aced0fc008934e85a0247b26436d5964127341d8da27adcbc0d7266b7e6` |
| `svg/p3-bunka.svg` | 309,558 B | `03a9ad5036bc0d22e3fbf208068e4f1e4bdf6c9139cec0d2ce1edd3f0146b8f9` |
| `2026-w51-ja-fr.text.md` | 54,952 B | `a199aad3fa7a65282fa60f5f916de31244ee9369404274c87caa8dd09a9b10fb` — identical to the round-2 verified value |
| `ABSTRACT.txt` | 302 B | `1f1af4506ee52ba5ad00aa5f861bf103fdf0c1c69f0cee490ee1286627fbe901` — identical to the round-2 verified value |

## 2. Watermark — GONE (verified in the rendered output, not from the claim)

- Cropped the P3 photo region out of `cards/p3-bunka.png` (placement
  x=1439.5 y=200 w=422.5 h=290, verified in the SVG) and enlarged it 2×:
  no "REDMI NOTE 13 PRO", no "2026.06.18 06:49", no remnant anywhere.
  Bottom strip at 3×: clean pillars / lantern / gate interior only.
- Temple composition intact: roof, pillars, gate interior, lantern all
  present; the crop only removed the bottom strip of the source asset.
- The JPEG embedded in `svg/p3-bunka.svg` is byte-identical to the fixed
  asset (SHA-256 `4c0b0ace…`, 189,926 B both).
- `pdftotext` of both PDFs: "REDMI" 0×. `grep -ri redmi` over the edition
  sources finds nothing outside the historical proofread records.
- Crops saved in the round-4 scratch dir (`p3-photo-2x.png`,
  `p3-photo-bottom-3x.png`, `asset-bottom-2x.png`).

## 3. Caption — still correct

- P1 card, under the cinema facade photo: 「映画館の外観。」 — read
  visually on the rendered card.
- Counts (checked myself in both PDFs, all 8 SVGs, and `.text.md`):
  `外観` = 1×, `客席` = 0× everywhere (`映画館の外観` 1× in
  `svg/p1-hyoushi.svg` and at `.text.md:348`). Caption untouched.

## 4. Cards — all 8 read visually

- **P1:** masthead, VIVANT lead, Geminids mini-feature, trend list,
  cinema facade photo + 「映画館の外観。」 caption, quiz Q7–Q10.
  Pairing badge visible in the footer on every page:
  "Lucerna HEBDOMADAIRE JAPONAIS VOL.8 — Texte en japonais ·
  Explications en français". No overflow, no overlap.
- **P2:** year-end money / lottery, 12月のことば, 4-word band
  (イルミネーション as the 4th word), exercises Q11–Q28. Clean.
- **P3:** kanji + Kōhaku, Kiyomizu photo (watermark-free, §2), culture
  calendar, exercises Q29–Q46. Both TO-FILL slots still boxed and
  unfilled. Clean.
- **P4:** ekiden + J1, table-tennis result rail, exercises Q47–Q64.
  TO-FILL (ekiden winners) present. Clean.
- **P5:** M-1, microphone photo + correct caption, exercises Q65–Q82.
  TO-FILL (M-1 winner) present. Clean.
- **P6:** BOJ deep read, chart bars correct (VIVANT 58 > 鬼滅 55.2,
  labels clear of the bars), exercises Q83–Q100. TO-FILL (BOJ decision)
  present. Clean.
- **P7:** A2/B1/B2 columns Q101–Q112, error clinic (4 items, French
  notes; all four Japanese corrections grammatically right), golden
  phrases with (p. N) citations, VOL.9 teaser. Teaser ends 2553.94,
  inside the guide. Clean.
- **P8:** test Q113–Q150 + all 150 answers; Tokyo Tower photo +
  correct caption; Q150 model text present (166 signs, confirmed by
  `run.py`). Clean.
- No overflow, overlap, clipped text, orphan, or wrong image on any card.

## 5. P8 true last baseline — measured myself, inside the guide

- SVG `<text y>`: max content baseline **2531.976** (Q37 answer
  「— Hiroshi Inaba chante « Touch »」); footer at y=2624 excluded.
- PDF span origins (both PDFs, page 8): max content span **1898.98 pt
  = 2531.97 SVG px**; footer spans at 1968 pt = 2624 px excluded.
- 2531.97 < 2560 guide. P8 answer-zone min font 9.98 pt (≥ 9.75 gate).

## 6. Nothing else changed vs the round-2 state

- `.text.md` and `ABSTRACT.txt` SHAs are byte-identical to the values
  round 2 verified (see §1).
- Fresh `run.py` rebuild in a scratch copy (tools/venv/bin/python):
  TOTAL 150, 0 FLOW OVERFLOW / HEAD TOO WIDE / BOX TITLE TOO WIDE,
  P8-keys ends y=2457, P7 teaser 2553.94 — reproduces the shipped SVGs
  **8/8 byte-identical**.
- `freeze.py diff` (core-ja r7 vs this edition): added CJK **25**,
  added Latin **416** — identical to the pre-cascade adjudication
  (per-page: p1 U+3000×1 + 興/収; p7 週×1; p8 13 quoted-Japanese chars;
  rest U+3000). No text changed by the cascade.
- `ja-core-checks.py` / `ja-core-bandscan.py` outputs are identical
  between this edition and the core (same per-page text counts
  475/446/405/469/399/382/417/1357; bandscan centre 681.52–1268.48,
  collisions ok ok, chart labels clear of the bars on both).

## 7. Facts vs the core (fresh check)

- Extracted all 150 French P8 answer notes and compared their numeric
  sets against the core's Japanese notes. Every apparent mismatch was
  a unit/format artefact, verified same-value: 19,36 milliards =
  193.6億; 3,58 millions = 358万人; 1,9 milliard = 19億; 13,26 millions
  = 1326万人; 10 millions = 1000万円. All dates, counts, and weekday
  pairings agree with the core (Q21 3万〜6万 / 30 000–60 000;
  Q22 2万5000 / 25 000; Q50 1–8; Q58 2年ぶり; Q90 2.8; Q113–Q120
  weekday keys; Q126 C = 1000万円 = 10 millions de yens).
- All 18 weekday-carrying dates re-verified with `date -d`
  (Asia/Tokyo): Dec 3 Thu, Dec 4 Fri, Dec 6 Sun, Dec 7 Mon, Dec 9 Wed,
  Dec 12 Sat, Dec 14 Mon, Dec 16 Wed, Dec 17 Thu, Dec 18 Fri,
  Dec 19 Sat, Dec 20 Sun, Dec 23 Wed, Dec 24 Thu, Dec 25 Fri,
  Dec 27 Sun, Dec 31 Thu, 2027-03-19 Fri — all match the edition.
- No international politics anywhere. BOJ / tax / subsidy items are
  domestic Japanese news; the BOJ decision is correctly framed as
  communicated/planned, not decided, with the Dec 18 result as TO-FILL.

## 8. Keys — verified

- `p8.py extract`: **150/150 noted**. `p8.py compare` vs core: **CLEAN**,
  keydiff=[137, 138, 139, 140] — the 4 P8 E-section keys, which are
  translation-exercise prompts and MUST be French (same as W50 ja-fr).
- Key balance: 64 single-letter keys, A24 / B23 / C17. No reshuffle.
- Spot-checked against stems: Q126 C (verified in SVG + extract JSON,
  not from the small card image), Q37 タッチ, Q149 A (De rien),
  Q150 ✓ (model text), Q31 A (42組), Q50 C (1-8), Q60 B,
  Q113–Q120 weekday keys all correct.
- Answers distinct in `.text.md`: 150 unique answer numbers.

## 9. French layer

- No leftover simplified-Chinese explanation markers in `.text.md`:
  scan for 兴/发/给/语/习/读/练/视/剧/电/让/边/达/过/还/这/那/为/与/
  从/说/请/谢/对/错/题/课 finds none. Zero TODO/FIXME markers.
- All glosses, exercise instructions (Compléter / Associer / Former
  une phrase / Vrai ou faux / Traduire / Rédaction / Choix multiple /
  Texte à trous), section headers, P8 answer notes, and the F-MAIL box
  are in French. Japanese headwords quoted inside French notes are
  intentional (the 25 added CJK, adjudicated in §6).
- French reads correctly throughout (checked in the cards), e.g. Q98
  note "La hausse n'est pas encore décidée, juste annoncée".

## 10. Gates re-run (all green, by me, tools/venv/bin/python only)

- `run.py`: TOTAL 150 (10/18/18/18/18/18/12/38), A2 48 / B1 75 /
  B2 27, 0 warnings, P8-keys ends y=2457, model chars 166; fresh run
  reproduces shipped SVGs 8/8 byte-identical.
- `freeze.py baseline` (via the `run.py` reproduction above): 8/8.
- `freeze.py diff`: added CJK 25, added Latin 416 — identical to the
  pre-cascade diff.
- `p8.py extract`: 150/150. `p8.py compare`: CLEAN, keydiff=[137,138,
  139,140] as designed.
- Print/web text: `pdftotext` plain byte-identical (52,813 B each) and
  layout byte-identical (106,158 B each); 8 pages each.
- P8 answer-zone min font 9.98 pt; P8 level chips vs core A2 9 / B1 24 /
  B2 2, identical.
- `occlusion_audit.py`: **0 flags**; 0 new vs core (selftest OK).
- `boxtitle_check.py`: **0 DEFECT** (41 titles, 491 body lines).
- `spill_sweep.py`: **0 SPILL** (35 boxes, 114 candidates, all OBSERVE).
- `ja-core-checks.py`: 8 golden phrases PHRASE 1 each, kinsoku [],
  P6 chart rects verified. `ja-core-bandscan.py`: left ends 244.80,
  centre 681.52–1268.48, right starts 1420.44, collisions ok ok;
  chart labels 『VIVANT』 ink end 221.08 < bar 338,
  『鬼滅の刃』無限城編 ink end 308.0 < bar 338.
- No re-render was needed for this proofread (all gates run on the
  shipped SVGs/PDFs); the render lock was not touched.

## 11. Hygiene (reader-facing)

- 150 exercises, 150 distinct answers in `.text.md`.
- ABSTRACT.txt: one French line, practice framing, no ASCII double
  quotes, 302 B.
- Title (headline 『VIVANT』、公開3日で58億円！) contains no masthead name.
- No week codes (`2026-w51` 0×) or language codes (`ja-fr` 0×) in the
  reader-facing text or SVGs. "VOL.8" appears only as the printed volume
  on the masthead/footer, by design; "VOL.9" appears only in the
  next-issue teaser (P7) and the reader-letter box, by design.
- Pairing badge visible on every page footer (Japanese text, French
  explanations); explanations fully in French.
- TO-FILL: 5 slots, all boxed and unfilled (P3 kanji, P3 Kōhaku songs,
  P4 ekiden winners, P5 M-1 winner, P6 BOJ decision) — intended
  placeholders for the fill round, none invented.

## Observation (not an issue — KIT documentation only)

- WEEKLY-KIT.md §8 records the bandscan centre as 651.61–1298.39, but
  the tool measures 681.52–1268.48 on BOTH this edition and the core
  (re-run just now). The gate passes (collisions ok ok) and the edition
  matches the core exactly; the KIT number is a stale transcription.
  KIT may be corrected at the coordinator's convenience; it does not
  affect this edition.

## Issues found

None.

**Verdict: FINAL — 0 issues.**
