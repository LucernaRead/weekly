# Proofread round 2 (independent) — 2026-w51-fr-zh-cn

**Verdict: FINAL — 0 issues.**

Independent round-2 proofread (fresh full round from scratch, 2026-12-10). Builder self-review round 1 claimed FINAL — 0 issues; this round re-verified everything from the rendered product, not from the builder's report. All 4 SHAs re-verified by the main agent before this round and match the files checked here.

## What was checked

### 1. Full text read (1,103 lines, .text.md + both PDFs)

- Read the entire `.text.md` (P1–P8) and the print/web PDF text (pdftotext -layout, byte-identical, 106,595 B each). French spelling, accents, gender/number agreement, conjugation, punctuation, repeated words, truncated sentences: no errors found.
- French core text vs core-fr: verified by diff of the two `.text.md` files (195 changed lines each side, all explanation/instruction layer) plus a targeted check of all 66 long French article paragraphs — 64/66 verbatim in the edition; the 2 absent ones are the P7 editorial notes, which appear in the edition translated into Chinese (编辑部点评 / 编辑部说明, lines 957/959). The 13 "missing" French stems are P8 answer lines and Q105–108 error sentences, all present in Chinese-annotated form ([改正] tag instead of [Corrigez], answers with Chinese notes). **Core article text is untouched.**
- Chinese explanation layer: every gloss verified against the article text it annotates (the glossed word genuinely appears in the article); no facts introduced beyond the core; layer is entirely Simplified Chinese — zero Traditional-only characters in the edition text (scanned 讓個們與為麼這邊對龍龜樂聲萬: none) and zero in the web PDF text; no English/French explanation residue.

### 2. Fonts (CJK-critical, independently re-verified)

- `pdffonts` print PDF: 24 CJK faces, all `NotoSerifCJKsc` / `NotoSansCJKsc` (TTC index 2); web PDF: 24 CJK faces, all `LucernaNotoSerifCJKSC` / `LucernaNotoSansCJKSC`. **0 JP/KR/TC faces in either PDF.**
- Glyph spot-check on web text (2,271 CJK chars, 496 distinct): 74 Simplified-form chars (国 11 / 学 10 / 说 3 / 发 2 / 读 16 / 简 13 / 体 15 / 给 1 / 为 3), **0 Traditional forms** (國學説發讀簡體給爲), 0 Japanese-only ー/ヶ.
- Kinsoku: my own sweep (visual lines rebuilt from `<text>` runs using the edition's own `svglib.text_w`, grouped by rounded baseline y + x-contiguity ≤ 12 px; 1,872 visual lines): **0 CJK violations, 0 NO_END violations, 0 Latin-closer orphans.** The only 3 flags are `:` line-starts in frozen French article text (P2 y224, P4 y1533, P6 y385) — all three present identically in core-fr at the same page + same text (core has 5 such, the edition 3; the other two were in French explanation text replaced by Chinese). Not edition defects; core text must not change.
- ABSTRACT.txt (260 B): Simplified Chinese, product framing ("以本周话题为素材的练习题"), real topics, A2–B2, 150 exercises, dates 2026-12-14–20. Correct.

### 3. All 150 answers verified one by one

- Against stems, article text, and French grammar. Numbering continuous 1–150, no gaps/duplicates (1–144 as numbered heads; 145–149 in the dialogue block; 150 the writing task). Model essay counted: **91 words** (required 80–100).
- Tricky ones re-checked independently: 114 `aimé` (COD follows the verb, no agreement); 53 `moins vite`; 119 C `jeudi 26` (26 Nov is a Thursday); 63 A (public saved Félix and Kylian, Brieuc eliminated by that choice — core-consistent); 134 `vote` (subjonctif after `il est prévu que`); 100 `s'est illuminée` (Lyon feminine, être agreement); 102 `vote`; 103 `était utilisé`; 120 B `irais` (si + imparfait → conditionnel); 145–149 dialogue keys (`quelle heure` / `21 h 10` / `un téléphone` / `devant la` / `prime`) all fit the dialogue.
- P8 printed answers in the rendered PDF (2× crop of the RÉPONSES block) match the .text.md RÉPONSES section; key 134 fits its line, no orphan `)`.

### 4. Dates / weekdays (all verified with `date -d`, Europe/Paris)

- 14 Mon, 15 Tue, 16 Wed, 17 Thu, 18 Fri, 19 Sat, 20 Sun (Dec 2026); 5 Sat, 7 Mon, 8 Tue, 9 Wed, 12 Sat, 25 Dec Friday; 4 Jan 2027 Monday; 18 Apr 2027 Sunday; 11 Dec Friday; 15 Jan 2027 Friday; 26 Nov Thursday; 2 Dec Wednesday; 29 Nov Sunday; 6 Mar 2027 Saturday. All correct.

### 5. Facts spot-checked externally

- **Miss France 2027** (fr.wikipedia.org/wiki/Miss_France_2027 + press): 12 Dec 2026, Arena Futuroscope, TF1 21h10, Foucault 32nd consecutive year, 31 candidates, jury chaired by Évelyne Dhéliat, marraine Sophie Thalmann (Miss France 1998), theme « Les Miss et la mode », outgoing Hinaupoko Devèze, Mandy Goudal 38 ans Poitou-Charentes — all match the article exactly.
- **Star Academy season 14** (fr.wikipedia.org/wiki/Saison_14_de_Star_Academy): from 10 Oct 2026, Mosimann director, Vianney parrain, 17 students aged 18–26, Brieuc Poncelet 18 ans Court-Saint-Étienne (Belgium) eliminated 5 Dec 2026, prime 9 Sat 5 Dec 21h10, 9 students remain after — all match.
- **Handball Euro women** (ffhandball.fr): France–Poland 30-17, Sat 5 Dec, Spodek Katowice; Euro 3–20 Dec; final Sun 20 Dec — all match.
- **Fête des Lumières 2026** (lyon.fr / france.fr): 5–8 Dec, 27 œuvres, 20 sites, 14 nationalities, hours Sat 19–23h / Sun 18–22h / Mon–Tue 19–23h, free; montée aux flambeaux 8 Dec Saint-Jean → Fourvière; Le Carnaval des Animaux (Terreaux, Saint-Saëns), Level Up (Jacobins), Twist & Shine (Bellecour), Paseo d'hiver until 3 Jan 2027 — all match.
- Cinema release dates (Le Chat chapeauté / Wildwood, 9 Dec) and prime de Noël range (152,45–442,11 €) were already independently verified in fr-ru / fr-pt round 2; not re-checked here.

### 6. All 8 cards viewed

- P1: clean; headline fits; P1 mot_gloss (« le 49.3 » + Chinese gloss) **not** struck through — the r2 fix is confirmed effective (2× crop checked).
- P2: clean; exercises 11–21 fit; no overflow/overlap.
- P3: clean; headline fits (r1 fix confirmed); Fourvière image + caption clean.
- P4: clean; headline fits; the `: la finale de handball à Katowice.` wrap is the frozen core text (see kinsoku above).
- P5: clean; cine_note (« Avengers: Doomsday »与« Dune : troisième partie »，12月16日星期三上映。) has **no orphaned `».`**; Lumière contact-sheet image is intentional (caption: "en trois versions").
- P6: clean; calendar table fits; `: Lisnard entre 13,5 et 17 %` wrap is the frozen core text (see kinsoku above).
- P7: clean; Vaugelas portrait + caption clean; Clinique des erreurs + Courrier des lecteurs fit.
- P8: clean; exercises 109–150 + model essay (91 words) + RÉPONSES block all fit; 2× crop of the answers block shows no overflow, no orphan, footer clear; Atget photo + caption clean.

### 7. Mechanical gates (independently re-run, all green)

- **p8.py compare** (core vs edition P8 SVG, total 150): `status: CLEAN  missing=[] extra_count=0 keydiff=[150]` — 121/121 noted each. Keydiff [150] is the translated writing label only.
- **freeze.py diff** (core vs edition SVG): added CJK 2,521, added Latin 259 — exactly the builder's totals. Removed strings inspected page by page: all French furniture/instructions/gloss notes (the core's French explanation layer), no article text. The 237 "unexpected" Latin strings are French terms quoted inside Chinese glosses (e.g. `le 49.3`, `Avengers`, `Dune`, `un derby`, `ne...jamais / ne...pas`) — the same legitimate class as fr-ru's 236.
- **occlusion_audit.py**: selftest 6/6 classes fired, clean controls silent; edition SVG dir: **0 flags**.
- **checks.py**: **PASS** (PAGELINE 5–8 = 1 each).
- **print/web text layers**: pdftotext -layout byte-identical (106,595 B each). Web PDF: 7/7 images JPEG (DCTDecode), 0 Flate (pdfimages -list re-verified). Both PDFs 8 pages, 1462.5 × 2025 pts.

## Brief-specific confirmations

1. **Builder's three r1→r4 fixes re-checked**: P3 headline fits (was too wide); P1 mot_gloss not struck through (was y=1844 rule); P8 key 134 `)` not orphaned (was 0.1 px overflow) — all three confirmed fixed on the final render.
2. **Fonts**: SC faces only, Simplified glyphs only, kinsoku 0 — see §2.
3. **No unresolved items.** Ready to publish.

## Non-defects noted (for the record, no action)

- The three `:` line-starts (P2/P4/P6) are frozen French article text wrapping before a colon, identical in core-fr. Core text must not change; not an edition defect.
- Q63 key A ("Brieuc éliminé par le public") follows from the article (the public saved Félix and Kylian; Brieuc was eliminated by that choice). Core-consistent.
- Q20 key B ("une grève… n'est pas annoncée") follows the article's explicit distinction (un préavis n'est pas une grève). Core-consistent.
