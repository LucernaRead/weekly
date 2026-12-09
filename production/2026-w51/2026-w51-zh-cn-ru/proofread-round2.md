# Proofread — round 2 (independent), 2026-W51 zh-cn-ru — NOT FINAL

Edition: `2026-w51-zh-cn-ru` (target zh-cn, native ru), VOL.8, Dec 14–20, 2026.
Core: `production/2026-w51/core-zh-cn/` (round-3 FINAL, 0 issues).
Date: 2026-12-08. Author: independent round-2 proofreader (fresh eyes, full SOP §8 round).
Scratch: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-zh-cn-ru-r2-dec08/`
(all gate logs, scripts, crops and extracted string dumps are there).

**This is the independent proofreading round. It does NOT certify FINAL:
1 edition-layer defect found (see §9, D1).**

## §1 SHA verification — 4/4 match

Recomputed with `sha256sum` on the shipped files (sizes match the KIT):

| File | Size (B) | SHA-256 | Match |
|---|---|---|---|
| `Lucerna-VOL8.pdf` (print) | 21,760,773 | `3ca25aac931c7779d392b7c21e0ca3833917a51b25fff25a0d5ad67c7bd84924` | yes |
| `Lucerna-VOL8.web.pdf` (web) | 2,835,402 | `b4dabf9c055337faca9aebc83772187f9d823a0d1b2b44c94914323ee6f1dc1b` | yes |
| `2026-w51-zh-cn-ru.text.md` | 58,269 | `eb59002097f197cf22437da6dec9bb5a464b4ed2b39c53850a65ef1a9d78371d` | yes |
| `ABSTRACT.txt` | 902 | `ec3b2903fafc4b97ea5b68d93b56eba113575e11e8565dcfe10c3cbac87682b5` | yes |

All four SHAs are exactly as dispatched by the coordinator. No stop condition triggered.

## §2 Gates re-run (all from scratch, tools venv, not builder logs)

| Gate | Command (tools/venv/bin/python) | Result |
|---|---|---|
| Freeze baseline | `freeze.py baseline --build <core> --core-svg <core>/svg --out <scratch>/freeze-baseline` | rc=0, **8/8 SVGs byte-identical**; shipped core SVGs unchanged by the run |
| Freeze diff | `freeze.py diff --core-svg … --edition-svg … --strict-cjk` | rc=0, **added CJK 0** on all 8 pages; added Latin strings 161 (all Russian explanation layer); removed per page p1 49 / p2 55 / p3 44 / p4 51 / p5 49 / p6 47 / p7 90 / p8 202 — identical to the KIT |
| P8 compare | `p8.py compare --core-p8 … --edition-p8 … --total 150` | rc=0, core 150 noted, edition 150 noted, **status CLEAN, missing=[], extra_count=0, keydiff=[]** |
| Occlusion audit | `occlusion_audit.py <edition>/svg` | rc=0, **selftest OK** (all 6 planted classes fired, clean controls silent), **0 flags** |
| Boxtitle | `boxtitle_check.py <edition>` | rc=0, **87 titles, 894 body lines, 0 DEFECT, 0 OBSERVE, 0 marginal** (see O2: the KIT's "892" is the builder's pre-final-run number) |
| Spill sweep | `spill_sweep.py <edition>` | rc=0, **36 boxes, 175 candidates, 0 SPILL, 175 OBSERVE** (see §8 triage) |
| Text layer | `pdftotext -layout` print vs web | **byte-identical, 102,045 B** both |
| P8 min font | from P8 SVG | **13.3 px = 9.98 pt** (same as core) |

Note on the SVG re-render: regenerating the registry with the edition's own
`dump_reg.py` re-rendered all 8 edition SVGs as a side effect (content modules
run as `__main__` build their pages; SVGs rewritten 20:28:50–20:32:01 UTC,
deterministic build). Content-identity was verified afterwards (current SVG
text multiset == shipped `.text.md` content; only 8 blank-line formatting
lines differ), and **all five SVG gates above were re-run on the rewritten
SVGs with identical results** (logs `*2.log` in scratch). The PDFs were not
touched; their SHAs in §1 still hold.

## §3 Three-way key check (re-verified independently)

Registry regenerated fresh with the edition's `dump_reg.py` → 150 entries,
by page 10/18/18/18/18/18/12/38, A2 60 / B1 64 / B2 26 — matches the KIT.

- (a) Registry keys vs core registry keys: **150/150 identical, 0 diffs**,
  no missing, no extra (`registry-r2.json` vs `registry-core-r2.json`).
- (b) Registry keys vs printed keys: **150/150** by two independent methods:
  (1) canonical `p8.py compare` → keydiff=[] (§2); (2) my own column-aware
  SVG parse of the P8 answers block (4 columns split by x-range, wrapped
  lines re-joined, `three-way-b.log`): 150 entries, numbers continuous
  1–150, keys match the registry for 149/150. The single non-match is Q150,
  whose registry key is the placeholder `(开放题，范文如下)` and whose printed
  form is `✓ Открытое задание — образец в разделе F (132 знаков).` — the
  open writing task, by design, not a literal key. Q112's printed key
  `中式DNA觉醒` parses exactly.
- (c) Key-in-article: whole-`.text.md` check finds only Q150's placeholder
  absent, identically in edition and core — i.e. no fan-out delta. By the
  builder's narrower prose-scope definition, Q112's key `中式DNA觉醒` does
  not occur in the P7 article prose (it occurs only as the Q112 stem and
  the printed P8 answer). See observation O1 — settled core adjudication,
  factually correct, non-blocking; not re-litigated here.

## §4 P8 true last-line baseline — re-measured, two methods

- SVG `<text>` nodes, max y below the footer band (y < 2596): **2537.12**
  (nodes `китайской / ДНК / .` — the wrapped Q112 note), identical in core.
- PDF page-8 span origins (PyMuPDF): max origin y below 2596 px =
  **2537.12 px** (1902.84 pt). Same value.
- 2537.12 is inside the 2560 guide. The flow cursor (2506.4) understates it,
  as the KIT says. Confirmed, not taken on trust.

## §5 D2 junctions — re-measured from card crops (my own crops)

- P1 masthead `简体中文版　VOL.8　复联5上映…`: spaces intact around `VOL.8`.
- P1 badge line `КИТАЙСКИЙ　ТЕКСТ　ПОЯСНЕНИЯ НА РУССКОМ`: full-width spaces intact.
- P1 dark band `Мстители, экзамены и лёд　см. стр. 2, 3 и 5`: clean.
- P2 glosslines (`kāiyuán 开园 — (о парке) открыться · yùshòu 预售 — …`):
  spaces intact at every CJK↔Latin junction, no gluing.
- P6 glosslines (`bàomíng rénshù 报名人数 — число подавших заявки · …`): clean.
- P7 A2 paragraph (`Слова недели: 词元 (cíyuán, Token), 手搓 (shǒucuō, …),
  夯爆了 (hāngbào le, …). Десять модных слов вышли 1 декабря, и 词元登顶了
  — Token на первом месте.`): clean, no eaten spaces.
- Fix regions re-checked on the final cards: P1 word-of-week gloss now 2 lines
  (`「预售」 yùshòu — предпродажа. 电影还没上映，先买票，叫预售。`),
  no rule crossing; P1 calendar note now 4 lines inside its box
  (`На момент сдачи номера: 7 дек. Финалы киберспорта завершаются 13 дек.;
  дата открытия «Мира льда и снега» уточняется. Всё время — пекинское.`);
  P7 frame title `本周句式　Конструкция` fits its box.
- **D2: 0 defects.**

## §6 Full read — Russian layer, 150 keys, facts

- Read all 150 registry keys + notes one by one (`answers-r2.txt`) and all
  286 distinct Russian explanation strings (extracted per page,
  `ru-strings-r2.txt`, plus the full `.text.md` read in normalized form).
- All 150 keys numerically verified against stems/articles, incl. arithmetic:
  474−347=127 (Q92), 474−343=131 (Q91), 347−335=12 → 120,000 (Q96),
  347−343=4 → 40,000 (Q77/Q84/Q94), 190,500 → 19.05 (Q72), 12,999 (Q24),
  1.25M → 125 (Q16), 400,000 m³ → 40 (Q17/Q133), 12M → 1200 (Q20),
  82 sub-items (Q36/Q139), 46 projects (Q34/Q125), 21st session (Q39),
  Beijing 4 matches 14/16/18/20 Dec (Q59), 6 games Dec 14 (Q58),
  PMGC $3M / PGC $1.5M (Q51/Q56). No wrong key, no wrong option letter
  (spot-verified Q47–Q51 options at full resolution after a downscale
  misread scare: Q48 options are 第一站/第二站/第三站, key C = 第三站 ✓).
- Russian numeral+noun agreement scanned programmatically across all pages:
  every combination is correct **except D1** (`132 знаков`). Correct examples
  checked: `82 подпункта`, `4 матча`, `46 проектов`, `140 артистов`,
  `190 500 человек`, `12 999 юаней`, `328 юаней`, `3,47 млн человек`,
  `4,406 млрд юаней` (4.406 bn, decimal comma), `1,25 млн м²`.
- Leftover-English sweep (all Latin tokens in all 8 SVGs): only allowed
  items — option letters, level badges, pinyin fragments, brands/acronyms
  (CBA, PMGC, PGC, PUBG, WCBA, Disney, Maimang 50, Mate X8, Token,
  China Haul, Star Awards), photo credits (Joe Mabel, Rinzewind42,
  Raysonho, Gnarlycraig, Mx. Granger, Tookapic; CC BY(-SA)/CC0/Wikimedia),
  TO-FILL, VOL.6/7/8/9, `Level A2→B1`, section letters, `не X, а Y`.
  No stray English sentence in the explanation layer.
- Dates/weekdays verified with `date -d` (Asia/Shanghai): Dec 1 Tue,
  Dec 14 Mon, Dec 15 Tue, Dec 16 Wed, Dec 17 Thu, Dec 18 Fri, Dec 19 Sat,
  Dec 20 Sun, Dec 13 Sun, Dec 5 Sat, Dec 7 Mon, Nov 6 Fri, Nov 13 Fri,
  Nov 19 Thu, Nov 27 Fri, Dec 31 Thu, Jan 5 2027 Tue — all article weekday
  claims match (12月1日星期二, 12月14日星期一, 12月16日星期三,
  12月18日星期五, 12月19日星期六, 12月20日星期日).
- Q112 key factual check (web, 3 sources): 《咬文嚼字》 published
  "2026年十大流行语" on Dec 1, 2026; **#10 is 中式DNA觉醒**; the list order
  (1 词元, 2 手搓, 3 ××友好型, 4 新大众××, 5 夯爆了, 6 不烧心,
  7 中国购物开箱, 8 大结果, 9 一人公司, 10 中式DNA觉醒) and "5 of 10
  AI-related" both match the edition. The key is factually correct (see O1).
- ABSTRACT.txt: single line, 513 chars, no ASCII double quotes, Russian,
  correct facts (VOL.8, Dec 14–20 2026, Avengers 5, presale >100M yuan,
  Harbin Ice and Snow World, UNESCO cuisine listing, Star Awards, luge
  World Cup + CBA, 3.47M exam applicants, word of the year Token,
  150 exercises, A2–B2).

## §7 Visual pass — all 8 cards reviewed (final render)

- P1: clean. Masthead, badge, dark headline band, calendar (7 days, all
  correct), contents, word-of-week, cinema photo + credit
  (Photo: Joe Mabel – CC BY-SA 3.0), flash quiz Q7–10, footer. No overflow.
- P2: clean. Harbin photo + credit (Rinzewind42 – CC BY 2.0), "А ты знал?"
  fact box, "А ты?" paragraph, vocab cards, Q11–28. No overflow.
- P3: clean. Hotpot photo + credit (Raysonho – CC0), culture calendar,
  TO-FILL box (Star Awards results, in Chinese + Russian), "А ты?",
  Q29–46. No overflow.
- P4: clean. Luge photo — the partial `var` banner lettering at its right
  edge is part of the source image (see O3), not a layout defect. Sports
  calendar, TO-FILL box (PMGC/PGC champions), match-words box, CBA schedule
  table, Q47–64. No overflow.
- P5: clean. Study-desk photo + credit (Gnarlycraig – public domain), exam
  calendar, TO-FILL box (post-exam reactions), checklist, "А ты?", Q65–82.
  No overflow.
- P6: clean. Chart bars 474/438/388/343/347 (2023–2027) with source caption
  (Ministry of Education, Nov 13, 2026; practice-data disclosure in Chinese
  + Russian), key-points box, three questions, "А ты?", Q83–100. No overflow.
- P7: clean. Three level columns (A2/B1/B2), error clinic (5 items, Russian
  glosses tight to each), frame construction box, reader's corner letter +
  editor disclosure + brush photo (Mx. Granger – CC0), golden quotes —
  **all 8 attributions in-column, tight to their quotes, with correct page
  refs** (p.1, p.2, p.3, p.4, p.5, p.6, p.6, p.7), next-issue preview
  (VOL.9), Q101–112. No overflow.
- P8: clean. Sections A–F with Russian heads, cloze/dialogue/writing,
  model essay (verified exactly 132 characters), answers block in 4 columns
  with per-page separators, last line `китайской ДНК.` at baseline 2537.12,
  footer clear. No overflow, no footer intrusion.
- **Visual: 0 defects.**

## §8 Spill OBSERVE triage — 0 real spill confirmed

All 175 OBSERVE candidates are neighboring content, not spilled content.
Independently triaged every small-gap (≤30 px) candidate (57 lines,
`spill-triage.log`): each fails the same-flow test on size, x-start and/or
gap (e.g. P1 ABOVE −20 px: candidate 18 pt vs box first line 25 pt,
gap-to-first 60.0 px vs ~25 px expected advance — the dark-band subtitle
above the calendar box; P1 BELOW +24 px: `本周词 Слово недели` heading
below the contents box, size 22 vs 21, x 1439.5 vs 1475.1, gap 40.0 px;
P2/P7 cases are section headings and example lines). The remaining 118
candidates sit >30 px from their box edge — beyond any plausible line
advance. **0 SPILL confirmed, not just trusted from the tool.**

## §9 Defects — 1 issue

### D1. Russian numeral agreement: "132 знаков" → "132 знака" (2 printed occurrences, 1 root cause)

Russian rule: numerals ending in 2/3/4 (except 12–14) govern the genitive
singular — 132 = сто тридцать два → "132 знака", not "132 знаков".

Occurrence 1 — P8, section F intro (content8.py:100), SVG `p8-ceyan.svg`
y=487, printed:
> Письмо: единственного верного ответа нет. Вот образец на **132 знаков**.

Occurrence 2 — P8, answer 150 note (content8.py:101; registry Q150 note),
SVG `p8-ceyan.svg` y=2491, printed:
> 150. ✓ Открытое задание — образец в разделе F (**132 знаков**).

The number itself is correct: the model essay was counted and is exactly
132 characters. Only the noun case is wrong.

Fix: in `content8.py:100–101`, change `{NCHARS} знаков` → `{NCHARS} знака`
in both f-strings (or make the unit numeral-aware), then rebuild the edition,
re-export the text, and re-run this proofreading round from scratch. The
self-check's claim of "no Russian grammar/case errors" missed this one.

## §10 Observations (non-blocking, recorded, not defects)

- O1. Q112 key-in-article (149/150 by prose scope): the key `中式DNA觉醒`
  is absent from the P7 article prose (verified: it occurs only as the Q112
  stem and the printed P8 answer, in both edition and core). Per the
  coordinator's standing adjudication (2026-12-08 20:10/20:13 UTC, run-log),
  Q112-class items are core editorial choices, factually correct,
  non-blocking observations. I verified the fact independently (§6): the key
  is the genuine #10 buzzword of 2026. Recorded as an observation only; it
  does not affect the verdict.
- O2. Boxtitle body-line count: my re-run reports 894 body lines vs the
  KIT's 892. The KIT number comes from the builder's 19:46 run, before the
  final 20:05–20:09 render; 894 is the final-render value (0 DEFECT either
  way). KIT number is stale, not a defect.
- O3. P4 luge photo right edge shows partial `var` banner lettering. It is
  baked into the source image (2010 Winter Olympics luge photo), not a
  layout defect. Noted, no action.
- O4. `dump_reg.py` re-renders all 8 edition SVGs as a side effect (content
  modules run as `__main__` build their pages). The rewrite proved
  content-identical and all gates were re-run on the rewritten SVGs with
  identical results (§2). Future proofreaders should expect this side
  effect and re-run gates after any registry regeneration.
- O5. Q67/Q71 verb agreement (`Записались 3,47 млн человек` vs
  `Записалось 3,47 млн человек`): both forms are grammatical in Russian
  with `миллион + genitive plural`; inconsistent but not an error.
  `Бэйцзин БГ` (Q55 note) follows the same-core sibling rendering
  (`Beijing BG` in zh-cn-en); transliteration choice, not a defect.

## Verdict

**Verdict: NOT FINAL — 1 issue.**
