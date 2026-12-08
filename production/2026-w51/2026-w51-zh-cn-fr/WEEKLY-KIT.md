# WEEKLY-KIT — 2026-w51-zh-cn-fr

Simplified Chinese target, French reader explanations. Lucerna Weekly
VOL.8, week 14–20 December 2026. Fan-out of FINAL core `core-zh-cn`
(independent round 3, 0 issues).

- Source core: `/home/hatch/workspace/weekly-git/production/2026-w51/core-zh-cn/`
  - Print `Lucerna-VOL8.pdf` 21,614,646 B,
    SHA-256 `937a40407b33cde86aef6f725150940f8a963c721f0356c600bf68b5faa6fd90`
  - Web `Lucerna-VOL8-web.pdf` 2,698,510 B,
    SHA-256 `630ff065d38a42d22e7e3b74f3f19c4d19b1b381b71e68c3e3da52294558a273`
  - `2026-w51-zh-cn-zh-cn.text.md` 46,462 B,
    SHA-256 `c0b80c3e19b4aeb04d1791ec073f1b947522eedc8978834dca55102ca86ee52b`
  - `ABSTRACT.txt` 295 B,
    SHA-256 `87f9567f32706ba6311a7d4efaacb1d53fab42051382afb71d1b0b8e1cc9c6f1`
  - 150 exercises (A2 60 / B1 64 / B2 26); by page 10/18/18/18/18/18/12/38.
    P8 min font 13.3 px = 9.975 pt (≥9.75 pt required).
    TO-FILL ×3 (P3 Star Awards, P4 PMGC/PGC champions, P5 post-exam reactions).
- This edition: 8 pages, 150 exercises, same numbering and keys.
  French notes differ from the English core notes (explanation layer);
  page/level/type/key identical 150/150 vs core (registry comparison).
- Scratch/logs:
  `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-fanout-zh-cn-fr-dec08/`

## Translation conventions (explanation layer only)

Frozen byte-identical: Chinese articles/headlines, exercise stems and
options/matching words, keys (3rd arg of `ex()`), MUSTER/MODELO Chinese
text, captions (Chinese), photo credits (English), box-title Chinese
parts, chart labels, P7 clinic wrong/right Chinese sentences, reader
letter Chinese text, P7 teaser Chinese text, `— Page {pg} —`
separators, type labels Chinese （单选/完成句子/词汇配对/完形单选/写作）,
`Notes｜` gloss prefix, `p. N` quote refs, dates `2026年12月14日—12月20日`,
`VOL. 8　第8号`, masthead `Lucerna`, `TO-FILL` markers.

Translated: bridges/glosses (Chinese term + pinyin kept, English
explanation → French), vocab `words` lists, P7 `tb`/teaching paras +
heads + clinic notes (3rd element) + sentence frame + readers'-corner
disclosure English tail + quotes glosses + VOL.9 preview label,
exercise notes (4th arg of `ex()`), `match_set` notes, `instr=` labels,
type-label English second parts in heads/bands, furniture (masthead
tagline/top strip/badge, footer, band subtitles, "Plus à la page 3"-
style strings, etvous "And you?" paras, "Answers on page 8", TO-FILL
English lines), P8 band/heads/keys header/right note/writing
glossline/`Model answer: `, render filenames.

French forms follow the W50 zh-cn-fr edition where they exist
(verified by grep against `production/2026-w50/2026-w50-zh-cn-fr/`).

- Furniture: footer `Lucerna　简体中文周报 VOL.8　LUCERNA —
  HEBDOMADAIRE EN CHINOIS SIMPLIFIÉ` + `Page {n} sur {total}`; top
  strip `每周读中文　LIRE DU VRAI CHINOIS, CHAQUE SEMAINE`; tagline
  `给学中文的人的周报 — LIRE LA VRAIE CHINE, EN CHINOIS`; badge
  `简体中文正文　法语讲解 — TEXTE EN CHINOIS SIMPLIFIÉ　EXPLICATIONS
  EN FRANÇAIS`; byline `Rédaction Lucerna　Niveau de lecture A2`;
  heads `Lire et choisir` / `Mots à compléter` / `Nombres` /
  `Appariement` / `Lire le calendrier` / `Heures, nombres` /
  `Lire le graphique`; `Essaie tout de suite`, `Quiz éclair`,
  `Cette semaine`, `Sommaire`, `Mot de la semaine`, `Brèves`,
  `Réponses page 8　答案见第8版`; `Lis la page N et choisis la
  meilleure réponse.`; `Remplis chaque blanc avec le bon mot.`;
  `Réponds avec les dates et les chiffres de la page N.`; `Lis le
  programme de la page 4.`; `Lis le graphique de la page 6.`;
  instr `Compléter la phrase` / `Compléter` / `Associe les mots` /
  `Rédaction`; `说说你自己　Et toi?` (tu-form); `你知道吗　Le
  savais-tu?`; `Exemple d'exercice　练习例子`; `Quatre mots pour la
  saison de glace`; `Retiens la phrase: …`; box titles `Chiffres de
  la semaine`, `Dates culturelles`, `Dates sportives`, `Dates
  d'examens`, `Points clés`, `Trois questions`, `Mots des matchs`,
  `Mots de la semaine`, `Clinique des erreurs`, `Structure de
  phrase`, `Coin des lecteurs`; bands `Vie quotidienne`, `Jeunesse`,
  `Lecture approfondie`, `Point de langue`, `Test et corrigés`
  (`Culture`/`Sport` stay English per W50); P7 heads `Mots neufs` /
  `Structures` / `Instantané` (shortened from `Mots nouveaux` /
  `Un instantané` — HEAD TOO WIDE, see FIX-LOG F1); P8 heads
  `Vrai ou faux` / `Le grand quiz` / `Compléter` / `Lire & répondre`
  / `En conversation` / `Écriture`; P8 `Réponses — par page, avec une
  note pour chaque réponse`, `Toutes les notes en français　✓ = la
  tâche d'écriture`, `Rédaction — pas de réponse unique. Un modèle de
  {NCHARS} caractères suit.`, `Tâche libre — modèle F ({NCHARS}
  caractères).`, `Modèle: `; P7 phrases header `Phrases de la semaine
  (mot pour mot, tirées des articles de ce numéro)`; next-week
  `La semaine prochaine (VOL.9)`; TO-FILL French form `TO-FILL: …,
  à compléter avant le bouclage. Ne rien inventer.` (P4 TO-FILL
  omits `Ne rien inventer.` — the core P4 TO-FILL English line omits
  "Do not invent.", so the French does too).
- P1 box date rows French (`16 décembre, mercredi — …`,
  `19–20 décembre — …`, `20 décembre, dimanche — …`); `CBA 赛程
  Calendrier de la CBA (heure de Beijing)`; press-time para →
  `Bouclage: 7 déc. Finales d'esport terminées le 13 déc. ; date
  d'ouverture de la Cité des glaces à confirmer — résultats à
  compléter avant le bouclage. Heures de Pékin.` (shortened — see
  FIX-LOG F3).

Applied via `scratch-fanout-zh-cn-fr-dec08/apply_map.py` (310 rules,
each asserting its exact pre-count; two-phase: verify all counts,
write nothing on any mismatch; idempotent). Registry comparison over
all `ex()`/`match_set()` calls: page/level/type/key identical 150/150
vs core; notes differ 146/150 (French vs English; 4 language-neutral).

## D2 fix (mandatory, brief §9)

Ported verbatim from `core-ko/svglib.py` into this edition's
`svglib.py` `Page.text` run loop (trailing-space runs advance by
unkerned width). Core-zh-cn's svglib did NOT have it. Eaten-space
scan on the final print + web PDFs (`eaten_space_scan.py`, difflib
alignment on whitespace-stripped text, ratio 1.0000): 40 intended
Latin–CJK spaces, 0 EATEN in both PDFs, sets identical.

## Build steps

Venv python (cairosvg lives only there):
`/home/hatch/workspace/weekly-git/tools/venv/bin/python`

1. Scratch build copy at `scratch-fanout-zh-cn-fr-dec08/build/`
   (content*.py, bslib4.py, svglib.py, run.py, render_serial.py,
   checks.py, assets/). Content `OUT` repointed to dirname-based
   `os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")`
   (×5 files); `render.py`/`render_pdf.py` BASE → edition dir, print
   PDF name → `Lucerna-VOL8-zh-cn-fr.pdf`. Run `run.py` ONLY in the
   scratch copy, NEVER in the edition dir.
2. `run.py` (detached `nohup`, ~2 min; exceeds the ~180 s exec cap):
   require 0 FLOW OVERFLOW / TOO WIDE, TOTAL 150. Final run4:
   P1-headline 1626, P1-week 2094, P1-quiz 2491, P2-feature 1008,
   P2 col3 1226.9, P2-ex 2309, P3-feature 1111, P3 col3 1449.9,
   P3-ex 2146, P4-feature 1139, P4 col3 1733.4, P4-ex 2222,
   P5-feature 881, P5 col3 1506.6, P5-ex 2113, P6-feature 971,
   P6 col3 1067.5, P6-ex 2113, P7-a2 1148, P7-b1 1239, P7-b2 1114,
   P7 col3 1654.3, P7 image ends 1868.1, P7 teaser ends 2554.1
   (footer line 2596; 41.9 clear), P8-ex 798.5, P8 image ends 1104.3,
   P8-keys 2521.8 (last column; max keys-column bottom 2554.7 < 2560).
   Model chars 132. Levels A2 60 / B1 64 / B2 26.
3. Registry dump in the build copy (`dump_reg.py`, out path fixed to
   this scratch dir — de-fr's first run overwrote the de-en registry
   via a hardcoded path; fixed before re-dumping) → `registry.json`;
   core registry dumped the same way from a core copy →
   `registry-core.json`; compare page/level/type/key: 0 diffs.
4. `checks.py` in the edition dir (adapted from zh-tw-fr): 8 quotes
   exactly 2× each （预售破亿 / 去之前，先看公告 / 三餐四季 /
   先看出发，再看过弯 / 先考这一轮 / 曲线第一次拐了头 / 词元登顶 /
   先看数字，再看说法）, TRAD_ONLY_HITS [], P6 bar widths
   [876.9, 810.3, 717.8, 634.55, 641.95] = [474,438,388,343,347]×1.85,
   bar labels present. PASS.
5. Render under the shared lock
   (`/home/hatch/workspace/weekly-git/tools/render.lock.d/`):
   `render_waiter.sh` (tight 2 s claim loop inside one script — a
   plain poll-then-claim lost the race twice to waiters already queued
   since 19:56); 3-line owner.txt; EXIT trap releases only my own
   claim; NEVER touch another holder's lock; stale only if owner.txt
   >30 min old AND owner PID dead. Free memory ≥500 MB checked before
   each page (avail 589–1489 MB during the final render).
   `render_serial.py` per page + `pdf` merge, then `webpdf.py svg/
   Lucerna-VOL8-zh-cn-fr.web.pdf` (first arg is the SVG directory).
   First render: lock claimed 20:09:21Z, released 20:23:xxZ. Final
   render (after the F3 press-time fix): claimed 20:51:33Z, released
   20:59:xxZ. Only p1 differs between the two renders (p2–p8 SVGs
   byte-identical).
6. Gates (logs in scratch dir): `freeze.py baseline` (core re-render),
   `freeze.py diff` core-svg vs edition-svg, `p8.py extract` +
   `p8.py compare --total 150`, `occlusion_audit.py`,
   `boxtitle_check.py` / `spill_sweep.py` (edition dir), `pdftotext`
   print vs web (one explicit file each), D2 eaten-space scan, P8
   last-baseline measurement from the real PDF span origins.
7. Export `.text.md` via `scratch-…/export_zhcn_textmd.py`
   (SVG-based, H1 + `## Page N — <name>` + every non-empty `<text>`
   node in document order, masthead "Lucerna" dropped, footers kept;
   format matches the shipped zh-tw-fr `.text.md`).
8. Visual proofread round 1 self on the rendered cards (all 8, P1
   re-checked after the F3 fix); see `proofread-round1-self.md`.
   This is a SELF proofread, NOT a FINAL certification — the
   independent proofreader is dispatched separately.
9. Copy final `svg/`, `cards/`, print PDF, web PDF, `.text.md` into
   the edition dir; remove the core-named PDFs and core `.text.md`.

NEVER edit `.py` build sources with `muse.write`/`muse.edit` (they strip
bracketed text and flatten indentation); use exec Python replacements
only. NEVER pass a glob to `pdftotext`. NEVER hand-edit `index.json`.

## Fixes made in this edition

1. **P7 heads too wide (first build).** `A2　流行语里的新词　Mots
   nouveaux` 431.5 px and `B2　十个词，一张快照　Un instantané`
   439.8 px vs 422.5 px column. Shortened to `Mots neufs` (382.6) and
   `Instantané` (401.0). See FIX-LOG F1.
2. **P8 keys flow overflow (first build).** French key notes wrapped
   to 2 lines on 14 keys; keys ended 2588.7 vs bottom 2560 (3
   overflow warnings). Shortened 7 notes (Q3/Q9 shared note, Q4,
   Q11, Q14, Q150, Q111, Q112) to one line each; keys now end
   2521.8 (max column bottom 2554.7). See FIX-LOG F2.
3. **P1 press-time paragraph spilled 6.3 px below its box (spill
   sweep, first render).** Shortened 5 lines → 4 lines; spill sweep
   now 0 SPILL. See FIX-LOG F3.

## Gates (final build, 2026-12-08)

- `run.py` run4: TOTAL 150, 0 FLOW OVERFLOW / TOO WIDE; P8-keys
  2521.8; levels A2 60 / B1 64 / B2 26; by page 10/18/18/18/18/18/
  12/38; by type 完成句子 69 / 单选 49 / 词汇配对 20 / 完形单选 11 /
  写作 1; model chars 132.
- `checks.py`: PASS — 8 quotes 2× each, TRAD_ONLY_HITS [],
  P6 bars exact, labels present.
- `freeze.py baseline` (core re-render): 8/8 SVGs byte-identical
  (core SHAs re-verified: p1 dc4b09fc, p2 ec069fc6, p3 7c6c273d,
  p4 3f86eedd, p5 d364b3a9, p6 107a53f6, p7 e13002f8, p8 b3eb07a5);
  shipped core SVGs unchanged by the run.
- `freeze.py diff` core vs edition: rc=0; TOTAL added CJK
  characters: 1 — `法` (badge `法语讲解` replacing `英语讲解`).
  All other CJK diffs are run re-segmentation (identical char
  multisets — D2 port) + the footer translation (第/版/共 removed,
  replaced by French `Page n sur 8`). 524 added Latin strings, all
  French explanation/furniture; scanned string by string, 0 leftover
  English furniture strings (`Reading level`, `Answers on page 8`,
  `Fill in`, `And you?`, `EXPLANATIONS IN ENGLISH`, etc. — 0 hits).
- `p8.py extract`: noted set = 150 of 150. `p8.py compare
  --total 150`: CLEAN, missing=[], extra_count=0, uncertain=[],
  keydiff=[].
- `occlusion_audit.py`: 0 flags (selftest OK).
- `boxtitle_check.py`: 56 titles, 585 body lines, 0 DEFECT,
  0 OBSERVE, 0 marginal.
- `spill_sweep.py`: 36 boxes, 99 candidates, 0 SPILL, 99 OBSERVE
  (rc=0).
- `pdftotext` print vs web: byte-identical (106,340 bytes). Both
  PDFs 8 pages, 1462.5 × 2025 pts.
- D2 eaten-space scan: align ratio 1.0000, 40 intended Latin–CJK
  spaces, 0 EATEN in print and web, sets identical.
- P8 last baseline (real PDF span origins): max body yMax 1907.29
  pt, footer baseline 1968.00 pt, gap 60.71 pt; SVG keys last
  baseline 2539.2 px = 1904.44 pt; P8 min font 13.3 px = 9.975 pt.
- Registry vs core: page/level/type/key 0 diffs; notes differ
  146/150 (French, as intended).
- `.text.md` export: 50,517 B; TO-FILL ×3 present in French.
- Weekday check (`date -d`, Asia/Shanghai): Dec 14 Mon, 15 Tue,
  16 Wed, 17 Thu, 18 Fri, 19 Sat, 20 Sun, 2026; Dec 31 Thu — all
  French calendar rows and the `12月31日星期四` cross-check correct.

## Final files (SHA-256, lowercase)

- Print `Lucerna-VOL8-zh-cn-fr.pdf`: 21,609,498 B,
  `633e88f813d4acd3606a8b72c7dd7261822c74be12fa87a34b7d33dac9898b79`
- Web `Lucerna-VOL8-zh-cn-fr.web.pdf`: 2,695,816 B,
  `84422770abaf30d53caef066156ce7e8a51d9126f3b7b2b81c12d7c595e281e2`
- `2026-w51-zh-cn-fr.text.md`: 50,517 B,
  `0ebb3f1714e011de13ddd6572b1534acc2246158fe73321db4e5508d74346461`
- `ABSTRACT.txt` (French): 393 B,
  `02b82417906c8a978bbe1ee98880cf8fe07a9f64bc43a36c31723e674f45d1c8`
- SVG hashes (first 8 hex): P1 `02fbd93e`, P2 `9cd0290b`,
  P3 `9e451366`, P4 `e670ea7b`, P5 `0e030aa0`, P6 `ba443d89`,
  P7 `9b85cb5f`, P8 `39799ad9` (identical between the scratch build
  copy and the edition dir).
- Cards (1950×2700 PNG): p1-touiban 1,413,607; p2-shenghuo 1,010,190;
  p3-wenhua 1,037,948; p4-tiyu 1,059,751; p5-qingnian 900,794;
  p6-shendu 838,208; p7-ciyu 851,064; p8-ceyan 1,311,803.
- Min font-size per page (px): p1 14.0, p2 15.5, p3 15.5, p4 15.5,
  p5 15.5, p6 17.0, p7 15.5, p8 13.3.

## TO-FILL (3, carried verbatim from the core)

1. P3 Star Awards results (`TO-FILL : résultats des Star Awards, à
   compléter avant le bouclage. Ne rien inventer.`).
2. P4 PMGC/PGC champions (`TO-FILL : champions PMGC/PGC, à compléter
   avant le bouclage.` — no `Ne rien inventer.`, per the core P4 line).
3. P5 post-exam reactions (`TO-FILL : réactions après l'examen, à
   compléter avant le bouclage. Ne rien inventer.`).
Nothing invented. P7 `Coin des lecteurs` carries the editor's example
letter + disclosure (no real letters had arrived by Dec 7; carried
forward to VOL.9 per the W50 promises; F-MAIL rule: only letters the
user sends directly count).

## Notes

- NO commit, NO push. Week 2026-w51 only; nothing under
  `production/2026-w50/`, `issues/`, `covers/` was touched. Core dir
  untouched (verified: core SVGs re-hashed unchanged by the freeze
  baseline run).
- Render products (svg/cards/PDFs) are kept in this production dir as
  working state, same as the sibling W51 fan-outs; they are not
  committed (insert strips render products per the 2026-12-04 rule).
- Known non-blocking observations (see `proofread-round1-self.md`):
  (a) 6 wrapped key paras in the P8 keys flow vs the core's 3 —
  multi-line keys are the designed behaviour (split=False paras) and
  the flow fits with 38 px margin; (b) the P4 luge photo's right-edge
  crop (Vancouver banner) is byte-identical geometry to the core.
- Self-proofread round 1 (`proofread-round1-self.md`) is CLEAN.
  This edition is NOT yet FINAL-certified — the independent
  proofreader is dispatched separately by the coordinator.
