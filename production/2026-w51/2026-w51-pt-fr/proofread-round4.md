# Proofread round 4 (independent) — W51 pt-fr fan-out, 2026-12-08/09

Independent proofread (SOP §8, full round) of edition `2026-w51-pt-fr`
(target pt, reader fr). The round-3 fix (Q98 singular → plural) was
re-verified from scratch; nothing below is taken from the builder's or
the fix agent's logs on trust. New in this round: the P4 day-strip dates
were checked against the web independently, per dispatch — that check
found **2 real defects** (see §1).

## 0. SHA verification (all four match the dispatch)

| file | bytes | sha256 | dispatch | result |
|---|---|---|---|---|
| `2026-w51-pt-fr.text.md` | 51,649 | `93c45df4c8fd54e332b6aa60f6025b03c6eff0bb608b4f8e937ac9b09c287261` | same | MATCH |
| `Lucerna-VOL8.pdf` (print) | 9,429,137 | `cf560a233f2eed5e91e44d7cc25f8ac662fc35618dda7a1cfe728dd42322db96` | same | MATCH |
| `Lucerna-VOL8.web.pdf` | 936,687 | `be75888c4edcee03cb4b2ba6d450438604725dff4d0cd2375199f0c9ce94f89a` | same | MATCH |
| `ABSTRACT.txt` | 488 | `26d03af1d97935e5d0dbeb64208c80ea5f2c93085d4957f521ea05b11266e5d4` | same | MATCH |

## 1. Issues found — 2 (both FACT, P4 day strip; both core-inherited)

### Issue 1 — P4 strip dates Benfica–Nacional as Sunday 6 Dec; the match was Saturday 5 Dec

- **Locations:**
  - `2026-w51-pt-fr.text.md:455–459` — `Dom 06.12 / Portugal / Benfica 4 × 0 Nacional`
  - `svg/p4-esporte.svg` strip row (y≈1297) — `Dom 06.12 | Portugal | Benfica 4 × 0 Nacional`
  - Print PDF P4 and web PDF P4 — same row, visible on the P4 card
  - Registry: edition `content34.py:156` — `("Dom 06.12", "Portugal", "Benfica 4 × 0 Nacional")`
  - Root: core-pt `content34.py:156` — identical row (core-inherited; all 11 pt fan-outs carry it)
- **What is wrong:** Nacional 0–4 Benfica was played **Saturday 5 December 2026**,
  15:30 Lisbon time, Estádio da Madeira, matchday 13 (Pavlidis 3', 53', 84';
  Prestianni 21'). Sources: FotMob, OneFootball, pitchlabstats, stadiro,
  desportonews — all agree on Sat 5 Dec. The strip's `Dom 06.12` is one day late.
  The edition's own article text does NOT make this error: P4 says the match
  happened "na jornada do fim de semana de 5 e 6 de dezembro" (correct window);
  only the strip pins it to the wrong day.
- **Fix suggestion:** move the row to `Sáb 05.12` (merge into the existing
  Sáb 05.12 Portugal row, or give Benfica its own Sáb 05.12 row). Note the
  strip then has two Portugal rows on 05.12 — keep both rows, one per match,
  or fold Benfica into the 05.12 row as `Braga vence; Porto 2 × 2 Santa Clara; Benfica 4 × 0 Nacional`.

### Issue 2 — P4 strip dates Grêmio–Mirassol as Sunday 6 Dec; the match was Wednesday 2 Dec

- **Locations:**
  - `2026-w51-pt-fr.text.md:467–471` — `Dom 06.12 / Brasileirão / Grêmio 1 × 0 Mirassol — o Grêmio se salva; Botafogo e Inter caem`
  - `svg/p4-esporte.svg` strip row (y≈1385) — same
  - Print PDF P4 and web PDF P4 — same row, visible on the P4 card
  - Registry: edition `content34.py:158` — `("Dom 06.12", "Brasileirão", "Grêmio 1 × 0 Mirassol — …")`
  - Root: core-pt `content34.py:158` — identical row (core-inherited; all 11 pt fan-outs carry it)
- **What is wrong:** Grêmio 1–0 Mirassol was played **Wednesday 2 December 2026**,
  21h30 Brasília, Arena do Grêmio, Brasileirão round 38 (Gustavo Martins 67').
  Sources: OneFootball, Sportradar, sports.ncnews.com.br, quenty, cortedosesportes —
  all agree on Wed 2 Dec. The strip's `Dom 06.12` is four days late.
  **Internal contradiction:** the strip itself lists Flamengo 0 × 0 Chapecoense
  on `Qua 02.12` as round 38, and Grêmio–Mirassol was the same round 38 —
  it cannot have been played on 6 Dec. The article text also places the
  Grêmio win in the round-38 paragraph (no explicit date there, so the article
  itself is not wrong — only the strip is).
- **Fix suggestion:** move the row to `Qua 02.12` (Brasileirão). The strip then
  has two Brasileirão rows on 02.12 (Flamengo–Chapecoense and Grêmio–Mirassol),
  which is correct — the whole round 38 was played that day.
- **Scope note for the coordinator:** both misdates sit in **core-pt**
  (`content34.py:156,158`), so they are inherited by every pt fan-out, not
  specific to pt-fr. The pt-en R2 sibling reportedly found the same two
  misdates. The fix route (core fix + re-export of all pt editions, vs
  in-map fix per edition as was done for Q98) is a coordinator decision;
  this report only establishes that THIS edition is wrong as shipped.
  After the fix, the strip must be re-verified against the web and the
  edition re-rendered (text.md + both PDFs + P4 SVG all carry the strip).

### Strip rows verified CORRECT (web, this round)

- `Sáb 21.11` Palmeiras 1 × 1 Flamengo, title decided — Sat 21 Nov 2026,
  round 36, Nubank Parque (palmeiras.com.br, OneFootball, FIFA) ✓
- `Qua 02.12` Flamengo 0 × 0 Chapecoense, round 38 — Wed 2 Dec 2026 ✓
  (same round-38 date as Grêmio–Mirassol, which is what exposes Issue 2)
- `Sáb 05.12` Braga vence (3–2 Arouca); Porto 2 × 2 Santa Clara — Sat 5 Dec
  2026, matchday 13 (apitofinal.pt, Global Sports Archive, livescore) ✓
- `Dom 06.12` Palmeiras 2 × 1 Grêmio, Copa final — Sun 6 Dec 2026, Mané
  Garrincha (CBF, palmeiras.com.br, pt.wikipedia) ✓
- `Dom 24.01` Supercopa 2027 preview — 24 Jan 2027 is a Sunday ✓ (`date -d`)

## 2. Round-3 fix re-verified (Q98) — FIXED, no longer an issue

- `2026-w51-pt-fr.text.md:1229` reads `98. [B2] Complétez la phrase — internações (internações = l'hospitalisation)`; registry `content56.py:234` key is `internações`; stem `As ___ por covid-19 estão crescendo em dez estados.` now agrees (plural article + plural verb + plural key). ✓
- Both PDFs P8: `98. internações — internações = l'hospitalisation` (print/web `pdftotext` byte-identical, §3). ✓
- Word-bank citation forms unchanged by design: text.md:669 and :773 still singular `internação` — NOT a defect (per dispatch). ✓
- Agreement sweep (my own script, `scratch-proof-pt-fr-r4-dec08/agreement-sweep.log`): 49 fill-in stems parsed from the five edition content files, **0 mismatches**. Q98 is now the only previously-flagged stem and it passes.
- `p8.py compare`: CLEAN, keydiff=[98] — the documented deliberate deviation, accepted (same pattern as ko-fr R2's accepted keydiff=[137,138,139]). Noted set 150/150 both sides. ✓

## 3. Gates re-run (independent, this round)

Scratch (all logs/scripts/cards):
`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-pt-fr-r4-dec08/`

- **`freeze.py diff`** (core-pt/svg vs edition svg): **rc=0.** Identical to round 3 in
  substance: added CJK = 1 × U+3000 only (P1, French masthead-strip furniture
  separator); added Latin strings 410, all French explanation layer. Per-page
  added/removed: p1 +29/−27, p2 +30/−30, p3 +38/−38, p4 +30/−30, p5 +35/−34,
  p6 +22/−23, p7 +40/−40, p8 +187/−200. `--strict-cjk` not applicable (pt target,
  French reader layer; per the pt-zh-tw 2026-12-08 ruling).
- **`p8.py compare`** (core vs edition P8 SVG, total 150): **CLEAN** — core 150
  noted, edition 150 noted, missing=[] extra_count=0 uncertain=[] keydiff=[98]
  (deliberate, §2).
- **`occlusion_audit.py`** (selftest first: OK, all 6 planted classes fired,
  clean controls silent): **0 flags** on the edition SVGs.
- **`boxtitle_check.py`**: **0 DEFECT, 0 OBSERVE, 0 marginal** (20 titles, 228 body lines).
- **`spill_sweep.py`**: **0 SPILL, 69 OBSERVE** (same below-threshold class as the core's; none is a spill).
- **Print vs web `pdftotext`**: plain diff **0** (48,936 bytes each), `-layout` diff **0**. Text layer present. Both PDFs **8 pages**.
- **Answers cross-check** (my own scripts, `answers_compare2.py` /
  `answers-compare3.log`): text.md Answers 1–150 vs print-PDF P8 answers —
  all 150 keys + notes match in substance. The only raw diffs are the two
  typographies (text.md paren style `key (note)` vs PDF dash style
  `key — note`, both handled by `p8.py`) and the known Q150 joiner/footer
  artifact. Q98 `internações` matches at both levels; Q150 `✓` intact.
- **P8 true last content baseline** (my own measure, PDF span origins, footer
  spans excluded): **1912.9 pt = 2550.6 SVG px**, last line
  `118. A — 4e bougie (violette) le dim. 20.` — **29.4 px clear** of the
  2580 px footer band. P8 min font **10.125 pt**, whole-doc min **10.125 pt** —
  above the SOP §1.1 floor of 9.75 pt.
- **Key-in-article**: not re-run in full this round (round 3 ran it: 7 misses,
  identical in core and edition, 0 edition-only misses — conjugated verb forms
  whose infinitives are in the body, core design). Spot-checked Q98's key
  `internações` — present in the P6 article (`as internações … estão crescendo`). ✓
- **Furniture heads**: freeze-diff counts identical to round 3 (p1–p7 unchanged
  by the fix; only p8 changed), so the round-3 furniture findings stand:
  Portuguese section/exercise heads retained, no stray reader-language furniture.
- **D2 (CJK↔Latin boundaries)**: unchanged from round 3 — all U+3000s are
  standalone furniture separator text elements; PDF text shows proper gaps at
  every boundary. **PASS.**
- **Dates/weekdays** (`date -d`, America/Sao_Paulo): P1 strip 14 Mon–20 Sun Dec,
  21 Mon, 25 Fri, 26 Sat, 31 Thu, 1 Jan 2027 Fri; P3 Advent Sundays 29 Nov /
  6 / 13 / 20 Dec; P5 Fuvest 6 Sun / 7 Mon, Unesp 13 Sun / 14 Mon, Enem
  15 Tue / 16 Wed, results 26 Jan 2027 Tue / 27 Jan Wed / 18 Jan Mon;
  Multishow 9 Dec Wed; P4 strip rows per §1 (5 of 7 correct, 2 wrong);
  P8 Rafael strip 6 Sun / 7 Mon / 16 Wed / 18 Fri / 20 Sun. **All match the
  text except the two P4 strip rows in §1.**
- **Facts/figures spot-checks (web, this round):** Vingadores Brazil premiere
  16 Dec 2026 (Disney Brazil / Omelete) ✓; Duna: Parte Três Brazil premiere
  17 Dec 2026, previews 15–16 Dec (Warner / Ingresso.com) ✓; Slayer 40 years
  of Reign in Blood (1986→2026) ✓; Sócrates died 4 Dec 2011, 15 years ✓.
  Round-3 internal-consistency figures (82/75 pts, 50.4%+49.6%=100%, 8,193
  deaths, 65,706/5,850, 8,147 vagas, R$ 691, 363k queue, Multishow counts,
  Sandy & Junior 6+6 dates, 20 years after 2007, 8 years after 2019) re-read
  and still consistent — no new discrepancies found.
- **TO-FILL**: exactly **×1** (P3 Prêmio Multishow 2026 winners, ceremony 9 Dec,
  after press time), carried verbatim from the core; no winners invented.
- **ABSTRACT.txt**: French, single line, no ASCII double quotes, names real
  topics + 150 exercices + A2–B2. **OK.**
- **Full text read**: all 1,333 lines of text.md read in full this round;
  all 150 answers re-checked against their stems (see §2/§3). No other
  content, spelling, agreement, numbering, level-badge, or cross-reference
  defect found. P7 FRASES quotes all verbatim from this edition's articles
  with correct page attributions.
- **Visual — all 8 cards viewed** (rendered from the print PDF at 110 dpi,
  `scratch-proof-pt-fr-r4-dec08/cards/p-1.png` … `p-8.png`): P1 masthead /
  headline / Washoe photo + French caption / quiz; P2 article / boxes /
  E VOCÊ? / gloss note / money strip; P3 Roberto Carlos photo + French
  caption / Advent box / TO-FILL placeholder; P4 sports article / numbers box /
  **day strip (the two misdated rows are plainly visible)** / exercises;
  P5 Fuvest article / library photo + French caption / plan box; P6 chart
  (50.4/49.6 bars, correct proportions) / timeline / gloss note; P7 three
  level columns / error clinic / readers' corner + disclosure / Thomas Nast
  photo + French caption / VOL.9 preview; P8 assessment A–H / RÉPONSES
  1–150 with Q98 `internações` / Q150 ✓ / Copacabana photo + French caption.
  **No overflow, overlap, truncation, orphan, wrong image, or footer
  intrusion on any page.** The P4 defect is content (wrong dates), not geometry.
- **Not re-run:** `run.py` (would rewrite the shipped SVGs; the rendered
  artifacts were verified directly instead). No git operations, no publish,
  no edits to the edition or the core — only this report was written into
  the edition directory.

## 4. Non-defects noted (carried from the core, by design)

- P4 closing note `Nota: esta edição fechou em 7 de dezembro…` stays in
  Portuguese (press-time note; pt-de did the same).
- P8 page separators translated (`— Page {pg} —`); E VOCÊ? prompts fully
  translated including the question; match instruction shortened to
  `Associez les mots` — deliberate W51 deviations, per KIT.
- Q56–59 comparatives compare goals to points (number-only practice, as in the core).
- P7 A2 column repeats the `em`-with-date point (deliberate recapitulation, noted in core round 3).
- Q16 note glosses `você` as `(tu)` — standard French pedagogical rendering of Brazilian `você`; the answer form `compara` is correct. Not a defect.
- P5 exercise A has two stems starting `A reaplicação do Enem é...` (Q68 dates, Q69 eligibility) — distinct options, core design. Not a defect.
- Word-bank citation forms stay singular (`internação`, text.md:669/:773) while the Q98 key is plural — by design, per dispatch; NOT a defect.
- `p8.py compare` keydiff=[98] — deliberate in-map correction, accepted; NOT a defect.

## Verdict

**Verdict: NOT FINAL — 2 issues.**

(2 edition issues, both in the P4 day strip, both core-inherited: Benfica–Nacional
dated Dom 06.12 but played Sáb 05.12; Grêmio–Mirassol dated Dom 06.12 but played
Qua 02.12. The round-3 Q98 defect is fixed and verified at text, registry, and
PDF level; all gates re-run clean.)
