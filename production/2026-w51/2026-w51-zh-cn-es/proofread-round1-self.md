# Self-proofread round 1 — 2026-w51-zh-cn-es (target zh-cn, native es)

- Date: 2026-12-08. Scope: full read of the rendered product (all 8 cards + full Spanish text layer + all gates).
- This is a **self-proofread**. It does **not** certify FINAL — an independent proofread follows.
- Verdict: **CLEAN after fix F7** (1 issue found, fixed, re-rendered, all gates re-run green).

## 1. Method

- Read the full Spanish layer from the exported `.text.md` (1,025 Latin-containing lines, P1–P8: headings, glosses, notes, `¿Y tú?` prompts, exercise instructions, P8 answer notes 1–150, golden sentences, editor's note, teaser) plus the rendered cards.
- Re-ran every gate on the final build-6 artifacts (see §7).
- Visually checked all 8 cards from the final render (§6) — looked at them, not just counted.

## 2. Issues found

### F7 (fixed) — Untranslated `and` in Spanish prose, P7 B1

- `Dos palabras más: 不烧心 (bù shāoxīn) and 大结果 (dà jiéguǒ). …` — the English connective survived inside a mapped literal.
- Fix: `and` → `y` (`content7.py:43` + `map.json`). Source-wide scan for English function words in string literals after the fix: 0 others.
- Rebuilt (build 6), full gate set re-run green, re-rendered, P7 card re-checked visually.

### Non-issues checked and cleared

- **Q112**: key `中式DNA觉醒` is byte-identical to core, but the P7 B2 article names only five of the ten buzzwords and never names the tenth by name (stem: `十大流行语的第十个是___`); solvable only from outside knowledge of the published top-ten list. Core-design item, not a translation defect — recorded for coordinator adjudication (`three_way_check.py` `CORE_DESIGN`).
- **Badge deviation**: the canonical tables.py badge collides with the P1 butterfly emblem; shortened form keeps all information. Recorded for coordinator adjudication (WEEKLY-KIT §7).
- **Key 119**: `119. B — 347万，40.000 más que en 2026.` — the Chinese answer value `347万` is kept as in the core (Chinese numerals in answer values are core content, not explanation layer).
- **Key 4**: `44.06 — Vengadores 4: ¥4.406 millones.` — 44.06亿元 = ¥4,406 million; Spanish `4.406 millones` (dot = thousands separator) is correct.
- **Keys 140/148**: `Previsto para mediados de diciembre.` — Harbin opening date TBC, correctly not invented.
- **Key 14**: `El 5 de enero es la ceremonia de apertura del Festival de Hielo y Nieve, no la apertura del parque.` — matches the core fact (ceremony vs park opening distinguished).
- **Keys 3/9**: `La preventa superó los ¥100 millones el 5 de diciembre, 21:06.` — time restored (F4).
- **P6 chart caption**: `Datos: Ministerio de Educación, 13 de noviembre de 2026. Solicitantes, no admitidos. Solo para practicar la lectura de gráficos.` — `Solicitantes` is the correct gloss for 报名人数.
- **P7 A2**: `Salieron diez palabras de moda el 1 de diciembre, y 词元 Token es la número uno.` — date and ranking match the core.
- **P7 B1**: `A las palabras de moda chinas les encantan los patrones: ××友好型 (favorable a ××) y 新大众×× (el nuevo ×× de masas).` — pattern glosses correct; `中国购物开箱 (China Haul)` kept as in the core.
- **P1**: `véanse las páginas 2, 3 y 5` — correct Spanish imperative; press-time paragraph sits inside its box (F5).
- **TO-FILL ×6** (3 heads + 3 notes, P3/P4/P5): all present, Spanish lines all carry `No inventar nada.` / `a completar antes del cierre` — nothing invented.

## 3. Spanish layer — spot-checks that passed

- Dates: `16 de diciembre, miércoles`, `19–20 dic.`, `14–20 dic.` — weekday/date pairs verified against the core KIT §4 (Dec 14 Mon … Dec 20 Sun).
- Glosses: `yùshòu — entradas en preventa`, `hè suì dàng — la temporada de cine de Año Nuevo`, `miǎo méi — agotado en segundos`, `xuěqiāo — un trineo`, `débǐ — un derbi, un partido entre equipos de la misma ciudad`, `chūshì — el examen de primera ronda (escrito)`, `fùshì — el examen de segunda ronda (entrevista)`, `bàolùbǐ — la proporción solicitantes/admitidos`, `fēngzhí — el máximo`, `guǎi — (de una tendencia) girar`.
- `¿Y tú?` prompts (P2–P6): all natural Spanish, all end `Escribe dos frases en chino.`
- Golden sentences (8): all verbatim from this issue's articles, with correct page references.
- Editor's note (P7): `Nota de la redacción: sin cartas reales hasta el 7 de diciembre. Aplazado al VOL.9, no cancelado.` — matches the Chinese disclosure; no letter invented.
- Writing model (P8 F): `Escritura — no hay una única respuesta correcta. Sigue un modelo de 132 caracteres.` / `Respuesta modelo: …` / `150. ✓ Tarea abierta — modelo en la sección F, arriba (132 caracteres)` — 132 characters matches the core writing model.

## 4. Core layer — verified untouched

- `verify_map.py`: **PASS** — edition literals = core literals with exactly the map substitutions applied; core layer byte-identical.
- Freeze baseline: **8/8 SVGs byte-identical** (core reproduction).
- Freeze-diff adjudication: **PASS** — 298 pure-content literals, 0 count mismatches; digit runs 1211 = 1211; CJK added only U+3000 ×7 (footer separators).
- Core SHAs re-verified: print `937a40407b33cde86aef6f725150940f8a963c721f0356c600bf68b5faa6fd90`, web `630ff065d38a42d22e7e3b74f3f19c4d19b1b381b71e68c3e3da52294558a273`, `.text.md` `c0b80c3e19b4aeb04d1791ec073f1b947522eedc8978834dca55102ca86ee52b`, `ABSTRACT.txt` `87f9567f32706ba6311a7d4efaacb1d53fab42051382afb71d1b0b8e1cc9c6f1`. Nothing in the core was modified.

## 5. D2 junction check

5 junction crops inspected on the rendered cards — P1 `本周日历　Esta semana`, P1 `12月14日–12月20日　14–20 dic.`, P8 masthead `测验与答案　Test y respuestas`, P8 `答案　Respuestas`, P3 `截稿前补填　TO-FILL` — **all clean, no eaten spaces. PASS.**

## 6. Visual check — all 8 cards (final build-6 render)

- **P1**: badge now `… — EDICIÓN PARA HISPANOHABLANTES`, ends 882.9, 44 px clear of the butterfly emblem (F6 verified). Press-time paragraph inside its box (F5). Headline, calendar, quiz, photo, footer all clean.
- **P2**: notes box, AI-phones feature, word cards, exercises A–D all render; no overflow/overlap.
- **P3**: TO-FILL box correct (Chinese note + `TO-FILL: resultados de los Premios Estrella, a completar antes del cierre. No inventar nada.`); exercises A–D render; footer clean.
- **P4**: CBA calendar renders (7 rows + note line); TO-FILL box correct; `¿Y tú?` box text fits (`¿Ves la CBA? ¿Te has montado alguna vez en un trineo?`); luge photo is the core image; no overflow.
- **P5**: TO-FILL box correct; exercises A–D render; `¿Y tú?` box fits.
- **P6**: chart renders (2023–2027 bars, 2027 highlighted); caption `Datos: Ministerio de Educación, 13 de noviembre de 2026. …` fits; exercises A–D render.
- **P7**: A2 `Palabras` / B1 `Estructuras` / B2 `Instantánea` heads fit at 24 pt (F1); error clinic 4 items + Spanish notes; sentence-pattern box; readers' corner letter + editor's note in-column; golden sentences; VOL.9 teaser; `Dos palabras más: … y 大结果 …` renders cleanly (F7). Photo credit present.
- **P8**: test 113–150, writing section F with model answer + photo, full answers block 1–150 with Spanish notes and `— Página N —` separators; keys end well above the footer; no overflow.
- No overflow, overlap, truncation, orphans, wrong image, or footer intrusion on any page.

## 7. Gates (final build 6)

| Gate | Result |
|---|---|
| `run.py` | TOTAL 150 (A2 60 / B1 64 / B2 26; pages 10/18/18/18/18/18/12/38), exit 0, zero warnings |
| `verify_map.py` | PASS (core byte-identical, map exactly applied) |
| `freeze.py baseline` | 8/8 SVGs byte-identical |
| Freeze-diff adjudication | PASS (298 pure-content, 0 mismatches; digits 1211 = 1211; CJK +U+3000 ×7 only) |
| `p8.py extract` / `compare` | 150/150 noted; CLEAN (missing=[] extra_count=0 keydiff=[]) |
| `occlusion_audit.py` | 0 flags (selftest all fired) |
| `boxtitle_check.py` | 56 titles, 585 body lines, 0 DEFECT, 0 OBSERVE, 0 marginal |
| `spill_sweep.py` | 36 boxes, 102 candidates, 0 SPILL |
| `checks.py` | PASS (badge, footer 8/8, `Página N de 8`, P8 separators, 9 golden sentences, TO-FILL = core 6) |
| `three_way_check.py` (final print PDF) | PASS (registry 150/150; printed 149/150, only #150 expected label diff; key-in-article 149, missing only Q112 core-design) |
| Print vs web text layer | byte-identical, 45,857 B each |
| P8 min font / last baseline | 13.3 px = 9.975 pt; max keys y 2537.12 (identical to core) |
| D2 junctions | 5 crops, all clean |
| Visual check | 8/8 cards looked at, no defects |

## 8. TO-FILL

3 items (P3 Star Awards results, evening 20 Dec; P4 PMGC/PGC champions + standings, finals end 13 Dec; P5 post-考研初试 reactions, 20 Dec). Harbin Ice World exact opening date still TBC.

## 9. Items needing adjudication (for the coordinator)

1. **Badge deviation** — tables.py badge shortened (F6); the canonical form collides with the P1 butterfly emblem.
2. **Q112 core-design item** — exercise solvable only from outside knowledge of the published top-ten list (see §2).
3. **Render-queue / service-restart heads-up** — restarts ~19:54 UTC and ~22:02 UTC on 2026-12-08 killed render drivers (mine, ko-ja's, zh-cn-ko's, zh-cn-nl's) and orphaned locks; ko-ja's driver died mid-re-render.
4. Core KIT §3 measurements stale (internal doc only); P4 TO-FILL English line omits `Do not invent.` — pre-existing core notes from round 3.

## 10. Verdict

**CLEAN after fix F7 — not FINAL.** One issue found in this round (F7), fixed, re-rendered, and all gates re-run green on the final artifacts. FINAL certification is by the independent proofreader.
