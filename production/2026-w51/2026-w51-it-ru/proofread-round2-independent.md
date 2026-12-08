# Independent proofread — round 2 — 2026-w51-it-ru (build 2)

- Edition: `2026-w51-it-ru` — Italian target text, Russian explanations. VOL.8, 14–20 dicembre 2026.
- Proofreader: independent, round 2. All checks re-run from scratch; nothing taken on the builder's word.
- Date: 2026-12-08 (EST). Scratch: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-it-ru-r2-dec08` (all logs there).
- Tools: `/home/hatch/workspace/weekly-git/tools/`; Python only `tools/venv/bin/python`. No git actions taken; no other edition/week/core touched; no Discord.

## 1. SHA verification — all match the builder's claims exactly

| File | Size | SHA-256 | vs claim |
|---|---|---|---|
| `La-Lucerna-VOL8-it-ru.pdf` (print) | 504,506 B | `f9c7b9c54b2efe52c986259e3270d5bc9dde2051dae32762abb5a6dafaf50373` | match |
| `La-Lucerna-VOL8-it-ru-web.pdf` (web) | 1,107,557 B | `8ca4429eb883a7829c8b695789718011f283ae0a851e9802d4b9964869583ef2` | match |
| `2026-w51-it-ru.text.md` | 57,745 B | `7c994a7bb4c85be6096b95a156a3ce42d42bea5eaf9c6cf878a8fef32bf5a7ea` | match |
| `ABSTRACT.txt` | 407 B | `1f4d2255759c76ebf8fef7118ffc54f1d214d2e4f7ccc90f54553e73910cfd7d` | match |

SVG hashes (8/8 match KIT §5, re-verified after every gate run — nothing moved):

| Page | SHA-256 |
|---|---|
| p1-prima | `462b027671a9020e0e94d3790fc0666c51d7b2051ee7e5ffbd0a1dc814ebbdd0` |
| p2-vita | `2262b71690afd46d4ecefc131f30abf5c4b1fe1ed9e7edb6ca5d2092e484a913` |
| p3-cultura | `1f715c6d588a3f3d4791e2357cc2f06721b737af30d4895a88164f74debd3a1b` |
| p4-sport | `24cd0515524c4e806badb790d41903ed9b5ac8974c294aa934b012f899c9e682` |
| p5-giovani | `e69f1ead2a48977b8d9559365ec4a2a8fcf51b53274c2cac69b2f239a70a894f` |
| p6-approfondimento | `180b688cc0e02adcd04619ac8d195c4b178404810a016ff05d3bb68a68be0338` |
| p7-lingua | `490bb399b4c461f793a8cfbe495ac035607315d6d5d739bb4ad3ca1602664a72` |
| p8-valutazione | `2b98336a4f0c7e2cb4f0eca48ef389c8a83afee1e836eb132fcb2b590dfff9dd` |

Card PNG hashes (8/8 match KIT §6 first-16): p1 `18e3a936600ee41b`, p2 `ee8578afb716ff49`, p3 `cf2c0c1c931983ba`, p4 `eb7ae4dba0702245`, p5 `f18f069b2b80398e`, p6 `ea85551f018c4f7b`, p7 `d1abb646e74d3165`, p8 `66a19acedd839a67`.

## 2. Gates re-run — what was actually run and what each returned

**On `checks.py`: no edition-local `checks.py` exists for this edition** (`ls checks.py head_check.py` in the edition dir: both absent), and **no `checks.py` exists anywhere under `tools/`** (grep of `tools/*.py`/`*.md` finds only a mention inside `tools/gates-zh-tw.py`; `run_build.py` contains no "checks" string). `tools/gates.py` is W47-specific (hardcoded W47 nl, VOL.4) and was not used. The builder's "checks.py: PASS" line is therefore unsupported by any file I could find, and I do **not** repeat it. The gates actually run, each in the scratch dir, are:

| Gate | Command / log | Result |
|---|---|---|
| run.py reproduction (scratch copy) | `run-copy/run.py` → `run-r2.log`; repro SVGs vs edition `sha256sum -c` | rc=0; TOTAL 150; by page 10/18/18/18/18/18/12/38; by level A2 46 / B1 71 / B2 33; model words 87; **0** FLOW OVERFLOW / 0 HEAD TOO WIDE / 0 NOSPACE; repro SVGs 8/8 byte-identical to edition |
| freeze baseline | `freeze.py baseline --build core-it --core-svg core-it/svg` → `freeze-baseline-r2b.log` | rc=0; **8/8 SVGs byte-identical**; shipped core SVGs unchanged by the run |
| freeze diff | `freeze.py diff --core-svg core-it/svg --edition-svg svg` → `freeze-diff-r2.json` | rc=0; added CJK 36, all U+3000; added Latin 199 — adjudicated below |
| p8 extract | `p8.py extract --p8 svg/p8-valutazione.svg --total 150` → `p8-extract-r2.log` | rc=0; noted set **150 of 150** |
| p8 compare | `p8.py compare --core-p8 … --edition-p8 … --total 150` → `p8-compare-r2.log` | rc=0; status **CLEAN**, missing=[] extra_count=0 uncertain=[] **keydiff=[]** |
| occlusion audit | `occlusion_audit.py --json … svg/` → `occlusion-r2b.log` | rc=0; selftest OK (all 6 planted classes fired, clean controls silent); **0 flags** |
| boxtitle check | `boxtitle_check.py <edition>` → `boxtitle-r2.log` | rc=0; 32 titles, 334 body lines, **0 DEFECT, 0 OBSERVE, 0 marginal** |
| spill sweep | `spill_sweep.py <edition>` → `spill-r2.log` | rc=0; 29 boxes, 133 candidates, **0 SPILL**, 133 OBSERVE |
| head check | `head_check.py run-r2.log` → `headcheck-r2.log` | rc=0; **HEAD CHECK PASS, 0 defects** |
| PDF text layers | `pdftotext` plain + `-layout`, print vs web, slim vs fat | print == web **byte-identical** (54,019 B both); slim == fat **byte-identical**; both 8 pages, 1462.5 × 2025 pt |
| P8 min font | PyMuPDF spans on P8, print + web | min span size **9.75 pt** (floor met) |

Note on the freeze-baseline log: my first invocation passed the edition dir as `--build` by mistake and returned rc=1 with edition-vs-core DIFFs (expected — it reproduced the edition, not the core). That run is `freeze-baseline-r2.log` and is **not** a gate result. The correct invocation (`--build` = core-it) is `freeze-baseline-r2b.log`, rc=0, 8/8 identical.

### Freeze-diff adjudication (added CJK 36, added Latin 199)

- Added CJK: 36 × U+3000 (ideographic space, used as the fan-out separator) — explanation-layer only.
- Added Latin 199: inspected every string in `freeze-diff-r2.json` (`freeze-diff-adjudication.txt`). All are **re-flow fragments, not new Italian target text**: P8 key runs split differently from the core's whole-key strings (e.g. core `1. 16 — Il Dunesday in Italia è il 16 dicembre` vs edition `1. 16 — Dunesday ` + continuation runs); P1–P7 fragments of Russian gloss notes that quote Italian words (e.g. `— la tredicesima · il saldo · la baita · il cenone · la tregua.`), split header runs (`VOL.8` from `SETTIMANALE ITALIANO VOL.8`), and P7 quote fragments (`Big `, `Dunesday `, `X Factor `) from the FRASI DELLA SETTIMANA lines, which the core holds as whole strings. The removed strings are the corresponding core whole strings. No Italian target sentence was added, removed, or changed: the substantive check (all 150 keys verified against stems in §4, plus p8 compare CLEAN) stands.

## 3. Build-2 fixes — verified on the rendered cards, not just in source

1. **P7 Manzoni NOSPACE — FIXED.** Card p7 viewed: the Manzoni portrait (Hayez) sits cleanly below ex. 108 in the B1 column with its caption ("Alessandro Manzoni, l'autore dei «Promessi sposi»: la lingua italiana è anche la sua. Foto: Francesco Hayez — Wikimedia Commons, dominio pubblico") fully inside the page; the B1 bridge is 3 lines at y=594.9/624.7/654.4 ("Примечание — после «è bello che», «spero che», «penso che» — congiuntivo presente: sia, porti, vinca."). run.py reports 0 NOSPACE.
2. **P8 keys FLOW OVERFLOW — FIXED.** Card p8 viewed: all three key columns end with clear space above the footer; last key `73. tesoretti` in column 2, key `150. ✓` in column 3. Measured (§6), not flow-cursor. run.py reports 0 FLOW OVERFLOW.

## 4. Full text read-through (P1–P8, from SVG `<text>` dumps, 3,642 elements)

All 150 exercises read against their stems; **all 150 keys verified** (spot-checked keys in the dump: 56 più, 57 meno, 59 meglio, 63 sono arrivati, 64 abbiamo guardato, 85 C, 86 B, 87 B, 113 A, 114 A, 116 A, 121 B, 125 B, 126 B, 128 A, 129 B, 130 A, 131 A, 132 A, 133–136, 137–140, 141–144, 145–149, 150 ✓). Numbering continuous 1–150; per-page counts 10/18/18/18/18/18/12/38.

- **P1**: Dunesday headline; week diary LUN 14–DOM 20 consistent; IN BREVE consistent (Sanremo Fri 11 Dec; manovra commission close 16 Dec; derby Sun 13 Dec; Roma–Juventus Sat 19 Dec 20:45); quiz 7–10 answerable.
- **P2**: "Caro Natale" internally consistent; 11–28 all answerable from the text (17,8 mld; 216 €; 74 €; 16 Dec IMU; 18 Dec strike; 6 gennaio market close; matching 25–28 correct). Russian glosses correct.
- **P3**: Sanremo article; 29–46 all verified (23 Big; 24º Campione; 16–20 febbraio; Moretti; direttore; finalisti; vincitore; indiscrezioni; Campione; presenze; è uscito; cambia; vinsero; è stato; 44–46 sentence-building correct).
- **P4**: MD14 article + table + MD15 programme; arithmetic consistent (Lazio 36 = 11W+3D over 14 unbeaten; Roma 33, 3 behind; 36−33=3; table matches P6 chart exactly). Programme 10 games, weekdays correct. 47–64 verified (52–55 matching correct; comparatives/superlatives correct). The "— otto gol in una partita! —," dash pair is correct Italian parenthetical punctuation, identical in `core-it/content34.py:124`.
- **P5**: X Factor / Ballando; 65–82 verified (3 dicembre; Secondigliano; «Vivian»; sabato 19; 100 punti bonus; vincitore; inedito; contratto; tesoretti; semifinale; squadra; futuro forms; Vero/Falso 80–82 correct).
- **P6**: Manovra deep-dive + Serie A chart (matches P4 table exactly); timeline 3–4, 9, 10, 12–13, 16 Dec consistent; 83–100 verified (85: 36−33=3 → C; 86: 33+33=66 → B; congiuntivo 93–96 cambi/voti/trovi/decida).
- **P7**: Three grammar columns correct (futuro semplice; congiuntivo after è bello che/spero che/penso che; periodo ipotetico; "Non si dice «Se avrei tempo»" correct). ERRORI TIPICI all correct (martedì→mercoledì 16; Il→La manovra; 19→18 dicembre strike; 33→36 punti). FRASI DELLA SETTIMANA: all 8 quotes verified verbatim against the edition's own articles. LETTERE DEI LETTORI explicitly labelled "esempio della redazione" with the Russian disclosure that no real letter arrived in time — no invented reader letter. LA PROSSIMA SETTIMANA (VOL.9): "Natale venerdì 25 dicembre" correct. 101–112 verified.
- **P8**: 113–150 all verified against stems and keys. Model text: 87 words by whitespace-token count (86 without the "–" token) — consistent with the builder's count; not an issue. Reading passage C dates all correct (16 Wed, 17 Thu, 18 Fri, 19 Sat).

Italian target text: correct Italian throughout, including the grammar columns (which are the teaching content). Russian explanations: correct Russian throughout (glosses, bridges, E TU boxes, P8 key notes). Two register/typography questions checked and resolved as non-issues: (a) "« la tredicesima »" with spaces inside guillemets is in the **core** itself (`core-it/content7.py:90`); (b) Russian "Прочитай…" (ты) in quiz bridges vs "Напишите…" (вы) in E TU boxes is exact W50 it-ru precedent (same strings in `2026-w50/2026-w50-it-ru/content12.py:146,250`, `content34.py:63,190`, `content56.py:64`).

## 5. Dates / weekdays — all verified against the calendar

`TZ='Europe/Rome' date -d` for 3, 4, 5, 6, 7, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 25 Dec 2026; 7 Jan 2027; 16, 20 Feb 2027; 15 Oct, 28 Oct 2026. Every weekday claim in the edition matches (X Factor Thu 3 Dec; Ballando semifinal Sat 5 Dec; F1 Sun 6 Dec; MD14 Mon 7 Dec games; Sarà Sanremo Fri 11 Dec; derby Sun 13 Dec; Dunesday Wed 16 Dec; Özpetek Thu 17 Dec; strike Fri 18 Dec; Ballando final Sat 19 Dec; Atalanta–Napoli Sun 20 Dec; Natale Fri 25 Dec; tregua ends Thu 7 Jan 2027; Sanremo Tue 16–Sat 20 Feb 2027; DPB Thu 15 Oct; CdM Wed 28 Oct).

## 6. Arithmetic — all verified

36−33=3 (ex. 85, Lazio–Roma gap); 33+33=66 (ex. 86); Lazio 36 pts = 11W+3D unbeaten over 14; 6.558 emendamenti; 144.028 presenze; 17,8 mld / 9,2 mld / 216 € / 74 € (Caro Natale); 57,4 mld tredicesime; 146,3 mld Fondo sanitario (+3,4).

## 7. Facts — fresh-checked against 2026-12-08 sources, all confirmed

- **Serie A MD14**: all 8 played results + Monday games exactly as printed (Bologna–Roma 1-0 Pobega 44'; Monza–Como 2-0; Frosinone–Inter 4-4; Napoli–Lecce 0-1; Genoa–Torino 2-2; Lazio–Atalanta 2-2; Juventus–Udinese 4-0; Milan–Parma 1-0 Jashari 83'; Venezia–Sassuolo 2-1, Fiorentina–Cagliari 3-1 Mon 7 Dec). Table Lazio 36 unbeaten, Roma/Inter/Milan 33. Sources: williamhillnews.it, tuttoatalanta.com, tuttomercatoweb.com, italiansoccerseriea.com, bettingstats.org, publish0x.com.
- **X Factor 2026**: Alex Fontana, 27, Secondigliano, Jake La Furia's team, 20th edition, final Thu 3 Dec at Unipol Forum Assago, 7,500+ spectators, Warner contract, Mad-Dog 2nd, Patrizia Napolano 3rd, Giacomo Calò 4th, inedito "Vivian", ten years of music. Sources: ecampania.it, sisal.it, metrotoday.it, billboard.it, musicattitude.it, corrierealpi.it (ANSA), radioglobo.it.
- **Dunesday**: Dune – Parte Tre and Avengers: Doomsday both in Italian cinemas Wed 16 Dec 2026, US Fri 18 Dec; Dune closes Villeneuve's trilogy (Dune Messiah); Barbenheimer 2023 parallel. Sources: culturera.com, recenserie.com, velvetcinema.it, theapexsphere.com.
- **Ballando semifinal Sat 5 Dec**: Anna Safroncik + Leonardo Lini won the first semifinal, all three tesoretti (unprecedented), 100 bonus points, 1st in general standings (604 pts); final Sat 19 Dec; second semifinal Sat 12 Dec. Sources: fattitaliani.it, ilcorrieredibologna.it, newscinema.it, gazzettadigenova.it, kisskiss.it.
- **Sanremo Giovani 2026**: six finalists + songs exactly as printed; final Fri 11 Dec on Rai 1 «Sarà Sanremo» 21:30, Teatro del Casinò; winner becomes 24th Campione. Sources: allmusicitalia.it, arte.icrewplay.com, claudiocirillo.com, radiofm.biz, gogomagazine.it, hot-news.it.
- **Sanremo 2027**: 16–20 Feb 2027, 77th edition, Teatro Ariston, Stefano De Martino host + artistic director, 24 artists (23 + Giovani winner), Big announced Fri 11 Dec 21:30 on Rai 1 with Mariasole Pollio. Sources: allmusicitalia.it, culturera.com, holiday.it, raipubblicita.it, lifestyleblog.it.
- **Moretti box office**: «Succederà questa notte» 144.028 presenze / €1.061.425, #1 by presenze weekend 3–6 Dec; «La notte delle fragole» (Ficarra e Picone, dir. Alessandro Genovesi) 142.325 presenze / €1.062.022, #1 by incassi; Cinetel ranks by presenze from 1 Dec 2026; film out 3 Dec with Jasmine Trinca and Louis Garrel. Sources: ANSA via mattinopadova.it/ilnordest.it, cinecittanews.it, cineguru.it, boxofficebiz.it, vivere.it.
- **Manovra 2027**: ~26 mld; DDL presented to the Camera 30 Oct 2026, A.C. 3174-bis, **157 articoli**; CdM approved 28 Oct 2026 (n.195); IRPEF 33% extended to €55,000 (art. 9); forfettario 85k→100k (EU authorisation pending for the IVA part — matches the edition); Fondo sanitario €146.3 mld (+€3.4 mld); exactly 6.558 emendamenti presented; ~700 segnalati ("circa 700" in the edition is consistent with the ~700 cap reported); Dec 10 deadline for government/rapporteur amendments; Aula approdo Fri 18 Dec; votes in commission from 3 Dec. Sources: grnet.it, pillar.it, marcomatteocci.com, szconsulting.it, vbrgroupsrl.it, ripartelitalia.it, misterlex.it, businessonline.it, studiopiccione.it, qualenergia.it, thepostinternazionale.it, lanotteonline.it.
- **Meloni / Atreju / caro energia**: Giorgia Meloni announced at Atreju on Sat 5 Dec 2026 a new ~€2.5 mld intervention on household energy bills, ready in the coming weeks. Sources: qualenergia.it, ilpoliticoweb.it, ANSA (5 Dec 2026), Il Messaggero.
- **F1 Abu Dhabi Sun 6 Dec**: Antonelli 3rd, world champion (title already secured; 10 wins, 18 podiums, youngest champion, first Italian since Ascari 1953); Verstappen won the finale. Sources: formula1.com, f1grandprix.motorionline.com, oasport.it, dailyvoa.com, sportal.it.
- **Caro Natale (Facile.it / Consumerismo No Profit)**: €17.8 mld total (+8.4%); gifts €9.2 mld, €216/person (+6%); cenoni €74/person (+17%); panettone €5.49–13.99/kg; heating +26% (€1,016 Oct–Mar, 646 Smc); survey EMG 16–20 Nov 2026, 1,501 respondents. Sources: facile.it, foodaffairs.it, borsaitaliana.it (Radiocor 5 Dec), icorrieridelrisparmio.it.
- **Tredicesime**: €57.4 mld net (Confcommercio, vs 55.8 in 2025). Sources: ripartelitalia.it, imprese-lavoro.com, lombardialive24.it.
- **Özpetek «Nella gioia e nel dolore»**: out Thu 17 Dec 2026, Vision Distribution; diva Adriana Parigi, friends, hidden love. Sources: cinecittanews.it, italyformovies.it, boxofficebiz.it, musiculturaonline.it.
- **Mercatino in Duomo**: 78 casette, open daily 9–21 until 6 Jan 2027. Sources: comune.milano.it (4 Dec 2026), radiolombardia.it, sudovestmilano.it.
- **Strike / tregua**: Fri 18 Dec national 24h freight strike (USB Lavoro Privato), overtime block 15–19 Dec; Christmas tregua 18 Dec–7 Jan. Sources: sindacato.it (MIT observatory, updated 8 Dec 2026), napolike.com, milanworld.net. The edition's split (bus/metro/taxi from 17 Dec; trains/planes/roads from 18 Dec) is not contradicted by the sources found.

Not separately web-verified: Coppa Italia "direttamente ai rigori" rule (plausible per current Coppa rules); image credits (Mina Sanremo 1960; Hayez Manzoni portrait; Vermeer letter-writer; Zajicek 1908 Am Hof; Joe Mania dunes; Austin Neill stage photo). Neither is flagged: the first is a rules statement consistent with the current format, the second are standard public-domain credits.

## 8. D2 junction scan — no defects

Full scan of adjacent same-baseline text runs on all 8 pages (`d2_junction_scan.py`, PIL true-ink measurement with the build's own fonts): 181 pairs scanned. 22 pairs measured −0.1 to −0.5 px (sub-pixel) and 10 spaced junctions measured <4 px (tightest 0.1–0.2 px in the P8 RISPOSTE header line; 3.6 px in the "— СТРАНИЦА n —" separators). All were adjudicated against 4× crops of the rendered cards (`p8-header-1382.png`, `p8-sep-1422.png`, `p1-quiz-2348.png`, `p4-prog-1140.png`): the spaces are visibly present and the joins are clean ("RISPOSTE — ОТВЕТЫ — по страницам: найди свой номер"; "— СТРАНИЦА 1 —"; "БЛИЦ-ВИКТОРИНА"; "ПРОГРАММА 15-ГО ТУРА (11–14 ДЕКАБРЯ)"). The measurements are sub-pixel/font-metric artifacts, not visible defects. D2: **0 defects**.

## 9. P8 last baseline — MEASURED (PDF span origin + SVG text y)

PyMuPDF on the print PDF, page 8 (`p8-baseline-r2.log`):

- "73. tesoretti — tesoretti =" span origin: **(403.875, 1905.69 pt)**, size 9.75 pt → 1905.69 pt × 4/3 = **2540.92 SVG units**, exactly as the builder claimed. SVG `<text>` y for the same element: **2540.92**. Guide 2560 → margin **19.08 SVG units / 14.31 pt**. Thin but real; the keys end 19.08 units above the guide and the footer text sits at y=2624, well clear.
- Same values on the web PDF (identical span origin). P8 min font 9.75 pt on both PDFs.

## 10. Cards — all 8 viewed

p1–p8 viewed in full. No overflow, no overlap, no footer intrusion, no clipped image, no missing caption on any page. P7 Manzoni portrait and P8 keys bottom verified visually (§3). The TO-FILL spots (5: Sanremo 2027 23 Big + Giovani winner; Serie A MD14 Monday games; Champions League MD6; Serie A MD15 results; manovra commission votes 16 Dec) are the known pending-fill state listed in KIT §2, to be filled by the fill round before printing — not proofread defects.

## Observations (not issues)

1. No `checks.py` exists for this edition or anywhere in `tools/` — see §2. The builder's "checks.py: PASS" line should not be carried forward as a gate result; the gates actually run are listed in §2.
2. "« la tredicesima »" spacing and the ты/вы mix are core text / settled W50 precedent (§4), not fan-out defects.
3. P1 "E poi? Venerdì 11 dicembre «Sarà Sanremo»…" refers to 11 Dec, before the 14–20 issue week — core text written from production-time perspective (paper built 7–8 Dec, TO-FILL), not a defect.

**Verdict: FINAL — 0 issues.**
