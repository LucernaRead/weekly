# WEEKLY KIT — De Lucerna, VOL.5 (Nederlands core, W48)

## 1. Spec

- Issue week: Mon 23 Nov – Sun 29 Nov 2026; slug week `2026-w48`; frontmatter week `2026-W48`; weekStart `2026-11-23`, weekEnd `2026-11-29`. VOL.5 confirmed via `tools/tables.py vol 2026-W48`.
- Edition: core build dir `production/2026-w48/core-nl/`; slug `2026-w48-nl-zh-cn` (Dutch text, Simplified Chinese explanations).
- Format: 8 pages, 1950×2700, 4 columns, newsprint `#fbfaf6`, cloth green `#37402f`, olive `#46581f`; Newsreader for Latin target text, Noto Serif CJK SC for Chinese. Masthead `De Lucerna` per `tools/tables.json` (nl article "De"). Pairing carried by the P1 subtitle slot + the pairing strip/footer on every page (`De Lucerna　荷兰语周报 VOL.5　LUCERNA DUTCH WEEKLY` + `第 N 版／共 8 版`) — no distinct badge element, identical to the shipped W45/W46/W47 core precedent. `tools/tables.py furniture` has no established zh-cn column; the W45/W46/W47 precedent is used instead.
- P1 headline "Dinsdag: PSV in Madrid, Feyenoord thuis" = 34 non-whitespace characters ≤ 56 (`tools/cover.mjs` LIMITS.headline, other class). Measured 53pt serif bold 1068.7px < 1323px column span, one line (the 49-char first draft measured 1525px and would have wrapped to 2 lines, shifting the numbers-box cliff — shortened before building).
- Levels A2–B2. Explanation layer: Dutch target text + Simplified Chinese small grey notes (W45/W46/W47 nl-core pattern).
- Every page carries a public-domain image (7 real photos + 1 program-drawn chart across 8 pages); only explicit Public Domain / CC0, each verified (see §5). Build code copied from the W47 core (post-D5 `svglib.py`, incl. the U+201C/U+201D/U+2019 fix2 port and the D5 font routing); no W47 file was modified.

## 2. Content per page

- P1 `Dinsdag: PSV in Madrid, Feyenoord thuis` (A2): Champions League matchday 5, Tue 24 Nov 21:00 — Real Madrid–PSV (Bernabéu) + Feyenoord–FC Porto (De Kuip, Ziggo Sport); Feyenoord's three-in-nine-days week in De Kuip (21 Nov Excelsior, 24 Nov Porto, 29 Nov Ajax); Sun 29 Nov 14:30 Feyenoord–Ajax, de Klassieker; Eredivisie after 12 rounds (PSV 26, Feyenoord 25, Ajax 25); Nations League group-2 decision Monday evening 16 Nov in Berlin (no score printed — see §4 debt); shoe season + Pakjesavond Sat 5 Dec (12 days from Mon 23 Nov). Numbers box, agenda, word of the week `de klassieker`, 1912 national-team photo, IN HET KORT, lightning quiz.
- P2 `De schoen staat klaar: Black Friday en pakjesavond` (A2): shoe custom one week after the arrival (Grave Sat 14 Nov, Amsterdam Sun 15 Nov), Pakjesavond 5 Dec in 12 days, surprise + poem, Black Friday Fri 27 Nov (Black Week from Mon 23 Nov; compare with last week's price), Sinterklaasjournaal 18:00; sint-oud photo; WIST JE DAT; EN JIJ box (best entries to VOL.6); four-word boxes SCHOEN / WORTEL / LIJSTJE / GEDICHT.
- P3 `Een week na de intocht: de schoen en het boek` (A2→B1): arrival look-back (Grave, Mayor Marieke Moorman; Amsterdam, key of the city, 88th edition), Sinterklaasjournaal (presenter Merel Westrik), Heel Nederland Leest (`Het diner`, Herman Koch, 2009, free at libraries), first Sunday of Advent Sun 29 Nov (Christmas Fri 25 Dec); gracht photo; SINTERKLAAS IN CIJFERS.
- P4 `Europees voetbal en de Klassieker` (B1): the two Tuesday matches, Feyenoord's De Kuip week, the Klassieker Sun 29 Nov 14:30, Eredivisie round 14 (Fri 27 Nov Groningen–Willem II 20:00; Sat 28 Nov PSV–Go Ahead Eagles 18:45, Excelsior–Telstar 16:30; Sun 29 Nov ADO–Utrecht 12:15) + round 12 results (Heerenveen–Feyenoord 5–3, Cambuur–PSV 2–5, Twente–Ajax 2–2) + standings after 12 (PSV 26, Feyenoord 25, Ajax 25); Kinderdijk photo; HET PROGRAMMA.
- P5 `Robinson op zondag — en de surprises` (B1): Expeditie Robinson (Sun 20:00 RTL 4, 19 candidates, 34 days, Malaysia, presenters Nicolette Kluijver and Edson da Graça, reporter Camille Vanuxem; new episode Sun 29 Nov), surprise-making for young people, the 4-line poem; strand photo; JONGEREN IN CIJFERS; EN JIJ.
- P6 `Kopen of zelf maken? Black Friday en pakjesavond` (B2): Black Friday vs homemade surprise, price comparison + delivery time, tradition lives by celebrating; OEFENDATA chart (100 jongeren: zelf een surprise 42, cadeau op Black Friday 31, cadeaubon 15, nog niets 12; bars 168/124/60/48; labelled invented practice data in Dutch + Chinese); VOOR OF TEGEN box.
- P7 language: A2 voetbalwoorden (klassieker/groepsfase/thuis/uit); B1 verleden tijd; B2 omdat-zinnen. PAS OP clinic (4 errors). HET WOORD box: `«de klassieker»`. Readers' corner: labelled editor's example letter + disclosures (see §6). 8 golden sentences, verbatim from this issue's own articles. VOLGENDE WEEK (VOL.6): Pakjesavond 5 Dec; letters + best P8 texts; more European football in December.
- P8: A–H, 38 items; reading text about Daan in Rotterdam; dialogue `DIALOOG BIJ DE SCHOEN`; translation 137/138 Dutch→Chinese, 139/140 Chinese→Dutch; F match set (klassieker / groepsfase / schoen / gedicht); model essay `Mijn week met Europees voetbal en Sinterklaas` (99 words incl. `–`, 97 excl.).

## 3. Measured exercise counts

- TOTAL 150; by page 10 / 18 / 18 / 18 / 18 / 18 / 12 / 38; by level A2 46 / B1 73 / B2 31; by type 完成句子 65 / 单选 44 / 词汇配对 8 / 判断对错 7 / 造句 8 / 完形单选 13 / 翻译 4 / 写作 1. Model essay 99 words (80–100 band).
- P8 answers: registry-generated, printed set 150/150 (`p8.py extract`, final build).
- Gloss counts (split on `·`): P1 4, P2 5, P3 5, P4 5, P5 5, P6 5; P7 word lists (；-separated, plain paras): A2 4, B1 4, B2 3.
- P8 answer font size, measured with PyMuPDF on the print PDF, page 8, answers zone: **10.12pt min / 10.12pt median** (SOP §1.1 floor 9.75pt — passes; answer-zone sizes {10.12, 10.5, 12.75}).

## 4. Trend/fact sources and verification debts

Trend-first from the Dutch ecosystem for 23–29 Nov 2026 (all searched 2026-11-16, browser.search; no invented polls/quotes/results).

### ⚠ Verification debt — results that did not exist at build time (2026-11-16)

This issue was built on Mon 16 Nov 2026, **before** the Mon 16 Nov Nations League match (Germany–Netherlands, 20:45, Berlin), the Sat 21 / Sun 22 Nov Eredivisie round 13, the Tue 24 Nov Champions League matches, and the Sun 29 Nov Klassieker. **No scores for any of these are printed anywhere.** The issue frames them as schedule/preview ("dinsdag", "zondag", "nog twaalf dagen") with verified schedule facts only. Open items for a post-29-Nov patch decision (parent/coordinator):

- Germany–Netherlands result, Mon 16 Nov 20:45, Olympiastadion Berlin (Nations League group 2 — the paper says only that the decision fell that evening, no score).
- Eredivisie round 13 results, Sat 21 / Sun 22 Nov 2026 (the paper previews the round-13 schedule and prints round-12 results + standings only).
- Champions League matchday-5 results, Tue 24 Nov 2026 (Real Madrid–PSV, Feyenoord–FC Porto).
- Feyenoord–Ajax result, Sun 29 Nov 14:30, De Kuip.
- W47 verification debt carried: Germany–Netherlands / Friday 13 Nov results and arrival details beyond the official schedule (see W47 KIT §4) — unchanged, still open for the same patch decision.

### Verified facts used

- Champions League league phase, matchday 5, Tue 24 Nov 2026, 21:00: Real Madrid–PSV (Santiago Bernabéu, Madrid), Feyenoord–FC Porto (Stadion Feijenoord / De Kuip, Rotterdam); Ziggo Sport. Sources: Ziggo Champions League programme (updated 5 Nov 2026); Sportradar fixture listings; multiple MD5 fixture lists.
- Eredivisie round 14 (KNVB competitieprogramma najaar 2026/'27): Fri 27 Nov Groningen–Willem II 20:00; Sat 28 Nov Excelsior–Telstar 16:30, PSV–Go Ahead Eagles 18:45, Cambuur–Sparta 21:00; Sun 29 Nov ADO–Utrecht 12:15, Feyenoord–Ajax 14:30, Fortuna–Heerenveen 14:30, PEC–AZ 16:45. Feyenoord–Ajax confirmed by Ajax official games page and Ziggo Klassieker page (De Kuip, ESPN).
- Feyenoord's week: Sat 21 Nov Feyenoord–Excelsior 18:45, Tue 24 Nov Feyenoord–FC Porto, Sun 29 Nov Feyenoord–Ajax — three matches in nine days, all in De Kuip (round-13 fixture from the W47-verified KNVB programme; 21→29 Nov is nine days inclusive).
- Eredivisie standings after round 12 (8 Nov 2026): PSV 26, Feyenoord 25, Ajax 25 (W47-verified via 9 sources; Ajax official site lists Feyenoord 25 after 12). Round-12 results: Heerenveen–Feyenoord 5–3, Cambuur–PSV 2–5, Twente–Ajax 2–2.
- Eredivisie round 13 (21–22 Nov 2026), KNVB official programme: Sat 21 Nov: NEC–PSV 16:30, Utrecht–Cambuur 18:45, Feyenoord–Excelsior 18:45, Groningen–Heerenveen 21:00, Telstar–PEC 21:00. Sun 22 Nov: Twente–Willem II 12:15, Ajax–ADO 14:30, Sparta–AZ 14:30, Go Ahead Eagles–Fortuna 16:45.
- Nations League Group A2 after 4 matches: Netherlands 8 pts (7:5 goals), Greece 8 (5:3), Germany 5 (3:2), Serbia 0 (3:8). Top 2 → quarter-finals March 2027 (W47-verified).
- Black Friday Fri 27 Nov 2026 (day after US Thanksgiving Thu 26 Nov); Black Week Mon 23 – Sun 29 Nov; Cyber Monday Mon 30 Nov. Sources: multiple Dutch deal overviews (sponsorkliks, holland-explorer, draadbreuk, acties.nl), all dated 11–16 Nov 2026.
- Pakjesavond Sat 5 Dec 2026 (12 days from Mon 23 Nov; 6 days from Sun 29 Nov). Shoe custom: shoe + carrot + drawing/wish list.
- Sinterklaas arrival (W47-verified): national arrival Sat 14 Nov 2026, Grave (Maaskade ~12:00, Mayor Marieke Moorman); Amsterdam Sun 15 Nov 2026, 88th edition (De Omval 10:15 → Scheepvaartmuseum ~11:30, key of the city, procession Stopera 13:00 → Leidseplein). Horse: Ozosnel. Sinterklaasjournaal daily 18:00, NPO Zapp, presenter Merel Westrik.
- First Sunday of Advent Sun 29 Nov 2026 (Advent Sundays 29 Nov, 6, 13, 20 Dec; Christmas Fri 25 Dec 2026 — verified with `date -d`).
- Heel Nederland Leest: all November 2026; `Het diner` by Herman Koch (2009); free at libraries from 1 Nov incl. non-members (W47-verified).
- Expeditie Robinson 2026: every Sunday 20:00 RTL 4; 19 Dutch/Flemish candidates; 34 days, uninhabited island in Malaysia; presenters Nicolette Kluijver and Edson da Graça, reporter Camille Vanuxem; started Sun 1 Nov 2026. No outcomes/eliminations used.
- Weekdays verified with `TZ='Europe/Amsterdam' date -d`: 23 Nov Mon, 24 Nov Tue, 27 Nov Fri, 28 Nov Sat, 29 Nov Sun, 5 Dec 2026 Sat, 25 Dec 2026 Fri.
- `tools/cover.mjs` LIMITS (read 2026-11-16): headline {cjk 30, ko 28, other 56}; excerpt other 165; teaser other 80; caption 38; alt 150; moreHeadline 60; moreSummary 115; wordTerm 14; wordGloss 120; pageTitle 16. Counting = Unicode chars after removing all whitespace.

## 5. Image credits (all PD/CC0, reused from the verified W43–W47 set)

- P1 1912 national team (`elftal1912.jpg`): Spaarnestad Photo, public domain (reused, W45/W46/W47).
- P2 Sinterklaas on horseback in Amsterdam, archive photo (`sint-oud.jpg`): File:Intocht Sinterklaas, Bestanddeelnr 254-7185.jpg, Anefo, Nationaal Archief, CC0 (reused, W47).
- P3 canal (`gracht.jpg`): W. Punt / Anefo, Nationaal Archief, CC0 (reused).
- P4 windmills at Kinderdijk (`kinderdijk.jpg`): File:Molens bij Kinderdijk, Bestanddeelnr 901-4766.jpg, Nationaal Archief, CC0 (reused, W43/W45/W46; new use on P4 — Kinderdijk is in South Holland, the same province as De Kuip).
- P5 tropical bay, no people (`strand.jpg`): File:Nagtabon Beach, Puerto Princesa (Unsplash).jpg, Elise Iovenko, CC0 (reused, W47).
- P6 chart is OEFENDATA (invented practice data, labelled as such on the page).
- P7 bookshop stacks (`boeken.jpg`): File:Heaps of books (Unsplash).jpg, Cristina Gottardi, CC0 (reused, W47).
- P8 fountain pen on journal (`pen.jpg`): File:Fountain pen on a journal (Unsplash).jpg, Aaron Burden, CC0 (reused, W47).
- Not used in this issue (present in `assets/` from the reused set): `westertoren.jpg`, `herfstbos.jpg`, `zakhorloge.jpg` (all CC0).
- Rejected, not used: a black-and-white Dam-square arrival photo (Joop van Bilsen / Anefo, CC0) — prominent blackface-era Pieten in the frame, tone risk for a 2026 paper. All De Kuip / Stadion Feijenoord photo candidates found on Commons (searched 2026-11-16) were CC BY / BY-SA (not PD/CC0) — P4 uses Kinderdijk instead. Full record: `assets/CREDITS.md`.

## 6. Readers' corner — honest note

No real reader letters / best P8 texts are known to have arrived (F-MAIL rule: only letters the user sends directly count; none received at cut-off). The corner prints a clearly labelled editor's example (`Anna (voorbeeldbrief van de redactie)`) PLUS on-page disclosure in Dutch (`Ter perse: nog geen echte brieven of beste pagina-8-teksten binnen — daarom dit voorbeeld; belofte naar VOL.6.`) and Chinese (`截稿时未收到真实来信或第 8 版最佳作文，刊登示例信，承诺顺延 VOL.6。`) plus invitation line. Promise carried forward to VOL.6. If real letters arrive later, the corner must be rebuilt. W47 promises honoured: Champions League Tue 24 Nov Real Madrid–PSV + Feyenoord–FC Porto (as a preview — see §4 debt, no invented result), Sun 29 Nov Feyenoord–Ajax (preview), Pakjesavond 5 Dec preview, letters + best essay (editor's example + disclosure, rolls to VOL.6).

## 7. Build / reproduce commands

Build dir `production/2026-w48/core-nl/` (copied from the W47 core build; `bslib4.py` foot() VOL.4 → VOL.5; `render.py` print PDF name `De-Lucerna-VOL5.pdf`):

```
cd ~/workspace/weekly-git/production/2026-w48/core-nl
~/workspace/weekly-git/tools/venv/bin/python run.py      # one process: content12 -> 34 -> 56 -> 7 -> 8
~/workspace/weekly-git/tools/venv/bin/python render.py   # cards + print PDF (cairosvg + pypdf)
~/workspace/weekly-git/tools/venv/bin/python ~/workspace/weekly-git/tools/occlusion_audit.py svg/
~/workspace/weekly-git/tools/venv/bin/python ~/workspace/weekly-git/tools/p8.py extract --p8 svg/p8-toets.svg --total 150
~/workspace/weekly-git/tools/venv/bin/python ~/workspace/weekly-git/tools/webpdf.py svg De-Lucerna-VOL5-web.pdf
~/workspace/weekly-git/tools/venv/bin/python ~/workspace/goals/lucernaread-social-media-operations/hidden_files/w48/scratch-nl/export48.py  # regenerates 2026-w48-nl-zh-cn.text.md (see exporter note)
```

Deliverables in the core dir: print PDF `De-Lucerna-VOL5.pdf` 13,816,023 bytes, sha256 `67ad1cfe4cbb8765468048ecbc6c5b6ea84cf51a01f68880793acd411bc3f1b2`; web PDF `De-Lucerna-VOL5-web.pdf` 1,826,411 bytes (< 7 MB), sha256 `4546f12d8bc26334b35f5ed25b34be36a3481478b3d576a78963ef87c15f455e`; both 8 pages, 1462.5 × 2025 pts. `svg/`, `cards/`, `WEEKLY-KIT.md`, `ABSTRACT.txt`, `2026-w48-nl-zh-cn.text.md` 43,489 bytes, sha256 `6e54140f9f7549d30becc5b2c8496ab31632aa7ac3cccc70a6b83f242c928406` (exported from the production source, never from PDF).

Geometry notes (final build 5): P1 headline flow ends col 2 y=1380 (bottom 1828); P1 mini-feature ends y=2298 (bottom 2300); P1 quiz ends col 3 y=2491 (bottom 2560). P2 feature ends col 1 y=1034; P2 col-3 stack ends 1447.25. P3 feature ends col 1 y=809; P3 col-3 ends 1106.6; P3 exercises end col 2 y=2436. P4 feature ends col 1 y=845; P4 col-3 (HET PROGRAMMA box) ends 1265.6; P4 exercises end col 2 y=2288. P5 main ends col 1 y=1280; P5 col-3 ends 1335.6; P5 exercises end col 2 y=2317. P6 main ends col 1 y=1062; P6 chart ends 665, content to 689.86; P6 col-3 ends 1000.0; P6 exercises end col 3 y=1926. P7 columns end A2 1160 / B1 1222 / B2 1371 (bottom 1560); P7 col-3 stack ends 1927.5 (< 1937); P7 photo ends 1891.8. P8 exercises end col 3 y=749 (bottom 1252); P8 pen photo placed at (1439.5, 764.7), ends 1062.1; P8 answers flow ends col 3 y=2458 (bottom 2560). No FLOW OVERFLOW / HEAD TOO WIDE in any build.

Exporter note: the W48 exporter (`hidden_files/w48/scratch-nl/export48.py` + `stub_bslib48.py`) is the W47 exporter with paths/dates/VOL updated (CORE → `production/2026-w48/core-nl`, header VOL.5 · 2026-W48, output `2026-w48-nl-zh-cn.text.md`); the recording stub loads the real `bslib4.py` (identical layout math/registry/wrap), replaces the draw surface with a recorder, and re-exports the real REG. Same deliberate superset vs W46: paragraph facts / agenda / PAS OP / disclosures ARE included; furniture (masthead, top strip, band, bylines, captions/credits, footers) and the P8 answers block are excluded. Format rules: header `# De Lucerna · 荷兰语周报 VOL.5 · 2026-W48`; `## Pagina N` sections; `## ` for titles/heads; `### ` for box titles; gloss as `> {s}` without the 译注｜/讲解｜ prefix; exercises `N. [LEVEL · 类型] body — 答案：key（note）` + ` [instr]`, writing omits the note; match headers `141–144. [B2 · 词汇配对] 把词和释义配对` + per-item lines with the key letter; golden sentences `> «quote» — Chinese (Pagina N)`; word-of-week `«term»: definition`.

## 8. Self-proofread record

Two full rounds, both over the rendered cards (all 8, viewed) + the full print-PDF text + all 150 keys re-verified against the printed text/charts.

- **Round 1** (build 4, 2026-11-16): 7 issues found, all fixed in source, full rebuild:
  1. Occlusion audit 7 × TEXTX on P7: golden quote #1 (918.7px > 873px column) wrapped to 2 lines and its Chinese translation spilled into quote #2's slot. Fix: shortened the quote to «Op dinsdag 24 november is het Europees voetbal» (verbatim substring of P1 para 1), Chinese shortened to match.
  2. Orphan sweep class (a) 1: P7 B2 bridge left a lone 。 on line 4. Fix: bridge width 422.5 → 370px (scan: 350–400 wraps to 4 lines with a 2–3-char tail; 405+ leaves lone 。); same height, no layout shift.
  3. Orphan sweep class (b) 1: P5 gloss wrapped with '）集。' at a line start. Fix: reordered the gloss list (de aflevering moved 2nd); all senses kept, now wraps 4 clean lines ending '项目、考验。'.
  4. Ex 21: answer Ozosnel is printed only on P3, but the exercise sits on P2 ("用第 2 版的数字和名字填空") — unverifiable from P2. Fix: replaced with "De hele week heet ___." (Black Week, printed on P2).
  5. Ex 30: "De stoomboot meerde aan om..." with key 12:00 — the issue prints only "vanaf 12:00 uur op tv" (TV time), not a mooring time. Fix: reworded to "De intocht in Grave is op tv vanaf..." (key B unchanged).
  6. Ex 31: "De boot in Amsterdam vertrok om..." — the boat arrived at De Omval 10:15, it did not depart then. Fix: "kwam aan om..." (key C unchanged).
  7. Ex 44: "Het programma in Grave duurde van 12:00 tot 16:00 uur: ___ uur." (key 4) — 16:00 appears nowhere in the issue. Fix: "Van 13:00 tot 18:00 uur: ___ uur." (key 5; both times in the SINTERKLAAS IN CIJFERS box).
  - Adjudicated non-defects (not fixed, verified by ink probe on the rendered cards): 6 creambox flags (P1 CREAM-RIGHT title 7.8px inside the box edge vs the tool's 8px threshold; P2/P5/P6 CREAM-BOTTOM ≤1.5px, Chinese last lines) — pixel probe of the strips below/right of each box found **0 ink pixels** in all 4 strips; the P5 class-(b) case is the same gloss item fixed in (3) above. Same adjudication class as W47.
- **Round 2** (build 5, 2026-11-16, final): all 8 cards re-viewed; full print text re-read (2,432 lines); all 150 keys re-checked against the printed text, charts and boxes (grammar drills checked for form, fact items for a printed source, arithmetic re-added: 42+31+15+12=100, 42+31=73, 23 Nov→5 Dec=12 days, 13:00→18:00=5 hours, 2009→2026=17 years); 8 golden sentences verified verbatim against their source pages; directory/agenda/IN HET KORT page references verified; P8 model essay 99 words re-counted. **Zero issues.** Round 2 is the sign-off round.

## 9. Gate outputs (final build 5, 2026-11-16)

- `run.py`: TOTAL 150; by page 10/18/18/18/18/18/12/38; by level A2 46 / B1 73 / B2 31; by type 完成句子 65 / 单选 44 / 词汇配对 8 / 判断对错 7 / 造句 8 / 完形单选 13 / 翻译 4 / 写作 1; model words 99; zero FLOW OVERFLOW / HEAD TOO WIDE. Log `hidden_files/w48/scratch-nl/build5.log`.
- `render.py`: 8 cards + print PDF 13,816,023 bytes. Log `render5.log`.
- `occlusion_audit.py svg/`: selftest OK (all 6 planted classes fired, clean controls silent); **0 flags**. Log `occlusion5.log`.
- `p8.py extract --p8 svg/p8-toets.svg --total 150`: noted set **150 of 150**.
- Orphan-punctuation sweep (both classes, all 8 SVGs): class (a) **0**, class (b) **0**. Log `orphan-sweep4.log`.
- Creambox/page-edge audit: 6 flags, all adjudicated false positives — ink probe (PIL, rendered cards) found **0 ink pixels** in the strips below the P2/P5/P6 box bottoms and right of the P1 title. Logs `creambox3.log`, `ink-probe3.log`.
- `webpdf.py`: web PDF 1,826,411 bytes (< 7 MB), 43,464 text bytes. Log `webpdf3.log`.
- Web vs print text layer: `pdftotext` byte-identical (43,464 bytes each); PyMuPDF position-sorted comparison, all 8 pages positional diff **0** / multiset diff **0** (6,491 tokens). Logs `print-text.txt`, `web-text.txt`, `webprint-pymupdf-final.txt`.
- P8 answer font (PyMuPDF, print PDF p.8, answers zone): min **10.12pt**, median **10.12pt** (floor 9.75pt). Log `p8-fontsize-final.txt`.
- `freeze.py baseline`: **8/8 SVGs byte-identical** (repointed files: none); core integrity: shipped core SVGs unchanged by the run. Log `freeze3.log`.
- `export48.py`: `2026-w48-nl-zh-cn.text.md` 43,489 bytes; 142 single-exercise lines + 2 match headers + 8 match items = **150**; 8 golden lines; 6 gloss lines. Log `export48-3.log`.
- Render lock: acquired 15:59 UTC 2026-11-16 after waiting since ~13:03 UTC (lock live the whole time, never removed by this builder); every render step started only with available ≥ 1.2 GB (checked before run.py / render.py / webpdf.py each time); lock released 17:00 UTC 2026-11-16 immediately after the final render, verified gone.
- No EPERM / Disk quota exceeded encountered in this build; no other line's processes touched; no W43/W45/W46/W47 files touched.

## 10. Delivery note

Files only, in `production/2026-w48/core-nl/`. No push, no insert, no `lint.mjs --write`, no Discord, no chat dumps. NOT inserted into the weekly repo — coordinator inserts serially. Fan-outs built from this frozen core. The §4 verification debt (Nations League / round-13 / Champions League / Klassieker scores) is an open item for a post-2026-11-29 patch decision.

## 11. §1.1 visual-spec audit (final build 5, against the shipped SVGs/cards)

- Palette/fonts: newsprint `#fbfaf6` page, cloth-green `#37402f` header bands, olive `#46581f` accents, cream `#f0eee5` boxes; Newsreader for Dutch target text (incl. the UnifrakturMaguntia masthead), Noto Serif CJK SC for Chinese — confirmed on all 8 rendered cards.
- Layout: 8 pages, 1950×2700, 4 columns; masthead `De Lucerna` + `荷兰语周报 VOL.5` on P1; every page carries the footer strip (`De Lucerna　荷兰语周报 VOL.5　LUCERNA DUTCH WEEKLY` + `第 N 版／共 8 版`, N = 1–8, verified on all cards) and the level kicker in the top band.
- Images: one PD/CC0 image per page (P1–P5, P7, P8 photos + P6 program-drawn OEFENDATA chart), each with a caption and a credit line naming the source; no image carries text; no halftone.
- Reader-facing cleanliness: no internal labels, no week/language codes, no repo links, no SOP/proofread wording anywhere on the pages (checked in the full print text); the readers' corner example is explicitly labelled as an editor's example in both languages.
- P8 answers zone ≥ 9.75pt floor: measured 10.12pt min/median (see §3/§9).
- Cover-relevant: P1 headline 34 chars ≤ 56; the P1 lead and the 6 secondary stories are the cover inputs (cover.json is the coordinator's step, not this build's).
