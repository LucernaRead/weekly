# FIX-LOG — W51 nl-ru fan-out, VOL.8

- Agent: `fanout-nl-ru-dec08`
- Tijd: 2026-12-08/09 (build + gates + self-proofread round 1)
- Bron: core-nl (FINAL, proofread-round3.md:132, 0 issues) + reference edition 2026-w51-nl-fr (KIT + scripts)
- Scratch / logs: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-fanout-nl-ru-dec08/` (`run.log`, `run2.log`, `run3.log`, `run4.log`, `run5.log`, `check_ru.log`, `check_ru5.log`, `compare_reg.log`, `compare_reg5.log`, `freeze-baseline.log`, `freeze-diff-final*.log`, `p8-compare-final*.log`, `occlusion-final*.log`, `boxtitle-final*.log`, `spill-final*.log`, `eaten-space-final*.log`, `p8-baseline-final*.log`, `textmd*.log`, `append-answers*.log`, `append-validate*.log`, `render.log`, `render_driver*.out`, `fix_ru.py`, `fix_ru2.py`, `fix_ru3.py`, `fix_ru4.py`)
- Werkwijze: alle `.py`-edits uitsluitend via exec-Python-replacements, elk asserted exact 1× in both trees (edition dir + build copy); geen andere inhoud gewijzigd. Geen commit, geen push, geen index.json-edit.

## Build fixes F0–F5 (fix_ru.py, 54 fixes — before first clean run)

### F0: Q150 type label (LOGIC)
- `content8.py:139`: type comparison `写作` → `Письмо`, so Q150 prints its ✓ note, not its key.

### F1: P1 bridge + box items (LAYOUT)
- P1 bridge 4→3 lines (drop deadline gloss; `kerstreces` shortened); P1 box items I1–I4 → 2 lines each.

### F2: P6 gloss 7→4 lines (LAYOUT)
- `minimumleeftijd мин. возраст · identificatieplicht удостоверение · helmplicht шлем · cyberaanval кибератака · leverancier поставщик.`

### F3: P8 key notes — all 44 two-line keys → 1 line (LAYOUT)
- Pattern notes abbreviated to `П.+Г.+время` / `П.+Г.+доп.` / `П.+Г.+время+место` / `П.+Г.+время+доп.`; Q137 note → `Стр. 1`; Q138 note → `См. статью на стр. 4`; Q139 note → `zaterdag`; Q140 note → `aannemen / verwerpen / wijzigen`. Notes are registry-only (not drawn in P1–P7 flows), verified via `bslib4.py` `Flow.ex`. Guard: content8 Q115 note replacement used the quoted+comma form so the E139 body (`... → ___`) was untouched.

### F4: P8 H bridge 2→1 line (LAYOUT)
- `Свободная тема; образец — ниже.`

### F5: P7 col3 (LAYOUT)
- Clinic notes → 1 line each; word gloss 4→2 lines (formula and drawn kept identical, count 2); letters dt 3→2 lines; letters final 4/3→2 lines, both forms → `Пример, не настоящее письмо. Присылайте тексты для VOL.9!`

## Gate round 1 findings (after run 2, render 1) — F6–F7 (fix_ru2.py, 3 fixes)

- Run 2: 0 `!!`; flows green. Gates: freeze --strict-cjk rc=0 (added CJK 0); p8 CLEAN keydiff [137,138]; **occlusion 1 TEXTX**; **boxtitle 1 DEFECT**; spill 1 SPILL (inherited P2).

### F6: P2 TEXTX (LAYOUT)
- Left head `KERSTVAKANTIE IN VIER WOORDEN　Четыре ключевых слова` (28 bold) collided with the right-anchored question on the same baseline (audit: `слова` overlaps `Wat hoort bij de kerstvakantie?` by 30.1×14.8 px). Shortened both sides: head gloss → `Четыре слова`; question → `Какие слова подходят?`.
- Verificatie: occlusion audit na fix 0 flags; P2-card toont duidelijke tussenruimte tussen kop en vraag.

### F7: P2 boxtitle DEFECT (LAYOUT)
- `ZO ONTHOUD JE HET　ЗАПОМНИ` over +7.0 px (core −18.0 px). Gloss → `ПОМНИ` (saves ~29 px at title size).
- Verificatie: boxtitle_check na fix 0 DEFECT, 1 OBSERVE (P4 inherited).

## Visual proofread findings — F8–F9 (fix_ru3.py, fix_ru4.py)

### F8: P3/P6 word-list orphans (LAYOUT, nl-fr F8 class)
- P3 B-list orphan `stembus` alone at top of col 2; P6 C-list 2nd line (`helmplicht · leverancier`) orphaned at top of col 3. Cause: the A-section bridge `Прочитай статью на стр. N и выбери правильный ответ.` wrapped to 2 lines. Shortened to the 1-line form `Прочитай стр. N и выбери ответ.` (verified 1 line at bridge size 20.5, width 422.5) on all five pages P2–P6.
- Verificatie: P3 orphan fixed (list `lijst · lichtkunstwerken · tijdslot · afsheid · stembus` now wholly in col 1; P3-ex flow end 2496 → 2378). P6 orphan NOT fixed by this (see F9).

### F9: P6 C-list split 1+1 (LAYOUT)
- F8 did not move P6's C list: the col-2 chain is too long for the bridge saving to propagate (Q88 still starts at col 2 top), and only ~45 px remained in col 2 for a 2-line (54 px) list. Kept the whole list together with `split=False` on the P6 C-list para (`content56.py:219`, precedent: fix3 D6/D7 used split=False on list paras); the list moved wholly to col 3.
- Verificatie: P6-card toont de lijst `minimumleeftijd · identificatieplicht · helmplicht · leverancier` geheel bovenaan col 3, gevolgd door Q93–96; P6-ex flow end 1926 → 2051 (bottom 2580); 0 `!!`; all gates re-run green.

## Build + gates (final, after F9 / run 5 / render 4)

- `run.py` (run5.log): rc=0, TOTAL 150 (A2 47 / B1 71 / B2 32; per pagina 10/18/18/18/18/18/12/38; model essay 98 woorden); geen `!!`.
- Render ronde 4 (2026-12-09 02:08–02:09 UTC, lock claimed attempt 1, 1130 MB beschikbaar, trap-release): rc=0.
- `freeze.py baseline`: **8/8 SVGs byte-identiek**. `freeze.py diff --strict-cjk`: rc=0, **added CJK 0** op elke pagina.
- `p8.py extract`: noted set **150/150**; `p8.py compare`: **CLEAN** (missing=[] extra_count=0 uncertain=[] keydiff=[137, 138]).
- `occlusion_audit.py` (real, non-`--selftest`): **0 flags** (selftest OK).
- `boxtitle_check.py`: **0 DEFECT, 1 OBSERVE** (P4 inherited `SPEELRONDE 16: NOG ONBEKEND` +40.5 px).
- `spill_sweep.py`: **1 SPILL** (P2 inherited +7.77 px, `lijnnummers IC, ICD en S.` — on plain white paper, overlaps nothing), 136 OBSERVE.
- `eaten_space_scan.py`: print 0 / web 0, sets identical.
- `p8_baseline.py`: last content y_svg 2535.64 ≤ 2560; footer gap 88.36 px; answer font min 10.125 pt = 13.50 px.
- `check_ru.py` (final build): **CHECKS: PASS** — gloss 0 fails; quotes 8/8; chart bars [164.0, 116.0, 72.0, 48.0]; key-in-article 137 PASS / 0 MISS / 2 COMPUTED / 10 ADJUDICATED / 1 EXEMPT / 0 UNCERTAIN.
- `.text.md`: 34/34 section heads present; Answers 150 entries, `--validate` OK.

## Artifacts (final)

| Bestand | Grootte | SHA-256 |
|---|---|---|
| `2026-w51-nl-ru.text.md` | 45,564 B | `88a211392af119be6acc464ef7f5a1104fcc4c3ed500003cb7762279790385f2` |
| `Lucerna-VOL8.pdf` (print) | 20,908,345 B | `ae9c6ac5c8c5aab29228fae717fa0e68756919e14ff1c50593729f9a9a3a4c23` |
| `Lucerna-VOL8.web.pdf` (web) | 1,718,309 B | `7e0e3567e433eb5069cf0d198796e0bc23960df3e053afba2baaed749d4254df` |
| `ABSTRACT.txt` | 495 B | `9823c544375cbb1967243730cfa7c307d68609ced3ccd320b56d45d7b5b85495` |

## Print vs web tekstidentiteit

- `pdftotext`: print 59,357 B / web 59,356 B; **1764 niet-lege regels byte-identiek**; whitespace-gestript md5 identiek (`f972565cb93d33bba4cf147bee437042`). Verschil: één lege regel in regelafbreking.

## Self-proofread round 1 (in edition dir: proofread-round1-self.md)

- Verdict: **CLEAN**. All 8 rendered cards read through (final renders); P7 quotes in-column and tight to quotes; full 150-key token-aware check (check_ru.py, final build); real occlusion audit. Fixes F6–F9 found and fixed in this round. This is **not** FINAL certification; the independent round follows.
