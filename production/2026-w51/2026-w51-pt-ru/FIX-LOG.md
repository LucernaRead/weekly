# FIX-LOG — 2026-w51-pt-ru

All fixes applied to the edition's own build sources (never to core-pt).
Each fix is synced into `map.json` and `gen_map.py` in the scratch dir
(`scratch-fanout-pt-ru-dec08/`), so a rebuild from the map reproduces
the fixed edition.

## F1 (2026-12-08) — build 1 overflow: ru-mode re-wrap

Cause: in `_D5_READER="ru"` mode svglib routes Latin AND Cyrillic to
Noto Sans, which is wider than the core's Newsreader, so Russian
strings wrap one line longer than the PT originals.
- Build 1 failed: FLOW OVERFLOW [P4-main] col 2 y=852 need 247
  bottom 1080; P8 image assert failed (f.y=978.87, ci=3, img_h would
  be 109 < 130).
- Fix: P4 gloss box shortened to 5 lines (`penta — пять раз чемпион ·
  artilheiro — лучший бомбардир · cair — вылететь в Серию B ·
  rodada — матчи недели · goleou — крупная победа.`); P8 Q150 bridge
  shortened to 2 lines (`Открытый вопрос; текст-образец — {NWORDS}
  слов, см. ниже.` — rendered as `Открытый вопрос; текст-образец —
  100 слов, см. ниже.`).
- Result: build 2 exit 0, TOTAL 150; P4-main ends 1069 (= core),
  P8-ex ends 949.15 (= core).

## F2 (2026-12-08) — P8-keys overflow: 16 answer notes too long

Cause: after F1, the P8-keys flow overflowed (ended y=2589, bottom
2560, 3 overflow warnings) because 16 Russian answer notes wrapped
to 2 lines each.
- Fix (`fix_f2.py`): shortened 16 notes (15 distinct strings;
  `подлежащее + глагол + время` occurs 4×) so each key line fits on
  one line (each new full key line measured ≤422.5 px at 13.5 pt
  serif). Pattern notes use the standard Russian grammar
  abbreviations `подл.` (= подлежащее) and `гл.` (= глагол).
  Other shortenings: n=29 dropped "дуэта"; n=47 dropped
  ", «Мане Гарринша»"; n=50 dropped "; «Гремио» спасся" (the stem
  asks only who was relegated); n=70 dropped "в университет";
  n=85 dropped "в стране"; n=89 → "Рост: PJ.2.1 + низкая
  ревакцинация."; n=104 → "Португалия: «Pai Natal»; Бразилия:
  «Papai Noel»"; n=108 → "«venceram» — прошедшее от «vencer»,
  мн. число"; n=112 → "После «quando» — сослагательное «estrear»";
  n=114 → "13-я зарплата — в два этапа: ноябрь + декабрь.";
  n=116 → "«Палмейрас» — пятикратный обладатель Кубка (5)."
- Result: build 3 exit 0, 0 warnings, TOTAL 150; P8-keys ends
  y=2431 (bottom 2560, 129 px slack — better than core's 2507).

## F3 (2026-12-08) — occlusion audit: match_set instruction too long

Cause: the match_set instruction label `Подобрать слово к
определению` (19.5 pt sans, drawn at x+196 in a 422.5 px column —
only 226.5 px available) measures ~318 px. Occlusion audit found
3 NEW flags, all from this one string: p2 EDGE (ink box ends at
x=1954, past the 1950 page edge) + p8 TEXTX ×2 (label overlaps the
model-text lines below it).
- Fix (`fix_f3.py`): shortened to `Подобрать слово` (same wording as
  the Vocabulário type name; pt-de precedent used the equally short
  `Wörter zuordnen`). 3 occurrences (P2, P4, P8 match_sets).
- Result: build 4 exit 0, TOTAL 150, 0 warnings; occlusion audit
  re-run: 0 flags.

## F4 (2026-12-08) — text.md Q150 export: open-question branch missing

Cause: coordinator flag — the pt family (7 editions) all share the
text.md Q150 export defect: raw `Texto modelo abaixo` + no ✓.
My `export_text_fanout.py` (copied from pt-de) had no open-question
branch at all, so line 1333 read
`150. [B1] Написать — Texto modelo abaixo (Текст-образец ниже
(100 слов))`. The PDF layer was already correct
(`content8.py:139`: `if e_["type"] == "Написать"` prints
`150. ✓ {note}`; p8 extract confirmed printed `✓`).
- Fix: added the branch to `export_text_fanout.py`, mirroring the
  PDF renderer: `if e["type"] == "Написать": line = f"{n}. ✓
  {note}"`, else the standard `[level] type — key (note)` form.
- Result: re-exported text.md (59,586 B); line 1333 is now
  `150. ✓ Текст-образец ниже (100 слов)`, matching the core's own
  text.md form (`150. ✓ Texto modelo abaixo (100 palavras)`) and
  the PDF layer. Registry keydiff vs core still [].

## F5 (2026-12-08) — freeze baseline re-verification after core p8 restore

Cause: coordinator flag — `core-pt/svg/p8-avaliacao.svg` was reverted
to the stale build (`2e39c005`) at 2026-12-08 23:22:05 UTC by an
unknown process; the coordinator restored it from three independent
build-copies (all `aba91276` = KIT §4).
- Check (read-only; core files untouched): sha256sum of all 8
  on-disk core SVGs now matches KIT §4 exactly (p1 `f892af34…`,
  p2 `5f5b0501…`, p3 `b34c7ce2…`, p4 `41b795cb…`, p5 `b0a63655…`,
  p6 `4654e703…`, p7 `0f4f6704…`, p8 `aba91276…`).
- My freeze baseline always used scratch `core-rebuild/svg`
  (rebuilt from core sources, p8 `aba91276…`), never the stale
  on-disk file — so the baseline was already correct.
- Re-ran freeze diff + p8 compare against the restored on-disk
  core-pt/svg: results identical to the core-rebuild baseline
  (freeze diff p8 +1422/−196, total added CJK 1, added Latin 282;
  p8 compare CLEAN). No rebuild or re-render was needed for this.
