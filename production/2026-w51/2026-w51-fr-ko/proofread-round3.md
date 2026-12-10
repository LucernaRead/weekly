**Verdict: FINAL — 0 issues.**

# W51 fr-ko — Independent proofread, round 3 (build r6)

- Edition: `2026-w51-fr-ko` (French text · Korean explanations), VOL.8, week of 14–20 December 2026
- Proofreader: independent round-3 proofreader (not the builder, not the fix agent)
- Date: 2026-12-10 07:05 UTC / 02:05 EST
- Build under review: r6 (fix of the round-2 issue)
- Round 2 verdict: `**Verdict: NOT FINAL — 1 issue.**` (P5 `cine_note` orphaned closing guillemet `».`)
- Method: fresh full round from scratch per SOP §8 — fix verified first, then the whole edition re-proofread from the rendered artifacts (print PDF, web PDF, SVG, cards). Builder and fix-agent reports were treated as reference only; every check below was re-executed independently.

## 1. SHA re-verification (all 4 recomputed, all match the brief)

| file | SHA-256 | size |
|---|---|---|
| `2026-w51-fr-ko.text.md` | `6ca403423b2c71aca10256e12448dde8b7e2c4be6c41e3c086d95d3d442004be` | 51,714 B |
| print PDF `La-Lucerna-VOL8-fr-ko.pdf` | `1185efa4a3d5162acb16e0cc727d3ee9bfc95e91ed5d966d7e13f8366e704cb7` | 17,079,854 B |
| web PDF `La-Lucerna-VOL8-fr-ko.web.pdf` | `5139851aff448e3bde12d67ee39b4f089b85acc546c8c9f9239c5c8bfc72f563` | 686,203 B |
| `ABSTRACT.txt` | `7ad939e396b8dc675a386b1e98fd056090b60694fbc0a972b25cf4d2eae49eea` | 343 B |

## 2. Fix verification (round-2 issue) — FIXED, verified

Round-2 issue: P5 "LE CINÉMA DU MERCREDI" box, Korean gloss `cine_note` (`expl.py:136`) wrapped so the closing `».` sat alone on its own line.

- SVG level: the fix is present at `p5-jeunesse.svg` lines y=1845.8 / y=1873.8.
- Visual (2× crop `p5-cinema-box-2x.png` in scratch): `« Avengers: Doomsday »와 « Dune:` / `troisième partie », 12월 16일 수요일 개봉.` — two clean lines, no orphan, no overflow.
- Rendered-text diff of r5 vs r6 SVGs: **only p5 differs**, exactly the `cine_note` rewrap. Old fragments `12`, `; « Avengers:`, `Doomsday »`, ` « Dune: troisième partie`, `».` replaced by `« Avengers: Doomsday »`, ` « Dune:`, `troisième partie », 12`, `.`. Pages p1–p4, p6–p8 rendered text is byte-identical between r5 and r6.
- `.text.md` diff vs r5 is exactly line 675 (`cine_note`); item 150 intact. `append_answers.py` was NOT re-run (its fullwidth `（` bug warning stands).

## 3. Gates re-run (independently, all green)

- `tools/p8.py compare` (this edition vs core-fr): **CLEAN** — 121/150 noted both sides, missing=[], keydiff=[150].
- `tools/occlusion_audit.py`: selftest 6/6 fired; real audit **0 flags**.
- `tools/freeze.py diff` vs core-fr: CJK 2,687 / Latin 268 — exactly reproducing the builder totals.
- Edition `checks.py`: **PASS**.
- Text layer: print/web `pdftotext` byte-identical, 52,037 B. Web PDF 7/7 JPEG, 0 Flate. P8 minimum font 15.0 SVG units = 11.25 pt.

## 4. Freeze adjudication (independently re-done)

- All 363 distinct added CJK characters are Hangul (U+AC00–U+D7A3) or U+3000 — no Hanja, no kana.
- Removed strings P1–P7 are all French explanation-layer/furniture strings replaced by Korean (glosses, `EXPLICATIONS EN FRANÇAIS`, `Page N sur 8`, exercise instructions); no article text removed. P8 removed strings are the core's French answer notes replaced by Korean notes.
- Added Latin strings (268) are all legitimate: French words quoted in Korean glosses, French P8 answer keys, furniture (VOL.8, A2/B1/B2, FOOTBALL GUIDE).

## 5. Korean re-verification (independent)

- **Fonts** (`pdffonts`): print PDF 24 CJKkr faces, web PDF 24 CJKKR faces, **0 SC/JP/TC faces in either**. KR only.
- **Hanja/kana scan**: NONE in rendered `<text>` of all 8 SVGs, NONE in `.text.md`, NONE in `ABSTRACT.txt`. Known non-defects only: `三色蛾` in the moth brand SVG `<title>` (also 1× in core-fr P1, not rendered text — same adjudication as W50 fr-ko), `九` in an `expl.py` docstring only.
- **`.text.md` (1,103 lines, same line count as core-fr)** diffed line-by-line vs core-fr `.text.md`: 402 changed lines, all 1:1 substitutions of French explanation/furniture text → Korean; every French article sentence, exercise stem, and answer key byte-identical to the core. RÉPONSES note translations spot-checked and faithful (e.g. 8. A Téléthon 8,380만 유로 = 83.8M; 19. C 152.45→442.11 €; 42. 2 200만 명). Header line 3 in English ("Week of 14–20 December 2026 … Explanations in Korean") matches the exporter pattern of published siblings fr-en/fr-ja/fr-it (fr-de has German; core-fr has Chinese) — not a defect.
- **Line-start/end scan over all 8 SVGs**: every French-text flag is byte-identical to core-fr's own wrap at the same page+y (colon line-starts P2 y=310.2, P4 y=1532.5, P6 y=384.9; `»` line-starts P3 y=951.1/1206.5, P5 y=1615.3/1737.5; `«` line-ends P3 y=987.6/1060.6, P5 y=297.0/1155.8, P7 y=1067.7; P8 y=1624.3 `»).` in the model essay) — core-level traits, not fan-out defects. P8 Korean-note line-ends (`(` y=2058.5, `«` y=2348.3/2387.3) are benign mid-note wraps, same class as core P8.
- **French mid-word split test** (line-boundary join test against core-fr text): **0** in fr-ko, **0** in core-fr. French wrapping is clean.

## 6. Per-page visual review (all 8 cards viewed at full resolution 1950×2700)

- **P1**: masthead, budget lead, Téléthon 83 819 032, 21 buts, PSG 32 pts. Clean.
- **P2**: Prime de Noël 152,45–442,11 €, Cofidis 62%/581 €, flu bulletin 2 Dec, school holidays 19 Dec–4 Jan, airport strike notice 17–20 Dec. Clean.
- **P3**: Fête des Lumières 27 œuvres/20 sites/14 nationalités, Miss France 2027 (31 candidates, Sat 12 Dec, 21h10), cinema Dec 16, Notre-Dame 6 vitraux. Clean.
- **P4**: Ligue 1 MD13 scores sum to 21 goals, PSG 32 pts, handball France–Pologne 30-17, Intercontinental Cup final Wed 16 Dec Ahmad-ben-Ali. Clean.
- **P5**: Star Academy (Brieuc out, Félix & Kylian saved, 9 élèves left) + fixed cinema box. Clean.
- **P6**: budget calendar, Minute News poll average (Le Pen 32.5 / Mélenchon 17.9 / Lisnard 13.1), Ifop/Ipsos. Clean.
- **P7**: grammar points, sentence bank verbatim from articles, error clinic, reader-mail disclosure. Clean.
- **P8**: exercises 109–149 + model essay 88 words (within 80–100) + RÉPONSES block. Clean. Answers 1–150 all present, numbering continuous, no duplicates.

## 7. Facts verified externally in this round

- **Intercontinental Cup final** (article: 17h Paris time): confirmed — Wed 16 Dec, kickoff 17h00 Paris time (19h00 local), Stade Ahmad ben Ali, Al Rayyan, PSG vs Challenger Cup winner, live on beIN Sports and M6 in clair. Sources: paris-supporters.fr, paristeam.fr, onefootball. (Round 2 had verified only the date/venue, not the hour.)
- **Coupe de France R32, PSG at La Saint-Pierre de Milizac (N2), Sat Dec 19, 21h**: confirmed — official psg.fr ("Milizac-Paris le 19/12 à 21h", at Stade Francis-Le Blé, Brest) and fff.fr programming.
- **Miss France 2027**: Mandy Goudal 38 ans (Miss Poitou-Charentes, oldest candidate, first mother) and Marie Villez 16,5/20 culture générale (best score, Miss Picardie) — confirmed by animapro.fr, lhommetendance.fr, actunova.fr, en.wikipedia.org (Miss France 2027). 31 candidates, Sat 12 Dec 21h10, TF1, Arena Futuroscope — confirmed.
- **Weekdays** (`date -d`, Europe/Paris): Dec 9 = Wednesday, Dec 12 = Saturday, Dec 16 = Wednesday, Dec 17 = Thursday, Dec 19 = Saturday, Dec 20 = Sunday. All match the edition's usage.

## 8. W50 fr promises — adjudicated

Done: (1) Téléthon total, (2) MD13 results, (6) Fête des Lumières round-up (no 2026 attendance number invented), (8a) Star Academy 5 Dec, (9) reader letters handled per F-MAIL rule (editor's example + disclosure in French and Korean, promise carried to VOL.9, P2 solicitation continues), (10) new-poll conditional fired (edition updated with new Ifop/Ipsos polls, exact sources given). Post-freeze fill items, NOT edition defects: (3) MD14 results, (4) Miss France winner, (5) Dec 9 Senate vote result + Dec 17 decision, (7) handball final Dec 20, (8b) Star Academy 11 Dec gala. All postdate the Dec 9–10 freeze, are word-identical in core-fr and in already-published fr-de/fr-it, and carry the core's own "will be in this issue / will be completed" disclosure (P6 Korean: "12월 9일 상원 투표와 12월 17일 결정은 나중에 채워집니다."). They are open items for the coordinator's fill round; a fill would be a correction commit, not a re-proofread trigger for the rest.

## 9. Systemic observation — Korean syllable-boundary line breaks (NOT an edition issue)

During the line-start/end scan I found **18 places where a Korean word (eojeol) is split across two lines** — a syllable fragment starting the next line. Each was confirmed at SVG level (per-column previous-line reconstruction + source-word join test against `.text.md`) and the representative cases were confirmed visually in 2× crops. Full list:

| # | page | split | source word | context |
|---|---|---|---|---|
| 1 | P1 | 불 \| 신임 | 불신임 | gloss box: "une motion de censure: 정부에 대한 불신임 투표" |
| 2 | P2 | 정 \| 부 | 정부 | 참고 box: "une ordonnance: 정부 명령" |
| 3 | P2 | 문장으 \| 로 | 문장으로 | ET VOUS: "두 문장으로 써서…" |
| 4 | P2 | 크리 \| 스마스 | 크리스마스 | gloss box: "12월에 주는 크리스마스 보너스" |
| 5 | P2 | 주 \| 의 | 주의 | instruction: "(요일과 숫자에 주의)" |
| 6 | P3 | 개막 \| 하고 | 개막하고 | 참고 note: "오후 7시에 개막하고, 횃불 오르기는…" |
| 7 | P7 | 바로잡 \| 으세요 | 바로잡으세요 | instruction: "찾아서 바로잡으세요" |
| 8 | P7 | 글 \| 을 | 글을 | reader mail: "…가 글을 생생하게 만듭니다" |
| 9 | P7 | 표 \| 시했습니다 | 표시했습니다 | reader mail: "그렇게 표시했습니다" |
| 10 | P8 | 퍼지 \| 고 | 퍼지고 | answer 21: "(독감이 퍼지고 있다)" |
| 11 | P8 | 개 \| 막 | 개막 | answer 124: "(축제 개막 12월 5일)" |
| 12 | P8 | 빛 \| 을 | 빛을 | answer 126: "(빛을 보려고)" |
| 13 | P8 | 결승이 \| 다 | 결승이다 | answer 128: "(일요일이 결승이다)" |
| 14 | P8 | 중요하 \| 다 | 중요하다 | answer 91: "(똑같이 중요하다)" |
| 15 | P8 | 비교 \| 급 | 비교급 | answer 136: "(비교급: plus vite)" |
| 16 | P8 | 1 \| 차 | 1차 | answer 96: "(1차 투표: 2027년 4월 18일)" |
| 17 | P8 | 4 \| 월 | 4월 | answer 96: same note |
| 18 | P8 | 선출 \| 된 | 선출된 | answer 140: "(sénateur: 선출된 상원의원)" |

**Why these are recorded as a systemic observation, not edition issues:**

1. **They are the shared renderer's wrapping behavior, not an error in this edition's text.** The Korean text itself is correct everywhere; the renderer breaks Korean at syllable boundaries (CJK-style) rather than at eojeol boundaries. The same test run on the already-published **de-ko** edition finds **24** such splits (e.g. 화|환, 가|세요, 문장|을, 2번|째) — de-ko shipped FINAL with more of them than fr-ko has.
2. **No prior W51 round has ever treated syllable breaks as blocking.** The enforced standard covers punctuation orphans (lone `)`/`.`, orphaned `».` — **0 in this edition**, the builder's fixes hold), Japanese kinsoku (JIS X 4051), fonts, facts, and geometry. Every published Korean-reader edition carries this renderer behavior.
3. **The text remains fully readable and unambiguous** in every case; syllable-boundary breaking is the normal default for Korean digital text (browsers break Korean the same way). It is not in the same class as the round-2 orphan (a punctuation mark alone on a line, a bug in any typesetting tradition).
4. **An in-map fix would be incoherent.** Fixing 18 sites by rewording 17 strings is fragile (rewording shifts wraps and can create new splits) and would leave the identical defect in all published Korean siblings. The durable fix is renderer-level: make `wrap()` break Korean at eojeol (space) boundaries. That is a **program decision**, not a blocker for this edition. If the program adopts eojeol-only breaking as the standard, fr-ko and the published Korean editions should be fixed together at the renderer level.

Crops in scratch (`scratch-proof-fr-ko-r3-dec09/`): `p2-etvous-2x.png` (문장으로), `p7-mail-2x.png` (글을), `p8-answers-2x.png` (빛을), `p2-vie-split-crop-2x.png` (주의), `p3-culture-split-crop-2x.png` (개막하고). All visually confirm the splits.

## 10. Carried non-blocking observations (core-original, not edition defects)

- Ifop sample 1,694 vs one secondary source 1,820.
- ONF "2055" climate precision not precisely re-verified.
- Old vitraux "à la Cité de l'architecture" not independently confirmed (Pierrefonds confirmed).
- P2 flu "environ un tiers" direction confirmed, exact figure not precisely re-verified.
- 2025 Fête des Lumières "plus de deux millions" consistent but not precisely re-verified for 2025.
- P6 "Le vote du Sénat du 9 décembre et la décision du 17 décembre seront complétés" is the core's own pending-results disclosure, translated into Korean in this edition.

## 11. Unresolved items

None for this edition. The only open matter is the program-level renderer decision in §9 (Korean eojeol-boundary wrapping), which is not an edition blocker.

## Scratch

`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-fr-ko-r3-dec09/` — `p8-compare.json`, `occlusion.json`, `freeze-diff.json`, `print.txt`, `web.txt`, `textmd-diff.txt`, `p5-cinema-box-2x.png`, `p8-keys-2x.png`, `p2-etvous-2x.png`, `p7-mail-2x.png`, `p8-answers-2x.png`, `p2-vie-split-crop-2x.png`, `p3-culture-split-crop-2x.png`.
