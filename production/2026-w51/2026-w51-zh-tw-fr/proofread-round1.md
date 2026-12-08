# Self-proofread round 1 — 2026-w51-zh-tw-fr (VOL.8)

Fan-out edition (zh-tw × fr), built from the FINAL zh-tw core (round 3,
Verdict FINAL, 0 issues, build 5). Proofread on the rendered product
(SVGs + 8 cards + print/web PDFs).
All 150 exercises, all facts, all figures identical to the core.

## Method

- Full text-layer audit of all 8 SVGs (build 4): furniture strings,
  band/box-title/head translations, TO-FILL, footers, key lines.
- `p8.py compare` vs core (keys identical), `freeze.py diff --strict-cjk`
  (CJK change adjudication), `checks.py`, `occlusion_audit.py`,
  `boxtitle_check.py`, `spill_sweep.py`.
- Printed-key verification: all 150 key lines reconstructed from the P8
  SVG, 1 line each, matching the registry; keys identical to the FINAL
  core (`keydiff=[]`). Sampled key-vs-stem checks (keys 1, 2, 3, marathon
  date, timeline count, ex. 71) all correct.
- French-residue scan of the sources: no French-dominant string contains
  a Chinese run longer than 12 chars (embedded terms only).

## Defects found and fixed (3 fix rounds, all before render)

1. **Overflow (build 1).** 12 warnings: P3-main +589 px, P4-main +454 px,
   P7-b1 +249 px, P8-keys +317 px; two P7 heads too wide. French runs
   longer than Chinese at the same point size. Fixed by tightening the
   P3/P4 glosses to the exact Chinese line counts, tightening the P7 B1
   column paras, shortening the two P7 heads (`Mots météores`,
   `Mots prix`), and shortening 32 two-line P8 key notes to one line.
   Verified by measurement with `bslib4.wrap` before applying.
   After fix: every flow ends at the core's exact value, 0 warnings.
2. **Spill (build 2).** `spill_sweep` 3 SPILL: the P2/P4 「你呢？」
   grey paras spilled 14.8 px below their 250 px boxes (3-line serif para
   + 3-line grey para); the P2 weather-box ABOVE flag was a knock-on of
   the same spill. Fixed by compressing both French grey paras to 2 lines.
   After fix: 0 SPILL.
3. **Untranslated bands (build 3).** Text-layer proof caught three
   section-band first args never translated (`Life`, `Youth`,
   `Deep read` — the fan-out script had no band first-arg replacements).
   Fixed per W50 fr: `Vie` / `Jeunesse` / `Lecture approfondie`.
   False alarms cleared in the same pass: `About Life` is the Andy Lau
   tour title (target content, kept); `Culture`/`Sport` stay English per
   W50 fr; there is no `賽果　Results` box in W51, so `Résultats` 0 is
   correct; `Hi-Life` (萊爾富) is the brand name.

## Checks passed (final build 4)

- `run.py`: RC=0, 0 warnings, TOTAL 150 (A2 44 / B1 74 / B2 32;
  by page 10/18/18/18/18/18/12/38; MCQ key balance A 21 / B 21 / C 25 —
  identical to core).
- `checks.py`: PASS (8 quotes 2×, SIMP_ONLY_HITS [], chart dots exact).
- `freeze.py baseline`: 8/8 byte-identical.
- `freeze.py diff --strict-cjk`: RC=1, adjudicated PASS (added CJK only
  法/語 from the `法語講解` badge + footers; added Latin = French layer).
- `p8.py extract`: 150/150. `p8.py compare`: CLEAN, keydiff=[].
- `occlusion_audit.py`: 0 flags. `boxtitle_check.py`: 0 DEFECT / 0 OBSERVE.
- `spill_sweep.py`: 0 SPILL, 159 OBSERVE (same class as core's 152).
- Text layer: no leftover English furniture (modulo intentional keeps:
  `About Life`, `IMAX`, `INFINITY VISION`, `WTT`, `TPBL`, `HBL`, `LINE`,
  `Spotify Wrapped`, `YouTube Recap`, `Frieren`, `Bocchi`, `DoReMi`,
  `ETtoday`, `MrBeast`, `50嵐`, `Culture`/`Sport` bands per W50);
  all French furniture present; TO-FILL intact (weather box, 1 occurrence);
  `法語講解` ×9 (badge + 8 footers); `Page N sur 8` ×8.
- Ex. 71 key 周杰倫 unchanged (core round-3 ruling).
- F-MAIL: editor's example letter + disclosure carried over in French
  framing; no reader letter invented.

## Visual inspection (rendered cards, 2026-12-07 ~15:49 UTC)

All 8 cards viewed. P1: masthead, badge line, À LA UNE, Notes glosses,
Fiche météores / Cette semaine / Mot de la semaine, Quiz éclair,
Mots des titres — clean, no overflow. P2: band Vie, photo + caption,
Exemple d'exercice, Tu as compris ?, Compléter, Calcule, Associer,
Faits de la semaine, Et toi ? (2-line French grey para inside its box),
Météo （待補） with TO-FILL in the French grey para — clean. P3: band
Culture, Fiche films / Fiche Monet / Fiche concerts, Et toi ?, Tu as
compris ?, Compléter, Calcule, Associer, Monet photo — clean. P4: band
Sport, timeline chart with French grey line, Fiche marathon, Matches
with French grey para, Et toi ? (shortened 2-line French para inside
its box), Tu as compris ?, Compléter, Lire le graphique, Associer —
clean. P5: band Jeunesse, Fiche Wrapped / Fiche anime / Fiche lucky bag,
Et toi ?, Exemple d'exercice, Tu as compris ?, Compléter, Calcule,
Associer, ex. 71 周杰倫 stem — clean. P6: band Lecture approfondie,
frise with French grey line, En chiffres, Trois questions, Lire la
frise, Compléter, Quiz de lecture — clean. P7: three columns with heads
Mots météores / Mots prix / Mots de la course (all fit), Clinique des
erreurs, Structure de phrase, Coin des lecteurs with French disclosure,
Phrases de la semaine with French glosses, La semaine prochaine (VOL.9),
quotes/teaser fit above the footer — clean. P8: Test & corrigé, Vrai ou
faux, Le grand quiz, Compléter, Lire et répondre, Dire dans le contexte,
Écrire, writing model (140 chars), Corrigé header + French right note,
all 150 keys in 4 columns, 1 line each, ending well above the footer —
clean. 0 remaining issues.

## Verdict

Round 1 complete: zero findings remaining. Ready for independent proofread.
