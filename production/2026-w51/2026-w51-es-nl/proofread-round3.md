# Proofread round 3 — builder self-proofread — 2026-w51-es-nl (build 5)

Date: 2026-12-08. Proofreader: the build-5 fix agent (self-proofread, NOT
independent — the independent round 3 file is
`proofread-round3-independent.md`, untouched). Method: verified the three
round-3 fixes (F/G/H) in every layer — source, SVG, `.text.md`, both PDF
text layers, and the rendered P8 card from the final slimmed print PDF —
re-ran every gate myself on the shipped build-5 artifacts, re-measured
the P8 last baseline from PDF span origins, diffed `.text.md` against
the build-4 copy, and re-checked the round-2 fixes (D/E) are intact.
Logs in
`goals/lucernaread-social-media-operations/hidden_files/w51/scratch-fix-es-nl-r3-dec08/`.

## 0. Deliverables — SHAs verified against disk (slimmed files are shipped)

| file | bytes | SHA-256 |
|---|---|---|
| `La-Lucerna-VOL8-es-nl.pdf` (print, slimmed) | 256,934 | `e0c2dc5c678707dd85cdc9594065cb8194f385cf3216422aaf506486d6497ece` |
| `La-Lucerna-VOL8-es-nl-web.pdf` (web, slimmed) | 276,075 | `0e3e6910c4f6ed841866bc37c0fbe7eb14c3727d5751c67ddaa2f08f3af88c41` |
| `2026-w51-es-nl.text.md` | 52,700 | `7488c359c5d2298e774eee7a6c0b422ff9cdd290c256f68fc49ff5f496315a04` |
| `ABSTRACT.txt` | 285 | `134c358f222b4fcf038624f1640a2987e543ae5a9a6190faf3001635384fb2c0` |

Fat (pre-slim) PDFs kept in scratch for the text-layer comparison:
print 1,558,980 bytes (`2776c8b4…`), web 412,749 bytes (`34234310…`).
`ABSTRACT.txt` unchanged since build 3. 8 SVG hashes: P1–P7 identical to
build 4; only P8 changed (`f4f01934…` → `47ca5aab…`).

## 1. The three fixes — verified in every layer

### Fix F — note 14, wrong square (content12.py:264)

- Source: `La Navideña op de Plaza de España is open tot 7 januari`.
- `.text.md:1111`: same line. P8 SVG: one line at y=1791.56 (same y as
  build 4). Print PDF text layer: 1×. Rendered P8 crop (`qc-p8-014.png`,
  from the final slimmed print PDF): one clean line, no wrap, no overlap
  with 13 above / 15 below.
- The correct Plaza Mayor fact is untouched: article sentence, caption,
  stems 13/23/24, key-23 note, and the P7 quote ("De markt op de Plaza
  Mayor is open van 27 november tot 31 december") all still read
  27 Nov–31 Dec / 104 casetas. That quote is the single remaining
  `Plaza Mayor is open` in the edition (SVG + `.text.md` + PDF layer,
  1× each); P8 has 0×.
- Cross-check: P2 article, stem 14, and key 24 (answer B) all say
  Plaza de España, consistent with the fixed note.

### Fix G — note 135, wrong grammar analysis (content8.py:65)

- Source: `Tijd vooraan, werkwoord, dan onderwerp`.
- `.text.md:1353`: same line. P8 SVG: two lines at y=2071.58/2087.24
  (same y as build 4). Print PDF text layer: present, split across the
  wrap newline. Rendered P8 crop (`qc-p8-135.png`): two clean lines, no
  overlap with 136 below. Siblings 133 ("Tijd vooraan, werkwoord op
  plaats 2") and 134 ("De tijd staat vooraan") are consistent in style
  and content.
- Old string `onderwerp + werkwoord + voorwerp` is 0× in all 8 SVGs,
  `.text.md`, and the print PDF text layer.

### Fix H — note 45, same copular error (content34.py:106; scope addition)

- Found by my own sweep of the wrong-analysis pattern before the
  coordinator's scope addition arrived; the addition confirmed the same
  defect class. Source: `onderwerp + koppelwerkwoord + naamwoordelijk
  deel + tijd`. "será" is a copula, "Capital Europea de la Cultura" is
  the predicative complement — no direct object anywhere.
- `.text.md:1173`: same line. P8 SVG: two lines at y=1550.78/1566.44
  (same y as build 4). Print PDF text layer: 1×. Rendered P8 crop
  (`qc-p8-045.png`): two clean lines, no overlap with 46 below.
- Sibling notes 102/104 keep `onderwerp + werkwoord + tijd` — correct
  there (`se anuncian`, `llega` are lexical verbs). A full grep for the
  word `voorwerp` across all build sources (*.py, SVGs, `.text.md`) now
  returns 0× — the word is gone from the edition entirely (it survives
  only in FIX-LOG/KIT/proofread docs as the record of the old strings).

## 2. Gates re-run by me (all logs in `scratch-fix-es-nl-r3-dec08/`)

| gate | result |
|---|---|
| `run.py` | rc=0, TOTAL 150; A2 48 / B1 74 / B2 28; per page 10/18/18/18/18/18/12/38; MODELO 99 words; 0 FLOW OVERFLOW / HEAD TOO WIDE; P7 col3 ends 1963.89; P8-keys flow ends y=2548 (bottom 2560) |
| `checks.py` (edition-local — EXISTS, and **I ran it myself**) | **PASS, rc=0**: 8 quotes ×2 each; badge 1; footer `SPAANS WEEKBLAD VOL.8` ×8; TO-FILL 19; forbidden `2026-w51`/`W51`/`TODO`/`cover` 0; CJK-in-SVG 0; `Pagina N van 8` once per page 1–8 |
| `style_check.py` | **ran, rc=0**: P1–P8 min font 11.62/12.75/11.62/12.75/11.62/12.75/11.62/10.12pt; visible-text CJK 0; 138 badges, no mismatches; fills-outside-palette list is chart/image colours only, no FAIL |
| `freeze.py baseline` (core rebuild) | **8/8** SVGs byte-identical; core SVGs unchanged by the run |
| `freeze.py diff` (core vs edition) | **rc=0**; added CJK 8, all U+3000; added Latin 450 (same as build 4); core Spanish text frozen |
| `p8.py extract` | **150/150**, numbers 1–150 continuous, no gaps/dupes |
| `p8.py compare` | **CLEAN** (missing=[], extra_count=0, uncertain=[]), keydiff=[137, 138] — legitimate translation keys, unchanged from build 4 |
| `occlusion_audit.py` | selftest OK; **0 flags** |
| `spill_sweep.py` | **0 SPILL**, 77 OBSERVE (same as build 4) |
| `boxtitle_check.py` | **0 DEFECT**, 2 OBSERVE, both inherited from core (P2 `Kerstmarkten` +132px, P5 `Cijfers` +46.7px) |
| print/web PDF text (final slimmed files) | byte-identical per page, 49,088 bytes each, SHA `031739f8…`; TO-FILL 19 each |
| slimming text check | print fat vs slim byte-identical (pdftotext 50,122 bytes each); print vs web byte-identical |
| P8 min font (PyMuPDF, final print PDF) | **10.125 pt** (≥ SOP §1.1 floor 9.75 pt) |
| P8 last baseline, MEASURED | PDF p8 key-150 spans origin **y=1899.11 pt** (same as build 4); SVG last key line y=2532.14; lowest body span key 111 y=1911.54 pt; footer rule 1947 pt → **35.46 pt clear**; footer crop viewed, last line well clear of the rule |

## 3. Round-2 fixes D/E — re-checked intact in build 5

- **Note 103**: `.text.md:1289` carries `escuchar → escucharemos (wij
  zullen luisteren)`; P8 SVG lines at y=2295.78/2311.44; print PDF text
  layer carries it split across the wrap newline ("wij zullen\n
  luisteren", same as build 4). Old string `(wij luisteren)` 0×
  everywhere.
- **Note 110**: `.text.md:1303` and P8 SVG carry `Cambridges woord van
  het jaar: human` on one line; print PDF text layer 1×. Old string
  `Cambridge’ woord` 0× everywhere.

## 4. `.text.md` diff vs build 4 — exactly the 3 fixed lines

Diffed build-5 `.text.md` against the build-4 copy in the independent
proofreader's scratch dir (SHA-verified `c283701c…`): only lines 1111,
1173, 1353 changed; everything else byte-identical. Byte delta +28 =
+5 (note 14, incl. ñ as 2 UTF-8 bytes) +17 (note 45) +6 (note 135).

## 5. Issues found in this self-proofread

None. The three round-3 issues are fixed and verified in every layer;
no new defect was found; all gates pass on the shipped artifacts.

**Verdict: SELF-PROOFREAD CLEAN — 0 issues. Build 5 is ready for
independent proofread round 4 (final sign-off per SOP).**
