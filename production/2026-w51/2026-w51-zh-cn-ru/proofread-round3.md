# Proofread — round 3 (independent), 2026-W51 zh-cn-ru — FINAL

Edition: `2026-w51-zh-cn-ru` (target zh-cn, native ru), VOL.8, Dec 14–20, 2026.
Core: `production/2026-w51/core-zh-cn/` (round-3 FINAL, 0 issues).
Date: 2026-12-08. Author: independent round-3 proofreader (fresh eyes, full SOP §8 round).
Scratch: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-zh-cn-ru-r3-dec08/`
(all gate logs, scripts, registry dumps and string extracts are there).

**This is a fresh full re-proofread of the rebuilt edition, not a two-line
verification.** Basis: round-2 NOT FINAL had exactly one defect (D1,
"132 знаков" → "132 знака", `content8.py:100–101`); FIX2 rebuilt text.md +
both PDFs from the fixed source. This round re-ran every gate from scratch,
re-read the whole issue, re-verified all 150 keys three ways, and re-viewed
all 8 cards.

## §1 SHA verification — 4/4 match

Recomputed with `sha256sum` on the shipped files:

| File | Size (B) | SHA-256 | Match |
|---|---|---|---|
| `Lucerna-VOL8.pdf` (print) | 21,760,768 | `acee20ce518c51502746402f3a6f7c4c4780409acebd00bb788875234f96a205` | yes |
| `Lucerna-VOL8.web.pdf` (web) | 2,835,391 | `aef11395c219eae332b9716b63ba9ccb713200bfefab8b2b1d9874ff1eb94371` | yes |
| `2026-w51-zh-cn-ru.text.md` | 58,265 | `a1be6a7fa6bc3dd8ee66d581e72f8ac7c51cf697b7b4f5b093a16e282e857036` | yes |
| `ABSTRACT.txt` | 902 | `ec3b2903fafc4b97ea5b68d93b56eba113575e11e8565dcfe10c3cbac87682b5` | yes |

WEEKLY-KIT.md also verified: `660379bce26247ddebe9ae2192368ab0268634e2ceffa566b98583ebb5e2cbbb`
(11,182 B). No stop condition triggered.

## §2 Round-2 defect D1 — verified fixed at the root and in print

- Source `content8.py:100–101` now reads `{NCHARS} знака` at both places.
- text.md lines 4874 / 6462: `132 знака`; full-text grep: **0 occurrences of
  "132 знаков"** in text.md, in all 8 SVGs, in `content8.py`, and in both
  PDFs' text layers (print.txt / web.txt each contain "132 знака" ×2).
- P8 card, seen with my own eyes: F intro `Вот образец на 132 знака.`
  and Q150 `150. ✓ Открытое задание — образец в разделе F (132 знака).`
- Model essay independently re-counted from the `content8.py` source:
  **132 characters** (spaces excluded; identical with spaces removed —
  the string contains no spaces after the join), and the rebuild log's
  `writing model chars: 132` agrees. The number was always right; only the
  noun case was wrong, and it is now right.

## §3 Gates re-run (all from scratch, tools venv, not builder logs)

| Gate | Command (tools/venv/bin/python) | Result |
|---|---|---|
| Freeze baseline | `freeze.py baseline --build <core> --core-svg <core>/svg --out <scratch>/freeze-baseline` | rc=0, **8/8 SVGs byte-identical**; shipped core SVGs unchanged by the run |
| Freeze diff | `freeze.py diff --core-svg … --edition-svg … --strict-cjk` | rc=0, **added CJK 0** on all 8 pages; added Latin 161 (all Russian explanation layer; non-Cyrillic fragments audited — only answer-key fragments, pinyin, brands/acronyms CBA/PMGC/PGC/Disney/Star Awards/Mate X8/Maimang 50/Token/China Haul, badges A2/B1/B2, TO-FILL, VOL.9 — no stray English sentence); removed per page p1 49 / p2 55 / p3 44 / p4 51 / p5 49 / p6 47 / p7 90 / p8 202 — identical to the KIT |
| P8 compare | `p8.py compare --core-p8 … --edition-p8 … --total 150` | rc=0, core 150 noted, edition 150 noted, **status CLEAN, missing=[], extra_count=0, keydiff=[]** |
| Occlusion audit | `occlusion_audit.py <edition>/svg` | rc=0, **selftest OK** (all 6 planted classes fired, clean controls silent), **0 flags** |
| Boxtitle | `boxtitle_check.py <edition>` | rc=0, **87 titles, 894 body lines, 0 DEFECT, 0 OBSERVE, 0 marginal** (894 is the final-render value; the KIT now says 894 too) |
| Spill sweep | `spill_sweep.py <edition>` | rc=0, **36 boxes, 175 candidates, 0 SPILL, 175 OBSERVE** (see §7 triage) |
| Text layer | `pdftotext -layout` print vs web | **byte-identical, 102,041 B** both |
| P8 min font | SVG text nodes / PDF spans | **13.3 px = 9.98 pt** (same as core) |

Registry regeneration note: my `dump_reg` copy re-rendered all 8 edition
SVGs as a side effect (content modules run as `__main__`); the rewritten
SVGs were verified **byte-identical** against the pre-run hashes
(`svg-before.sha256`, 8/8 OK), so all gates above stay valid. Core registry
regenerated the same way; core SVGs likewise byte-identical after the run.

## §4 Three-way key check (re-verified independently)

Registry regenerated fresh: 150 entries, by page 10/18/18/18/18/18/12/38,
A2 60 / B1 64 / B2 26 — matches the KIT.

- (a) Registry keys vs core registry keys: **150/150 identical, 0 diffs**
  (`three-way.log`).
- (b) Registry keys vs printed keys: **150/150** by two independent methods:
  (1) canonical `p8.py compare` → keydiff=[] (§3); (2) my own column-aware
  SVG parse of the P8 answers block (4 columns by x-range, wrapped lines
  re-joined, `Страница` separators excluded, `three-way-b.log`): 150
  entries, numbers continuous 1–150, keys match the registry for all 150
  (Q150 printed `✓ Открытое задание`, the open writing task, by design;
  Q112 printed `中式DNA觉醒` exactly). Note: my first parse attempt used
  the wrong answers-heading threshold and mis-joined wrapped lines; I
  discarded it, fixed the threshold (y > 1370, excluding the heading at
  y=1358) and re-ran — the corrected parse is the one reported here.
- (c) Token-aware key-in-article, prose only (text.md before the P8 answers
  heading at line 4907; numeric keys matched on token boundaries, not as
  substrings of longer numbers): only Q112 `中式DNA觉醒` absent
  (`three-way.log`). Q39 key `21` and Q111 key `A` pass this check only
  incidentally — "21" occurs in prose solely as the time `21:06` and as
  question numbers, never as the article fact (the P3 article never states
  the session number); "A" is a bare option letter. All three (Q39/Q111/
  Q112) are covered by the standing coordinator adjudication — see O1.

## §5 P8 true last-line baseline — re-measured, two methods

- SVG `<text>` nodes, max y below the footer band (y < 2596): **2537.12**
  (nodes `китайской / ДНК / .` — the wrapped Q112 note), identical to core.
- PDF page-8 span origins (PyMuPDF), below 1947 pt (= 2596 px): max
  **1902.84 pt = 2537.12 px**, text `китайской ДНК`, in both PDFs.
- 2537.12 is inside the 2560 guide. The flow cursor (2506.4) understates it,
  as the KIT says. Confirmed, not taken on trust.

## §6 Full read — Russian layer, 150 keys, facts

- Read the whole `.text.md` (6,482 lines) and all 620 distinct Russian
  explanation strings (extracted per page, `ru-strings.json`).
- All 150 keys re-verified one by one against stems/articles, incl.
  arithmetic: 474−347=127 (Q92), 474−343=131 (Q91), 347−335=12 → 120,000
  (Q96), 347−343=4 → 40,000 (Q77/Q84/Q94), 190,500 → 19.05 (Q72),
  12,999 (Q24), 1.25M → 125 (Q16), 400,000 m³ → 40 (Q17/Q133),
  12M → 1200 (Q20), 82 sub-items (Q36/Q139), 46 projects (Q34/Q125),
  21st session (Q39), Beijing 4 matches 14/16/18/20 Dec (Q59), 6 games
  Dec 14 (Q58), PMGC $3M / PGC $1.5M (Q51/Q56), 3.47M applicants,
  44.06亿元 = 4,406 млрд юаней (Q4 note, decimal comma), 1.2% ≈ 4/343
  (P6). No wrong key, no wrong option letter.
- Russian numeral+noun agreement scanned programmatically over the flattened
  print text: every combination correct — `132 знака` ×2, `82 подпункта`,
  `4 матча`, `46 проектов`, `140 артистов`, `190 500 человек`,
  `12 999 юаней`, `328 юаней`, `3,47 млн человек`, `4,406 млрд юаней`,
  `1,25 млн м²`, `400 000 м³`, `120 000 выше`. **Zero "знаков" anywhere.**
- Leftover-English sweep (all Latin tokens in all 8 SVGs): only allowed
  items — option letters, level badges, pinyin fragments, brands/acronyms
  (CBA, PMGC, PGC, PUBG, WCBA, Disney, Maimang 50, Mate X8, Token,
  China Haul, Star Awards), photo credits (Joe Mabel, Rincewind42,
  Raysonho, Gnarlycraig, Mx. Granger, Tookapic; CC BY(-SA)/CC0/Wikimedia),
  TO-FILL, VOL.6/7/8/9, `Level A2→B1`, section letters, `не X, а Y`.
  No stray English sentence in the explanation layer. No TODO/FIXME/TBD/
  Lorem/internal labels anywhere in the text.
- Dates/weekdays verified with `date -d` (Asia/Shanghai): Dec 1 Tue,
  Dec 14 Mon, Dec 15 Tue, Dec 16 Wed, Dec 17 Thu, Dec 18 Fri, Dec 19 Sat,
  Dec 20 Sun, Dec 13 Sun, Dec 5 Sat, Dec 7 Mon, Nov 6 Fri, Nov 13 Fri,
  Nov 19 Thu, Nov 27 Fri, Dec 31 Thu, Jan 5 2027 Tue — all article weekday
  claims match (12月1日星期二, 12月14日星期一, 12月16日星期三,
  12月18日星期五, 12月19日星期六, 12月20日星期日). P8 section-D story
  dates (14 Mon, 16 Wed, 18 Fri, 19 Sat, 20 Sun) all match.
- P7 golden quotes: all 8 are verbatim from this issue's own articles,
  with correct page refs (p.1, p.2, p.3, p.4, p.5, p.6, p.7, p.6).
- P7 reader's corner: VOL.6 previewed VOL.7 real letters; none received by
  Dec 7, deferred to VOL.9 — consistent with the editor's disclosure in
  both languages.
- ABSTRACT.txt: single line, 512 chars, no ASCII double quotes, Russian,
  correct facts (VOL.8, Dec 14–20 2026, Avengers 5, presale >100M yuan,
  Harbin Ice and Snow World, UNESCO cuisine listing, Star Awards, luge
  World Cup + CBA, 3.47M exam applicants, word of the year Token,
  150 exercises, A2–B2).
- Both PDFs: 8 pages each (pypdf).

## §7 Visual pass — all 8 cards reviewed (final render)

- P1: clean. Masthead, badge, dark headline band, calendar (7 days, all
  correct), contents, word-of-week, cinema photo + credit
  (Photo: Joe Mabel – CC BY-SA 3.0), flash quiz Q7–10, footer. No overflow.
- P2: clean. Harbin photo + credit (Rincewind42 – CC BY 2.0), "А ты знал?"
  fact box, "А ты?" paragraph, vocab cards, Q11–28. No overflow.
- P3: clean. Hotpot photo + credit (Raysonho – CC0), culture calendar,
  TO-FILL box (Star Awards results, in Chinese + Russian), "А ты?",
  Q29–46. No overflow.
- P4: clean. Luge photo — the partial `var` banner lettering at its right
  edge is part of the source image (baked in, not a layout defect).
  Sports calendar, TO-FILL box (PMGC/PGC champions), match-words box, CBA
  schedule table, Q47–64. No overflow.
- P5: clean. Study-desk photo + credit (Gnarlycraig – public domain), exam
  calendar, TO-FILL box (post-exam reactions), checklist, "А ты?", Q65–82.
  No overflow.
- P6: clean. Chart bars 474/438/388/343/347 (2023–2027) with source caption
  (Ministry of Education, Nov 13, 2026; practice-data disclosure in Chinese
  + Russian), key-points box, three questions, "А ты?", Q83–100. Bar
  lengths proportional (2027 bar visibly longer than 2026). No overflow.
- P7: clean. Three level columns (A2/B1/B2), error clinic (4 items, Russian
  glosses tight to each), frame construction box, reader's corner letter +
  editor disclosure + brush photo (Mx. Granger – CC0), golden quotes —
  **all 8 attributions in-column, tight to their quotes, with correct page
  refs** (p.1, p.2, p.3, p.4, p.5, p.6, p.6, p.7), next-issue preview
  (VOL.9), Q101–112. No overflow.
- P8: clean. Sections A–F with Russian heads, cloze/dialogue/writing,
  model essay, writing photo (Tookapic – CC0), answers block in 4 columns
  with per-page separators, last line `150. ✓ Открытое задание — образец
  в разделе F (132 знака).` at baseline 2537.12, footer clear. No overflow,
  no footer intrusion.
- **Visual: 0 defects.**

## §8 Spill OBSERVE triage — 0 real spill confirmed

All 175 OBSERVE candidates are neighboring content, not spilled content.
I triaged every small-gap (≤30 px) candidate myself (39 lines): P1 ABOVE
−20 px is the dark-band subtitle above the calendar box; P1 BELOW +24 px
is the `本周词 Слово недели` heading below the contents box; P2 BELOW
+20 px is the `Запомни предложение` example line below the vocab-cards
box; P2 ABOVE −24 px is the `冰雪词语卡` heading above that box; P7 ABOVE
−23.91 px is the `Конструкция: 不是…而是… — не X, а Y.` gloss line above
the reader's-corner box. Each was confirmed on its card as a separate
element in its own place. The remaining 136 candidates sit >30 px from
their box edge — beyond any plausible line advance. **0 SPILL confirmed,
not just trusted from the tool.**

## §9 D2 junctions — re-checked on the cards

- P1 masthead `简体中文版　VOL.8　复联5上映…`: spaces intact around `VOL.8`.
- P1 badge line `КИТАЙСКИЙ　ТЕКСТ　ПОЯСНЕНИЯ НА РУССКОМ`: full-width spaces intact.
- P1 dark band `Мстители, экзамены и лёд　см. стр. 2, 3 и 5`: clean.
- P2 glosslines (`kāiyuán 开园 — (о парке) открыться · yùshòu 预售 — …`):
  spaces intact at every CJK↔Latin junction, no gluing.
- P6 glosslines (`bàomíng rénshù 报名人数 — число подавших заявки · …`): clean.
- P7 A2 paragraph (`Слова недели: 词元 (cíyuán, Token), 手搓 (shǒucuō, …),
  夯爆了 (hāngbào le, …). Десять модных слов вышли 1 декабря, и 词元登顶了
  — Token на первом месте.`): clean, no eaten spaces.
- **D2: 0 defects.**

## §10 Defects — 0 issues

None. Round-2 D1 is fixed at the root and verified in source, text, SVG,
both PDFs and on the P8 card; no new defect was found in any gate, in the
full read, or in the visual pass.

## §11 Observations (non-blocking, recorded, not defects)

- O1. Q39 / Q111 / Q112 keys not derivable from article prose are
  NON-BLOCKING observations, not defects, per the coordinator's standing
  adjudication (dispatched with this round; also recorded in round-2 §10 O1
  and FIX2-LOG §6). Note: the file `coordinator-adjudication-round2.md`
  was not found in the edition directory — the ruling itself is on record
  in the dispatch, in round-2 §10 O1 and in FIX2-LOG §6, and I applied it
  as dispatched without re-litigating it. Q112's key is factually correct
  (round-2 §6 verified it independently: 《咬文嚼字》 2026十大流行语 #10)
  and all three keys ARE in the printed issue in the P8 answer notes.
- O2. Round-2's report wrote the P2 photo credit as "Rinzewind42"; the
  edition (SVG, text.md, core) consistently says **Rincewind42**, which is
  the photographer's name. The round-2 spelling was a transcription slip
  in that report, not an edition defect. No action.
- O3. P4 luge photo right edge shows partial `var` banner lettering. It is
  baked into the source image (2010 Winter Olympics luge photo), not a
  layout defect. Noted, no action.
- O4. Q67/Q71 verb agreement (`Записались 3,47 млн человек` vs
  `Записалось 3,47 млн человек`): both forms are grammatical in Russian
  with `миллион + genitive plural`; inconsistent but not an error.
  `Бэйцзин БГ` (Q55 note) follows the same-core sibling rendering
  (`Beijing BG` in zh-cn-en); transliteration choice, not a defect.
- O5. The three TO-FILL boxes (P3 Star Awards results, P4 PMGC/PGC
  champions, P5 post-exam reactions) are intentional press-time
  placeholders in both languages ("不得预写 / Не выдумывать"), per SOP —
  not defects.

## Verdict

**Verdict: FINAL — 0 issues.**
