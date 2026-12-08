# Independent proofread round 2 — 2026-w51-es-zh-tw (build 5)

Independent proofreader (did not build this edition). Full SOP §8 round from
scratch on the shipped build-5 files, 2026-12-08. Edition dir:
`production/2026-w51/2026-w51-es-zh-tw`. Scratch (all logs, re-run outputs,
crops):
`goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-es-zh-tw-r2-dec08/`.
Nothing was fixed by the proofreader. The builder's round-1 report and KIT
were read first and **nothing in them was taken on trust** — every claim below
was re-verified by an independent re-run or a fresh check.

## §1 Issue

### Issue 1 — P5 «Stranger Things» season 5 is presented as arriving in December 2026; it aired in 2025 (core-inherited, core-es content56.py)

The P5 item treats the season-5 release as a coming attraction of this
Dec 14–20, 2026 issue, with 2026 weekdays. In reality the final season
aired a year earlier: Volume 1 premiered **Wednesday, November 26, 2025**;
Volume 2 arrived **Thursday, December 25, 2025**; the finale aired
**Wednesday, December 31, 2025**, with limited theatrical screenings in the
US/Canada (Netflix Tudum schedule; corroborated by Tom's Guide, TV Guide,
Bleeding Cool, CinemaBlend, Rolling Stone India, cstonline.tv). The
edition's weekdays — "el viernes 25" and "el jueves 31" — match **2026**
(`date -d`, Europe/Madrid: 2026-12-25 Friday, 2026-12-31 Thursday), not the
real 2025 dates (2025-12-25 Thursday, 2025-12-31 Wednesday). The episode
titles are the real Vol 2 titles («Shock Jock», «Escape from Camazotz»,
«The Bridge», episodes 5–7) and Vol 1 did have four episodes and did
briefly crash the platform — the facts are right, the **year is wrong**:
by December 2026 the whole season has been out for a year, so the item
cannot run as "llega / se estrenó / ¿Ves … el 25 o esperas al final?".

Evidence — every touchpoint in the shipped `2026-w51-es-zh-tw.text.md`:

- Article, text.md:603 — "Y en casa, en el sofá: el viernes 25 de diciembre
  llega a Netflix el volumen 2 de la temporada final de «Stranger Things»:
  tres episodios —«Shock Jock», «Escape from Camazotz» y «The Bridge»—.
  El volumen 1 se estrenó el 26 de noviembre, con cuatro episodios, y llegó
  a colapsar temporalmente la plataforma. El capítulo final, el jueves 31
  de diciembre, también en cines en Estados Unidos." (Also present verbatim
  in the shipped `svg/p5-juventud.svg` and on the rendered P5 card.)
- Fact box, text.md:613 — "25 — de diciembre, viernes: «Stranger Things»,
  volumen 2（12月25日週五：《怪奇物語》第二卷）".
- BENIDORM O SERIES box, text.md:623 — "el viernes 25 llega
  «Stranger Things»."
- ¿Y TÚ?, text.md:631, text.md:633 — "¿Ves «Stranger Things» el 25 o
  esperas al final?" / "《怪奇物語》你是25號就看，還是等大結局？"
- Stems: text.md:649 (Q68, "El volumen 2 de «Stranger Things» llega el..."),
  text.md:651 (Q69, "El capítulo final es el..."), text.md:667 (Q74,
  "El ___ final es el 31 de diciembre."), text.md:675 (Q76, "El 25
  estaremos ___ «Stranger Things»."), text.md:679 (Q78, "Todos están ___
  el capítulo final."), text.md:687 (Q81, "El volumen 1 se estrenó el 26
  de noviembre. ¿Verdadero o falso?"), text.md:987 (Q120, "«Stranger
  Things» ___ el 25 de diciembre.").
- Keys: text.md:1219 (Q68 B), text.md:1221 (Q69 C, "大結局12月31日週四，
  也在美國電影院上映"), text.md:1231 (Q74 capítulo), text.md:1235 (Q76
  viendo), text.md:1239 (Q78 esperando), text.md:1245 (Q81 Verdadero,
  "第一卷11月26日上線，曾導致平臺短暫崩潰"), text.md:1323 (Q120 B).
  All six-plus-one keys print identically in `svg/p8-ejercicios.svg`
  (verified by the p8 extract + three-way re-runs, §4).
- Q74 is an additional affected key beyond the coordinator's list
  (Q68/Q69/Q76/Q78/Q81/Q120): its stem keys the finale to "el 31 de
  diciembre" and its key is "capítulo" (capítulo final).

No fix applied here (verification + verdict only, per brief). The fix is a
follow-up task; the one-year-anniversary reframe pattern is being
established on es-pt build 10.

## §2 SHA / size verification (KIT §9 — all match)

Re-hashed on disk with `sha256sum` + `stat`:

| file | bytes | sha256 | vs KIT §9 |
|---|---|---|---|
| `La-Lucerna-VOL8-es-zh-tw.pdf` (print) | 678,013 | `bc0a03a5b586d3f6c7a144fbb0be606aa35a150cc92828f2e891eee26d891634` | match |
| `La-Lucerna-VOL8-es-zh-tw-web.pdf` (web) | 760,062 | `f76d8ac7d4cedd2bca79b4913b19ae31ed1afd06df506bcc4ca61faaa96973f1` | match |
| `2026-w51-es-zh-tw.text.md` | 50,980 / 1,383 lines | `1d0451f47fd4874990ee7fe672ebb9daaf1c3ce1dcf33bb185d1dab2be8ef0c0` | match |
| `ABSTRACT.txt` | 266 | `cc68e72464aca56334312dcbc01bae8ff4f17a3ccedc8b56a5b066587c1ade03` | match |

SVG hashes, all 8 re-hashed — identical to KIT §9 (p1 `72640062…`,
p2 `249769d3…`, p3 `84635bfa…`, p4 `cb707e19…`, p5 `30b20b4c…`,
p6 `740119c8…`, p7 `9aaf5474…`, p8 `e67c21a7…`). ABSTRACT.txt content is
byte-identical to the Traditional-Chinese line in KIT §10 (single line,
0 ASCII double quotes).

## §3 Gates re-run by the proofreader (all from scratch copies / on the shipped outputs)

No edition-local `checks.py` exists and no `tools/checks.py` was invoked —
**no checks.py PASS is claimed**. Tools actually run (logs in scratch):

| check | tool / script | result |
|---|---|---|
| run.py (scratch copy, OUT repointed by the copy) | edition `run.py` via `tools/venv/bin/python` | exit 0, TOTAL 150, 0 FLOW OVERFLOW / HEAD TOO WIDE; by page 10/18/18/18/18/18/12/38; A2 48 / B1 74 / B2 28; MODELO 99 words; types 完成句子 47 / 單選 52 / 詞語配對 16 / 造句 7 / 句型轉換 6 / 判斷對錯 4 / 克漏字單選 13 / 翻譯 4 / 寫作 1. Re-run SVG hashes byte-identical to shipped. |
| freeze baseline | `tools/freeze.py baseline` (core-es) | **8/8 byte-identical**; core SVGs unchanged by the run |
| freeze diff + adjudication | `tools/freeze.py diff` + builder `adjudicate_freeze.py` (re-run) + my own independent s2t/re-wrap scripts | adjudication PASS (see §7) |
| p8 extract | `tools/p8.py extract` | **150/150** noted |
| p8 compare | `tools/p8.py compare` | **CLEAN**, keydiff=[137, 138] (expected: A2 翻譯 keys in TC) |
| occlusion audit | `tools/occlusion_audit.py` selftest + `--core core-es` | selftest OK (all 6 classes fire); **0 flags**, core 0, NEW vs core 0 |
| boxtitle | `tools/boxtitle_check.py` | **0 DEFECT, 2 OBSERVE** (P2 +112.0 px, P5 +17.7 px — inherited, identical to core) |
| spill sweep | `tools/spill_sweep.py` | **0 SPILL**, 101 OBSERVE (30 boxes) |
| style check, shipped print + web PDFs | `tools/style_check.py <pdf> <svg-dir>` | rc=0 both; P8 min font **10.12 pt** (floor 9.75 pt); badges 138, no mismatches; CJK 496 chars |
| edge scan, shipped print PDF | `tools/pdf_edge_scan.py <edition-dir>` | **8 pages, 0 TOUCH, 0 NEAR** |
| D2 junction scan, rendered cards | builder `measure_junctions.py` (re-run) | **141 junctions, 0 at ≤1 px** (min gap 4 px) |
| three-way key check | builder `three_way_check.py` re-run against **my own regenerated registry** (dumped from my run.py re-run; JSON-equal to builder's registry) | (a) registry vs core 147/150 — diffs only 137, 138 (TC 翻譯 keys) + 150 (explanation label); (b) printed keys 150/150, registry vs printed 150/150; Q150 prints "✓ 範文見本頁 H 區（99詞）"; (c) key-in-article 150 checked, 0 missing |
| text layers | `pdftotext -layout` on both shipped PDFs | byte-identical, 111,127 B each |

## §4 P8 last baseline — MEASURED from PDF span origins (shipped print PDF)

Re-ran builder `measure_p8_baseline.py` on the shipped print PDF (span
origins, never the flow cursor):

- Separator "— 第 8 頁 —" origin **1900.17 pt = SVG y 2533.56**;
  footer hline SVG y 2596 → **62.4 px clear**.
- Last answer baseline (Q74 note "大結局") **SVG y 2538.04** → **58.0 px
  clear** of the footer hline.
- Footer text SVG y 2624. Flow cursor 2471 is not the last baseline —
  measured values govern. Matches the KIT §8 figures.

## §5 P8 separator check (coordinator CHECK ITEM — resolved)

- In the P8 SVG (runs concatenated per baseline): all 8 separators present
  in the spaced reader-language form **"— 第 1 頁 —" … "— 第 8 頁 —"**
  (baselines SVG y 1342.0, 1579.3, 1610.6, 1642.3, 1670.8, 2145.4, 2237.0,
  2533.6).
- In **both** PDF text layers (byte-identical): all 8 separators present
  (pdftotext renders them unspaced, "—第1頁—" … "—第8頁—" — a pdftotext
  spacing artifact, not a defect).
- **"PÁGINA" (uppercase) count: 0** in all 8 SVGs, in text.md, and in both
  PDF text layers. No "PÁGINA" separator remains anywhere. (The
  mixed-case "(Página N)" in the P7 golden-sentence glosses and the P1
  BREVES "(Página 3)" are page cross-references inherited from the core,
  not separators.)
- **"第8頁" ×7 in text.md explained — legitimate cross-references, not a
  separator defect:** 6× "答案見第8頁" (text.md:183 P1 quiz line;
  :279, :391, :525, :637, :775 in the P2–P6 exercise headers) + 1×
  text.md:969 "第8頁 La gran prueba de la semana + todas las respuestas"
  (P8 section header). Same pattern for the other pages: "第2/3/4/5頁" 2×
  each = "EJERCICIOS 第N頁練習" + "讀第N頁文章"; "第6頁" 1× only
  (text.md:773) because P6 has no "讀第6頁文章" comprehension line (its
  section A reads the charts). The P8 separators themselves use the spaced
  "— 第 N 頁 —" form and are **not** in text.md as separator lines (the
  export uses its own "## Page P8" / "RESPUESTAS" headings) — that is
  why no spaced "第 N 頁" form occurs in text.md.

## §6 The three corrected notes — verified (exact strings, printed + in text.md)

- Note 14, text.md:1111 — "14. [A2] 完成句子 — 7 (西班牙廣場 Navideña
  開到1月7日)". Printed in the P8 key (crop-verified): "14. 7 —
  西班牙廣場 Navideña 開到1月7日". Correct: La Navideña is at the
  **Plaza de España** (fresh-checked §9: 21 Nov 2026–7 Jan 2027, 600 m²
  ice rink), not the Plaza Mayor.
- Note 45, text.md:1173 — "45. [B1] 造句 — Granada será Capital Europea
  de la Cultura en 2031. (主語 + 繫動詞 + 表語 + 時間)". Printed
  (crop-verified). Grammatically right: "será" is copular and takes no
  direct object; "Capital Europea de la Cultura" is the predicative
  complement (表語), "en 2031" a time adverbial.
- Note 135, text.md:1353 — "135. [B1] 造句 — El sábado es la gala de
  los Forqué. (時間狀語 + 繫動詞 + 主語)". Printed (crop-verified).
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

- Re-ran `adjudicate_freeze.py`: (a) s2t identity over all 40,940 edition
  SVG chars — **0 Simplified leaks**; the 10 s2t-changed chars are the
  Taiwan-allowlist forms 布×8 (all in 公布), 托×1 (聖托馬斯), 里×1
  (里亞索; the second 里 in the text, in 馬德里, is unchanged by s2t).
  (b) Latin-word multiset diff core vs edition: exactly the 7 expected
  words (PÁGINA/SPANISH/WEEKLY/LUCERNA 8→0 furniture; Oxford 5→3,
  Cambridge 3→2, Forqué 17→14 — proper names inside TC gloss literals;
  Spanish target text keeps all occurrences). (c) 25 added + 23 removed
  strings, all P8 re-wrap fragments.
- My own independent checks: s2t over SVGs (40,940 chars), text.md
  (43,275 chars) and ABSTRACT.txt — **0 leaks in all three**; allowlist
  counts identical (布 8 / 托 1 / 里 1). Re-wrap check: all 566 added
  strings present (whitespace-stripped) in the edition full text; all 577
  removed strings present in the core full text — the 25/23 "unexplained"
  fragments are pure re-wrap artifacts, verified independently.
- t2s was **not** used as a test (genuine Traditional text differs from
  Simplified under t2s by design).

## §8 Full text read (text.md, 1,383 lines, end to end)

- All 150 keys checked against their stems/articles as read; every key
  matches its stem and the article facts it cites (including the
  Stranger Things keys, which are internally consistent with the article
  — the defect is the article's year, §1, not a key/stem mismatch).
  Registry-vs-printed 150/150 and key-in-article 150/150 re-verified
  mechanically (§3).
- Weekdays re-checked with `date -d` (Europe/Madrid): 2026-12-14 Mon,
  15 Tue, 16 Wed, 17 Thu, 18 Fri, 19 Sat, 20 Sun, 21 Mon, 22 Tue,
  23 Wed, 25 Fri, 31 Thu; 2026-12-03 Thu, 12-06 Sun, 12-10 Thu, 12-11
  Fri, 12-08 Tue, 12-09 Wed, 11-29 Sun; 2027-01-15 Fri, 01-20 Wed,
  01-26 Tue, 01-28 Thu, 01-30 Sat, 02-06 Sat, 01-01 Fri — **all match
  the edition**. (The only weekday mismatch in the edition is the
  Stranger Things 2025 dates presented with 2026 weekdays, §1.)
- Arithmetic re-checked: 176 + 174 = 350; Nov 29 → Dec 23 = 24 days;
  Nov 29 → Jan 15–20 = 47–52 days; escrutinio Dec 4–7 = 4 days;
  2,870 − 98 = 2,772 (2025 total); 205 series × 100,000 numbers;
  400,000 / 125,000 / 50,000 / 20 prize ladder — all consistent.
- Model text counted independently by whitespace split: **99 words** ✓.
- Golden sentences 8/8: verbatim Spanish against P1–P6 articles, each
  with a single (Página N) gloss line, no doubled page refs. (P7 quote-3
  gloss correctly says 馬約爾廣場市集 — the Plaza Mayor market — and was
  not touched by the Q14 fix.)
- TO-FILL: 19 markers verbatim, unfilled, same set as core (RAE director;
  Goya nominations Tue 15 Dec 11:00; Forqué winners Sat 19 Dec; J16 +
  Champions J6 results + Copa-table footer; P6 result box 10 places;
  pensions figure Tue 15 Dec). Winner consistency PP/Feijóo per core KIT §6.
- No Simplified leakage in the reading (see §7); Taiwan forms used
  throughout (週報, 頁, 裡, 樂透/彩券, 馬德里, 巴塞隆納, 塞維亞, 維戈,
  畢爾包, 格拉納達, 潘普洛納, 貝尼多姆, 哥雅獎, 福爾奎獎, 怪奇物語,
  復仇者聯盟：末日崛起, 沙丘：第三部, 通膨, 國王盃, 歐冠, 準決賽).

## §9 Fresh fact checks (web sources, 2026-12-08 — not the builder's or core's citations)

| item | edition claim | fresh check |
|---|---|---|
| La Navideña | Plaza de España, ice rink, until 7 Jan (text.md:211, :1111) | **Confirmed.** diario.madrid.es, eldiariodemadrid.es, planinfantil.es, capital.es: La Navideña, Plaza de España, 21 Nov 2026–7 Jan 2027, 600 m² natural ice rink. |
| Plaza Mayor market | 27 Nov–31 Dec, 104 casetas (text.md:205) | **Confirmed.** eldecano.es, vozdeldia.es, emesa-m30.es, elfolio.es, viajarviviendo.com, elvertice.es, 4umadrid.com: 27 Nov–31 Dec 2026, 104 casetas. (One outlier, tiempo.com, says opening 25 Nov; the consensus + association date is 27 Nov.) |
| **Stranger Things 5** | Vol 2 "el viernes 25 de diciembre", finale "el jueves 31 de diciembre" (text.md:603) | **REFUTED — Issue 1.** Vol 1 Nov 26, 2025 (Wed); Vol 2 Dec 25, 2025 (Thu); finale Dec 31, 2025 (Wed), US theatrical screenings. See §1. |
| El Gordo | Tue 22 Dec, 9:00, Teatro Real; 2.870 bn (+98M vs 2025); 205 series; 100,000 numbers; 1,807 prizes; all-new balls (text.md:33–62) | **Confirmed.** ultragambler.com, betbrothers.es, agentlotto.com, sabinillasbeach.com: identical figures (205 series vs 198 in 2025; €2.870 bn; new ball sets). |
| Goya / Forqué | Nominations Tue 15 Dec 11:00; 232 films; gala Sat 6 Feb 2027, Navarra Arena, Pamplona; Forqué Sat 19 Dec, 32nd, IFEMA; "La bola negra" 10 Feroz noms, Oscar candidate (text.md:341–357) | **Confirmed.** kinotico.es, audiovisual451.com, spainaudiovisualhub.digital.gob.es, culturamas.es, cinerama.es, zinema.com: 232 films, nominations Dec 15, gala Feb 6, 2027 Pamplona; Forqué Dec 19 IFEMA, César Benítez Medalla de Oro. |
| Films | «Vengadores: Doomsday» Thu 17 Dec; «Dune: Parte tres» Fri 18 Dec; Dune re-releases from Dec 4 (text.md:357) | **Confirmed.** 3djuegosguias.com, vanidad.es, criticasfrikis.com, seriecinema.es, todoaccion.com: Doomsday Spain Dec 17, 2026; Dune Part Three Dec 18, 2026. |
| Benidorm Fest | Songs Thu 17 Dec; artists presented Oct 14, from 896 songs; semis Tue 26 / Thu 28 Jan 2027, final Sat 30 Jan 2027, Palau d'Esports L'Illa; Eurovisión undecided (text.md:591–603) | **Confirmed.** masdecibelios.es, es.wikipedia.org, pixidia.com, elfocodiario.com, malditosmusicos.com: 18 artists Oct 14 from 896 songs; songs Dec 17; galas Jan 26/28/30, 2027; RTVE president proposed maintaining the Eurovision withdrawal. |
| UCL J6 | Tue 8 / Wed 9 Dec: Villarreal–Sabah 18:45, Barça–Man City 21:00, Betis–Como 18:45, Arsenal–Real Madrid 21:00, PSV–Atlético 21:00 (text.md:461–469) | **Confirmed.** flashscore.es, vavel.com, deportesymarcadores.com, elfolio.es, razonysaber.com: all five fixtures, dates and kick-off times exact (including the surprising Sabah). |
| Copa R32 | Dec 15–17: Zaragoza–Barça Tue 21:00, Reus–Real Sociedad Wed 19:00, Arosa–Atlético Wed 21:00, Real Ávila–Real Madrid Thu 21:00; Zamora–Betis, Cartagena–Sevilla Tue; Sant Andreu–Valencia Wed; Granada–Athletic Thu (text.md:461–469, :503–519) | **Confirmed.** rfef.es (official schedule) + eurosport.es, elgrafico.com, elfolio.es: all pairings, days and times exact. |
| LaLiga J17 | Sat 19 / Sun 20 Dec: Barça–Real Sociedad Sat 21:00, Celta–Atlético Sun 16:15, Deportivo–Real Madrid Sun 21:00; Athletic–Betis Mon 21 (text.md:453–459) | **Confirmed.** riazor.org, yhocam.com, lagrada.org, partidos-de-hoy.com: all fixtures and times exact, incl. Sevilla–Racing Sat 14:00, Valencia–Espanyol Sat 16:15, Osasuna–Villarreal Sat 18:30, Rayo–Málaga Sun 14:00, Alavés–Elche Sun 18:30; Getafe–Levante still unscheduled. |
| Granada 2031 | Announced Thu 3 Dec, Museo Arqueológico Nacional, by Tanja Mlaker; beat Cáceres, Las Palmas, Oviedo; 9 cities started; shares with Victoria, Gozo; motto «Una llave para Europa» (text.md:363–369) | **Confirmed.** lamoncloa.gob.es, letralia.com, extradigital.es, lavozdelsur.es, elfolio.es: exact. |
| Fira de Santa Llúcia | Since 1786; 27 Nov–23 Dec (text.md:207) | **Confirmed.** es.firadesantallucia.cat (official): first documented date 1786, 240th anniversary, Nov 27–Dec 23, 2026. |
| Spain tourists | ~90M international tourists Jan–Oct, record; spend €127.524 bn (text.md:243–245) | **Confirmed.** INE Frontur/Egatur via diariofinanciero.com, diariodesantiago.es, lamoncloa.gob.es (published Dec 2, 2026): 89.9M (+4.9%), €127.524 bn (+7.5%), both records. |
| Words of the year | Oxford «slopaganda» Dec 1 (+1,300% use); Cambridge «human» Nov 18; Collins «mogging» Nov 3; Dictionary.com «maxxing» Oct 25; FundéuRAE 2025 «arancel» Dec 17 (text.md:861–869) | **Confirmed.** smithsonianmag.com, englishclass101.com, fastcompany.com, alphabetaminds.com, englishmetro.com: all four 2026 picks and dates exact; FundéuRAE 2025 «arancel» as stated. |

## §10 Card viewing (all 8 rendered cards, in full)

P1 portada, P2 vida, P3 cultura, P4 deporte, P5 juventud, P6 afondo,
P7 lengua, P8 ejercicios — all viewed end to end from the shipped build-5
cards. No overlap, no spill, no clipped text, no missing glyphs, no
footer intrusion on any page. Footers and page lines correct on all 8
("第{n}頁／共8頁"). Targeted crops verified: P1 BREVES box (VALENCIA
"…el Maratón, bajo la lluvia." sits inside the box — the Pass-2 spill fix
holds); P8 note 14 ("14. 7 — 西班牙廣場 Navideña 開到1月7日"), note 45
("45. Granada será Capital Europea de la Cultura en 2031. — 主語 +
繫動詞 + 表語 + 時間"), note 135 ("…Forqué. — 時間狀語 + 繫動詞 + 主語")
— all three read correctly in print. P5 card shows the Stranger Things
item as printed (§1 — a content defect, not a rendering defect).
Geometry gates agree with the viewing (occlusion 0, boxtitle 0 DEFECT,
spill 0, edge 0/0, junctions 0 at ≤1 px).

## §11 Observations (non-blocking; not issues)

- O1. The `.text.md` export header (week slug, "production source
  manuscript", build source file names, "## Page P1" headings) is the
  shared `export_text_fanout.py` template, byte-identical in every sibling
  and already in all 54 published W51 editions. Per the settled
  coordinator adjudication it is a systemic template observation, **not**
  a defect for this single edition. Noted here only; it does not affect
  the verdict.
- O2. Cosmetic dangling "。" wraps inherited from the core layout (a lone
  "。" on its own line): P1 «décimo» gloss, P3 gloss box, P4 section-D
  instruction, P5 word-box list ("capítulo" wraps to the next column) and
  section-B instruction, P7 A2/B1 glosses. Cosmetic only; meaning intact.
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

- **SHAs verified: all match.** Print 678,013 B `bc0a03a5…`, web 760,062 B
  `f76d8ac7…`, text 50,980 B / 1,383 lines `1d0451f4…`, ABSTRACT 266 B
  `cc68e724…`; all 8 SVG hashes match KIT §9.
- **Gates (all re-run by me):** run.py TOTAL 150 (A2 48 / B1 74 / B2 28,
  MODELO 99 words, 0 overflow); freeze baseline 8/8 + adjudicated PASS;
  p8 extract 150/150, compare CLEAN, keydiff=[137, 138]; occlusion 0;
  boxtitle 0 DEFECT / 2 OBSERVE (inherited); spill 0; style rc=0 both
  PDFs (P8 min 10.12 pt, badges 138); edge scan 0 TOUCH / 0 NEAR;
  D2 junctions 141, 0 at ≤1 px; three-way all green (147/150 registry vs
  core with only the expected 137/138/150 diffs; printed 150/150;
  key-in-article 150/150). No edition-local checks.py exists; none claimed.
- **P8 baseline measured from PDF span origins:** separator "— 第 8 頁 —"
  origin 1900.17 pt = SVG y 2533.56, **62.4 px clear** of the footer hline
  (SVG y 2596); last answer baseline (Q74 "大結局") SVG y 2538.04,
  **58.0 px clear**.
- **Three corrected notes verified** (text.md + printed P8, crop-checked):
  note 14 "西班牙廣場 Navideña 開到1月7日" (text.md:1111); note 45
  "(主語 + 繫動詞 + 表語 + 時間)" (text.md:1173); note 135
  "(時間狀語 + 繫動詞 + 主語)" (text.md:1353). All grammatically right;
  copular-error sweep finds no other instance ("賓語" 0×).
- **P8 separator check:** all 8 "— 第 N 頁 —" separators present in the
  P8 SVG and in both PDF text layers; "PÁGINA" 0× everywhere. "第8頁" ×7
  in text.md = 6× "答案見第8頁" cross-references + 1× P8 section header
  (text.md:969) — legitimate, not a separator defect.
- **s2t Traditional-usage check:** 0 Simplified leaks across SVGs
  (40,940 chars), text.md and ABSTRACT; only the 10 Taiwan-allowlist
  chars (布×8, 托×1, 里×1).
- **Issues: 1** — the P5 «Stranger Things» item presents the 2025 season-5
  release as arriving in December 2026 (§1, evidence at
  text.md:603, :613, :623, :631, :633, :649, :651, :667, :675, :679, :687,
  :987 and keys :1219, :1221, :1231, :1235, :1239, :1245, :1323). It is
  core-inherited and blocks FINAL; the fix (one-year-anniversary reframe,
  keys preserved) is a follow-up task.
- All other fresh fact checks pass (La Navideña, Plaza Mayor, El Gordo,
  Goya/Forqué, films, Benidorm Fest, UCL J6, Copa R32, LaLiga J17,
  Granada 2031, Fira de Santa Llúcia, Spain tourists, words of the year).

**Verdict: NOT FINAL — 1 issue.**
