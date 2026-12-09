# Independent proofread round 2 — 2026-w51-zh-cn-es (target zh-cn, native es)

- Date: 2026-12-08. Scope: full re-do per SOP §8 (fresh eyes; builder self-check CLEAN not taken on trust).
- Method: SHA check → full read of the rendered text layer (all 8 pages, all 150 exercises + answers re-verified) → all mechanical gates re-run from scratch → badge deviation independently measured (incl. all 10 sibling zh-cn editions) → full furniture-label census → source-wide English-function-word scan → 5 D2 junction crops → all 8 cards visually inspected.
- Scratch: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-zh-cn-es-r2-dec08/`

## 0. SHA verification (all 4 match, sizes match)

| File | Size | SHA-256 | Match |
|---|---|---|---|
| `2026-w51-zh-cn-es.text.md` | 52,597 B | `1af583958d033316ee0bfc4a16510a74c891d7252490c7bb0293dbdd7927b64e` | ✓ |
| `Lucerna-VOL8.pdf` (print) | 21,604,332 B | `b900e39d7070b646f935b32ed15f0166779a9a5176bb4070591740a52f7e5f3f` | ✓ |
| `Lucerna-VOL8.web.pdf` (web) | 2,688,481 B | `0cb2a8327af93287dbfc70fbcfb0e0f0e90c583444841f46e09169f4098937c0` | ✓ |
| `ABSTRACT.txt` | 530 B | `287239067700aff2547cffe2ffdc1be4c066f539d3b775f3246ffe75691a65fb` | ✓ |

## 1. Adjudication: badge deviation — ACCEPTED (collision real, fix preserves information)

Builder shortened the canonical tables.py badge (F6). I measured it independently with the edition's own `svglib.text_w` (Newsreader SemiBold 14 pt — the face the renderer actually uses for Latin in a bold `sans` run) and parsed the shipped P1 SVG:

- Canonical badge `TEXTOS EN CHINO SIMPLIFICADO　EXPLICACIONES EN ESPAÑOL — LA EDICIÓN PARA LOS LECTORES HISPANOHABLANTES` = **936.1 px**, starts x=88 → **ends x=1024.1**.
- Butterfly emblem (nested svg in shipped `p1-touiban.svg`): **x 927.0–1023.0, y 384.5–455.5**; badge baseline y=434 sits inside that y-range, and the emblem element is painted after the badge text. The canonical badge would run **97.1 px into the emblem** and hide its tail letters. **Collision is real, not a measurement artifact.**
- Shipped badge `… — EDICIÓN PARA HISPANOHABLANTES` = 794.9 px → **ends x=882.9, 44.1 px clear** of the emblem. Verified visually on the P1 card at 2× zoom (crop `zoom-p1-badge.png` in scratch): full badge text legible, clear gap to the butterfly.
- Sibling comparison — all 10 other W51 zh-cn editions + core share the **identical emblem position** (x=927.0, y=384.5, 96×71). Their shipped badges all clear it: core 695.8 (231.2 clear), de 801.4, **en 911.6 (only 15.4 clear — the closest)**, fr 723.3, it 413.6, ja 256.0, ko 421.1, nl 645.9, pt 599.5, ru 434.5. The es canonical badge is the only one that would collide; the shipped es badge (44.1 px clear) has **more clearance than the closest sibling** (en, 15.4 px). No cross-edition inconsistency to an unacceptable degree: de/fr badges carry a Chinese prefix, es/en/it/nl/pt/ru do not — that is each edition's own furniture pattern, not a defect in this edition.
- Information preserved: Simplified-Chinese texts / Spanish explanations / edition for Spanish-speakers — all three facts survive; only `LA … PARA LOS LECTORES` (redundant wording) was dropped. `EDICIÓN PARA HISPANOHABLANTES` conveys the same meaning.
- `tables.py furniture es --target zh-cn --week 2026-w51` confirms the canonical string is exactly what was measured.

**Verdict on the badge: deviation accepted.** (The tables.py badge template still does not account for the emblem — a tooling note for the coordinator, not a defect in this edition.)

## 2. F1 labels — full census, PASS

- Extracted all 458 distinct Latin-script runs from the 8 shipped SVGs and reviewed them: every Chinese furniture label is retained with a Spanish gloss only (`头条 Portada`, `数字看本周 Esta semana en cifras`, `贺岁档片单 Próximamente`, `即学即练 Pruébalo ahora`, `本周日历 Esta semana`, `本期目录 Contenido`, `本周词 Palabra de la semana`, `快讯 Breves`, `闪电问答 Quiz relámpago`, `生活 Vida`, `文化 Cultura`, `体育 Deporte`, `青年 Juventud`, `深读 Lectura profunda`, `词语 Foco de lengua`, `A2 流行语里的新词 Palabras`, `B1 流行语的句式 Estructuras`, `B2 十个词，一张快照 Instantánea`, `易错诊所 Clínica de errores`, `本周句式 Estructura de frase`, `读者园地 Rincón de lectores`, `本周金句 Frases de la semana`, `下期预告 La próxima semana (VOL.9)`, `测验与答案 Test y respuestas`, `判断对错 Verdadero o falso`, `本周大测验 El gran test / El gran quiz`, `完成句子 Completar`, `读一读，答一答 Leer, responder`, `情景说话 En conversación`, `写一写 Escritura`, `答案 Respuestas`, plus all section glosses, `¿Y tú?` prompts, `Notas｜`, `TO-FILL` boxes, footers `Página N de 8`, `— Página N —` separators).
- No `Top story` / `Titulares` anywhere in the shipped edition (SVG grep: 0 hits). The one `Top story` hit is in the fan-out `map.json` — the **key** side: `["头条　Top story", "头条　Portada", 1]` — i.e. the core's English gloss was correctly translated to `Portada`; the shipped SVG renders `头条　Portada`.
- `Level A2→B1` kept untranslated in band subtitles and `Photo: …` credits kept — both per W50 precedent recorded in the KIT; not defects.

## 3. F7 re-check — PASS, no untranslated English remains

- `content7.py:43` now reads `Dos palabras más: 不烧心 (bù shāoxīn) y 大结果 (dà jiéguǒ). …` — verified in the rendered P7 card and PDF text layer.
- Source-wide AST scan of all string literals in `content*.py` + `bslib4.py` + `render.py`/`run.py`/`svglib.py` for English function/content words: the only hits are Spanish words that collide with the English list (`no`, `Has estado`, `Te has montado/presentado`), the deliberate furniture `TO-FILL`, `CC BY` licence tags, `China Haul` (kept per KIT exclusions), and code/docstrings/print labels — **0 English words in Spanish prose**.
- Freeze-diff added-Latin scan (486 strings): the only English-word hits are the three Spanish `¿Y tú?` prompts (`Has estado`, `Te has montado`, `Te has presentado`) — Spanish verb forms, not English.

## 4. Full text read (print text layer, 45,857 B) — all 150 answers re-verified

- Numbering 1–150 continuous in stems and in the P8 answers block (distinct set complete; P8 extract 150/150; three-way 150/150 parsed).
- Every key re-checked against its stem/article/chart: all correct, including the arithmetic (P6: 474→343 = −131; 347−343 = +4; 474−347 = 127; 347−335 = 12 above forecast; 4/343 ≈ 1.2%); P4 Q58 = 6 matches (Dec 14), Q59 = 4 (Beijing's four matches 14/16/18/20), Q60 = 20 (WCBA); Q66/Q74/Q76 timetable vs Dec 19 Sat / Dec 20 Sun; Q20 = 1200 (1200多万台); Q119 `347万，40.000 más que en 2026` (Chinese numeral kept as core content, per round-1 note).
- Weekdays verified with `date -d` (Asia/Shanghai): Dec 14 Mon – Dec 20 Sun; Dec 16 Wed, Dec 18 Fri, Dec 19 Sat, Dec 20 Sun, Dec 31 Thu, Dec 1 Tue, Dec 5 Sat — all match the text.
- Facts spot-checked against live sources: Avengers: Doomsday opens mainland China Wed 16 Dec 2026, two days before North America (18 Dec); presales opened 4 Dec, passed ¥100M (Venture/SEATmio: ¥100M+ in two days; FilmBunch/Dengta: ¥90M+ by 13:34 on 5 Dec, consistent with the edition's 21:06 Dec 5 ¥100M mark); Chinese cuisine inscribed by UNESCO 1 Dec 2026, 21st session, Xiamen, 82 sub-items, China now 46 projects — most in the world; Endgame 44.06亿 (Wikipedia all-time China list; includes the 2026-09-25 re-release; the edition's phrasing mirrors current press usage, e.g. Sina 2026-12-04). The 21:06 presale time (F4) is present in Q3/Q9 notes.
- Golden sentences (8): all verbatim from this issue's own articles with correct page refs; editor's note matches the Chinese disclosure (no real letter, deferred to VOL.9); VOL.9 teaser honours W50 promises (solstice, 沙丘3, letters + best composition).
- Writing model: exactly **132 characters** (counted independently; stem requires 120–180); Q150 key `(132 caracteres)` matches.
- TO-FILL: 6 placeholders (3 heads + 3 notes, P3/P4/P5) = core 6; all Spanish lines carry `No inventar nada.` / `a completar antes del cierre`; nothing invented. Harbin opening date correctly left TBC.
- ABSTRACT.txt: one line of Spanish, no ASCII double quotes, facts match the issue (Vengadores 5, preventa >¥100M, Harbin, UNESCO, Premios Estrella, luge + CBA, 3.47M, Token, 150 ejercicios, A2–B2, 14–20 Dec 2026).

## 5. Adjudicated non-blocking observations — NOT re-judged as defects (per brief)

- **Q39**: key `21 — La 21.ª sesión del comité` is factually correct (verified live: 21st session, Xiamen) but the session number is not in the P3 prose — it lives in the P8 answer note. Non-blocking observation, as adjudicated.
- **Q111**: key `A` — `画地为牢`落选 not named in the article prose; answer note only. Non-blocking observation, as adjudicated.
- **Q112**: key `中式DNA觉醒` byte-identical to core (three-way (a) 150/150); the P7 B2 article names only five of the ten buzzwords and never names the tenth. Core-design item, not a translation defect. Three-way (c) key-in-article: **only Q112 missing**, as expected.
- Core KIT §3 stale measurements: known internal-doc issue, not a defect in this edition.

## 6. Gates re-run (all from my scratch; edition dir untouched — SVG hashes re-verified unchanged vs KIT §5 after registry dumps)

| Gate | Result |
|---|---|
| `freeze.py baseline` (core reproduction) | **8/8 SVGs byte-identical**; core SVGs re-hashed unchanged |
| `freeze.py diff --strict-cjk` | Tool rc=1 **solely** for added CJK = U+3000 ×7 (one per page p2–p8). Adjudicated **PASS**: every added U+3000 is the footer separator — the Spanish footer has 4 segments (3 separators) vs the core's 3 segments (2 separators); U+3000 is a whitespace separator mandated by SOP §1.1, not target-language content. P1 nets 0 (badge CJK removal offsets it). Digit runs added == removed exactly. Same numbers as builder's freeze-diff6. |
| `p8.py extract --total 150` | 150/150 noted |
| `p8.py compare` vs core | **CLEAN** (missing=[], extra_count=0, keydiff=[]) |
| `occlusion_audit.py` | Selftest OK (all 6 classes fired, clean controls silent); **0 flags** |
| `boxtitle_check.py` | 56 titles, 585 body lines, **0 DEFECT, 0 OBSERVE, 0 marginal** |
| `spill_sweep.py` | 36 boxes, 102 candidates, **0 SPILL**, 102 OBSERVE (informational) |
| `checks.py` (edition self-checks) | **PASS** — badge OK on p1, footer 8/8, page lines OK, P8 separators 1–8, golden sentences present, forbidden-label scan OK, TO-FILL 6 = core 6 |
| `verify_map.py` | **PASS** — 0 unexpected literals, 0 missing; core layer byte-identical, map exactly applied; 179 remaining Latin literals are code/keys/acronyms as designed |
| Registry three-way (my own dumps, separate processes per edition) | **PASS** — (a) registry vs core 150/150; (b) printed keys 150/150 parsed, 149/150 match, mismatch only #150 (printed `✓ Tarea abierta` vs registry `(开放题，范文如下)` — expected); (c) key-in-article missing only Q112 |
| Print vs web text layer | byte-identical, 45,857 B each (`pdftotext -raw`) |
| P8 min font / true last baseline | 13.3 px = **9.975 pt** (≥ 9.75 pt); SVG text-node max content y **2537.12, identical to core** (footer 2624 excluded) |
| Flow ends (my registry dump) | Match KIT §4: P8-keys 2506.4/2560; TOTAL 150 (A2 60 / B1 64 / B2 26); writing model 132 chars |
| D2 junctions (5 crops viewed) | **All clean, no eaten spaces**: P1 `本周日历　Esta semana`, P1 `12月14日–12月20日　14–20 dic.`, P8 `测验与答案　Test y respuestas`, P8 `答案　Respuestas`, P3 `截稿前补填　TO-FILL` |

## 7. Visual check — all 8 cards looked at (final build-6 render)

- **P1**: badge clears the butterfly (2× zoom verified); press-time paragraph inside its box; headline, calendar, TOC, word of the week, quiz, photo + credit, footer all clean.
- **P2**: feature, notes box, AI-phones, word cards, exercises A–D all render; no overflow/overlap.
- **P3**: TO-FILL box correct (Chinese + Spanish lines); exercises A–D render; footer clean.
- **P4**: CBA calendar (7 rows + note line) renders; TO-FILL box correct; `¿Y tú?` box fits; luge photo is the core image; no overflow.
- **P5**: TO-FILL box correct; exercises A–D render; `¿Y tú?` box fits.
- **P6**: chart renders (2023–2027 bars, 2027 highlighted, values 474/438/388/343/347); caption fits; exercises A–D render.
- **P7**: A2 `Palabras` / B1 `Estructuras` / B2 `Instantánea` heads fit at 24 pt; error clinic 4 items with Spanish notes directly under each, in-column; sentence-pattern box; readers' corner letter + editor's note in-column; 8 golden sentences; VOL.9 teaser; `y 大结果` renders cleanly (F7); photo credit present.
- **P8**: test 113–150, writing section F with model answer + photo, full answers block 1–150 with Spanish notes and `— Página N —` separators; keys end well above the footer; no overflow.
- No overflow, overlap, truncation, orphans, wrong image, or footer intrusion on any page.

## 8. Notes for the coordinator (not defects)

1. Badge deviation accepted (see §1). The tables.py canonical badge template still does not account for the centered butterfly emblem — any future es (or other long-badge) edition will hit the same collision; a template-level note/fix is worth considering, but it is not this edition's defect.
2. `freeze.py diff --strict-cjk` returns rc=1 for any fan-out whose footer gains a U+3000 separator segment; the tool counts U+3000 as CJK. The adjudication (footer separator, SOP §1.1) is recorded here and matches the builder's.
3. No git operations performed; no files in the edition dir modified (only this report added). Registry dumps were run in separate processes per edition (core, then edition) — no two editions' content modules were ever loaded in one process, and no SVG was re-saved with changed bytes (hashes re-verified vs KIT §5).

## 9. Verdict

**Verdict: FINAL — 0 issues.**
