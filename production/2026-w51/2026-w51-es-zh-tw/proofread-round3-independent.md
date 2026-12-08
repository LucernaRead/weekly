# Independent proofread round 3 — 2026-w51-es-zh-tw (build 7)

Independent proofreader (did not build or fix this edition). Full SOP §8 round
from scratch on the shipped build-7 files, 2026-12-08. Edition dir:
`production/2026-w51/2026-w51-es-zh-tw`. Scratch (all logs, re-run outputs):
`goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-es-zh-tw-r3-dec08/`.
Nothing was fixed by the proofreader. The builder's round-1 report, round-2
independent report, KIT and FIX-LOG were read first and **nothing in them was
taken on trust** — every claim below was re-verified by an independent re-run
or a fresh check.

Build 7 = build 6 (Stranger Things anniversary reframe) + the Q78 stem fix
(one line, present → past progressive). Round 2 was NOT FINAL on Stranger
Things only; this round re-verifies the whole reframe plus the Q78 fix.

## §1 SHA / size verification (KIT §9 — all match)

Re-hashed on disk with `sha256sum` + `stat`:

| file | bytes | sha256 | vs KIT §9 |
|---|---|---|---|
| `La-Lucerna-VOL8-es-zh-tw.pdf` (print) | 679,072 | `3262252ff52464b4c3d0a01bae810841e53b1ceecf0524ef9e2bd8959eda9271` | match |
| `La-Lucerna-VOL8-es-zh-tw-web.pdf` (web) | 760,911 | `7b559bde0f333cc774979be9514a16f31722c97eafe6229244686013eacf6fbb` | match |
| `2026-w51-es-zh-tw.text.md` | 51,085 / 1,383 lines | `283a51368149e7363645937dd3be165f8fd15a1e062e6dcf1c34ba873b48ad6a` | match |
| `ABSTRACT.txt` | 266 | `cc68e72464aca56334312dcbc01bae8ff4f17a3ccedc8b56a5b066587c1ade03` | match |

SVG hashes, all 8 re-hashed — identical to KIT §9 (p1 `72640062…`,
p2 `249769d3…`, p3 `84635bfa…`, p4 `cb707e19…`, p5 `d1f02526…`,
p6 `740119c8…`, p7 `9aaf5474…`, p8 `da9ee0c1…`).

Build-6 comparison (from `build6-svg.sha256` in the fix scratch): p1–p4, p6,
p7, p8 hashes are **identical** to build 6; only p5 differs
(build 6 `1f24ee3f…` → build 7 `d1f02526…`). p8 is byte-identical to build 6,
as KIT claims. text.md diff vs build 6 (`text-build6.md`): **exactly 1 line**
— the Q78 stem, text.md:679.

## §2 The seven-item Stranger Things reframe — verified in source + text.md + registry + cards + both PDF text layers

Weekdays re-checked with `date -d` (Europe/Madrid): 2025-11-26 Wednesday,
2025-12-25 Thursday, 2025-12-31 Wednesday; 2026-12-25 Friday, 2026-12-31
Thursday, 2026-12-17 Thursday. All match the reframe.

| # | item | evidence |
|---|---|---|
| 1 | Article, text.md:603 | "hace un año, el jueves 25 de diciembre de 2025, llegó a Netflix el volumen 2 de la temporada final de «Stranger Things»: tres episodios —«Shock Jock», «Escape from Camazotz» y «The Bridge»—. El volumen 1 se había estrenado el 26 de noviembre, con cuatro episodios, y llegó a colapsar temporalmente la plataforma. El capítulo final, el miércoles 31 de diciembre, también en cines en Estados Unidos. La pregunta de la semana: ¿qué pasó con Once y con Vecna?" — identical in content56.py:24, in `svg/p5-juventud.svg`, on the rendered P5 card, and in both PDF text layers (per-page pdftotext: "se había estrenado", "miércoles 31 de diciembre", "¿qué pasó con Once y con Vecna?" all present). |
| 2 | Fact box, text.md:613 | "25 — de diciembre, jueves: «Stranger Things», volumen 2, hace un año（12月25日週四：《怪奇物語》第二卷，一年前）" — in content56.py, p5 SVG, P5 card, and both PDF text layers (per-page: "25 — de diciembre, jueves" + "12月25日週四" present). |
| 3 | shb, text.md:623 | "el viernes 25 vuelve «Stranger Things», un año después" — 2026-12-25 IS a Friday (rewatch framing). In content56.py:39, p5 SVG, P5 card, both PDF text layers. |
| 4 | etvous, text.md:631 | "¿Vuelves a ver «Stranger Things» el 25 o esperas al final?" + gloss "《怪奇物語》你25號重看，還是等大結局？" — in content56.py:51, p5 SVG, P5 card, both PDF text layers ("Vuelves a ver" present). |
| 5 | Q68 stem + note, text.md:649 / :1219 | Stem "El volumen 2 de «Stranger Things» se estrenó el... A. 26 de noviembre · B. 25 de diciembre · C. 31 de diciembre"; key B UNCHANGED (my registry dump: `{'n': 68, 'key': 'B', 'note': '《怪奇物語》第二卷2025年12月25日首播'}`); note "《怪奇物語》第二卷2025年12月25日首播" prints on P8 (card + PDF text layer). |
| 6 | Q69 note, text.md:1221 | "69. [B1] 單選 — C (大結局2025年12月31日週三，也在美國電影院上映)" — finale was WEDNESDAY (`date -d 2025-12-31` = Wednesday). Prints on P8 (card + PDF text layer). Dec 25/31 weekday sweep of ALL Traditional notes: the only weekday-tagged Dec 25/31 notes are :613 (週四, 2025 ✓) and :1221 (週三, 2025 ✓). Other Dec 25/31 mentions carry no weekday: :215 (Plaza Mayor 11月27日–12月31日), :937 (quote-3 gloss), :1105 (note 11), :1219 (2025年12月25日首播), :1323 (Q120 note "12月25日回歸"). Q81 note "第一卷11月26日上線" carries no weekday (2025-11-26 was Wednesday; nothing in the edition claims otherwise). |
| 7 | Q78 stem + key, text.md:679 / :1239 | Stem "Todos estaban ___ el capítulo final. (esperar)" — past progressive; key "esperando" UNCHANGED (registry: `{'n': 78, 'key': 'esperando', 'note': 'esperar → esperando'}`); gloss states no upcoming finale. Prints on P5 card ("Todos estaban ___ el capítulo final. (esperar)") and P8 ("78. esperando — esperar → esperando", card + PDF text layer). Section-C grammar point still works (estar + gerund, now in the imperfect). |

UNCHANGED items verified: Q69 options/key C (stem text.md:651, key text.md:1221);
Q76 gerund "viendo" (text.md:1235); D V/F Vol 1 "El volumen 1 se estrenó el 26
de noviembre. ¿Verdadero o falso?" Verdadero (stem text.md:687, key
text.md:1245); P8 Q120 key B "vuelve" (stem text.md:987, key text.md:1323
"《怪奇物語》12月25日回歸" — consistent with the rewatch framing: returns
Dec 25, 2026 as a rewatch); Q74 "El ___ final es el 31 de diciembre." key
"capítulo" (text.md:667, :1231).

Old strings, 0× in text.md, content56.py, p5 SVG, p8 SVG, and both PDF text
layers (flat, whitespace-insensitive search): "el viernes 25 de diciembre
llega", "el jueves 31 de diciembre, también", "Todos están ___ el capítulo
final", "llega a Netflix el volumen 2", "el viernes 25 llega «Stranger
Things»".

Note on method: `pdftotext -layout` interleaves the two columns, so a flat
search on the -layout output misses phrases that span the column break
("se había estrenado", "miércoles 31 de diciembre", "el viernes 25 vuelve"
all read 0 there). Per-page extraction without `-layout` confirms all of
them present in both PDFs — the -layout zeros are a pdftotext artifact, not
missing text.

## §3 Gates re-run by the proofreader (all from scratch copies / on the shipped outputs)

No edition-local `checks.py` exists and no `tools/checks.py` was invoked —
**no checks.py PASS is claimed**. Tools actually run (logs in scratch):

| check | tool / script | result |
|---|---|---|
| run.py (scratch copy `r3-build/`, edition .py + assets only) | edition `run.py` via `tools/venv/bin/python` | exit 0, TOTAL 150, 0 FLOW OVERFLOW / HEAD TOO WIDE; by page 10/18/18/18/18/18/12/38; A2 48 / B1 74 / B2 28; MODELO 99 words; types 完成句子 47 / 單選 52 / 詞語配對 16 / 造句 7 / 句型轉換 6 / 判斷對錯 4 / 克漏字單選 13 / 翻譯 4 / 寫作 1. Regenerated SVG hashes byte-identical to shipped (all 8). |
| registry dump (my own run) | `dump_reg_r3.py` (dump_reg.py repointed to my scratch) | 150 entries, **JSON-equal to the builder's build-7 registry**. Q68 key B, Q69 key C, Q78 key "esperando" (§2). |
| freeze baseline | `tools/freeze.py baseline` (core-es) | **8/8 byte-identical**; core SVGs unchanged by the run |
| freeze diff + adjudication | `tools/freeze.py diff` (core vs edition) + `adjudicate_freeze6.py` (re-run from my scratch, repointed at my diff) + my own independent s2t/re-wrap scripts | adjudication PASS (see §7) |
| p8 extract | `tools/p8.py extract` | **150/150** noted |
| p8 compare | `tools/p8.py compare` | **CLEAN**, keydiff=[137, 138] (expected: A2 翻譯 keys in TC) |
| occlusion audit | `tools/occlusion_audit.py` selftest + `--core core-es` | selftest OK (all 6 classes fire); **0 flags**, core 0, NEW vs core 0 |
| boxtitle | `tools/boxtitle_check.py` | **0 DEFECT, 2 OBSERVE** (P2 +112.0 px, P5 +17.7 px — inherited, identical to core) |
| spill sweep | `tools/spill_sweep.py` | **0 SPILL**, 101 OBSERVE (30 boxes) |
| style check, shipped print + web PDFs | `tools/style_check.py <pdf> <svg-dir>` | rc=0 both; P8 min font **10.12 pt** (floor 9.75 pt); badges 138, no mismatches; CJK 496 chars |
| edge scan, shipped print PDF | `tools/pdf_edge_scan.py <edition-dir>` | **8 pages, 0 TOUCH, 0 NEAR** |
| D2 junction scan, rendered cards | builder `measure_junctions.py` (re-run) | **141 junctions, 0 at ≤1 px** (min gap 4 px) |
| three-way key check | builder `three_way_check6.py` re-run against **my own regenerated registry** (`registry-r3.json`) | (a) registry vs core 147/150 — diffs only 137, 138 (TC 翻譯 keys) + 150 (explanation label); (b) printed keys 150/150, registry vs printed 150/150; Q150 prints "✓ 範文見本頁 H 區（99詞）"; (c) key-in-article 150 checked, 0 missing |
| text layers | `pdftotext -layout` on both shipped PDFs | byte-identical, 111,465 B each |

## §4 P8 last baseline — MEASURED from PDF span origins (shipped print PDF)

Re-ran builder `measure_p8_baseline.py` on the shipped print PDF (span
origins, never the flow cursor):

- Separator "— 第 8 頁 —" origin **1900.17 pt = SVG y 2533.56**;
  footer hline SVG y 2596 → **62.4 px clear**.
- Last answer baseline (Q74 note "大結局") **SVG y 2538.04** → **58.0 px
  clear** of the footer hline.
- Footer text SVG y 2624. Flow cursor 2471 is not the last baseline —
  measured values govern. Identical to builds 5 and 6 (KIT §7).

## §5 P8 separator check

- In the P8 SVG (runs concatenated per baseline): all 8 separators present
  in the spaced reader-language form **"— 第 1 頁 —" … "— 第 8 頁 —"**.
- In **both** PDF text layers: all 8 separators present (pdftotext renders
  them unspaced, "—第1頁—" … "—第8頁—" — a pdftotext spacing artifact, not
  a defect).
- **"PÁGINA" (uppercase) count: 0** in text.md, in all 8 SVGs (checked via
  the Latin-word multiset diff, §7), and in both PDF text layers.
- **"第8頁" ×7 in text.md — legitimate:** 6× "答案見第8頁" (text.md:183 P1
  quiz line; :279, :391, :525, :637, :775 in the P2–P6 exercise headers)
  + 1× text.md:969 "第8頁 La gran prueba de la semana + todas las
  respuestas" (P8 section header). Same pattern for the other pages.

## §6 The three corrected notes — verified (exact strings, printed + in text.md)

- Note 14, text.md:1111 — "14. [A2] 完成句子 — 7 (西班牙廣場 Navideña
  開到1月7日)". Printed in the P8 key (card-viewed): "14. 7 — 西班牙廣場
  Navideña 開到1月7日". Correct: La Navideña is at the **Plaza de España**
  (fresh-checked round 2: 21 Nov 2026–7 Jan 2027, 600 m² ice rink), not the
  Plaza Mayor.
- Note 45, text.md:1173 — "45. [B1] 造句 — Granada será Capital Europea
  de la Cultura en 2031. (主語 + 繫動詞 + 表語 + 時間)". Printed
  (card-viewed). Grammatically right: "será" is copular and takes no
  direct object; "Capital Europea de la Cultura" is the predicative
  complement (表語), "en 2031" a time adverbial.
- Note 135, text.md:1353 — "135. [B1] 造句 — El sábado es la gala de
  los Forqué. (時間狀語 + 繫動詞 + 主語)". Printed (card-viewed).
  Grammatically right: "es" is copular, no direct object; "El sábado"
  is a time adverbial; "la gala de los Forqué" is the subject.
- Copular-error sweep: the only sentence-formation notes using a
  subject/verb/object analysis are Q43, Q44, Q45, Q135. Q43
  ("Las nominaciones se anuncian el martes 15. (主語 + 動詞 + 時間)",
  text.md:1169) and Q44 ("«Dune: Parte tres» llega el viernes 18.
  (主語 + 動詞 + 時間)", text.md:1171) are correct — passive-se and
  intransitive verbs, no object claimed. **"賓語" (direct object) occurs
  0× anywhere in the edition's notes.** No other instance of the error
  class exists.

## §7 Traditional-Chinese usage — s2t test (not t2s)

- Re-ran `adjudicate_freeze.py`: (a) s2t identity over all 41,033 edition
  SVG chars — **0 Simplified leaks**; the 10 s2t-changed chars are the
  Taiwan-allowlist forms 布×8 (all in 公布), 托×1 (聖托馬斯), 里×1
  (里亞索). (b) Latin-word multiset diff core vs edition: exactly the 29
  expected words (7 furniture/proper-name + 20 reframe words + están
  (2, 1) / estaban (0, 1), each matching the build-6/7 edits). (c) 29
  added + 23 removed strings, all re-wrap fragments.
- My own independent checks: s2t over SVGs (41,033 chars), text.md
  (43,364 chars) and ABSTRACT.txt — **0 leaks in all three**; allowlist
  counts identical (布 8 / 托 1 / 里 1). Re-wrap check: every added string
  present (whitespace-stripped) in the edition full text and every removed
  string present in the core full text — **0 missing on either side**.
- t2s was **not** used as a test (genuine Traditional text differs from
  Simplified under t2s by design).

## §8 Full text read (text.md, 1,383 lines, end to end)

- All 150 keys checked against their stems/articles as read; every key
  matches its stem and the article facts it cites. Registry-vs-printed
  150/150 and key-in-article 150/150 re-verified mechanically (§3).
  Matching items spot-checked in full: Q25–28 (belén c / caseta a /
  tió d / alumbrado b), Q34–37 (nominación d / gala c / largometraje a /
  cartelera b), Q52–55 (jornada b / fase liga d / eliminatoria a /
  pleno c), Q141–144 (investidura c / escaño a / mayoría b / gestora d).
- Weekdays: systematic sweep of all 126 weekday+date mentions, deduped to
  14 unique weekday+date+month triples, each checked with `date -d`
  (Europe/Madrid). One apparent mismatch in my own script's output
  ("miércoles 31 de diciembre, 2026") was the script's context window
  assigning 2026 to the Stranger Things finale line, whose "2025" sits
  200 chars earlier in the same paragraph; direct grep confirms "el
  miércoles 31 de diciembre" occurs only in that 2025 paragraph
  (text.md:603, content56.py:24), and 2025-12-31 IS a Wednesday. **All
  weekday pairs in the edition are correct.** Other verified pairs:
  2026-12-14 Mon, 15 Tue, 16 Wed, 17 Thu, 18 Fri, 19 Sat, 20 Sun,
  21 Mon, 22 Tue, 23 Wed, 25 Fri, 31 Thu; 2027-01-15 Fri, 01-20 Wed,
  01-26 Tue, 01-28 Thu, 01-30 Sat, 02-06 Sat.
- Arithmetic re-checked: 176 + 174 = 350; Nov 29 → Dec 23 = 24 days;
  Nov 29 → Jan 15–20 = 47–52 days; escrutinio Dec 4–7 = 4 days;
  2,870 − 98 = 2,772 (2025 total); 205 series × 100,000 numbers;
  400,000 / 125,000 / 50,000 / 20 prize ladder — all consistent.
- Model text counted independently by whitespace split: **99 words** ✓.
- Golden sentences 8/8: verbatim Spanish against P1–P6 articles, each
  with a single (Página N) gloss line, no doubled page refs. (P7 quote-3
  gloss correctly says 馬約爾廣場市集 — the Plaza Mayor market — and was
  not touched by the Q14 fix.)
- TO-FILL: **19 markers** verbatim, unfilled, same set as core (RAE director;
  Goya nominations Tue 15 Dec 11:00; Forqué winners Sat 19 Dec; J16 +
  Champions J6 results + Copa-table footer; P6 result box 10 places;
  pensions figure Tue 15 Dec). Winner consistency PP/Feijóo per core KIT §6.
- No Simplified leakage in the reading (see §7); Taiwan forms used
  throughout (週報, 頁, 裡, 樂透/彩券, 馬德里, 巴塞隆納, 塞維亞, 維戈,
  畢爾包, 格拉納達, 潘普洛納, 貝尼多姆, 哥雅獎, 福爾奎獎, 怪奇物語,
  復仇者聯盟：末日崛起, 沙丘：第三部, 通膨, 國王盃, 歐冠, 準決賽).

## §9 Fresh fact checks (web sources, 2026-12-08)

Re-fetched fresh this round (not the builder's or core's citations):

| item | edition claim | fresh check |
|---|---|---|
| **Stranger Things 5** | Vol 2 "hace un año, el jueves 25 de diciembre de 2025"; finale "el miércoles 31 de diciembre" (text.md:603) | **Confirmed.** Tom's Guide, TV Guide, Bleeding Cool, CinemaBlend, Rolling Stone India, TV Insider: Vol 1 Nov 26, 2025 (Wed, 4 episodes); Vol 2 Dec 25, 2025 (Thu, episodes 5–7: «Shock Jock», «Escape from Camazotz», «The Bridge»); finale Dec 31, 2025 (Wed), 500+ US/Canada theatrical screenings. The 2026 weekdays in the reframe (Dec 25 Friday = rewatch line) are correct for 2026. |
| «Puedes verlo todo» | "El 25 de diciembre llega «Puedes verlo todo»" (text.md:357) | **Confirmed.** eldiariodemadrid.es, encadenados.org, cinemagavia.es, guiamadrid.app: Nathan Fielder & Lance Oppenheim documentary on Elizabeth Holmes, Spain release Dec 25, 2026 (Avalon), after a Nov 26 pre-screening in 100+ cinemas. |
| UCL after J5 | "el Real Madrid es el único equipo con pleno de victorias: 15 puntos, primero. El Barcelona va cuarto, con 12 puntos" (text.md, P4) | **Confirmed.** football-central.com, footmundo.co.uk, allsportdaily.com, africasoccer.com, onlinesportson.net: after matchday 5, Real Madrid 15 pts (only perfect record, 1st), PSG 13, Como/Barça/Liverpool/Betis 12, Barça 4th on goal difference (+11). |

The remaining fact items (La Navideña, Plaza Mayor, El Gordo, Goya/Forqué,
films, Benidorm Fest, UCL J6, Copa R32, LaLiga J17, Granada 2031, Fira de
Santa Llúcia, Spain tourists, words of the year) were fresh-checked in
round 2 on 2026-12-08 and are unchanged since build 5 — I re-read each
claim against its article and stem during the full read (§8) and found no
discrepancy; I did not re-fetch them this round.

## §10 Card viewing (all 8 rendered cards, in full)

P1 portada, P2 vida, P3 cultura, P4 deporte, P5 juventud, P6 afondo,
P7 lengua, P8 ejercicios — all viewed end to end from the shipped build-7
cards. No overlap, no spill, no clipped text, no missing glyphs, no
footer intrusion on any page. Footers and page lines correct on all 8
("第{n}頁／共8頁"). Targeted observations:

- P1: masthead/kicker/headline clean; BREVES box holds "…el Maratón, bajo
  la lluvia." inside; QUIZ RELÁMPAGO clean; dangling "。" after the P1
  «décimo» gloss wrap is cosmetic, inherited.
- P2: «LA NAVIDAD EN LAS CALLES» title overhangs into empty space
  (inherited, boxtitle OBSERVE); exercises 11–28 clean; «¿Y TÚ?» gloss
  present.
- P3: gloss box clean (one dangling "。" wrap, inherited cosmetic);
  TO-FILL boxes (Goya nominations, Forqué winners) verbatim; exercises
  29–46 clean.
- P4: Copa table clean; TO-FILL result boxes verbatim; exercises 47–64
  clean; D-instruction wrap leaves a lone "。" — cosmetic, inherited.
- P5: the reframe prints cleanly in full — article "hace un año, el jueves
  25 de diciembre de 2025, llegó…" through "…¿qué pasó con Once y con
  Vecna?", fact box "25 — de diciembre, jueves: … hace un año（12月25日
  週四…一年前）" (closing ")" wraps to its own line, cosmetic),
  BENIDORM O SERIES "el viernes 25 vuelve «Stranger Things», un año
  después.", etvous "¿Vuelves a ver «Stranger Things» el 25…?" + gloss
  "你25號重看，還是等大結局？", Q68 "se estrenó el...", Q74, Q76, Q78
  "Todos estaban ___ el capítulo final. (esperar)", Q81; microphone
  illustration + boxes clean; word-box list wraps "capítulo" onto the
  next column (inherited core layout); exercises 65–82 clean.
- P6: result box + 350-seat chart + timeline chart clean; TO-FILL
  (10 places) verbatim; exercises 83–100 clean.
- P7: three language columns + ERRORES TÍPICOS box clean; the P7 clinic
  note reads "應該說 «entre el 15 y el 20»。"; golden sentences 8/8 with
  single gloss lines; letter + model text clean.
- P8: sections A–H all present; answer key 1–150 complete, separators
  "— 第 N 頁 —" visible; Q14 "西班牙廣場 Navideña 開到1月7日",
  Q45 "主語 + 繫動詞 + 表語 + 時間", Q135 "時間狀語 + 繫動詞 + 主語",
  Q68 "《怪奇物語》第二卷2025年12月25日首播", Q69 "大結局2025年12月31日
  週三", Q78 "esperando", Q120 B "《怪奇物語》12月25日回歸", Q150
  "✓ 範文見本頁 H 區（99詞）" — all read correctly in print.
  Geometry gates agree with the viewing (occlusion 0, boxtitle 0 DEFECT,
  spill 0, edge 0/0, junctions 0 at ≤1 px).

## §11 Observations (non-blocking; not issues)

- O1. The `.text.md` export header (week slug, "production source
  manuscript", build source file names, "## Page P1" headings) is the
  shared `export_text_fanout.py` template, byte-identical in every sibling
  and already in all published W51 editions. Per the settled coordinator
  adjudication it is a systemic template observation, **not** a defect for
  this single edition. Noted here only; it does not affect the verdict.
- O2. Cosmetic dangling "。" / ")" wraps inherited from the core layout (a
  lone "。" on its own line): P1 «décimo» gloss, P3 gloss box, P4 section-D
  instruction, P5 word-box list ("capítulo" wraps to the next column),
  fact-box gloss closing ")", and P7 A2/B1 glosses. Cosmetic only; meaning
  intact.
- O3. Boxtitle 2 OBSERVEs (P2 +112.0 px, P5 +17.7 px) are inherited from
  the core at identical values; overhang is into empty column space,
  confirmed visually.
- O4. Render-driver log cosmetic bug (its `ls` lines name
  `La-Lucerna-VOL8-es-ko.pdf` — sed repointing missed two filenames);
  the edition PDFs were written with the correct es-zh-tw names. No
  effect on artifacts.
- O5. P7 «BENIDORM O SERIES» / «UNA SEMANA, CINCO CITAS» boxes have no
  gloss in the core either; no gloss added. P7 quote-6 gloss is a
  one-line condensation, as in es-ko.

## §12 Handoff summary

- **SHAs verified: all match.** Print 679,072 B `3262252f…`, web 760,911 B
  `7b559bde…`, text 51,085 B / 1,383 lines `283a5136…`, ABSTRACT 266 B
  `cc68e724…`; all 8 SVG hashes match KIT §9. Only p5 changed vs build 6
  (p8 byte-identical); text.md diff vs build 6 = exactly the Q78 stem line.
- **Reframe verified end to end** (source + text.md + registry + cards +
  both PDF text layers): all seven items present and correct; old strings
  0× everywhere; Q68 key B / Q69 key C / Q78 key "esperando" unchanged;
  Q69 options, Q76 "viendo", D V/F Vol 1 Verdadero, P8 Q120 key B
  "vuelve" unchanged; Dec 25/31 weekday sweep clean (2025-12-25 Thu,
  2025-12-31 Wed, 2026-12-25 Fri).
- **Gates (all re-run by me):** run.py TOTAL 150 (A2 48 / B1 74 / B2 28,
  MODELO 99 words, 0 overflow; regenerated SVGs byte-identical to shipped);
  registry JSON-equal to builder's build-7 registry; freeze baseline 8/8 +
  adjudicated PASS; p8 extract 150/150, compare CLEAN, keydiff=[137, 138];
  occlusion 0; boxtitle 0 DEFECT / 2 OBSERVE (inherited); spill 0; style
  rc=0 both PDFs (P8 min 10.12 pt, badges 138); edge scan 0 TOUCH / 0 NEAR;
  D2 junctions 141, 0 at ≤1 px; three-way all green (147/150 registry vs
  core with only the expected 137/138/150 diffs; printed 150/150;
  key-in-article 150/150). No edition-local checks.py exists; none claimed.
- **P8 baseline measured from PDF span origins:** separator "— 第 8 頁 —"
  origin 1900.17 pt = SVG y 2533.56, **62.4 px clear** of the footer hline
  (SVG y 2596); last answer baseline (Q74 "大結局") SVG y 2538.04,
  **58.0 px clear**.
- **Three corrected notes verified** (text.md + printed P8): note 14
  "西班牙廣場 Navideña 開到1月7日" (text.md:1111); note 45
  "(主語 + 繫動詞 + 表語 + 時間)" (text.md:1173); note 135
  "(時間狀語 + 繫動詞 + 主語)" (text.md:1353). All grammatically right;
  copular-error sweep finds no other instance ("賓語" 0×).
- **P8 separator check:** all 8 "— 第 N 頁 —" separators present in the
  P8 SVG and in both PDF text layers; "PÁGINA" 0× everywhere. "第8頁" ×7
  in text.md = 6× "答案見第8頁" cross-references + 1× P8 section header
  (text.md:969) — legitimate, not a separator defect.
- **s2t Traditional-usage check:** 0 Simplified leaks across SVGs
  (41,033 chars), text.md and ABSTRACT; only the 10 Taiwan-allowlist
  chars (布×8, 托×1, 里×1). All freeze-diff fragments verified present in
  the respective full texts (0 missing).
- **Full read:** all 150 keys checked against stems/articles; weekdays all
  correct (see §8 for the one script artifact, resolved); arithmetic
  consistent; model text 99 words; golden sentences 8/8; TO-FILL 19.
- **Fresh fact checks this round:** Stranger Things dates (Vol 1 Nov 26,
  2025 Wed; Vol 2 Dec 25, 2025 Thu; finale Dec 31, 2025 Wed, theatrical),
  «Puedes verlo todo» Spain release Dec 25, 2026, UCL table after J5
  (Real Madrid 15 pts 1st, Barça 12 pts 4th) — all confirmed.
- **Issues: 0.**

**Verdict: FINAL — 0 issues.**
