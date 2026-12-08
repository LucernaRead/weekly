# Independent proofread round 2 — 2026-w51-zh-cn-it (target zh-cn × native it)

Proofreader: independent (round 2, sceptical). Builder self-check
(`proofread-round1-self.md`, CLEAN) was NOT relied on; every gate below
was re-run from scratch and every answer re-checked against the article.
Build 3. Report date: 2026-12-08.

## 0. SHA verification (all four match the dispatch; no stop needed)

| File | Size (B) | sha256 | Dispatch | Result |
|---|---|---|---|---|
| `Lucerna-VOL8.pdf` (print) | 21,603,017 | `7ecc3c0b429913f98caaf5c1894f37508645fe3a03c9dcd18e426da2bf8436b0` | same | MATCH |
| `Lucerna-VOL8-web.pdf` (web) | 2,687,334 | `971cbe6fe87c12d4e61a711a21203559b607ea8a39215d5680a8cec915255ca0` | same | MATCH |
| `2026-w51-zh-cn-it.text.md` | 47,766 | `aa99d5603cc3b7245b40c919803a54615271958f2f2b8ec723bc86505849ce8e` | same | MATCH |
| `ABSTRACT.txt` | 300 | `2d08124eb117eb57e863111d8ee60068b977c4c554f0d0645b1154a7a52f9fd1` | same | MATCH |

Core SHAs re-verified against the dispatch: core print
`937a40407b33cde86aef6f725150940f8a963c721f0356c600bf68b5faa6fd90`,
core web
`630ff065d38a42d22e7e3b74f3f19c4d19b1b381b71e68c3e3da52294558a273`
— both match the files in `core-zh-cn/`.

## 1. Gates re-run (all independent, in my scratch
`hidden_files/w51/scratch-proof-zh-cn-it-r2-dec08/`)

- **freeze.py diff --strict-cjk** (`freeze-diff.log`, `freeze-diff.json`):
  rc=0. TOTAL added CJK characters: 0 on all 8 pages. CJK drops are
  only the masthead badge line (P1) and the footer page number
  (`第{n}版／共8版` → `Pagina {n} di 8`), both per the W50 pair precedent.
- **freeze.py baseline** (core self-reproduction, `freeze-baseline.log`):
  rc=0, **8/8 SVGs byte-identical**; shipped core SVGs unchanged by the run.
- **p8.py compare** (`p8-compare.log`, `p8-compare.json`): core 150 noted,
  edition 150 noted, status **CLEAN**, missing=[], extra_count=0,
  keydiff=[].
- **occlusion_audit.py** (`occlusion.log`, `occlusion.json`): selftest OK
  (all six planted classes fired, clean controls silent); **0 flags**
  (core 0, NEW vs core 0). Note: `--selftest` alone runs only the
  selftest, so the audit was run without it, with `--core`.
- **boxtitle_check.py** (`boxtitle.log`): 56 titles, 582 body lines,
  **0 DEFECT, 0 OBSERVE**, 0 marginal.
- **spill_sweep.py** (`spill.log`): 36 boxes, 97 candidates,
  **0 SPILL, 97 OBSERVE** (same OBSERVE count as core).
- **pdftotext print vs web**: byte-identical, both 45,900 B default and
  97,732 B with `-layout` (the KIT's 97,732 B figure is the `-layout`
  output — confirmed, not a discrepancy).
- **P8 true last baseline** (own script `r2_p8_baseline.py`, SVG `<text>`
  y, NOT flow cursor): max baseline in the keys region (y 1384–2560) is
  **y=2523.69** — the Q37 line (`37. 艺人 — Oltre 140 artisti nel primo
  elenco.`), exactly the builder's figure. Footer rule y=2596; clean gap
  **72.31 px**. P8 min font size **13.3 px = 9.98 pt** (whole page and
  keys region).
- **FIX-1 re-check** (P7-b2 head too wide): head re-measured with PIL
  true advances — `B2` prefix 33.2 px + CJK `　十个词，一张快照　`
  240.0 px + `Istantanea` (Newsreader SemiBold 24) 125.0 px =
  **398.2 px < 422.5 limit**; visually fits on the P7 card.
- **FIX-2 re-check** (P1 press line): press line is 4 wrapped lines,
  last baseline **y=1339.325**, **18.68 px clear** of the box bottom
  (1358.0); visually inside its box on the P1 card.
- **D2/D3 junction re-test** (own script `r2_junctions2.py`,
  background-adaptive modal-colour ink detection on the rendered PNG
  cards): **181** CJK↔Latin space junctions measured (ASCII space +
  U+3000 separators; my count also includes footer lines the builder's
  160-count excluded — medians agree), **median gap 25 px**,
  P8 13.3 pt key lines 3–4 px. Tightest real gap ≈2 px at P8
  `写 | 120~180` (y=600.3), visually confirmed present on an 8× crop;
  the two other sub-2 px readings (`bàomíng | 报名` P5,
  `dic., e | 词元` P7) are PIL-vs-Cairo advance drift of ~1 px, both
  visually confirmed as clear spaces. **No eaten space — D3 NOT ported
  is justified.**
- **Registry/keys**: p8 compare CLEAN (above); model text counted
  **exactly 132 characters**; answer-key numbers 1–150 complete, no
  gaps/duplicates; all 8 golden sentences occur exactly 2× each
  (article + P7 list); P7 attributions verified in-column on the card
  (clinic glosses, golden-sentence `(Pagina N)` refs, reader-letter
  disclosure, VOL.9 teaser).

## 2. Full read-through (all 3804 lines of `.text.md` + all 8 cards)

- Italian layer: read end to end against the Chinese context. No typos,
  no mistranslations, no leftover English in the explanation layer found
  (residual English is only intended keeps: photo credits, acronyms inside
  Chinese stems, the `TO-FILL` label, `Lucerna`). Italian number style
  consistent (comma decimals, dot thousands: `1,25 milioni`, `190.500`,
  `12.999 ¥`, `3,47 milioni`, `4,74 milioni`, `4,406 miliardi`).
- Dates/weekdays verified with `date -d`: Dec 1 Tue, Dec 7 Mon,
  Dec 13 Sun, Dec 14 Mon, Dec 16 Wed, Dec 18 Fri, Dec 19 Sat, Dec 20 Sun,
  Dec 22 Tue, Dec 31 Thu, Jan 5 2027 Tue — all as printed.
- Arithmetic re-checked: 474−343=131; 474−347=127; 347−343=4 (+1.2%);
  347−335=12; CBA Dec 14 = 6 games; Beijing 4 games/week; 41+3+2=46.
- Fresh fact checks (web, 2026-12-08): 中餐申遗 Dec 1 Xiamen, 21st
  session, 46 total world #1, 82 sub-items (Xinhua/广州日报); 2026十大
  流行语 Dec 1 《咬文嚼字》 list in exact order incl. ⑩中式DNA觉醒,
  5 AI-related, 画地为牢落选 + 黄安靖 explanation; 考研 347万 (+4万 vs
  343万; 2023:474/2024:438/2025:388/2026:343), exam Dec 19–20, 19th
  morning 思想政治理论/管理类综合能力 (教育部, Nov 13); 复联5 Dec 16
  China, 2 days before North America, presale Dec 4, >¥100M by Dec 5
  21:06, 复联4 ¥4.406B cumulative incl. re-release; 哈尔滨冰雪大世界
  28th, 1.25M m², 400,000 m³, ~100 slides, 400 m west slide, Frozen zone
  first time, ¥328 (Dec 4), presale Dec 6 09:00 for Dec 24+ only, opening
  mid-Dec TBC, Jan 5 = 43rd festival opening, Dec 7 7th 采冰节. **All
  load-bearing facts confirmed true.**
- TO-FILL ×3 present and unfilled (P3 Star Awards, P4 PMGC/PGC,
  P5 post-考研 reactions), each with 截稿前补填，不得预写 + Italian
  `Non inventare.` (P3, P5; P4 omits it — see O-1).
- W50 promises §11: all 4 covered (考研初试 P5+P6; 冰雪大世界 P2+Q148;
  冬至 P7 teaser; 来信/最佳作文 P7 disclosure → VOL.9).
- ABSTRACT.txt: Italian, single line, no ASCII double quotes, all facts
  in-issue (Avengers 5, Harbin, UNESCO cuisine, CBA, magistrale exam;
  150 exercises, A2–B2, answers p. 8).
- 8 cards viewed: no overflow, overlap, footer intrusion, or wrong image.
  P1 press line inside its box; P7-b2 head fits; P8 keys end well above
  the footer.

## 3. Issues (3 — all core-inherited; the answers are factually TRUE per
## §2, but none of the three is derivable from the printed issue)

### I-1 — Q39: the session number is never stated in the issue
- Location: P3 exercise C, stem `.text.md` L1311:
  `中餐申遗在第___届常会上通过评审。` ; P8 key `.text.md` L3559:
  `39. 21 — La 21ª sessione del comitato.`
- Evidence: `二十一` / `21` occurs **0 times** in the P3 article prose,
  sidebars, calendar, P3 SVG, and the core P3 SVG/text — verified by grep
  on the edition `.text.md`, the core `.text.md`, both P3 SVGs, and by
  reading `core-zh-cn/content34.py` (Q39's key is defined at line 99–100
  with no session number anywhere in the article source). The P3 article
  says only "通过了联合国教科文组织的评审" with no session number.
- The KIT's explanation ("article states the session in characters") is
  **false** — there is no such sentence in characters or digits.
- Externally the answer is true (Xinhua, Dec 1: 第21届常会, Xiamen), so
  the answer key must NOT be changed; the article must gain the fact.

### I-2 — Q111: the 画地为牢落选 debate is never stated in the issue
- Location: P7 B2 exercise, stem `.text.md` L2818:
  `「画地为牢」落选了，说明什么？ A. 有人争论，榜单不是人人都同意 ·
  B. 这个词没人用 · C. 这个词是错的` ; P8 key:
  `111. A — Assenza dibattuta; le liste non sono unanimi.`
- Evidence: `画地为牢` occurs **exactly once** on P7 — in the question
  stem itself (SVG grep of `p7-ciyu.svg`: 1 occurrence; same in core).
  The B2 prose (`core-zh-cn/content7.py` lines 46–61) never mentions the
  word, the shortlist miss, or any debate; the answer note is the only
  place the debate is stated. A reader has no article basis to choose A
  over B/C.
- Externally true (《咬文嚼字》主编黄安靖, Dec 2: 热梗、尚不具备流行语
  属性、依附特定节目语境，引发网友讨论） — again, the fix is to put the
  fact in the prose, not to change the answer.

### I-3 — Q112: the tenth buzzword never appears in the P7 article
- Location: P7 B2 exercise, stem: `十大流行语的第十个是___。` ;
  P8 key `.text.md` L3736–3740: `112. 中式DNA觉醒 — La decima parola:
  il risveglio del DNA cinese.`
- Evidence: `中式DNA觉醒` / `DNA` / `觉醒` occur **0 times** in
  `p7-ciyu.svg` and in the P7 article text (grep); the only occurrences
  in the whole edition are the P8 answer-key lines themselves. The printed
  P7 columns name only **9 of the 10** words (A2: 词元、手搓、夯爆了；
  B1: ××友好型、新大众××、中国购物开箱、一人公司、不烧心、大结果；
  B2: the five AI words, adding only 一人公司）. The KIT's explanation
  ("split across wrapped lines in the dump") misattributes the P8-key
  occurrence as article evidence — the match is the answer key, not the
  article.
- Externally true (Dec 1 list, #10 = 中式DNA觉醒） — the fix is to name
  the tenth word in the B2 prose, not to change the answer.

**Fix suggestion (all three, one fix):** fix in the **core**
(`core-zh-cn/content34.py` P3 article + `content7.py` B2 prose), then
re-fan-out this edition — the defects are identical in the FINAL core and
in every fan-out. Concretely: (a) P3 article: add the session number,
e.g. "在第21届常会上通过评审" (and the Italian `21ª sessione` follows
automatically from the key note); (b) P7 B2 prose: add one sentence
naming the tenth word and the 画地为牢 debate, e.g. after the five-AI
sentence: "La decima parola è 中式DNA觉醒；「画地为牢」non è entrata
in lista e la scelta ha fatto discutere." (core English + each fan-out's
reader language). Weaker alternative: rewrite Q39/Q111/Q112 to ask only
what the printed prose states. Do NOT change the three answer keys —
they are factually correct.

## 4. Observations (not issues)

- **O-1** P4 TO-FILL Italian omits `Non inventare.` (P3/P5 have it);
  Chinese 不得预写 is present in all three boxes, so the instruction is
  unambiguous. Already noted in core round-3 observation 2.
- **O-2** P7 golden sentences: `「先看数字，再看说法」` (Pagina 6) is
  listed after `「词元登顶」` (Pagina 7) — page order is not monotonic
  in the list. Page refs are correct; no ordering is promised. Cosmetic.
- **O-3** The KIT's three-way key-check explanations for Q39/Q112 are
  wrong (see I-1/I-3) and should be corrected when the fix lands, so the
  next proofreader is not misled.
- **O-4** My junction count (181) vs the builder's (160): I also count
  U+3000 separators and footer lines their counter excluded; medians agree
  (25 px) and the substance agrees (no eaten space).
- **O-5** The P4 luge photo's cut-off "van…" banner is in the source
  photo (core round-3 observation 3). Pre-existing.
- **O-6** VOL.9 preview "跨年夜《沙丘3》来了" — Dec 31 falls in the
  VOL.10 week, not VOL.9 (core round-3 observation 3, carried forward).
  A forward teaser, not a dated claim inside VOL.9; not re-flagged.

## 5. P7 attribution check (per brief)

Clinic quotes + Italian glosses in-column ✓; golden sentences + `(Pagina
N)` refs, all 8 verified verbatim against their articles with correct
page numbers ✓; reader letter (小林） + disclosure + VOL.9 carry-over ✓;
teaser (VOL.9 preview) ✓. No attribution outside its column, no overlap.

**Verdict: NOT FINAL — 3 issues.**
