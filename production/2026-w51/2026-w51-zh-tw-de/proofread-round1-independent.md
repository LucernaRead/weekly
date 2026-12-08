# Proofread round 1 — INDEPENDENT — 2026-w51-zh-tw-de (Traditional Chinese × German, VOL.8)

- Date: 2026-12-07 ~15:30–16:05 UTC. Proofreader: fresh independent subagent (did NOT build this edition, did NOT do the builder's round 1).
- Method: read the builder's `proofread-round1.md`, `WEEKLY-KIT.md`, core `proofread-round3.md` (FINAL) and the W51 SOP; verified all three artifact SHAs before starting; re-ran every gate myself from `tools/venv/bin/python` into my own scratch dir; did my own target-identity checks (full-charset set diff, long-string diff, exercise-stem parse, match-set parse, source-diff classification) instead of trusting the builder's freeze adjudication; read all 8 pages' text end-to-end from both PDFs and the SVGs; viewed all 8 rendered cards; re-derived a sample of keys by hand; re-verified the lead facts against fresh web sources and all weekdays with `date -d`.
- Scratch logs: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-zh-tw-de-dec07/`

## 0. Artifacts verified (SHA-256, before starting)

| File | Bytes | SHA-256 | Match to brief/KIT |
|---|---|---|---|
| `Lucerna-VOL8-zh-tw-de.pdf` (print) | 12,077,455 | `42777329304b977143a5a508bbed427398373c0ab1694472a208f258668f69d6` | yes |
| `Lucerna-VOL8-zh-tw-de-web.pdf` (web) | 2,188,968 | `1dc5f2712f5b41a4ebb104a235fae77956bbc05676831c8309f97f60b454d438` | yes |
| `2026-w51-zh-tw-de.text.md` | 55,394 | `ceaf92945493af882a408636fa7d8dc4db811ae30fdca2f1f1f948266687d93c` | yes |

- 8 pages each. `pdftotext -layout` print vs web: **byte-identical, 109,484 B each**.
- Per-page minimum font (PyMuPDF), print and web identical: P1 12.0 · P2 11.62 · P3 11.62 · P4 11.62 · P5 11.62 · P6 12.75 · P7 11.62 · P8 9.75; overall minimum **9.75pt** (P8 keys, SOP §1.1 floor); 0 spans below 9.75pt on either PDF.
- `.text.md` vs print-PDF text layer (blank-normalized multiset): pdf-only chars are just the `Lucerna` masthead/footer wordmark; md-only chars are markdown structure + the H1 title line + `Page N` heading digits; **zero CJK differences, zero digit differences** apart from the heading digits.
- ABSTRACT.txt is German (reader language), single line, VOL.8, 150 exercises A2–B2, weekly topics named. Correct.

## 1. Target identity — CONFIRMED byte-identical (independent checks, not the builder's word)

The freeze multiset diff is segmentation-sensitive, so I verified target identity four independent ways:

1. **Full-charset set check** (all text of all 8 SVGs, both sides): edition CJK charset − core CJK charset = **∅ — zero truly new CJK characters**. Core-only chars: 22 (see §1a).
2. **Long-string check** (strings with ≥20 CJK chars): **0** edition strings not present verbatim in the core. The 7 core long strings absent from the edition are all explanation/furniture (see §1b).
3. **Exercise-stem parse** (134 `q/f/a/b/c.ex` calls + 4 `match_set` calls = all 150 exercises): **0 stem diffs, 0 key diffs, 0 level/type diffs**. Match-set lefts (target words) identical in all 4 sets; only the right-hand notes and the `Match`→`Zuordnen` label changed. The 21 edition notes containing CJK are all German sentences quoting target proper nouns/titles (《沙丘》, 《復仇者聯盟》, 50嵐, 工展會, 火流星, 童話奇想曲). Stems containing Latin letters are only the target-content acronyms already in the core (LINE, Facebook, IMAX, HBL, WTT, Spotify).
4. **Source-diff classification** (all CJK-containing changed lines in `content12/34/56/7/8.py`): every removed CJK line is a gloss, exercise note, `instr="Fill in"`→`"Lückentext"` line (stem string itself unchanged), box label, byline, P7 vocab-column paragraph, Fehlerklinik entry, 金句 gloss, or F-MAIL note. The 6 `p.para` hits are box prompts (word-of-the-week, 你呢？, 看流星雨三問), not article body. No article paragraph changed.
5. **Rebuild reproducibility**: re-ran the edition's own `run.py` from a scratch copy (registry TOTAL 150, A2 44 / B1 74 / B2 32, by page 10/18/18/18/18/18/12/38, by type 單選 67 / 完成句子 54 / 配對 16 / 完形單選 12 / 寫作 1 — all matching the KIT). The 8 produced SVGs are **byte-identical to the shipped build-6 hashes** recorded in the KIT. (Note: `content12.py:15` hardcodes `OUT` to the real edition svg dir, so my run rewrote the 8 shipped SVGs in place; I verified afterwards, hash by hash, that they are identical to the KIT build-6 values — content unchanged, only mtimes moved. See §7.)

### 1a. The 22 core-only CJK characters — all explanation-layer only

`候 包 即 喜 寄 承 把 括 掉 教 楚 清 源 示 科 裝 諾 貴 跟 造 飛 驚` — I listed all 19 core strings containing any of them; every one is a Chinese gloss/note/byline/P7-vocab/P8-key-note string, e.g. the core Notes paraphrase `法厄同。台北河濱公園就能看，肉眼即可。` (the article itself ends `…肉眼就能看。記得穿暖一點，帶一件外套。怎麼看流星雨，詳見第7版。`, identical in the edition), the Monet note `藝術家，包括莫內《睡蓮》、梵谷《麥田與收割…` (the article says `除了莫內《睡蓮》，還有梵谷《麥田與收割者》…`, identical in the edition), the P7 vocab glosses (`流星雨就是…`, `漲價就是…`, `封路就是…`), and the F-MAIL disclosure (`承諾順延至`). None occurs in any article, stem, caption, or key in the core.

### 1b. Freeze `--strict-cjk` adjudication — VERIFIED (rc=1, explained)

My independent run reproduces the builder's numbers exactly: per-page added CJK 4/2/1/1/1/5/1/5 = **20 total** (德×3, 語×9, 《×4, 》×4), added Latin strings 547. Adjudication, verified by me:
- 語×9 / 德×3: the badge/footer `繁體中文正文　德語講解` (8 page footers + P1 badge line) — the only new reader-language name; 德 is otherwise already in the core charset (德國耶誕市集), 語 likewise (語言).
- 《/》×4 each: German notes quote film titles (《沙丘》, 《復聯5》) four more times than the Chinese notes did — quoted target words inside German explanations, not new target text. Set-level check (§1.1) confirms zero new CJK characters overall.

## 2. Explanation layer — clean

- **F1 verified fixed in print**: P5 box title reads `練習例子　Übungsbeispiel`; `Practice example` occurs **0×** anywhere in the edition SVGs; `Übungsbeispiel` occurs 2× (P2 + P5). Visually confirmed on the P5 card (box fits).
- **F2 verified fixed in print**: P5 blueberry gloss reads `… 7 günstige Alternativen: Makrelenhecht (秋刀魚), Trauben, Brokkoli, …`; `Saury` occurs **0×** anywhere; `Makrelenhecht` present. Visually confirmed on the P5 card (fits inside its column).
- **No other English residue**: swept all pure-Latin strings for English labels. Remaining hits are all legitimate: section bands translated to German (Leben, Kultur, Sport — the correct German word, Jugend, Vertiefung, Sprachfokus, Test & Lösungen); `Life` on P3 is part of the target title 《About Life》; `Test` hits are `Test & Lösungen` / `Blaubeer-Test` / `Der große Wochentest`; the P8 photo credit `Photo: Taking notes with a pencil — CC0 (Unsplash)` is byte-identical to the core (carried-over credit furniture, not German-layer text). No `Practice/Example/Answer/Notes/Quick quiz/This week/Fill in/Headline words/Word of the week` anywhere.
- **No Chinese residue in the German layer** beyond quoted target words being explained (the 21 notes in §1.3, plus German gloss sentences quoting titles/team names/vocab words — same pattern as W50).
- **No German inside target content**: stems 0 diffs (§1.3); articles 0 new long strings (§1.2); the only Latin inside Chinese sentences is the core's own brand acronyms.
- **No internal labels/codes/week numbers/"cover"** on reader-facing pages: grep over all SVG text for `cover / w51 / 2026-w51 / TODO / FIXME / SIMP / lorem / XXX` — zero hits. `VOL.8` on every page (issue number, correct); `VOL.7` occurs once, inside the carried-over Chinese F-MAIL disclosure (`VOL.7曾預告…` — target text, not a leak); `VOL.9` in the disclosure and in `Nächste Woche (VOL.9)` (下期預告, correct).

## 3. Keys — all 150 verified

- `p8.py extract --total 150`: **150/150**. `p8.py compare` vs core: **CLEAN, missing=[] extra=0 keydiff=[]**.
- Hand re-derivation (sample, against stems + articles): 23. B (32−17=15), 24. A (40+5=45), 42. A (500−400=100), 77. B (249+249=498), 78. C (10×5=50), 114. A (福袋 249元, not 231), 134. 20 (marathon Dec 20), 71. 周杰倫 — all correct as printed.
- Ex. 71 key stays **周杰倫** (German note: `Jay Chou führt die lokalen Charts an.`). The core round-3 note about a defensible MrBeast reading carries over unchanged; not a defect.
- Model text (ex. 150): counted from the source string in `content8.py` (`len(MODELO.replace(" ", ""))`) = **140 chars**; printed note `(140 Zeichen)` is exact.

## 4. TO-FILL, F-MAIL, red line

- **TO-FILL: exactly 1** in the whole edition (P2 weather box): `TO-FILL nach der Wochenprognose des CWA.`, with （待補） and the `12月14日到20日逐日氣溫，待中央氣象署一週預報公布後補上` line unchanged from the core. No Dec 14–20 temperature is stated anywhere in the issue.
- **F-MAIL (P7 Leserecke)**: example letter byte-identical to the core (`「編輯好：12月14日晚上，我想和爸爸去圓山河濱公園看雙子座流星雨…12月20日早上，我想去市政府前廣場看臺北馬拉松起跑…——台北小讀者（編輯範例）」`); the Chinese deferral disclosure carried over verbatim; the German reader note is present: `Ein Beispielbrief der Redaktion, kein echter Brief. Das Versprechen gilt jetzt für VOL.9.` No letter invented.
- **Red line**: no international politics anywhere in the issue (read end-to-end: meteor shower, films, marathon, Monet, Christmas markets, Wrapped, blueberry, anime, lucky bags, spoonbills, LINE, health coins).
- Cross-page consistency spot-checked: LINE deadline 31. Dez., 23:59 Uhr (P2/P8, keys 13/19/108/124); marathon 20. Dez. 6:30 Uhr, 9,000/19,000, ~28,000 (P4/P6/P8); Monet 57 Originale / 53 Künstler, NT$400/500 (P3/P8); 福袋 NT$249, 100,000 Stück, Ziehung 19. Feb. 2027 (P5/P8); Andy Lau 20 Shows ab 18. Dez. (P3/P8). All agree.

## 5. Gates re-run by me (build 6, fresh; logs in my scratch dir)

| Gate | Result |
|---|---|
| `run.py` (scratch copy) | TOTAL 150, A2 44 / B1 74 / B2 32, rc=0 (`rebuild.log`); 8 SVGs byte-identical to shipped build 6 |
| `checks.py` | CHECKS PASS, SIMP_ONLY_HITS [], chart dots exact P4 `[188.0, 483.88, 1075.62, 1371.5]`, P6 `[188.0, 385.25, 582.5, 977.0, 1371.5]` (`checks-ind.log`) |
| `freeze.py baseline` (core) | **8/8 SVGs byte-identical**, core integrity confirmed (hashes before+after unchanged; core hashes match round-3 record) (`freeze-baseline-ind.log`) |
| `freeze.py diff --strict-cjk` | rc=1 — ADJUDICATED PASS, §1b (`freeze-diff-ind.json/log`) |
| `p8.py extract --total 150` | 150/150 (`p8-extract-ind.json/log`) |
| `p8.py compare` vs core | CLEAN, missing=[] extra=0 keydiff=[] (`p8-compare-ind.json/log`) |
| `occlusion_audit.py` | selftest OK, **0 flags** (`occlusion-ind.log`) |
| `spill_sweep.py` | **0 SPILL**, 159 OBSERVE (`spill-ind.log`) |
| `boxtitle_check.py` | 49 titles, 803 body lines, **0 DEFECT, 0 OBSERVE, 0 marginal** (`boxtitle-ind.log`) |

## 6. Facts re-verified against fresh sources + `date -d`

- Weekdays (`date -d`, Asia/Taipei): Dec 14 Mon, 15 Tue, 16 Wed, 18 Fri, 19 Sat, 20 Sun, 21 Mon, 24 Thu, 30 Wed, 31 Thu; Feb 19 2027 Fri — all match the edition's labels.
- Geminids (fresh search, IMO 2026 calendar via timeanddate/Star Walk/skyatnight): peak Dec 14 ~14:00 UT (= 22:00 Taipei), ZHR 150, parent asteroid 3200 Phaethon, active Dec 4–20 — matches the edition. (Moonset ~21:33 is the Taipei Astronomical Museum forecast cited in the byline; core round 3 verified it against the trend-pool sources. I did not independently re-derive that one figure; it is unchanged core target text.)
- Dune 3 / Avengers duel (fresh search): US both Dec 18; Taiwan Dec 15 and Dec 16 respectively; Dune takes the Taiwan IMAX screens — matches the edition.
- Taipei Marathon (fresh search, official regulations via taiwanwhatson/fatmarathoner): Sun Dec 20 2026, 06:30 start at City Hall Plaza, 9,000 full / 19,000 half, ~28,000 total, Gold Label — matches the edition.
- All other facts are unchanged core target text, verified FINAL by core round 3 with fresh sources (GTO German Christmas Market, 工商時報, HBL, etc.); nothing in the fan-out touched them (§1).

## 7. Visual check — all 8 rendered cards viewed

P1: masthead, headlines, Hinweise boxes, 本週大事/一詞 boxes, Schnellquiz + Schlagzeilenwörter — clean, no overflow/overlap/cut-off. P2: rain photo + credit, Hinweise boxes, 練習例子 Übungsbeispiel box, weather TO-FILL box and 你呢？ box (`LINE-Konto verknüpft? Schreib uns!`) both fit. P3: Monet Water Lilies photo + credit, German Christmas Market article in place, all boxes fit. P4: basketball photo + credit, timeline chart with dots and date labels renders, German timeline caption fits. P5: both fix regions verified at full page (練習例子 Übungsbeispiel box; Makrelenhecht gloss fits its column); harbour photo + credit in place. P6: timeline chart renders, Hinweise boxes fit, no overflow. P7: three vocab columns, Fehlerklinik, Satzmuster box, Leserecke (letter + disclosure + German note), 本週金句 (8 quotes + German glosses + page refs), 下期預告 — all fit. P8: sections A–F, model essay, full 150-key list in 4 columns, notes photo + credit — all fit, no footer intrusion.

## 8. Observations (not defects, no fix)

1. P3 headline `劉德華紅館20場，星期五開唱` wraps with `唱` alone on line 2 — same as core round 3, normal wrap.
2. P4 HBL paragraph flows across columns 2→3, leaving one-line continuation `到27日也在新竹。` at the top of column 3 — same as core round 3, standard flow break.
3. P5 lucky-bag article splits mid-phrase across columns 1→2 (`福袋一袋` / `袋249元`) — same as core round 3, readable.
4. P2 bottom white space in columns 2–3 — content ends early, same as core round 3.
5. P8 photo credit stays in English, byte-identical to the core — carried-over credit furniture, not German-layer text.
6. My rebuild run rewrote the 8 edition SVGs in place (hardcoded `OUT` in `content12.py:15`); verified afterwards hash-by-hash against the KIT build-6 values — byte-identical, content unchanged. All gates above were run on the shipped SVGs before that rebuild, and the rebuild itself confirms sources→artifacts reproducibility.
7. The core round-3 KIT-doc note (bare `export_zhtw_textmd.py` command raising IndexError) is a core documentation matter, not this edition's defect; the shipped `.text.md` here is complete and verified (§0).

**Verdict: FINAL — 0 issues.**
