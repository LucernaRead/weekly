# WEEKLY-KIT — 2026-w52-it-ko

## §1 Identity
- Edition: `2026-w52-it-ko` — Italian target, KOREAN readers.
- Volume: VOL.9. Issue: 21–27 dicembre 2026 (Monday 21 – Sunday 27
  December 2026; weekdays verified with `date -d`, Europe/Rome).
- Source: `production/2026-w52/core-it/` (Italian core, round-3
  independent proofread FINAL). Core four SHA verified at start and
  matched dispatch: text `ea4a3694…732b` (47,151 B), print
  `83c8c4ca…40c4` (428,296 B), web `59f8a14f…32f` (358,207 B),
  ABSTRACT `1e8f85c0…d07` (263 B).
- Build base: sibling `2026-w52-it-en` (same core, English layer,
  independent proofread round 2 FINAL zero findings) — only the
  explanation-layer strings were swapped English → Korean, mirroring
  the W51 it-ko method. Italian target content byte-identical to the
  core; explanation layer (glosses, instructions, captions, P8 notes,
  furniture, badge/NOTE prefix 해설 —) in Korean, written natively.
  TO-FILL markers: 11, preserved verbatim.
- Fan-out built 2026-12-14 by the it-ko fan-out builder. Not published.

## §2 Build / reproduce
- Sources: `bslib4.py`, `svglib.py`, `run.py`, `content12.py`,
  `content34.py`, `content56.py`, `content7.py`, `content8.py`,
  `render.py`, `dump_reg.py`, `checks.py`, `assets/` (7 images +
  CREDITS.md + lucerna-moth.svg).
- Translation via scratch `map.json` + `apply_map.py` (two-phase:
  verify all [old, new, count] on copies, abort writing nothing on
  any mismatch, then apply; 493 replacements, 263 entries; coverage
  checked against AST literal inventory core-vs-it-en: no unmapped
  English literal). Italian verb-form answer notes also converted to
  Korean-explained short forms; Italian-only furniture heads gained
  short Korean glosses (W51 it-ko pattern).
- Font layer: `svglib.py` CJK face switched SC → KR
  (`_kr_index`, families "Noto Serif/Sans CJK KR", `_D5_READER="cjk"`);
  Korean explanation layer never falls back to the SC face. D2/D2b
  trailing-space fix ported verbatim from W51 it-ko, plus D2c
  (2026-12-14): CJK-class runs advance by per-glyph rounded sum —
  at 13 px a Hangul run measures 12.56/glyph kerned but CairoSVG
  draws 13/glyph, eating the following space (P8 keys, gap 0.6 px
  before, clear after; wrap widths unchanged, no line reflows).
- Built with `/home/hatch/workspace/weekly-git/tools/venv/bin/python` only:
  1. `python run.py` — TOTAL 150, zero warnings.
  2. Claim render lock (`tools/render.lock.d/` + owner.txt, available
     2642 MB build 1 / 2632 MB build 2, gate ≥500), `python render.py`
     (8 cards + print PDF + web PDF via `tools/webpdf.py`), release lock.
  3. `tools/flate_to_jpeg.py --quality 80` on both PDFs, then
     `tools/font_dedup.py` on the print PDF (per-page CJK subsets
     merged: Sans KR Regular 8→1, Sans KR Bold 8→1, Serif KR Regular
     7→1, Serif KR Bold 1→1; pages remapped 8/8).
  4. `python dump_reg.py` — registry.json to scratch +
     `2026-w52-it-ko.text.md` from SVG text.
  5. `python checks.py`; `tools/freeze.py baseline|diff`;
     `tools/p8.py compare`; `tools/occlusion_audit.py`;
     `tools/boxtitle_check.py`; `tools/spill_sweep.py`;
     `pdftotext` plain + `-layout` print vs web.
- Build 2 (self-proofread fix): P7 FRASI page refs «Pagina N» → «N면»
  and the D2c junction fix; full rebuild + re-render + re-gate.
- Build 3 (2026-12-15, D-1 fix after independent proofread round 2):
  D2d no-space Hangul-junction guard in this edition's local
  `svglib.py` only (shared tools untouched; coordinator to promote —
  see FIX-LOG). Latin/digit runs not ending in a space advanced by
  PIL kerned width while CairoSVG draws Latin unkerned, so a
  following Korean particle («vedere의») overlapped true ink (18
  negative gaps, worst −1.07 pt). D2d: at every no-space boundary
  with exactly one Hangul side, advance grows to unkerned drawn
  width − true-ink bearings + 1.2 px (0.9 pt) target gap; spaced
  boundaries and wrap widths unchanged, no reflows. Full rebuild +
  re-render under render lock (claimed 2026-12-15T19:03:41Z,
  available 1614 MB) + re-gate; q80 both PDFs, no q85.
- `ABSTRACT.txt`: one line, Korean, practice framing, no ASCII
  double quotes.
- Scratch: `goals/lucernaread-social-media-operations/hidden_files/w52/scratch-fanout-it-ko/`
  (inventory, map, build/render/gate logs, registry, pdftotext).

## §3 Counts (registry, verified)
- TOTAL exercises: **150**.
- By page: P1 10, P2 18, P3 18, P4 18, P5 18, P6 18, P7 12, P8 38.
- By level: A2 46, B1 71, B2 33.
- By type: 문장을 완성하세요 62, 객관식 61, 단어 짝짓기 12, 문장 만들기 7,
  참 거짓 판단 3, 오류 찾기 4, 쓰기 1.
- Model text (P8 H): 95 words.
- Answer keys identical to core registry (key/level/page per number;
  only the #150 open-task label is translated).
- `run.py`: TOTAL 150, **0 FLOW OVERFLOW / 0 HEAD TOO WIDE / 0 NOSPACE**.

## §4 Per-page contents
- P1 PRIMA (A2, 10 ex.): La Supercoppa torna a casa — Inter–Lazio
  Tue 22 Dec 21:00 San Siro, single-match final after four Riyadh
  editions; Serie A Christmas break, resumes 2 Jan; week calendar;
  Christmas cinema mini-feature (Dunesday bilancio TO-FILL); IN BREVE.
- P2 VITA (A2, 18 ex.): Panettone o pandoro? — 42.0% vs 38.8%
  (AstraRicerche), generations, Federconsumatori +4.1%, €181.60/person;
  school holidays, travel peaks, strike ban; Vigilia and avanzi;
  winter solstice Mon 21 Dec 21:50.
- P3 CULTURA (A2→B1, 18 ex.): three films Fri 25 Dec; Dunesday
  bilancio TO-FILL; Sanremo 25 Campioni (Primogenito + Santamarea ex
  aequo), Festival 16–20 Feb 2027; Greccio/Matera living nativities;
  Vatican Christmas schedule; Gubbio light tree.
- P4 SPORT (B1, 18 ex.): Lazio top and unbeaten 39 pts, derby 2–1;
  MD15/MD16 results TO-FILL; Champions MD6; Alta Badia night slalom
  Mon 21 Dec, 3Tre Wed 23 Dec (results TO-FILL); Santo Stefano
  volleyball + basketball; standings box; Christmas week fixtures.
- P5 GIOVANI (B1, 18 ex.): Google «Un anno di ricerche» — «Cosa vuol
  dire six seven», growth-not-volume basis; Sinner; Christmas books;
  Sanremo Giovani winners; Ballando final 19 Dec winner TO-FILL.
- P6 APPROFONDIMENTO (B2, 18 ex.): manovra 2027 — ~€26bn, 157
  articles, ~6,558 amendments, Irpef 33% to €55,000, health fund
  €146.3bn; committee/Aula/Senate timetable, vote outcomes TO-FILL;
  real-data Serie A standings chart (Lazio 39 … Juventus 24).
- P7 LINGUA (A2→B2, 12 ex.): futuro semplice / congiuntivo / periodo
  ipotetico; ERRORI TIPICI; LA PAROLA (la finale secca); LETTERE DEI
  LETTORI (editors' example — no real letter arrived); FRASI DELLA
  SETTIMANA (8, verbatim from this issue); LA PROSSIMA SETTIMANA
  (VOL.10).
- P8 VALUTAZIONE E RISPOSTE (38 ex.): sections A–H, the week's test;
  RISPOSTE — all 150 answers with short Korean notes; 150. ✓ model
  text.

## §5 Files — sizes and SHA-256
- Text `2026-w52-it-ko.text.md`: 50,603 B
  `60890cb0b7a86677153a85d937b2aff1eb0010ba96e85f7755a9805250ade7f4`
- Print PDF `Lucerna-VOL9-it-ko.pdf`: 488,880 B
  `3293151ffbed7c7ca9a486f67c2dab4eec8a9b7bb08080b3cedb77aa6936775e`
- Web PDF `Lucerna-VOL9-it-ko.web.pdf`: 770,994 B
  `5985581e98aea07985e43431f004977fcbc9b8bfec4976edadb82bdbc5b99a55`
- `ABSTRACT.txt`: 430 B
  `b90897f344bf2a9fc260a5c4591dbafdc9e9e2b87603016b1ff26c57ea1b97d8`
- SVGs: p1 `4f12f7d1…b7b` (162,553 B), p2 `58aef96d…839` (76,373 B),
  p3 `392417f8…1f1` (73,727 B), p4 `deae9410…9f9` (75,549 B),
  p5 `a66f3b87…317` (58,210 B), p6 `6f914a2a…470` (48,696 B),
  p7 `69af6790…28c` (71,281 B), p8 `8be0cda8…070` (272,597 B).
- Cards (1950×2700 PNG): p1 1,096,644 B, p2 1,026,236 B, p3 953,248 B,
  p4 800,766 B, p5 823,004 B, p6 831,359 B, p7 674,267 B,
  p8 1,351,151 B.

## §6 Gates (all passed; build 3 re-gated 2026-12-15)
- `run.py`: TOTAL 150, 0 FLOW OVERFLOW / 0 HEAD TOO WIDE / 0 NOSPACE.
- `checks.py`: PASS (8 golden FRASI quotes, counts [1,3,2,1,1,1,1,1];
  Korean footer ×8; page lines 제 N 면 / 총 8 면 ×8; TO-FILL == 11;
  forbidden 2026-w52 / W52 / TODO / standalone "cover" all 0).
- Freeze baseline (self-reproduction): **8/8 byte-identical**.
- Freeze diff core-vs-edition: adjudicated — added CJK 3,695 chars,
  all Hangul + U+3000, **no Han ideographs**; added Latin 266 strings
  are explanation-layer fragments (Italian terms quoted inside Korean
  notes, VOL.9, credits); removed strings all explanation layer,
  longest 97 chars (P1 San Siro caption), none >100, no article text
  removed.
- `p8.py compare`: **CLEAN, missing=[] extra_count=0 keydiff=[]**
  (note-set 150/150, equal to core).
- Occlusion audit: **0 flags** (selftest OK, all 6 planted classes
  fired, clean controls silent).
- Boxtitle check: **0 DEFECT**, 0 OBSERVE, 0 marginal (37 titles,
  331 body lines).
- Spill sweep: **0 SPILL** (29 boxes, 159 candidates, 159 OBSERVE —
  adjudicated: head/band texts near box edges or geometry identical
  to the core).
- pdftotext print vs web: plain **byte-identical** (51,294 B);
  `-layout` **byte-identical** (106,082 B). Both 8 pages,
  1462.5×2025 pt, embedded text layer. Compression (flate q80 +
  font_dedup) text layer byte-identical pre/post both PDFs.
- JPEG q80 re-encode: render mean-abs-diff worst page print 0.000019,
  web 0.000312 (gate ≤0.0005; no q85 escalation needed).
- D-1 junction rescan (final print PDF, true-ink gaps): 313 no-space
  Latin/Digit↔Hangul junctions, **min +0.829 pt, 0 negative, 0 below
  0.5 pt** (L→H min +0.853, D→H min +0.829, H→D +2.871, H→L
  +3.373); spaced junctions min +2.262 pt, unchanged from build 2.
  Punctuation-inclusive scan (673 junctions incl. P→H/H→P) min also
  +0.829 pt.
- Fonts (pdffonts, both PDFs): Noto Sans/Serif CJK **KR** subsets
  embedded; no SC face anywhere.
- P8 min answer font: **9.75 pt** (both PDFs, PyMuPDF spans).
- P8 last answer baseline: **1902.3 pt** on a 2025 pt page (real span
  origin, answers region; key 150 at 1875.6 pt), above the footer.
- All 8 cards visually inspected page by page (build 2), plus P7
  FRASI and P8 keys zooms; build 3: P1/P8 cards re-inspected
  page-level and P8 answer crops q22/36/41/50/63/64/71/97/101/102/
  103/111 at 4× — clear ink gap at every named junction, no
  overflow, overlap or footer intrusion after D2d.

## §7 TO-FILL (11 markers, 7 groups — stay boxed and unfilled)
1. Supercoppa result/scorers/winner — P1 «CHI VINCE?» — after 22 Dec.
2. Dunesday bilancio (presenze/incassi) — P1 + P3 (3 markers) —
   after 16 Dec opening data.
3. Serie A MD15 Monday results + standings — P4 (2 markers) — after
   14 Dec evening.
4. Serie A MD16 results 18–20 Dec — P4 — after 20 Dec.
5. Alta Badia (21 Dec) and 3Tre (23 Dec) slalom results — P4.
6. Manovra committee + Camera vote outcomes; Senate schedule/final
   approval — P6 — 16 Dec / before Christmas / by 31 Dec.
7. Ballando con le Stelle winner (final 19 Dec) — P5.

## §8 Notes for the independent proofreader
- Explanation layer is Korean throughout; Italian remains only as
  target-language core text, quoted terms, gloss word lists and
  verb-form answer notes, mirroring the W51 it-ko reference edition.
- Reader letters: no real letter arrived; P7 prints the editors'
  example with Korean disclosure, promise rolled to VOL.10 (F-MAIL).
- Self-proofread: `proofread-round1.md` (builder round, not FINAL).
  Independent round 2: NOT FINAL for D-1 only (Latin→particle ink
  overlap); fixed in build 3 (D2d, see FIX-LOG). Awaiting a fresh
  full independent proofread round; not self-certified FINAL.
  Fixes: `FIX-LOG.md`.
- Nothing published: no insert, commit, push or index.json change.
