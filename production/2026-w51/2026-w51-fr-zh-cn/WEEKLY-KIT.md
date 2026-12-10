# WEEKLY-KIT — 2026-w51-fr-zh-cn (FR text · Simplified Chinese explanations)

## §1 Contents (identical to core-fr)

- 8 pages, 150 exercises: P1 10 / P2 15 / P3 18 / P4 18 / P5 17 / P6 18 / P7 12 / P8 42.
- By level: A2 51 / B1 76 / B2 23.
- Lead: Budget 2027 (49.3, deadline Thu 17 Dec midnight) + Téléthon 40e
  (83,819,032 €) + Ligue 1 MD13 + Miss France 2027.
- P2 Vie quotidienne (prime de Noël, grippe, marchés de Noël).
  P3 Culture (Fête des Lumières, vitraux Notre-Dame, Miss France, cinéma du 16).
  P4 Sport (Ligue 1 J13, handball Euro, PSG à Doha, Coupe de France).
  P5 Jeunesse & musique (Star Academy, cinéma du mercredi).
  P6 Politique & chiffres (budget jour par jour, sondages, climat).
  P7 Langue en main (passé composé, futur simple, superlatif, subjonctif,
  conditionnel; Vaugelas; courrier des lecteurs — editor's example + disclosure).
  P8 Exercices & réponses (109–150 + all 150 answers with notes + model essay).
- ABSTRACT: `Le Lucerna 法语周报：2027 年预算 12 月 17 日截止、里昂灯光节、法甲第 13 轮与手球决赛、法国小姐 2027 与星学院——给中文读者的 150 道以本周话题为素材的练习题，A2–B2，2026年12月14日至12月20日。` (260 B)

## §2 W50 promises (fr)

All 10 covered: Téléthon total (P1/P2); Ligue 1 MD13 + MD14 (P4);
Miss France 2027 (P3); Dec 9 Senate budget vote (P1/P6); Fête des Lumières (P3);
handball Euro final Dec 20 (P4); two Star Academy galas (P5, Dec 5 + Dec 11 primes).

## §3 Build / reproduce

Edition dir: `/home/hatch/workspace/weekly-git/production/2026-w51/2026-w51-fr-zh-cn/`
Scratch: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-fanout-fr-zh-cn-dec09/`

```sh
cd /home/hatch/workspace/weekly-git/production/2026-w51/2026-w51-fr-zh-cn
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py        # -> svg/ (8 pages)
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py     # -> cards/*.png + print PDF (under the shared render lock)
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/webpdf.py svg La-Lucerna-VOL8-fr-zh-cn-web.tmp.pdf
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py La-Lucerna-VOL8-fr-zh-cn-web.tmp.pdf La-Lucerna-VOL8-fr-zh-cn-web.pdf --quality 80
```

- Render lock: atomic `mkdir tools/render.lock.d` + `owner.txt`; release deletes
  ONLY `owner.txt`, never the directory. Never remove a lock dir you did not
  create unless `owner.txt` is older than 30 min AND the owner PID is verified dead.
- One Python process per build/capture: never run two edition builds (or a build
  + a registry capture of another edition) in one process — the second reuses the
  cached core expl module and overwrites svg/ with core-French content (fr-ru lesson).
- `.text.md` export (fresh process):
  `W51_BUILD_DIR=<edition dir> W51_OUT_MD=<edition dir>/2026-w51-fr-zh-cn.text.md
  W51_HEADER_TITLE="Le Lucerna　法语周报 VOL.8"
  W51_HEADER_SUB="Week of 14–20 December 2026　150 exercises　A2–B2　Text in French　Explanations in Simplified Chinese"
  tools/venv/bin/python hidden_files/w51/scratch-core-fr-dec07/export_fr_w51.py`
  (never `append_answers.py` — its fullwidth `（` detection bug can corrupt item 150).

## §4 Gate outputs (final r4 artifacts)

- run.py exit 0, 0 FLOW OVERFLOW / 0 HEAD TOO WIDE / 0 NOSPACE; TOTAL 150;
  P1-headline ends y=1794 (bottom 1812); P8-keys ends y=1999 (bottom 2560).
- Freeze vs core-fr: exit 0; added CJK 2,521; added Latin 259 (French terms in
  glosses + labels); removed = French furniture/instructions only, no article text.
- p8.py: extract 121/150 noted; compare CLEAN, missing=[] extra_count=0
  uncertain=[] keydiff=[150].
- Occlusion audit: selftest OK (all 6 planted classes fired, clean controls
  silent); svg: 0 flags.
- checks.py: PASS (BADGE 1, FOOTER 8, FORBIDDEN 0, PAGELINE 8/8, golden counts 2/3/4/4/2/4/4/2).
- Three-way registry check: PASS — (a) 149/150 vs core (Q150 label translated);
  (b) 150/150 printed, 149/150 match (Q150 truncated label); (c) 28 key-in-article
  checked, 0 missing.
- Text layer: print vs web byte-identical, 51,126 B.
- Render diff (slim): max 0.000206 ≤ 0.0005 (p1 0.000206, p2 0.000181, p3 0.000070,
  p4 0.000129, p5 0.000095, p6 0.000000, p7 0.000031, p8 0.000106).
- Fonts: print 24 CJK faces, all SC (8 Sans-Bold, 8 Sans-Regular, 1 Serif-Bold,
  7 Serif-Regular); web 24 CJK faces, all SC; 0 JP/KR/TC faces in either PDF.
  Glyph spot-check on web text: 71 Simplified-form chars (国/学/说/发/读/简/体/给),
  0 Traditional forms, 0 Japanese-only ー/ヶ.
- Kinsoku sweep (all 8 pages; `<text>` grouped into visual lines by rounded
  baseline y + x-contiguity, gap ≤ 12 px, widths from the edition's own
  `svglib.text_w`): 1,872 visual lines, 0 CJK violations. The 3 remaining
  `:` line-starts are frozen French article text wrapping before a colon
  (P4 and P6 byte-identical to core-fr; P2 same class) — renderer behaviour on
  frozen text, not edition defects. 0 lines start with `)`; 0 lines end with
  an opening bracket.
- P8 min font: 15 pt (keys flow).

## §5 Build history

- r1: 1 defect — HEAD TOO WIDE [P3-main]: `LYON ET LE CINÉMA　里昂与电影`
  (426.8 > 422.5 col at 25 pt). Fix (fr-ru precedent: head_lire 25→22):
  `content34.py:55` head size 25→22 (375.6 ≤ 422.5), gloss kept.
- r2: 0 build warnings. 1 occlusion flag — [LINEX] P1: the hline at y=1844 cut
  through the CJK mot_gloss `像预算一样，赶在圣诞节前。` (fr-ja r3→r4 defect class).
  Fix: `content12.py:117` gloss gap `wy + 10` → `wy + 16` (ink top now ~1850,
  clear of the rule); verified visually at 1× and by audit.
- r3: 0 build warnings, occlusion 0 flags. Kinsoku sweep (v1, rough 0.55em widths)
  reported 75 false violations — all merge artifacts of the width estimate.
  v2 with real `text_w` widths: 4 candidates; 3 are the frozen-French `:` class
  (above); 1 real defect — P8 key 134's note `)` orphaned alone at a line start
  (line 417.9 + `)` = 422.6 vs col 422.5, over by 0.1 px; fr-ko defect class).
  Fix: `expl.py` n_d5 `prévu que 从句后用虚拟式` → `prévu que 从句用虚拟式`
  (drop 后, −15 px; line + `)` = 407.6, fits with margin); verified visually at 2×.
- r4 (final): 0 build warnings; all gates green (§4); all 8 cards viewed;
  both fix spots re-verified at 1×/2× on the final render.

## §6 Notes

- svglib.py: copied from core-fr (TTC index 2 = SC, `_D5_READER = "cjk"`,
  families `Noto Serif CJK SC` / `Noto Sans CJK SC`). Kinsoku wrap ported from
  fr-ja r5: NO_START `。、，．！？：；）」』】…‥·` (Japanese kana and ー dropped;
  U+00B7 · added); NO_END `（(［｛〈《「『【`; START/oidashi + END + seam repair
  (SEAM_SLACK = 28) + Latin word-integrity repair. One deviation from fr-ja:
  NO_END defined once and shared (fr-ja redefined it in the repair without 【).
- Translation style (W50 fr-zh-cn): furniture `FRENCH　中文`; band_*_sub keeps
  French keywords + Chinese gloss as last segment; gloss boxes g1–g6
  `term 中文释义` separated by \u3000, ending with 。; m_* `term = 释义 letter`;
  n_* terse Chinese keeping French terms; gp* `语法｜<point> — <forms>.`.
- P5 cine_note written date-last from the first draft (fr-ko orphan preemption):
  `《Avengers: Doomsday》与《Dune : troisième partie》，12月16日星期三上映。`
- Core content*.py already contain hardcoded Chinese exercise-type labels
  (`完成句子`, `单选`, etc.) — identical in fr-en; not a defect.
- Edition-local size patch: `content34.py:55` head_dieppe_ex 25→22 pt (see §5 r1).
- Edition-local layout patch: `content12.py:117` mot_gloss gap 10→16 (see §5 r2).
- Edition-local note trim: `expl.py` n_d5 (see §5 r3).

## §7 Proofread

- Round 1 (self-review, this file's builder): see `proofread-round1.md`.
  **Verdict: FINAL-candidate — 0 issues.** Awaiting independent round 2.
