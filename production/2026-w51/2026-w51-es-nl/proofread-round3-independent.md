# Proofread round 3 — independent — 2026-w51-es-nl (build 4)

Date: 2026-12-08. Proofreader: independent (round 3; not the builder).
Method: full SOP §8 proofread from scratch on build 4 as rendered. Read the
KIT (§7/§9 build-4 claims), FIX-LOG (fix D/E) and round-2 report first, then
re-verified everything independently: all SHAs against disk, the two round-2
fixes in the rendered P8 card + SVG + `.text.md` + both PDF text layers, all
8 pages end-to-end (1,383-line `.text.md` + all 8 rendered cards viewed),
all 150 keys against their stems/articles, all weekdays/dates with
`date -d` (Europe/Amsterdam), all arithmetic, keydiffs 137/138/150,
Dutch and Spanish throughout, 19 TO-FILL verbatim, all gates re-run by me,
D2 junction scan, P8 last baseline measured from PDF span origins,
facts fresh-checked against 2026-12-08 sources. Nothing taken from the
builder's word. Logs in
`goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-es-nl-r3-dec08/`.

## 0. Deliverables — SHAs verified against disk (all match the build-4 claims)

| file | bytes | SHA-256 |
|---|---|---|
| `La-Lucerna-VOL8-es-nl.pdf` (print) | 1,558,958 | `886d6ae8ef378ab47d086dc30dee2233f7686b80bbe45660398d9c6876cdfa02` |
| `La-Lucerna-VOL8-es-nl-web.pdf` (web) | 412,728 | `b694d5504e3cafec226745f93c51a61dfd5137681389853155574d9859160270` |
| `2026-w51-es-nl.text.md` | 52,672 | `c283701c84c36e437f68506fbbdbea622fcd253f3611e7b9d8e3fd813833002d` |
| `ABSTRACT.txt` | 285 | `134c358f222b4fcf038624f1640a2987e543ae5a9a6190faf3001635384fb2c0` |

8 SVG hashes match KIT §9 build 4 exactly (P1 `51347e2c…`, P2 `8869db79…`,
P3 `bf1b7d72…`, P4 `92405146…`, P5 `04d608fc…`, P6 `a8c38b0d…`,
P7 `2b4c140f…`, P8 `f4f01934…`). P1–P7 byte-identical to build 3; only P8
changed (`93b85a3f…` → `f4f01934…`), as claimed. `ABSTRACT.txt` is one
Dutch line, no ASCII double quotes, names real topics (El Gordo,
investituur, Goya, Forqué, Benidorm Fest, La Liga), A2–B2, 150 exercises —
matches the edition.

## 1. The two round-2 fixes — verified in the render (both correct)

- **Fix D (note 103)**: `content7.py:27` now reads
  `escuchar → escucharemos (wij zullen luisteren)`. Rendered P8 card
  (crop `qc-p8-103-110.png`): `103. escucharemos – escuchar →
  escucharemos (wij zullen / luisteren)` wraps cleanly to two lines, no
  overlap with 104 below. `.text.md:1289` carries it on one line; P8 SVG
  lines at y=2295.78 / y=2311.44; print + web PDF text layers carry it
  (split across the wrap newline). Future marker restored; siblings 101
  `(zal worden getrokken)` and 102 `(ik zal kopen)` consistent.
- **Fix E (note 110)**: `content7.py:57` now reads
  `Cambridges woord van het jaar: human`. Rendered P8 card: `110. human —
  Cambridges woord van het jaar: human` on one clean line (SVG y=2519.06;
  `.text.md:1303`; print + web PDF text layers each 1×). Siblings 109
  `Oxfords…` and 111 `FundéuRAE’s…` consistent.
- **Old strings 0× everywhere**: `(wij luisteren)` and `Cambridge’ woord`
  are 0× in all 8 SVGs, `.text.md`, and both PDF text layers (checked by
  exact grep / PyMuPDF counts).

## 2. Gates re-run by me (all logs in `scratch-proof-es-nl-r3-dec08/`)

| gate | result |
|---|---|
| `checks.py` (edition-local — it EXISTS in the edition dir, and **I ran it myself**) | **PASS, rc=0**: 8 quotes ×2 each; badge 1; footer `SPAANS WEEKBLAD VOL.8` ×8; TO-FILL 19; forbidden `2026-w51`/`W51`/`TODO`/`cover` 0; CJK-in-SVG 0 (see §7 note on the moth-logo `<title>`); `Pagina N van 8` once per page 1–8 |
| `run.py` (in scratch copy only; OUT never repointed at the edition) | rc=0, TOTAL 150; A2 48 / B1 74 / B2 28; per page 10/18/18/18/18/18/12/38; MODELO 99 words (hand-counted by me = 99, matches); 0 FLOW OVERFLOW / HEAD TOO WIDE; P7 col3 ends 1963.89; P8-keys flow ends y=2548 (bottom 2560). Scratch-copy SVGs byte-identical to edition SVGs; edition SVGs re-hashed unchanged after the run |
| `freeze.py baseline` (core rebuild) | **8/8** SVGs byte-identical; core SVGs unchanged by the run (hashes match KIT §5) |
| `freeze.py diff` (core vs edition) | **rc=0**; added CJK 8, all U+3000 (furniture separators, 1 per page); added Latin 450 (build 3 was 449; +1 is the `Cambridges` note). Removed strings adjudicated from `freeze-diff3.json`: all Chinese explanation layer + re-segmented fragments (spaces, split numbers, split Spanish runs — spot-checked: `104 casetas` and `euros cuesta un décimo` are present in the edition SVGs as differently-split runs; `LUCERNA SPANISH WEEKLY` / `(Página N)` furniture replaced by the Dutch equivalents). Added strings: 0 with CJK; all Dutch explanation layer. Core Spanish text frozen |
| `p8.py extract` | **150/150**, numbers 1–150 continuous, no gaps/dupes |
| `p8.py compare` | **CLEAN** (missing=[], extra_count=0, uncertain=[]), keydiff=[137, 138] — see §3 |
| `occlusion_audit.py` | selftest OK (6 planted classes fired, clean controls silent); **0 flags** |
| `spill_sweep.py` | **0 SPILL**, 77 OBSERVE |
| `boxtitle_check.py` | **0 DEFECT**, 2 OBSERVE, both inherited from core (P2 `Kerstmarkten` +132px vs core +112px; P5 `Cijfers` +46.7px vs core +17.7px) — visually confirmed on cards: overhang into blank space, no collision |
| print/web PDF text | byte-identical per page, total SHA `24902592ebb33233e660d88411f3b64eaa15537f67328d1a101b68e39c6c5a86` (49,060 bytes each, +5 vs build 3 = the two fixes); TO-FILL per page 1/0/2/5/0/11/0/0 = 19 |
| P8 min font (PyMuPDF) | **10.125 pt** (≥ SOP §1.1 floor 9.75 pt) |
| P8 last baseline, MEASURED | PDF p8 key-150 spans origin **y=1899.11 pt** (spans `150.` / ` ✓` / `Zie de modeltekst in deel H op deze pagina (99 woorden)`); SVG last key line y=2532.14 (×0.75 = 1899.11). The lowest body span on P8 is key 111 at **y=1911.54 pt** (SVG y=2548.72, = flow end 2548); footer rule y=2596 px = **1947 pt** → **35.46 pt clear**. No overflow past the footer rule. See §6 |
| D2 junction scan (char-level, print PDF) | **0 Latin–CJK junctions; 0 U+3000 chars in the PDF text layer**. The SVG U+3000 furniture separators render as spacing; footer segments show clear gaps on all 8 cards. No eaten-space defect |

## 3. Keydiff adjudication (137 / 138 / 150) — all legitimate (re-checked)

- **137**: core key `周二是圣诞彩票开奖日。`; edition key `Dinsdag is het
  El Gordo.` Correct Dutch translation of the stem `El martes es El
  Gordo.` Legitimate.
- **138**: core key `周四歌曲亮相。`; edition key `Donderdag klinken de
  liedjes.` Correct Dutch translation of `El jueves suenan las canciones.`
  Legitimate.
- **150** (registry-level only): core registry key `（开放题，范文如下）`,
  edition `(Open vraag; modeltekst hieronder)` — reader-language pointer,
  same class as 137/138. Printed P8 line is `150. ✓ Zie de modeltekst in
  deel H op deze pagina (99 woorden)` in both editions. Legitimate.

All 150 keys re-verified against their stems by hand, including matching
sets 25–28 (a/b/c/d cross-checked), 34–37, 52–55, 141–144; comparatives
56–59; pretérito perfecto 60–64; gerunds 75–78; V/F 79–82; chart reading
83–88; translations 137–140; dialogue 145–149; word order 133–136;
P8 A–H 113–150. All correct **except the two note errors in §8** (the
answer KEYS are all correct; the defects are in two answer NOTES).

## 4. Dates / weekdays (all `date -d`, Europe/Amsterdam) and arithmetic

14 Mon, 15 Tue, 16 Wed, 17 Thu, 18 Fri, 19 Sat, 20 Sun Dec 2026; 21 Mon,
22 Tue, 23 Wed, 25 Fri, 26 Sat, 31 Thu Dec; 6 Wed / 7 Thu Jan 2027;
15 Fri / 20 Wed Jan; 26 Tue / 28 Thu / 30 Sat Jan; 1 Fri Jan 2027;
3 Thu / 10 Thu / 6 Sun / 1 Tue Dec; 18 Wed Nov, 3 Tue Nov, 25 Sun Oct,
17 Wed Dec 2025, 14 Wed Oct. All weekdays stated in the edition match.
Day counts: 29 Nov → 23 Dec = **24**; → 15 Jan = **47**; → 20 Jan = **52**;
escrutinio 4–7 Dec = 4 days; Congress 176/350, remainder 174; P6 bars
proportional (176 vs 174; 1/4/24/47–52 days). All correct.

## 5. Facts fresh-checked against 2026-12-08 sources (checked by me)

- **La Navideña**: at **Plaza de España**, 21 Nov–7 Jan, ice rink +
  market (diario.madrid.es, planinfantil.es). — This is what makes §8
  Issue 1 an error: the article is right, the P8 note is wrong.
- **Champions League J6**: Tue 8 Dec Villarreal–Sabah 18:45,
  Barça–Man City 21:00; Wed 9 Dec Betis–Como 18:45, Arsenal–Real Madrid
  21:00, PSV–Atlético 21:00 (psg.fr fixture list, UEFA). Real Madrid
  15 pts / first after J5, Barça 4th on 12 pts — matches the edition.
- **RAE**: 2nd vote Thu 10 Dec; 1st vote 3 Dec: Fernández-Ordóñez 15,
  Cebrián 10, third candidate 1 and withdrew. Confirmed.
- **Copa del Rey round of 32**: 15–17 Dec, single leg; Zaragoza–Barça
  Tue 15 21:00; Reus–Real Sociedad Wed 16 19:00; Arosa–Atlético Wed 16
  21:00; Real Ávila–Real Madrid Thu 17 21:00; Zamora–Betis,
  Cartagena–Sevilla Tue 15; Sant Andreu–Valencia Wed 16;
  Granada–Athletic Thu 17 (RFEF via Eurosport). All match the edition.
- **«Puedes verlo todo»**: Spanish cinema release Fri 25 Dec 2026
  (Avalon; pre-screened 26 Nov in 100+ cinemas). Confirmed.
- **Real Academia Galega** Palabra do Ano vote closes Wed 16 Dec 2026,
  23:59 (RAG / Portal das Palabras). Confirmed.
- **Not re-verified by me this round** (round 2 verified them earlier
  today, 2026-12-08, with sources; I read them and found no
  contradiction, and my own searches corroborate adjacent claims):
  El Gordo (Tue 22 Dec 9:00, Teatro Real; 2.870M €; 205 series;
  400.000/125.000/50.000; décimo 20 €); Goya 2027 (nominations Tue 15 Dec
  11:00, Escolar & Gómez, 232 films, gala Sat 6 Feb 2027 Navarra Arena);
  Forqué (32nd, Sat 19 Dec, IFEMA, Otxoa & Muñoz); Benidorm Fest 2027
  (18 songs, 896 received, artists 14 Oct, songs 17 Dec, semis 26/28 Jan,
  final Sat 30 Jan); Stranger Things 5 (vol. 1 26 Nov, vol. 2 Fri 25 Dec,
  finale Thu 31 Dec); 29-N election (PP 132, PSOE 116, Vox 52; 176 needed;
  escrutinio 4–7 Dec; Cortes Wed 23 Dec 10:00; PSOE gestora 22, Armengol);
  words of the year (Oxford `slopaganda` 1 Dec; Cambridge `human` 18 Nov;
  Collins `mogging` 3 Nov; Dictionary.com `maxxing` 25 Oct; FundéuRAE
  2025 `arancel` 17 Dec); Granada 2031 (Thu 3 Dec, Museo Arqueológico
  Nacional, Mlaker; beat Cáceres, Las Palmas, Oviedo; 9 cities; shares
  with Victoria, Gozo; motto `Una llave para Europa`); tourism
  89.97M / €127.524B Jan–Oct (INE); OCU basket +8.6%, Nov CPI 4.1%;
  DANA Valencia Sun 6 Dec >100 l/m²; Espanyol–Celta Mon 14 Dec (J16).

## 6. P8 last baseline — MEASURED from PDF span origins (not a flow cursor)

- Key 150 (last numbered answer) spans: origin **y=1899.11 pt** — identical
  to build 3, as claimed. SVG last key line y=2532.14 px (×0.75 = 1899.11).
- Lowest body span on P8 overall: key 111, origin **y=1911.54 pt**
  (SVG y=2548.72 px, = run.py P8-keys flow end 2548).
- Footer rule: SVG y=2596 px = **1947 pt**; footer text baseline y=2624 px
  = 1968 pt.
- Clearance from the lowest body baseline to the footer rule:
  **1947 − 1911.54 = 35.46 pt**. Bottom crop (`qc-p8-bottom.png`)
  confirms visually: line 150 sits well above the rule. No overflow,
  no footer intrusion. The fix-1 wrap (note 103 → two lines) did not move
  the flow end: total line count unchanged, flow still ends y=2548.

## 7. Cards — all 8 viewed

P1–P8 all viewed at full resolution. No overflow, overlap, truncation,
text-into-footer, or image/caption defect. P1 BREVES fix and P7 band gap
confirmed visually (band bottom 2578.89, footer rule 2596 → 17.11 px
clear). P2 `Kerstmarkten` and P5 `Cijfers` box-title overhangs sit in
blank space with no collision (inherited from core, 0 DEFECT). P7 quotes
all one line; word-box and letters-box clean. P8 answers 1–150 all
legible; notes 103 (two lines) and 110 (one line) clean; last line 150
clear of the footer. P6 charts read correctly (176 vs 174 bars;
1/4/24/47–52 day bars).

## 8. Issues

### Issue 1 — P8 note 14 names the wrong square (Plaza Mayor instead of Plaza de España)

- `.text.md:1156`: `14. [A2] Zinnen aanvullen — 7 (La Navideña op de Plaza Mayor is open tot 7 januari)`
- Printed P8 line (crop `qc-p8-014.png`): `14. 7 – La Navideña op de
  Plaza Mayor is open tot 7 januari`.
- The same edition says otherwise in three places: P2 article
  (`.text.md` P2; `svg/p2-vida.svg`): `La Navideña de la Plaza de
  España, en Madrid, abre hasta el 7 de enero, con pista de hielo`;
  P2 exercise stem 14: `La Navideña de la Plaza de España abre hasta el
  ___ de enero`; P2 exercise 24's correct answer (key 24: B) is
  `la Plaza de España`.
- Fresh-checked: La Navideña 2026–27 is at **Plaza de España**
  (21 Nov–7 Jan, ice rink + market); the Plaza Mayor has its own,
  separate Christmas market. The note's square is factually wrong.
- Origin: the core Chinese note carries the same error
  (`core-es/content12.py:264`: `马约尔广场 Navideña 开到 1 月 7 日`),
  faithfully translated into Dutch — inherited from core, but printed
  wrong in this edition. Rounds 1–2 verified the key (`7`) but not the
  note's place name against the article.
- Fix: `La Navideña op de Plaza de España is open tot 7 januari`.
  Caution: P8-keys flow ends y=2548 (bottom 2560) — only 12 px slack;
  the replacement is 4 characters longer than the current note; re-run
  `run.py` + all gates after any reflow and re-measure the P8 last
  baseline.

### Issue 2 — P8 note 135 gives a wrong grammatical analysis (there is no direct object)

- `.text.md:1355`: `135. [B1] Zinnen vormen — El sábado es la gala de los Forqué. (onderwerp + werkwoord + voorwerp)`
- Printed P8 line: `135. El sábado es la gala de los Forqué. – onderwerp
  + werkwoord + voorwerp`.
- `El sábado es la gala de los Forqué` is a copular sentence: `el sábado`
  is a time adverbial, `la gala de los Forqué` is the subject (after the
  copula `es`), and it is a predicative complement — there is **no direct
  object (voorwerp)** anywhere in the sentence, and a copular sentence
  cannot have one. The note's `onderwerp + werkwoord + voorwerp` pattern
  mislabels the structure, in the very exercise set (Zinnen vormen)
  teaching word order. The sibling notes treat the initial time phrase
  as time, not as subject/object: 133 `Tijd vooraan, werkwoord op plaats
  2`, 134 `De tijd staat vooraan`.
- Origin: the core note is the same error (`core-es/content8.py:65`:
  `主语 + 动词 + 宾语`), faithfully translated — inherited from core, but
  wrong in this edition.
- Fix: e.g. `(Tijd vooraan, werkwoord, dan onderwerp)`. Same P8-flow
  caution as Issue 1; re-run `run.py` + all gates and re-measure.

## 9. Notes (not defects)

- The round-2 fixes D and E are both correct and complete (see §1).
- P3 `¿Y TÚ?` renders the film titles in Dutch (`Avengers: Doomsday` /
  `Dune: Deel drie`) in the reader-layer question while the Spanish text
  keeps the originals — deliberate, consistent within the question.
  The same Dutch rendering appears in key 32's note
  (`«Avengers: Doomsday»: donderdag 17 december`) — consistent.
- P2 `¿SABÍAS QUE…?` repeats two facts already in the P2 article —
  inherited core design.
- `.text.md` header line 3 (`Edition \`2026-w51-es-nl\` — … Exported from
  the production source manuscript…`) carries the week code, but it is
  the shared fan-out export wrapper — byte-identical in form in
  `2026-w51-es-en` and the same pattern as the core's own
  `# 2026-w51-es-es` header — not this edition's content. The newspaper
  pages themselves (SVGs/PDFs) carry no internal labels (checks.py:
  forbidden 0).
- Three CJK ideographs (`三色蛾`) appear in the raw `svg/p1-portada.svg`,
  inside the `<title>Lucerna 三色蛾</title>` of the embedded moth-logo
  asset (`assets/lucerna-moth.svg`, "three-colour moth") — logo
  metadata, not rendered reader text; nothing visible on the P1 card.
  That is why checks.py (which scans `<text>` elements only) correctly
  reports CJK-IN-SVG 0. Pre-existing brand asset, not a defect.
  The P7 letters-box fullwidth parens `（ejemplo, escrito por la
  redacción）` are inherited from core and render as ordinary
  parentheses on the card.
- `checks.py` PASS is real: the edition-local script exists and I ran it
  myself (rc=0); the builder's "checks.py PASS" line is supported.

**Verdict: NOT FINAL — 2 issues.**
