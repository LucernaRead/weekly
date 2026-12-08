# Independent Proofread — Round 3 — 2026-w51-es-de (build 4)

- Edition: 2026-w51-es-de (Spanish target text, German explanations)
- Build: 4 (build-3 spill fix F4 only)
- Proofreader: independent round 3, 2026-12-08 (SOP §8, from scratch; builder's claims not taken on trust)
- SOP: `hidden_files/w51/SOP-2026-w51.md` (read in full, as in round 2)
- Scratch (all logs, crops, adapted check scripts):
  `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-es-de-r3-dec08`
- Builder scratch: `hidden_files/w51/scratch-fanout-es-de-dec08`; fix scratch (build 4):
  `hidden_files/w51/scratch-fix-es-de-spill-dec08`; core: `production/2026-w51/core-es`
- Prior proofread: `proofread-round2-independent.md` (build 3, NOT FINAL — 1 issue: the P1 BREVES spill)

## 1. Claimed SHAs verified against disk — all match exactly

| File | SHA-256 (verified 2026-12-08) | Size |
|---|---|---|
| `La-Lucerna-VOL8-es-de.pdf` (print) | `8da24491fd21c6b7912c3a06d82035932c4a3ece14aee1d7b1671e9b1fe50bb9` | 1,561,216 B |
| `La-Lucerna-VOL8-es-de-web.pdf` (web) | `157fe9610796d9173020666cf21df23843f34c0ec0999c21c5c9316819c1cad1` | 415,037 B |
| `2026-w51-es-de.text.md` (text) | `29d7202132de727e8d18c6513c24095b27f5457f24ae78073738965cdbc6168b` | 53,227 B |
| `ABSTRACT.txt` | `2665923b858ab828cc0b3636330ec77865a4cbdcb1e668e61161cd7ebb3c4cbe` | 378 B |

All four match the builder's claims exactly. All 8 SVG hashes match WEEKLY-KIT.md §5 exactly
(`sha256sum -c` against the KIT hashes: all 8 OK), and were re-verified unchanged AFTER every
gate run in this round (`svg-hashes-final-r3.txt` identical to the fix agent's
`svg-hashes-build4.txt`).

Card PNG hashes measured on disk (KIT §5 lists SVG hashes only — there is no card-PNG hash
list in the KIT to compare against, so these are recorded, not verified):
p1 `65777d98…`, p2 `e1543c76…`, p3 `dd664430…`, p4 `0298ed24…`, p5 `c4fefda5…`,
p6 `eb4ed92a…`, p7 `6989cc74…`, p8 `fd830532…` (full hashes in scratch `card-hashes-r3.txt`).

## 2. The build-4 fix — verified on the rendered output, not just in source

- `content12.py:145`: `p.rect(bx, 1874, CW, 432, fill=BOX)` — box height is 432 (build 3: 416).
- `content12.py:150`: the VALENCIA brief text is untouched
  (`"La DANA del domingo 6 deja más de 100 litros por metro cuadrado; el Maratón, bajo la lluvia."`).
- Only the p1 SVG changed vs build 3: build-3 `d51eb70b…` → build-4 `fc9e5ebf…`;
  p2–p8 hashes are byte-identical to the fix agent's `svg-hashes-build3.txt`. Confirmed by direct
  comparison of both hash files.
- Spill-sweep measurement (my own run, `spill-r3.log:60–61`): BREVES box
  `(1439.5, 1874.0, 422.5, 432.0)`, bottom **2306.0**. The line "bajo la lluvia." sits at
  **y=2300.4** — **5.6 px inside the box**, above its bottom edge. The next text, the quiz
  header at **y=2348.0**, is **42 px clear** of the box bottom (spill log: `BELOW +42.00px …
  'Antworten auf Seite 8'`, an expected observe, not a spill).
- Visual: on the P1 card (`crop-r3-p1-breves.png`, 2× detail crop) "bajo la lluvia." is
  clearly inside the beige box, with the box's bottom edge visible below it. The round-2
  blocking issue is FIXED.
- The print PDF text layer contains "bajo la lluvia." (`print-r3.txt:255`), and print/web
  pdftotext output is byte-identical (see §3).

## 3. Gates re-run independently — results

| Gate | Tool / method | Result |
|---|---|---|
| run.py (scratch copy) | `tools/run.py` on a scratch copy of the edition | **TOTAL 150**, zero FLOW OVERFLOW / HEAD TOO WIDE / NOSPACE. By level: A2 48 / B1 74 / B2 28. By page: 10/18/18/18/18/18/12/38. MODELO 99 words. Flow ends match KIT (P7 col-3 1934.89, P8-keys 2502/2560). Scratch SVGs byte-identical to edition SVGs after the run. |
| freeze baseline | `tools/freeze.py` | **8/8 SVGs byte-identical**, core integrity intact. |
| freeze diff (my run) | `tools/freeze.py` diff vs core-es | **445 added Latin strings, 14 added CJK chars (all U+3000)** — matches KIT. Page data of my `freeze-diff-r3.json` is identical to the fix agent's `freeze-diff.json` (only the `edition_svg` path string differs). Adjudicated in §7. |
| p8 extract | `tools/p8.py` extract | **150/150** noted. |
| p8 compare vs core | `tools/p8.py` compare | **CLEAN** — missing=[], extra_count=0, keydiff=[137, 138] (see §5). |
| occlusion audit | `tools/occlusion_audit.py` | Selftest OK (all 6 planted classes fired); **0 flags**. |
| boxtitle | `tools/boxtitle_check.py` | **34 titles, 291 body lines, 0 DEFECT, 1 OBSERVE, 1 marginal** (see §4a). |
| spill sweep | `tools/spill_sweep.py` | **30 boxes, 77 candidates, 0 SPILL, 77 OBSERVE** (see §2, §4b). |
| style check | `tools/style_check.py` | **PASS** — min fonts p1 11.62, p2 12.75, p3 11.62, p4 12.75, p5 11.62, p6 12.75, p7 11.62, p8 10.12 pt (floor 9.75 pt); paper #fbfaf6 present; VOL.4/5 counts 0; CJK in visible text 0; badges 138 (A2 42 / B1 71 / B2 25), no mismatches; fills outside palette are raster-image colours. |
| print vs web PDF text | `pdftotext` both PDFs, byte compare | **Byte-identical, 50,005 bytes**. |
| checks | my own adaptation `checks_esde_r3.py` (see §6) | **CHECKS PASS, rc=0**. |
| keycheck | my own adaptation `keycheck_esde_r3.py` (scratch copy) | **REG 150; printed answers 150, pages 1–8; KEY DIFFS 0; REG vs CORE keys 147/150, diff=[137, 138, 150]; quotes census 0 defective** (all 8 golden sentences body=1, p7=1). |

## 4. The two open gate items — adjudicated independently

### (a) Boxtitle P2 +58.0 px — PASS as observation, not a blocking issue

- My own run: `P2 [TITLE] observe over=+58.0px (right) … 'Märkte'`; tool verdict
  **0 DEFECT, 1 OBSERVE, 1 marginal** (marginal: P1 "KURZNACHRICHTEN" +0.7 px, negligible).
- Visually confirmed on the P2 card (`crop-r3-p2-boxtitle.png`): "Märkte" overhangs the beige
  box's right edge by 58 px into empty gutter space — no overlap, no clipping, fully legible.
- The core is worse on the same title (+112.0 px, per round 2's core run, re-confirmed by the
  tool's `core=112.0` field in my run). The edition improved on the core. **Adjudication:
  PASS as an observation.**

### (b) Spill P1 BREVES — FIXED (was round 2's blocking issue)

- My own run: **0 SPILL**. The BREVES box bottom is 2306.0 and "bajo la lluvia." is at
  y=2300.4, inside the box (see §2). **Adjudication: FIXED, verified numerically and visually.**

## 5. Keys 137/138 — verified correct

Both are E-section (TRADUCE) items whose keys are the reader-language source sentences
(Spanish→German, as in W50 es-de):

- **137** — stem "El martes es El Gordo." → key "Dienstag ist der Tag der El-Gordo-Ziehung."
  Correct idiomatic German.
- **138** — stem "El jueves suenan las canciones." → key "Am Donnerstag erklingen die Lieder."
  Correct.
- 139/140 are German→Spanish, unchanged from core. 150 is the writing-item registry key, never printed.
- All 150 answer keys were cross-checked against stems/articles in the full text.md read
  (§10): matching sets 25–28, 34–37, 52–55, 141–144 all resolve to the correct letters;
  comparatives (56–59), pretérito perfecto (60–64), gerunds (75–78), future forms (101–104),
  cloze items (113–120, 145–149), and all MCQ keys match their stems. No key error found.

## 6. Check tools actually run (no unsupported "checks.py PASS")

- **No edition-local `checks.py` exists** in `2026-w51-es-de/` or in `core-es/` (verified by
  `ls`; repo-wide find shows `checks.py` files only in other editions, incl.
  `2026-w51-es-en/checks.py` in the same es target family).
- I wrote my own adaptation from the es-en script (`checks_esde_r3.py` in scratch, badge/footer/
  page-line strings changed to the German ones, SVGDIR pointed at this edition) and ran it
  myself: **CHECKS PASS, rc=0** — 8 quotes ×2 each, badge 1, footer "SPANISCHE WOCHENZEITUNG
  VOL.8" ×8, TO-FILL 19, forbidden "2026-w51"/"W51"/"TODO"/"cover" all 0, CJK-in-SVG 0,
  page lines "Seite N von 8" once each for N=1–8 (`checks-r3.log`).
- The KIT's checks claim is therefore supported: the fix scratch holds `checks_esde_fix.py`
  (same adaptation, same PASS), and my independent adaptation passes too.
- Two raw-scan artefacts, both NOT defects (checked, not assumed): a whole-file `grep` for
  "W51" hits once inside a base64 image blob in p7, and for CJK hits 3 chars inside the moth
  logo's `<title>Lucerna 三色蛾</title>` in p1 (SVG metadata, not visible text). The
  `<text>`-element checks correctly report 0 for both.

## 7. Freeze-diff adjudication (my own analysis of `freeze-diff-r3.json`)

- **Added: 445 Latin strings (405 distinct entries), 14 CJK chars, all U+3000.** All 445 are
  German explanation-layer text (glosses, notes, captions, furniture, P8 key notes, P7
  teaching paragraphs). The 11 strings my Spanish-marker heuristic flagged as suspects are
  all German teaching/answer notes that quote the Spanish stem and then explain it in German
  (e.g. `135. El sábado es la gala de los Forqué. — Subjekt + Verb + Objekt`,
  `140. Sin la mayoría absoluta, hay que pactar. — hay que = man muss`). **0 added Latin
  strings read as Spanish sentences.**
- **Removed non-CJK strings:** my count is **389 per-page entries / 730 counting multiplicity /
  321 union-distinct**. Every one is a tspan-split fragment, number, whitespace, or furniture
  artefact. The 8 longest (>40 chars) are all Spanish stems followed by "— " whose German-gloss
  portion was replaced — the stem itself survives in the edition's corresponding German-note
  string (verified one by one, e.g. `135. El sábado es la gala de los Forqué. — ` survives
  in `135. El sábado es la gala de los Forqué. — Subjekt + Verb + Objekt`). **No Spanish
  sentence was removed** (corroborated by p8 compare CLEAN + keycheck 147/150 with only
  reader-language keydiffs [137, 138, 150]).
- **KIT-count observation (O1, KIT-only, non-blocking — see §12):** the KIT's
  "386 distinct removed strings without CJK (724 counting multiplicity)" is not reproducible
  from the freeze-diff JSON by any counting method I tried (389 entries / 730 multiplicity /
  321 union-distinct; build-3 and build-4 freeze diffs have identical page data, so this is
  not a build-3/build-4 difference). The substance of the round-2 correction is correctly
  reflected in the KIT; only the two exact counts are off by 3 / 6. Suggested one-line KIT
  touch-up, not an edition defect.

## 8. P8 last baseline — MEASURED (not flow cursor)

- SVG text y=**2485.9** for "150. ✓ Siehe den Mustertext in Abschnitt H (99 Wörter)"
  (`svg/p8-ejercicios.svg`).
- PDF span origin **(1111.58, 1864.43)** at 10.125 pt for the note text; "150." span at
  (1079.625, 1864.43) — same baseline, consistent (2485.9 × 2025/2700 = 1864.4).
- Footer rule SVG y=2596 / PDF y=1947; footer text baseline PDF y=1968.0.
- Item 150 sits **110.1 SVG units above the footer rule**. The lowest keys text overall is
  item 74 ("74. capítulo — …") at y=2553.7, still **42.3 units above the footer rule**.
- Visually confirmed (`crop-r3-p8-keys-bottom.png`): all keys end clear of the footer rule.
- Model text independently counted: **99 words** (programmatic count), matching run.py and the
  "(99 Wörter)" label.

## 9. D2 junction scan — same-baseline Latin–CJK junctions, eaten spaces

- Method: parsed all 1,797 `<text>` elements across the 8 SVGs; listed every U+3000 separator
  line (132 same-baseline U+3000 lines) and all 67 text elements with a leading/trailing ASCII
  space. The trailing-space elements are overwhelmingly (a) standalone `" "` separator
  elements between absolutely-positioned neighbours, or (b) a text element ending in a space
  followed by another absolutely-positioned element on the same baseline.
- Key point: every fragment is absolutely positioned (`x`/`y` per element), so stripping a
  trailing space can only widen a gap by one space width — it cannot collapse two words
  together. No junction depends on a trailing space for separation.
- Adjudicated visually against card crops: masthead top strip + badge line
  (`crop-r3-p1-masthead.png`), P1 footer (`crop-r3-p1-footer.png`), P3 level indicator
  "A2 → B1" (`crop-r3-p3-level.png`), P8 items 60–64 with "→" / "—" separators
  (`crop-r3-p8-ex60.png`), P8 item 150 "✓ Siehe den Mustertext…" (`crop-r3-p8-keys-bottom.png`).
  **Every checked junction renders with its gap intact; no eaten space anywhere.**
- **D2 result: 0 issues.** No source-text change needed (and none made).

## 10. Text / facts — full read + fresh checks (2026-12-08)

- Read `2026-w51-es-de.text.md` end to end (1,385 lines) + all 8 cards viewed in full
  (`view-p1.png` … `view-p8.png` in scratch). Spanish target text and German explanation
  layer both read as correct throughout; no overflow, overlap, footer intrusion, or truncated
  text on any page.
- **Dates/weekdays:** all verified with `date -d` against the Europe/Madrid calendar:
  Mon 14, Tue 15, Wed 16, Thu 17, Fri 18, Sat 19, Sun 20, Mon 21, Tue 22, Wed 23, Fri 25,
  Thu 31 Dec 2026; Thu 10 Dec; Tue 8 / Wed 9 / Fri 11 Dec; Sun 29 Nov; Fri 27 Nov;
  Sat 21 Nov; Sat 14 Nov; Fri 6 Nov; Wed 6 Jan, Tue 26 / Thu 28 / Sat 30 Jan, Sat 6 Feb 2027;
  Fri 1 Jan, Fri 15 / Wed 20 Jan 2027; Thu 3 Dec; Fri 4 / Mon 7 Dec. All match the paper.
- **Arithmetic (recomputed):** 176+174=350; 29 Nov→23 Dec = 24 days; 29 Nov→15 Jan = 47 days,
  →20 Jan = 52 days; escrutinio 4–7 Dec = 4 days; 232 = 139+85+8; model text 99 words. All correct.
- **Facts fresh-checked against 2026-12-08 sources (web search, this round):** El Gordo
  (Tue 22 Dec 9:00 Teatro Real; 2.870 Mrd. €, +98M; 400.000/125.000/50.000 € per décimo;
  20 €; 205 series; 100.000 numbers); Goya nominations Tue 15 Dec 11:00, Irene Escolar &
  Ricardo Gómez, YouTube, 232 largometrajes (139/85/8), 41st edition, gala Sat 6 Feb 2027
  Navarra Arena Pamplona; Forqué 32nd edition Sat 19 Dec IFEMA, Gorka Otxoa & Rocío Muñoz,
  La bola negra 5 nominations, fiction/series nominee lists as printed, César Benítez Medalla
  de Oro; Granada Capital Europea de la Cultura 2031, announced Thu 3 Dec by Tanja Mlaker at
  Museo Arqueológico Nacional, beat Cáceres/Las Palmas/Oviedo, shared with Victoria (Gozo),
  motto "Una llave para Europa", 9-city process; Benidorm Fest 18 songs Thu 17 Dec, 896
  received, presented 14 Oct, semifinals Tue 26 + Thu 28 Jan 2027, final Sat 30 Jan, Palau
  d'Esports L'Illa; Stranger Things vol 2 Fri 25 Dec (3 episodes: "Shock Jock",
  "Escape from Camazotz", "The Bridge"), vol 1 26 Nov (4 episodes), final chapter Thu 31 Dec,
  also in US cinemas; OCU cesta +8,6 % (17 fresh foods, highest since 2018, >2× the 4,1 %
  Nov IPC); Randstad 588.365 Christmas contracts, +9,1 % vs 2025 (539.210); Valencia DANA
  Sun 6 Dec (>100 l/m² at provincial stations: Gandía 110, Benimaclet 107, Tavernes 101;
  city observatory 81,2 l/m², wettest December day since 1892; marathon ran in rain) —
  the paper's "más de 100 litros por metro cuadrado" is defensible as written (provincial
  stations exceeded 100).
- **Zero factual errors found.** The P6 election figures (29-N result, seats) are the paper's
  scenario-internal figures, internally consistent (176+174=350; dates as above), unchanged
  from build 3 which round 2 verified.
- **Words of the year:** Oxford "slopaganda" 1 Dec (+1.300 %); Cambridge "human" 18 Nov;
  Collins "mogging" 3 Nov; Dictionary.com "maxxing" 25 Oct; FundéuRAE 2025 "arancel"
  17 Dec 2025; Real Academia Galega vote closes Wed 16 Dec. All as printed (round 2's
  verification stands; dates re-checked against the calendar this round).
- **TO-FILL: 19 spots, verbatim and unfilled** — 19 occurrences in text.md (13 lines) and 19
  in the SVGs (P1 1, P3 2, P4 5, P6 11; P2/P5/P7/P8 0). Labels as in the KIT. All are
  legitimate pending items (post-publication results / official sources).
- **Internal labels:** no week codes, TODO, "cover", SOP/proofread/lint language in the SVG
  text layer (checks.py PASS) or in the article body. The text.md lines 1–7 export preamble
  ("Edition `2026-w51-es-de` …") is the standard fan-out preamble, byte-pattern-identical
  to es-en and es-it; not an es-de defect.
- **ABSTRACT matches the edition:** German abstract (378 B) names El Gordo 22 Dec, Christmas
  markets, Goya/Forqué, Liga/Copa, Benidorm Fest, investiture, 150 exercises A2–B2, answers
  p. 8 — all present in the edition.
- **F1/F2/F3 (build fixes) re-confirmed on the rendered cards:** F1 P7 col-3 ends 1934.89,
  next-week band rect y=2453.89–2549.89, 46 units clear of the footer rule (2596) —
  visually confirmed (`crop-r3-p7-quotesband.png`); F2 all 8 P7 quotes carry a single
  "(Página N)" attribution, no duplicates, no wrapping collisions — visually confirmed
  (same crop); F3 P1 décimo gloss is 1 line at y=1830.2, clear of the row-B rule (y=1844).

## 11. Round-2 KIT corrections — all applied (verified)

1. Freeze total **445** (not 446) — KIT "Target identity" and "Measurements" both say 445;
   my independent run returns 445. ✓
2. Boxtitle **0 DEFECT, 1 OBSERVE** (not "1 DEFECT") — KIT says 0 DEFECT, 1 OBSERVE;
   my run returns 0 DEFECT, 1 OBSERVE, 1 marginal. ✓
3. "0 removed non-CJK strings" replaced — KIT now says removed strings are tspan-split
   fragments / numbers / furniture artefacts with no Spanish sentence removed; my
   adjudication (§7) confirms the substance. Only the exact counts differ slightly
   (KIT 386/724 vs my 389/730 — observation O1, §12). ✓ (substance)
4. checks.py situation — KIT now records the es-en adaptation and CHECKS PASS rc=0; verified
   in §6 with my own adaptation. ✓

## 12. Observations (not issues)

- **O1 (KIT only):** freeze-diff removed-string counts in WEEKLY-KIT.md ("386 distinct …
  (724 counting multiplicity)") are not reproducible from the freeze-diff JSON
  (389 per-page entries / 730 multiplicity / 321 union-distinct; identical data in build 3
  and build 4). Suggested one-line KIT touch-up to 389/730 (or 321 union-distinct). Not an
  edition defect; does not affect the verdict.
- Marta's letter says "estudio español en Pekín" — kept verbatim from core per W50 precedent
  (target content, not the explanation layer). Same as round 2.
- Forqué series nominee spelled "Ravalear" in the paper; one source (cinerama.es) spells
  "Ravalejar" in its table, others (vanidad.es, 35milimetros.es) spell "Ravalear" — the paper
  matches the latter sources. Same as round 2.
- The text.md export preamble (lines 1–7) carries the edition slug; identical pattern in
  es-en and es-it. Cross-edition question, not an es-de defect.

## 13. Check tools actually run — exact list

| # | Tool / command | Result (log in scratch) |
|---|---|---|
| 1 | `sha256sum` on both PDFs, text.md, ABSTRACT.txt, 8 SVGs, 8 card PNGs | All 4 file SHAs match claims; all 8 SVG hashes match KIT §5; re-verified unchanged after all gates |
| 2 | `run.py` in scratch copy (`edition-copy`) | TOTAL 150, 0 FLOW OVERFLOW / HEAD TOO WIDE / NOSPACE (`run-r3.log`) |
| 3 | `sha256sum` scratch SVGs vs edition SVGs | Byte-identical (`svg-hashes-after-runpy.txt`) |
| 4 | `tools/freeze.py baseline` (core-es) | 8/8 byte-identical (`freeze-base-r3.log`) |
| 5 | `tools/freeze.py diff` core vs edition | 445 added Latin, 14 added CJK (all U+3000) (`freeze-diff-r3.log`, `freeze-diff-r3.json`); adjudicated (`freeze-adjudicate-r3.log`) |
| 6 | `tools/p8.py extract` | 150/150 noted (`p8-extract-r3.log`) |
| 7 | `tools/p8.py compare` vs core | CLEAN, keydiff=[137, 138] (`p8-compare-r3.log`) |
| 8 | `tools/occlusion_audit.py` | Selftest OK (6/6 classes), 0 flags (`occlusion-r3.log`) |
| 9 | `tools/spill_sweep.py` | 30 boxes, 77 candidates, 0 SPILL, 77 OBSERVE (`spill-r3.log`) |
| 10 | `tools/boxtitle_check.py` | 34 titles, 291 body lines, 0 DEFECT, 1 OBSERVE, 1 marginal (`boxtitle-r3.log`) |
| 11 | `tools/style_check.py` (print PDF) | PASS, min fonts as §3 (`style-r3.log`) |
| 12 | `pdftotext` print + web, `cmp` | Byte-identical, 50,005 bytes (`print-r3.txt`, `web-r3.txt`) |
| 13 | `checks_esde_r3.py` (my adaptation of es-en checks.py) | CHECKS PASS, rc=0 (`checks-r3.log`) |
| 14 | `keycheck_esde_r3.py` (my adaptation, scratch copy) | REG 150, printed 150, KEY DIFFS 0, REG vs CORE 147/150 diff=[137,138,150], quotes 0 defective (`keycheck-r3.log`) |
| 15 | D2 junction scan (own Python over all 8 SVGs) | 132 U+3000 lines, 67 trailing/leading-space elements; all adjudicated visually, 0 eaten spaces (`d2-junctions-r3.log`) |
| 16 | P8 baseline measurement (own Python: SVG text y + PyMuPDF span origins) | SVG y=2485.9; PDF (1111.58, 1864.43) @10.125pt; 110.1 units above footer rule |
| 17 | `date -d` (TZ=Europe/Madrid) for 35 dates | All weekdays match the paper |
| 18 | Word/arithmetic check (own Python) | Model text 99 words; 176+174=350; 24 / 47–52 / 4 days |
| 19 | Web search fresh-checks (2026-12-08) | El Gordo, Goya, Granada, Benidorm Fest, Stranger Things, Forqué, OCU, Randstad, Valencia DANA — all confirmed, 0 factual errors |
| 20 | Visual: all 8 cards viewed in full + 10 detail crops | No overflow, overlap, footer intrusion, or truncated text |

No git commands were run. No edition file was modified. All work was done in the scratch
directory or in read-only inspection of the edition directory.

**Verdict: FINAL — 0 issues.**
