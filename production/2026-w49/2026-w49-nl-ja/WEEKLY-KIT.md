# WEEKLY KIT — De Lucerna, VOL.6 (Nederlands × Japanese, W49 fan-out)

## 1. Spec

- Issue week: Mon 30 Nov – Sun 6 Dec 2026; slug week `2026-w49`; frontmatter week `2026-W49`; weekStart `2026-11-30`, weekEnd `2026-12-06`. VOL.6 from `tools/tables.py vol 2026-W49`.
- Edition: fan-out build dir `production/2026-w49/2026-w49-nl-ja/`; slug `2026-w49-nl-ja` (Dutch target text, Japanese explanations). Built from frozen core `production/2026-w49/core-nl/` (core print `f2585fd7…`, 13,864,677 B — re-verified unchanged before building; core files never modified).
- Format: 8 pages, 1950×2700, 4 columns, newsprint `#fbfaf6`, cloth green `#37402f`, olive `#46581f`; Newsreader for Dutch target text; Japanese explanation layer in Noto Sans CJK JP / Noto Serif CJK JP (web PDF font subset list confirms `LucernaNotoSansCJKJP` + `LucernaNotoSerifCJKJP`). Masthead `De Lucerna` per `tools/tables.json` (nl article "De"). Pairing carried by the P1 subtitle slot + the pairing strip/footer on every page (`De Lucerna　オランダ語週刊 VOL.6　本文はオランダ語　解説は日本語` + `Nページ（全8ページ）`).
- P1 edition line is the Japanese form `オ ラ ン ダ 語 週 刊　VOL.6　PAKJESAVOND　TOP 2000` (36pt serif, olive, centred, spaced) — the Japanese reader-language pattern. Footers keep the same Japanese pairing strip.
- P1 headline "Zaterdag is het pakjesavond!" = 28 non-whitespace characters ≤ 56 (`tools/cover.mjs` LIMITS.headline, other class).
- Levels A2–B2. Explanation layer: Dutch target text + Japanese small grey notes, gloss bridges, exercise instructions, P8 answer notes, readers'-corner disclosure — all natively written in Japanese (not translated from the core's Chinese notes).
- P7 `HET WOORD` box title is set at 23pt (core size), `DE GRAFIEK` on P6 at 22pt, `VOOR OF TEGEN?` on P6 at 21pt. (Exporter note: see §7 — all three titles are at/above the exporter's 19pt `###` threshold, so ja exported 18 `###` on first pass.)
- F-MAIL: no real reader letters / best P8 texts are known to have arrived; the corner prints the core's labelled editor's example letter + disclosures in Dutch and Japanese, promise carried to VOL.7 (see §6).

## 2. Content per page (Dutch frozen from core; Japanese explanation layer only)

- P1 `Zaterdag is het pakjesavond!` (A2): Pakjesavond Sat 5 Dec; Sinterklaasjournaal last regular episode Fri 4 Dec 18:00, longer year review Sat 5 Dec, Sinterklaas departs Sun 6 Dec; new Sinterklaas Gijs Naber, first episode 2.3M viewers — a record; Top 2000 Stemweek from Mon 30 Nov 08:45; football preview + press-time disclosure. Word of the week `«pakjesavond»`. Numbers box, agenda, inhoud, IN HET KORT (`PAKJESAVOND · P.7`), lightning quiz. Exercises 1–10.
- P2 `Van Sinterklaas naar Kerstmis: de lichten gaan aan` (A2): Amsterdam Light Festival 15th ed. 26 Nov–17 Jan; Christmas Village Museumplein 3–27 Dec; Royal Christmas Fair The Hague 3–23 Dec 12:00–21:00; Magisch Maastricht 27 Nov–27 Dec; Valkenburg cave market 13 Nov–30 Dec, €9–11; Rotterdam Markthal Christmas weekend from Sat 5 Dec; 2nd Sunday of Advent Sun 6 Dec; Christmas holiday 19 Dec–3 Jan (background only). Four-word boxes MARKT / LICHT / IJSBAAN / ADVENT; WIST JE DAT; EN JIJ. Exercises 11–28.
- P3 `Sinterklaasliedjes in de hitlijst` (A2→B1): Single Top 100 week 47 — Pepernoot #41, Pietengym #57 (new), Zie ginds komt de stoomboot #94; Last Christmas #20→#13, Mariah Carey #38→#30, #1 Jamie Miller Babydoll; Gijs Naber / 2.3M / 26th season; Winter Efteling 16 Nov–31 Jan. SINTERKLAAS IN CIJFERS. Exercises 29–46.
- P4 `Speelronde 15 en schaatsen in Thialf` (B1): round 13 results (36 goals, no draws) + standings after 13 (PSV 29, Ajax 28, Twente 27, AZ 26, Feyenoord 25); round 14 preview (TO-FILL); round 15 preview (AZ–PSV Sat 5 Dec 20:00 topper on pakjesavond; Ajax–Utrecht Sun 6 Dec 14:30); KNVB Cup round 2 (1–3 Dec; Ajax–FC Den Bosch Thu 3 Dec 21:00; Feyenoord/AZ/PSV/NEC postponed to 16–17 Dec); Thialf World Cup 4–6 Dec; Europe MD6 preview (8–10 Dec). Standings box "DE STAND NA 13 RONDEN" with the conditional Klassieker sentence (build-10 core fix). TO-FILL box "UITSLAGEN: NOG NIET BEKEND" + Japanese disclosure. Exercises 47–64.
- P5 `Stemmen voor de Top 2000 — en de laatste surprise` (B1): Stemweek (voting Mon 30 Nov 08:45 – Mon 7 Dec 16:00; top 10 Mon 7 Dec 17:00–18:00; full list 14 Dec; 28th edition; first time fully on NPO 3 TV; new DJs); stembus route Delft→Middelburg→Heusden→Harderwijk→Volendam→Groningen Sat 5 Dec→Diepenheim Sun 6 Dec, daily 12:00–16:00; café concerts Ilse DeLange 1 Dec Goes, MEAU 3 Dec Baarn, Hiigo 6 Dec Zwolle; morning show **weekdays** 06:00–09:00; Expeditie Robinson ep. 6 Sun 6 Dec 20:00 RTL 4 (19 candidates from 1 Nov, Malaysia; **tot nu toe** three out by ep. 4); Spotify NL 21 Nov (Babydoll #1, Last Christmas #19, Pepernoot #22); surprise-making. JONGEREN IN CIJFERS; EN JIJ. Exercises 65–82.
- P6 `Kan het kabinet-Jetten blijven?` (B2): 12 Nov tax-plan crisis — D66+CDA with PRO+Volt bypassing VVD; Kamer 79–71 amendment, 76–74 whole plan; VVD voted against its own cabinet's budget; Yesilgöz "mislukt experiment"; 13–16 Nov crisis talks; trust restored Mon 16 Nov evening, D66/VVD/CDA continue, no fourth party; Sybrand Buma adviser ~1 month, does not negotiate himself; **an mkb package is coming but its amount is not yet fixed** (core build-9 fix of the fabricated €100M); structural 66/150 seats, Eerste Kamer approval still needed before year-end; `WAT GEBEURT ER NU?` section (Eerste Kamer votes mid-December, its VVD faction will vote for, mkb figures only with the Voorjaarsnota 2027); Sinterklaasfeest comeback. OEFENDATA chart (100 jongeren, invented practice data, labelled): surprise maken 38, cadeau kopen 27, Top 2000 stemmen 21, Robinson kijken 14. Exercises 83–100.
- P7 language: A2 pakjesavond words; B1 het perfectum; B2 als-zinnen. PAS OP clinic (4 errors). HET WOORD box: `«pakjesavond»`. Readers' corner: labelled editor's example letter + disclosures (see §6). 8 golden sentences, verbatim from this issue's own articles, each with a Japanese gloss and source page. VOLGENDE WEEK (VOL.7): Top 10 Mon 7 Dec, European football 8–10 Dec, letters + best P8 texts, Christmas markets continue. Exercises 101–112.
- P8: A cloze 8 (113–120), B general MC 8 (121–128), C reading about Sanne in Amsterdam + 4 MC (129–132), D sentence-making 4 (133–136), E translation 4 (137/138 Dutch→Japanese, 139/140 Japanese→Dutch), F match 4 (141–144: pakjesavond→c, surprise→d, stembus→b, gedicht→a), G dialogue cloze 5 (145–149), H writing 1 (150, model essay `Mijn week met pakjesavond en de Top 2000`, 100 words).

## 3. Measured exercise counts

- TOTAL 150; by page 10 / 18 / 18 / 18 / 18 / 18 / 12 / 38; by level A2 47 / B1 72 / B2 31; by type 文の完成 65 / 選択問題 44 / 対応付け 8 / 正誤判断 7 / 文を作る 8 / 穴埋め選択 13 / 翻訳 4 / 作文 1. Model essay 100 words (80–100 band).
- P8 answers: registry-generated, printed set 150/150 (`p8.py extract`, final build). Keys identical to core except 137/138, which are the translation-direction pair (Dutch→Japanese here; Dutch→Chinese in the core) — expected and gated.
- P8 chip counts: identical to the shared registry (same as core: A2 8, B1 24, B2 6) — the P8 card shows the same chip pattern as the other nl editions.
- P8 answer font size, measured with PyMuPDF on the print PDF, page 8: **10.12pt min** (SOP §1.1 floor 9.75pt — passes; core 10.125pt).

## 4. Trend/fact sources and verification debts

All facts are the frozen core's; no new facts were introduced and no fact was re-checked in this fan-out (per brief: do not redo trend research, do not change facts). Sources, verification and the correction history are the core KIT §4 (core-nl/WEEKLY-KIT.md), adopted unchanged:

- Eredivisie round 13 results + standings; round 15 schedule; KNVB Cup round 2; Thialf World Cup 4–6 Dec; European MD6 preview; Top 2000 Stemweek; Sinterklaasjournaal 2026 (Gijs Naber, 2.3M first episode, 26th season); Single Top 100 week 47; Christmas markets/festivals; Winter Efteling; Expeditie Robinson 2026; cabinet crisis 12–16 Nov 2026 (incl. the struck €100M fabrication — the mkb package has no amount yet).
- **Verification debt carried over unchanged from the core**: round-14 results (27–29 Nov), round-15 results (4–6 Dec), Champions League MD5 (24 Nov), Europa League MD5 (26 Nov) did not exist at build time (2026-11-23) and are not printed; the P4 TO-FILL box + P1 disclosure say so. Robinson ep. 5 (29 Nov) is closed by wording (`tot nu toe zijn er drie uit`). Open item for a post-6-Dec patch decision (coordinator).

## 5. Image credits (all PD/CC0, reused from the verified W43–W47 set — same as core §5)

- P1 Sinterklaas on horseback in Amsterdam (`sint-oud.jpg`): Anefo, Nationaal Archief, CC0.
- P2 Westertoren + canal (`westertoren.jpg`): Wim van Rossem / Anefo, Nationaal Archief, CC0.
- P3 canal boat (`gracht.jpg`): W. Punt / Anefo, Nationaal Archief, CC0.
- P4 1912 national team (`elftal1912.jpg`): Spaarnestad Photo, public domain.
- P5 tropical bay, no people (`strand.jpg`): Elise Iovenko, CC0.
- P6 chart is OEFENDATA (invented practice data, labelled as such on the page).
- P7 bookshop stacks (`boeken.jpg`): Cristina Gottardi, CC0.
- P8 fountain pen on journal (`pen.jpg`): Aaron Burden, CC0.
- Full record: `assets/CREDITS.md` (W48).

## 6. Readers' corner — honest note

No real reader letters / best P8 texts are known to have arrived (F-MAIL rule: only letters the user sends directly count; none received at cut-off). The corner prints a clearly labelled editor's example (`Bram (voorbeeldbrief van de redactie)`) PLUS on-page disclosure in Dutch (`Ter perse: nog geen echte brieven of beste pagina-8-teksten binnen — daarom dit voorbeeld; belofte naar VOL.7.`) and Japanese (`手紙も作文もまだなし — 例文。VOL.7へ。`) plus invitation line (`送ってください。VOL.7に掲載！`). Promise carried forward to VOL.7. If real letters arrive later, the corner must be rebuilt. W48 promises honoured: Pakjesavond Sat 5 Dec as headline/life main line; "more European football in December" (preview only — CL MD6 8–9 Dec and EL MD6 10 Dec fall after the issue week); readers' letters + best P8 texts in VOL.6 P7 (conditional — none arrived, so example + disclosure again, promise to VOL.7).

## 7. Build / reproduce commands

Build dir `production/2026-w49/2026-w49-nl-ja/` (copied from frozen core-nl; explanation layer rewritten per `scratch-nl-fanout/apply_edition.py` + `map-ja.json` / `const-ja.json` / `instr-ja.json`; proof-fix re-render under the shared lock with `scratch-nl-fix/render-fix.sh ja`):

```
cd ~/workspace/weekly-git/production/2026-w49/2026-w49-nl-ja
~/workspace/weekly-git/tools/venv/bin/python run.py      # content12 -> 34 -> 56 -> 7 -> 8
~/workspace/weekly-git/tools/venv/bin/python render.py   # cards + print PDF (cairosvg + pypdf)
~/workspace/weekly-git/tools/venv/bin/python ~/workspace/weekly-git/tools/occlusion_audit.py svg/
~/workspace/weekly-git/tools/venv/bin/python ~/workspace/weekly-git/tools/p8.py extract --p8 svg/p8-toets.svg --total 150
~/workspace/weekly-git/tools/venv/bin/python ~/workspace/weekly-git/tools/webpdf.py svg De-Lucerna-VOL6-nl-ja-web.pdf
~/workspace/weekly-git/tools/venv/bin/python ~/workspace/goals/lucernaread-social-media-operations/hidden_files/w49/scratch-nl-fanout/nl_textmd.py <edition-dir> <slug>.text.md ja
~/workspace/weekly-git/tools/venv/bin/python ~/workspace/goals/lucernaread-social-media-operations/hidden_files/w49/scratch-nl-fanout/gates_nl49.py ja
```

Measured fingerprints (all measured by this builder, 2026-11-24, proof-fix re-render — F-JA-1; supersedes the 2026-11-24 first-render build in the §9 history note):

| file | bytes | sha256 |
|---|---|---|
| print PDF `De-Lucerna-VOL6-nl-ja.pdf` | 18,092,346 | `bb7f8d7113385cf9c3c3262fd611db706bfa09a3ba38f79e510ffdd9eb75b29d` |
| web PDF `De-Lucerna-VOL6-nl-ja-web.pdf` | 2,151,450 (< 7 MB) | `d6e81a19c75d129730b32659cea0444b50878c625ac256a90e7a6cd12f265af9` |
| `2026-w49-nl-ja.text.md` | 49,094 | `604e94f39952c4105514b1aa65dabf859f933b870ff92213c426d69abb7f478b` |
| `ABSTRACT.txt` | 326 | `bc2203b7be3be48145e65230aea12b5b87950e82c9ea382f6ce52aad68a64ed7` |

Both PDFs 8 pages, 1462.5 × 2025 pts. SVG hashes: p1 `2cf9b488…`, p2 `6a2b2fea…`, p3 `7b19ced2…`, p4 `f19ad443…`, p5 `53fed6b6…`, p6 `e39cbeb2…`, p7 `e48cdc21…`, p8 `e89bc611…` (full values measured here by `sha256sum svg/*.svg`). Only p8 changed vs the first render (P8 S+V notes); p1–p7 byte-identical.

Geometry notes (final build, from `run-ja.log` — own measurements, not core values): P1 headline flow ends col 2 y=1357 (bottom 1828); P1-extra ends y=2264 (bottom 2300); P1 quiz ends col 3 y=2491 (bottom 2560). P2 feature ends col 1 y=1175; P2 col-3 ends 1433.6; P2 exercises end col 3 y=2407. P3 feature ends col 1 y=1092; P3 col-3 ends 1149.1; P3 exercises end col 2 y=2436. P4 feature ends col 2 y=362; P4 col-3 ends 1402.9; P4 exercises end col 2 y=2377. P5 main ends col 2 y=362; P5 col-3 ends 1378.1; P5 exercises end col 2 y=2495. P6 main ends col 1 y=1529 (bottom 1560); P6 chart ends 665, content to 689.86; P6 col-3 ends 1059.0; P6 exercises end col 3 y=1926. P7 columns end A2 1252 / B1 1318 / B2 1220 (bottom 1560); P7 col-3 stack ends **1869.5** (unchanged by the proof-fix round — ja had no P7 finding); P7 photo ends 1891.8. P8 exercises end col 3 y=844 (bottom 1252); P8 pen photo placed at (1439.5, 860.2), ends 1157.7; P8 answers flow ends col 3 y=2566 (bottom 2560 — see §8 note: not a defect, no overflow flag, last glyph baseline ≈2551, inside the bottom; visually verified on the rendered P8 card). No FLOW OVERFLOW / HEAD TOO WIDE in any build.

Exporter note: `nl_textmd.py` (scratch, this family only — not a shared tool) exports any raw line starting `HET WOORD`, `VOOR OF TEGEN?`, or `DE GRAFIEK` at size ≥19 as `###`; the ja titles (HET WOORD 23pt, VOOR OF TEGEN? 21pt, DE GRAFIEK 22pt) are at/above the thresholds, so ja exported 18 `###` on first pass, matching the core.

## 8. Self-proofread record

One full round by this builder over the rendered cards (all 8, viewed at 100 dpi) + the gate-verified `.text.md` (counts + `verify_nl` + residual scans; see the note below on the line-by-line read) + all 150 keys re-verified against the core registry via `p8.py compare`:

- **Gates** (see §9): all green on first run.
- **Visual**: 8/8 pages clean — no overflow, no overlap, no footer intrusion, no tofu blocks. P7 col3 (PAS OP / HET WOORD / BRIEVEN) ends well clear of the 1937 ZINNEN rule; the BRIEVEN invite is inside the box. P8 answers block fully legible; Q36 note reads `binnenkomen: komt binnen` (ASCII colon) on the P8 card.
- **150 keys**: `p8.py compare` vs core CLEAN, keydiff exactly [137, 138]; 150 keys identical to core except 137/138 (translation-exempt); arithmetic re-added (20−13=7, 38−30=8, 2.3−1.7=0.6, 41+57=98, 38+27=65, 38+27+21+14=100).
- **Language check**: explanation layer fully Japanese; zero simplified-only chars in any SVG `<text>` (gate); zero other-language fresh values (gate); the only Dutch in the explanation layer is quoted Dutch (gloss headwords, exercise stems) — intended. `VOL.5` 0 hits; `TODO`/`FIXME` 0 hits. Q74 note reads `finale = 決勝` (correct Japanese) on the P8 card. The `：` fullwidth colon survives only in the Japanese CJK notes where it is legitimate punctuation (per the family record — untouched).
- **Rework round (P7 col3 defect, 2026-11-23, previous builder; verified by this builder)**: the first-round self-check measured `P7 col3 ends 1957.0` — the mild form: the fixed ZINNEN rule at y=1937 passed just below the invite line inside the BRIEVEN box's bottom cream strip. Fix, per the ja-line precedent (shorten P7 col3 reader glosses; Dutch target text frozen, layout constants untouched): PAS OP gloss3 → "stemmenの過去分詞はgestemd。", gloss4 → "als節の後は動詞が先頭：blijf ik thuis。", HET WOORD gloss → "pakjesavond = パッケスアーフォント：12月5日の夜、大きなプレゼントの夜。"; this builder re-ran run.py (RC=0, TOTAL 150, `P7 col3 ends 1869.5`, 67.5px clear of the rule), rendered both PDFs under the shared lock, ran all gates (see §9, all green), viewed all 8 cards, and measured all KIT fingerprints (§7). Also in the same pass: Q36 answer note `binnenkomen：komt binnen` → `binnenkomen: komt binnen` (fullwidth colon copied from the core's Chinese note template; the note is Dutch-language only and the P8 key note already used `:`; applied identically in all 10 nl editions). The note renders on P8, so the p8 SVG carries the ASCII colon; p8.py compare is unaffected (noted-set + keys only) and still CLEAN with keydiff exactly [137, 138]. `verify_nl.py` (family scratch script, not a shared tool) gained a documented one-item exception for this single intentional literal change; all other Dutch literals verify frozen.
- **Observation (not a defect, core-inherited, no fix — Dutch layout frozen)**: on P3 the SINTERKLAAS IN CIJFERS box's last line "januari." sits just past the box's cream bottom edge (rect bottom 1149.1, "januari." baseline 1153.9, +4.8px) — geometry byte-identical in the finalized core-nl (same rect, same text position), which passed three independent proof rounds with zero issues; the line is fully legible, uncovered, overlapping nothing (occlusion 0 flags). Recorded here for the coordinator/independent proofreader; the fan-out does not alter frozen core layout.
- **Note on the text.md read (context hygiene, per the resume dispatch)**: the previous builder died at 23:31 UTC from a context-length error caused by reading full 432-line `.text.md` files line by line edition after edition. This builder therefore did NOT read the ja `.text.md` line by line; the text layer was verified instead by the gates (export counts 142 ex + 2 match headers + 8 match items = 150, 18 `###`, header correct, zero simplified-only chars, print/web text byte-identical 49,254 B) plus `verify_nl` (gloss headwords, match notes, golden quotes 8/8, source residuals) plus the 8 rendered cards. A full line-by-line text.md read remains open for the independent proofreader.
- **Proof-fix round (F-JA-1, 2026-11-24, nl-fix)**: the independent proofreader failed this edition on one finding. S+V notes mixed single-kanji initials "主＋動＋時間" / "主＋動＋時間＋目的語" (Q97/133/136) with full-word notes (Q98/100/134/135) → full-word style throughout: "主語 + 動詞 + 時間", "主語 + 動詞 + 時間 + 目的語", plus Q135 separator normalized full-width ＋→ASCII + ("主語＋動詞＋目的語＋方法" → "主語 + 動詞 + 目的語 + 方法") to match Q98/Q134 (`content56.py` Q97, `content8.py` Q133/135/136; Q99 is a full sentence, kept). Re-ran run.py (RC=0, TOTAL 150, 0 overflow), re-rendered both PDFs under the shared lock (`scratch-nl-fix/render-fix.sh ja`), re-ran all gates (see §9, all green), verified the new strings in the P8 SVG / text.md (0 "主＋動"), and viewed the rendered P8 card at 72dpi and a 150dpi crop of the Q133–136 notes — all full-word with ASCII "+" separators (at 72dpi the small "+" reads as a dot; the 150dpi crop shows the "+" clearly). Only the p8 SVG changed vs the first render; all KIT fingerprints re-measured (§7). **Note on P8 answers flow end 2566:** the flow cursor ends 6px past the nominal 2560 bottom, but run.py raised no FLOW OVERFLOW — per `bslib4.py` Flow logic the per-para fit check passed for every paragraph, and the reported end-y includes a trailing size offset, so the last glyph baseline is ≈2551, inside the bottom; the rendered P8 card shows the last key line (150) complete and clear of the footer. Not a defect; no change made. The proofreader's observation on the Q89 note wording ("budget") is core-inherited and was left untouched per the fix brief.
- **Zero open issues from the builder's side.** Final sign-off is by the separate independent proofreader; this builder does not declare the issue finalised.

## 9. Gate outputs (final — proof-fix re-render, 2026-11-24)

- `run.py`: RC=0, TOTAL 150; by page 10/18/18/18/18/18/12/38; by level A2 47 / B1 72 / B2 31; by type 文の完成 65 / 選択問題 44 / 対応付け 8 / 正誤判断 7 / 文を作る 8 / 穴埋め選択 13 / 翻訳 4 / 作文 1; model words 100; **zero FLOW OVERFLOW / HEAD TOO WIDE**; P7 col3 ends 1869.5. Log `scratch-nl-fix/run-ja.log`. Re-running run.py regenerates byte-identical SVGs (8/8 hashes match §7).
- `gates_nl49.py ja` (post-fix run): **FAILURES: none** (exit 0, 32 PASS lines); log `scratch-nl-fix/gates-ja.log`. All checks green, incl. verify_nl rc=0, p8 extract 150/150, p8 compare CLEAN keydiff exactly [137, 138], occlusion selftest OK + 0 flags, freeze 8/8 direct sha256, print/web text byte-identical (49,277 bytes each; 6,984 words each), P8 min font 10.12pt, 150 keys identical to core except 137/138, text.md 142 ex + 2 match headers + 8 match items = 150, 18 `###`, zero simplified-only chars, §1.1 paper #fbfaf6 / no #f7f1e2 / VOL.6 no VOL.5, residual scans 0 hits. (First render earlier the same day: same gates green; its fingerprints — print `90d31e89…` 18,092,349 B, web `0c666e25…` 2,151,535 B, text.md `f416151b…` 49,076 B — are superseded by §7.)
- `verify_nl.py ja`: gloss headwords identical + in Dutch body; match notes identical; golden quotes 8/8 frozen + in body; source residual zero CJK; Dutch literals frozen (source) except the one documented intentional Q36 `：`→`:` change (see §8). rc=0.
- `p8.py extract`: noted **150/150**. `p8.py compare` vs core: **CLEAN**, keydiff exactly `[137, 138]` (translation-direction pair, expected).
- `occlusion_audit.py svg/`: selftest OK (all 6 planted classes fired); **0 flags**.
- `freeze.py diff` vs core-nl/svg: rc=0; added strings are Japanese explanation text only (`gates-ja.json`).
- 150 keys vs `core-nl-p8.json`: identical except 137/138 (translation-exempt), 0 missing.
- Web vs print text layer: `pdftotext` byte-identical (49,277 bytes each); word multiset equal (6,984 words each).
- P8 answer font (PyMuPDF, print PDF p.8): min **10.12pt** (floor 9.75pt).
- `nl_textmd.py` export: 49,094 B; 142 single-exercise lines + 2 match headers + 8 match items = **150**; 18 `###` (core 18); 8 golden lines; header `# De Lucerna · オランダ語週刊 VOL.6 · 2026-W49`; zero simplified-only chars.
- §1.1: paper `#fbfaf6` present; no `#f7f1e2`; VOL.6 in footer, no VOL.5.
- No EPERM / Disk quota exceeded encountered; no other line's processes touched; no W48/W43–W47 files touched; core-nl untouched. Render lock: proof-fix re-render under the shared lock via `scratch-nl-fix/render-fix.sh ja` (claimed after a stale holder's death was verified, released after render; owner.txt only, lock dir kept).

## 10. §1.1 visual-spec audit (final build, against the shipped SVGs/cards)

- Palette/fonts: newsprint `#fbfaf6` page, cloth-green `#37402f` header bands, olive `#46581f` accents, cream `#f0eee5` boxes; Newsreader for Dutch target text, Noto Sans/Serif CJK JP for the Japanese explanation layer (incl. the UnifrakturMaguntia masthead) — confirmed on all 8 rendered cards.
- Layout: 8 pages, 1950×2700, 4 columns; masthead `De Lucerna` + `オランダ語週刊 VOL.6` on P1; every page carries the footer strip (`De Lucerna　オランダ語週刊 VOL.6　本文はオランダ語　解説は日本語` + `Nページ（全8ページ）`, N = 1–8, verified on all cards) and the level kicker in the top band.
- Images: one PD/CC0 image per page (P1–P5, P7, P8 photos + P6 program-drawn OEFENDATA chart), each with a caption and a credit line naming the source; no image carries text; no halftone.
- Reader-facing cleanliness: no internal labels, no week/language codes, no repo links, no SOP/proofread wording anywhere on the pages (checked in the print text); the readers' corner example is explicitly labelled as an editor's example in both languages.
- P8 answers zone ≥ 9.75pt floor: measured 10.12pt min (see §3/§9).
- Cover-relevant: P1 headline 28 chars ≤ 56; the P1 lead and the 6 secondary stories are the cover inputs (cover.json is the coordinator's step, not this build's).

## 11. Delivery note

Files only, in `production/2026-w49/2026-w49-nl-ja/`. No push, no insert, no `lint.mjs --write`, no Discord, no chat dumps. NOT inserted into the weekly repo — coordinator inserts serially. The §4 verification debt (round-14 / round-15 / CL MD5 / EL MD5 results) is an open item for a post-2026-12-06 patch decision. The Robinson ep.-5 item is closed by wording (see §4) and needs no patch. **Not finalised**: an independent proofreading round is still required (coordinator to dispatch); this builder does not declare the issue finalised.
