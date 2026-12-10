**Verdict: NOT FINAL — 1 issue.**

Independent round-2 proofread of W51 fr-ja (build r4), performed from scratch on the rendered product. The builder's round-1 verdict (FINAL, 0 issues) is not sustained: one genuine kinsoku violation is present in the P8 answers block, visually confirmed in the render. Per SOP §8, one problem found means not final until a fix plus a full clean re-proofread round.

## Issue 1 (genuine, must fix) — P8 kinsoku: line starts with small kana ゥ, word split mid-word

- **Location:** P8, RÉPONSES block, "— 1ページ —" column (left column), answer 6.
- **Rendered text (broken):**
  - Line 1: `6. 0-2（ト`
  - Line 2: `ゥールーズ – PSG : 0-2）`
- **Correct text:** `6. 0-2（トゥールーズ – PSG：0-2）` (`.text.md` line 1071).
- **Why it is an issue:** JIS X 4051 行頭禁則 — small kana (ゥ) must not start a line; the place name トゥールーズ is also split mid-word across the line break. A Japanese reader sees a visibly wrong break.
- **Evidence:** rendered PNG crop `hidden_files/w51/scratch-proof-fr-ja-r2-dec09/p8-crop-kinsoku.png` (SVG y≈1936–1956); also visible on the full-page render `p-8.png`.
- **Suggested fix:** re-wrap the answer-6 note so トゥールーズ does not split — e.g. move the whole `（トゥールーズ – PSG：0-2）` to the next line, or shorten the line (drop the space before `（`, or use the compact form `6. 0-2（トゥールーズ戦：0-2）` as in answer 57 on the same page, which renders intact). Re-render P8 and re-run all three gates + a visual check of the whole answers block.
- **Note for the fix agent:** the builder's claim "1,678 visible lines, 0 kinsoku violations" is falsified by this instance. The kinsoku sweep must be re-run with a column-aware check (the naive scan's 5 apparent line-end 「（」 hits were fragment artifacts — all verified mid-line, e.g. P2 `読者の手紙（7ページ）に`, P4 `比較級（plus / moins）を使って…`, P8 `語で書きましょう：「Mon Noël」。…`) and the answers block must be visually verified after the fix. My column-aware re-scan of all 8 SVGs found 1,638 visual lines with exactly **1 bad line-start, 0 bad line-ends** — this one.

## Gates re-run (independent, all re-executed)

- **SHAs (4/4 match the brief):** text `91cd97d1…` 53,506 B; print `559eb9ca…` 20,366,385 B; web `578facb5…` 853,940 B; ABSTRACT `a4529471…` 354 B. Print/web text layers byte-identical in both modes (raw 54,006 B; -layout 108,285 B).
- **Freeze:** re-run, added CJK 3,736 / added Latin 278 — fully adjudicated. 256 of 260 Latin-bearing added strings verbatim in core text; the 4 exceptions are legitimate (p2 `— la prime de Noël: 12` — phrase in core 5×, `: 12` is a gloss page ref; p8 `«depuis»` / `«déjà»` — words in core 4×/3×, guillemet citation; p8 `Proposer` — infinitive gloss for answer 113 `propose（Proposer、現在形です）`). **0 genuine leaks.** Core identity confirmed: content34/56/7/8, bslib4, run.py byte-identical to core-fr; expl.py key set 309/309 identical (values translated); content12.py 2 layout-only tweaks; render.py only BASE path + output filename; svglib.py 148 changed lines = JP font mapping + kinsoku oidashi code.
- **P8 compare:** re-run **CLEAN** (121/150 noted both sides, missing=[], extra_count=0, keydiff=[150]). keydiff=[150] is only the translated writing label: core `150. Question ouverte — les points sont dans…`, fr-ja `150. ` + Japanese 作文 label.
- **Occlusion audit:** re-run, selftest 6/6 classes fired, edition **0 flags**.
- **checks.py:** **PASS** (FOOTER 8, FORBIDDEN TO-FILL 0, PAGELINE 1 each). P8 min font 15.0 SVG units = 11.25pt.
- **Web press:** 7/7 DCTDecode JPEG, 0 Flate; render diff worst 0.000206 (builder's figure re-verified by file inspection, not re-rendered).

## Japanese re-verification (independent)

- **Fonts — JP only, both PDFs:** print 24 CJK faces, all NotoSans/SerifCJKjp (8 Sans Bold + 8 Sans Regular + 1 Serif Bold + 7 Serif Regular); web 24 all JP (NotoSans/SerifCJKJP). **0 SC/KR/TC in either.** (`pdffonts` on both PDFs.)
- **Kinsoku:** 1,638 visual lines across 8 SVGs, column-aware scan: **1 violation** (Issue 1 above), 0 bad line-ends. The 5 line-end 「（」 flags from the builder's r3 fix round were re-checked and are fragment artifacts, not violations.
- **Simplified scan:** 0 Simplified-only characters in the rendered layer (`.text.md` + ABSTRACT + 8 SVGs + print text layer). Method: euc_jp-encodability test over all 360 distinct CJK chars in the edition sources — 21 chars fail euc_jp, but all 21 occur **only in build-code comments/internal labels** (Chinese exercise-type names such as 单选, 词汇配对, 句型转换, 阅读判断, 改错, 对话补全, 翻译, 跟练), never in rendered text. The 11 pt-zhtw cross-check hits (万会体内参国学当断来点) are Japanese-shared kanji — false positives, correctly dismissed.
- **Three alleged small-reading misreads — confirmed as misreads, text is correct:** P3 `正しい？ 間違い？`; P5 解説 `éliminé : 去らなければならない`; P6 `12月9日の上院採決と12月17日の決定はあとで埋めます` (see below).
- **P6 chart_note TO-FILL is core-original:** fr-ja `12月9日の上院採決と12月17日の決定はあとで埋めます` renders core-fr's `…le vote du 9 décembre et la décision du 17 décembre seront complétés.`; fr-en has the same note (`will be filled in`). Core KIT §九 lists 9 TO-FILL items with a fill round scheduled after 20 December; the prose-preview mechanism (`Les résultats seront dans ce numéro.`) is the specified one, and no literal `[TO-FILL]` appears in text.
- **ABSTRACT.txt:** Japanese, single line, no ASCII double quotes; budget Dec 17 deadline, Lyon lights, Ligue 1 + handball final, Miss France 2027, 150 exercises, A2–B2, 2026-12-14–20. Correct.

## Visual check — all 8 pages viewed (p-1.png … p-8.png, 110 dpi renders)

No overflow, overlap, truncation, or missing image on any page. Footers 1–8ページ present on all pages. Spot observations (all checked, none an issue):
- P1 masthead badge `49.3か政令か 12月17日` fits; quiz 7–10, EN BREF, LE MOT DE LA SEMAINE all clean.
- P2 DIRE LA DATE: `政治ユーモア賞` is the faithful translation of core's `prix de l'humour politique` (real French event), not a stray fragment.
- P3: ZOOM, DATES À RETENIR, POUR OU CONTRE boxes clean; exercises 26–43 laid out correctly.
- P4: commentator-phrases box, MICRO-DRILLS, 1924 Olympics image + caption clean.
- P5: Lumière image, ACHETER MALIN, LE CINÉMA DU MERCREDI, LE DÉBAT clean. The outing box `Vendredi 11 : Star Academy (la tournée, 21 h 10)` is verbatim core text (core-fr line 649).
- P6: LE CALENDRIER box with the TO-FILL note; exercises 79–96 clean.
- P7: BOÎTE À OUTILS, LES PHRASES DE LA SEMAINE (97–104), 誤りのクリニック (105–108), reader-letter box with explicit editorial-example disclosure, LA SEMAINE PROCHAINE clean.
- P8: exercises 109–150 + RÉPONSES block; model essay 88 words (W50 measure; 91 blank-split), within 80–100. Only defect on the page is Issue 1.

## Facts — independently spot-checked

- **Ligue 1 J13 (all 9 scores, externally verified, multi-source incl. psg.fr):** Toulouse–PSG 0-2, Lille–Auxerre 1-1, Lens–Le Havre 0-1, Monaco–Angers 2-1, Paris FC–Le Mans 0-0, Strasbourg–Lorient 0-2, Troyes–Lyon 1-2, Rennes–Brest 4-3, Marseille–Nice 1-0. Total 21 goals ✓; PSG 32 pts, Marseille & Paris FC 24 ✓. Matches the paper exactly.
- **Téléthon 2026 (externally verified, France Télévisions):** 83 819 032 € exactly; 40e édition; parrain Patrick Fiori; 30 h direct; counter stopped night of 5→6 Dec at 1h47; 2025 was 83 504 259 €; donations open until 11 Dec via 36 37. Matches the paper exactly.
- **Miss France 2027 (externally verified, Wikipedia + press):** 31 candidates; Sat 12 Dec 2026, Arena Futuroscope, TF1 21h10, Jean-Pierre Foucault; Hinaupoko Devèze (Miss France 2026) crowns successor; Mandy Goudal, Miss Poitou-Charentes, 38 ans, 2 enfants, oldest candidate / first mother; Marie Villez (Picardie) 16,5/20 culture générale; theme « Les Miss et la mode »; jury president Évelyne Dhéliat; marraine Sophie Thalmann (Miss France 1998). Matches the paper exactly.
- **Star Academy 5 Dec (externally verified, multi-source):** Brieuc éliminé; Félix & Kylian sauvés par le public; rule change (public saves two, classmates no longer vote); 9 élèves remain; Noémie won the Top 3 battle, Isabella 17,2/20 on « Carmen » (Stromae); next prime Fri 11 Dec (tour places; tour starts 6 Mar 2027 à Douai); Groland last show 12 Dec. Matches the paper exactly.
- **Weekday/date pairs (verified with `date -d`, Europe/Paris):** 14 Dec Mon, 15 Tue, 16 Wed, 17 Thu, 18 Fri, 19 Sat, 20 Sun; 5 Dec Sat, 6 Sun, 7 Mon, 8 Tue, 11 Fri, 12 Sat, 13 Sun; 26 Nov Thu; 9 Dec Wed; 2 Dec Wed; 27 Nov Fri; 15 Jan 2027 Fri; 18 Apr 2027 Sun (presidential first round); 4 Jan 2027 Mon; 2–3 Jan 2027 Sat/Sun. All match the text.
- **Full `.text.md` read (1,104 lines):** numbering 1–150 complete, none missing. Answers spot-checked across all pages (P1 1–10, P2 11–25, P3 26–43, P4 44–61, P5 62–78, P6 79–96, P7 97–108, P8 109–150) — all consistent with the text; 133 `Selon moi` fits the blank; 129 A is the only sensible option.

## W50 promises (fr, 10) — adjudication

- **Filled in this edition:** (1) Téléthon total 83 819 032; (2) Ligue 1 MD13 results; (8a) Star Academy 5 Dec result; (9) reader letters — P7 example is explicitly disclosed as an editorial example, not a reader letter, and the P2 ET VOUS ? solicitation continues; (6) Fête des Lumières article present (Dec 5–8 coverage; only the 2026 attendance number is pending publication per KIT §九 item 9 — fill if published, never invent).
- **Correctly previewed, fill scheduled per core KIT §九 (fill round after 20 Dec):** (3) MD14 results — TO-FILL item 2; (4) Miss France 2027 winner — item 3; (5) Senate 9 Dec vote + 17 Dec decision — items 1 & 7 (P6 chart_note states it); (7) handball Euro final 20 Dec — item 5; (8b) Star Academy 11 Dec gala — item 4. The prose previews (`Les résultats seront dans ce numéro.`) are the mechanism the KIT specifies.
- **Conditional:** (10) 2027 presidential poll — no new poll before press; P6 uses the verified Ifop (27–30 Nov) / Ipsos (26 Nov–3 Dec, 12,490) figures; no numbers invented.
- No W50 promise is violated by this edition.

## Unresolved items

- **Issue 1 only.** After the fix: full re-render, all three gates re-run, visual check of the P8 answers block, and a fresh full re-proofread round (round 3) before any publish. The fix touches P8 only (answers-block re-wrap); P6 exercises have only 5px slack per KIT §十.3, but no P6 change is needed.
- Nothing else is open. No other defect, leak, or factual error was found in this round.

## Evidence files

- Report: this file (`proofread-round2.md` in the edition dir).
- Scratch: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-fr-ja-r2-dec09/` — page renders `p-1.png` … `p-8.png`, kinsoku crop `p8-crop-kinsoku.png`, gate re-run outputs.
