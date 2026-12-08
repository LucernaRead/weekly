# Self-proofread — round 3 (fix verification) — 2026-w51-es-en (build 5)

- Edition: `2026-w51-es-en` — Spanish target, English reader-native
- Week: 2026-W51, issue dates 14–20 December 2026, VOL. 8
- Proofreader: fix agent (built build 5; NOT independent — the
  independent re-proofread of build 5 is still pending, publish HELD)
- Date: 2026-12-08
- Edition dir: `/home/hatch/workspace/weekly-git/production/2026-w51/2026-w51-es-en`
- Core: `/home/hatch/workspace/weekly-git/production/2026-w51/core-es`
- Scratch logs: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-fix-es-en-r3-dec08/` (`$SCR` below)
- Scope: this is a FIX verification, not a full re-proofread. Round 2
  (independent) already read the whole edition on build 4 with verdict
  FINAL — 0 issues. The freeze diff vs build 4 proves the ONLY changes
  in build 5 are the two fixed notes (see §2), so this round verifies
  the fixes, the unchanged surroundings, and re-runs every gate on the
  shipped build-5 artifacts. No git commands were run; nothing was
  published.

## 1. The fixes — source, SVG, rendered PDF text, rendered card

### F5 — note 135 (content8.py:65)

- Source: `f.ex("B1", "Sentence building", "El sábado es la gala de
  los Forqué.", "Time first, verb, then subject",` — correct: a
  copular sentence has no direct object; "el sábado" is a time
  adverbial, "la gala" is the subject/predicative complement. The
  wording matches the sibling notes 133 ("Time first, verb second")
  and 134 ("Time first").
- SVG (p8-ejercicios.svg): "135. El sábado es la gala de los Forqué.
  — Time first, verb, then" / "subject" — wraps to 2 lines, inside
  the answers column, no overflow.
- Rendered print PDF text (whitespace-normalised): "135. El sábado es
  la gala de los Forqué. — Time first, verb, then subject" — present
  verbatim.
- Rendered P8 card (100 dpi, `$SCR/card-p8-8.png`, crop
  `$SCR/crop-135.png`): both lines print clean, clear of entry 136.

### F6 — note 45 (content34.py:106)

- Source: `e.ex("B1", "Sentence building", "Granada será Capital
  Europea de la Cultura en 2031.", "S + V + predicative complement +
  time",` — correct: "será" is copular (ser); "Capital Europea de la
  Cultura" is the predicative complement (Spanish "atributo"), not an
  object. Adjudication: bare "complement" was the correct hypernym
  (a predicative complement IS a complement; SVC is a standard
  pattern label), so it was NOT wrong the way "object" was — but for
  an English-speaking B1 reader it is imprecise/misleading, since it
  does not distinguish a subject/predicative complement from an object
  complement and is routinely misread as the object-like element
  after the verb. The precise term (Quirk et al. / Huddleston &
  Pullum) removes the ambiguity; the fix round exists to eliminate
  exactly that misreading. Recorded in FIX-LOG.md F6.
- SVG: "45. Granada será Capital Europea de la Cultura en 2031. — S
  + V +" / "predicative complement + time" — still 2 lines, same y
  positions as build 4; entry 46 unmoved (y=1564.78).
- Rendered print PDF text: "45. Granada será Capital Europea de la
  Cultura en 2031. — S + V + predicative complement + time" — present
  verbatim.
- Rendered P8 card (crop `$SCR/crop-45.png`): both lines print clean,
  clear of entry 46.

### Unchanged surroundings — verified

- Note 14 (content12.py:264, text.md:1111): "14. 7 — La Navideña open
  until 7 January" — unchanged, present verbatim in the rendered PDF
  text. It names no square and is not wrong.
- Whole-edition grep: no "(S + V + object)"-style analysis on a
  copular sentence remains. The two other "S + V + time" notes
  (content34.py:102 "Las nominaciones se anuncian el martes 15.",
  :104 "«Dune: Parte tres» llega el viernes 18.") are non-copular
  (passive "se anuncian", intransitive "llega") and correct as
  written. Zero "object" strings remain in the shipped text.md.
- Core untouched: core-es/content8.py:65 still reads "主语 + 动词 +
  宾语"; freeze baseline 8/8 byte-identical confirms core SVGs
  intact. Only the edition's content8.py and content34.py were
  edited.
- Keys, stems, article text untouched: registry keydiff vs core still
  [137, 138] (the two legitimate translation keys); freeze-diff delta
  vs build 4 is ONLY the two fixed notes (added: 135 new line,
  "subject", "predicative complement + time"; removed: none).

## 2. SHA verification — shipped build-5 artifacts

| File | Size | sha256 |
|---|---|---|
| `La-Lucerna-VOL8-es-en.pdf` (print, slimmed) | 256,131 B | `6bf33a06a56692678ebb3fbe8105ca99c19538602a9fde277b96fe7eec4d2826` |
| `La-Lucerna-VOL8-es-en-web.pdf` (web, slimmed) | 275,291 B | `3793ca623bd068851240f62ca0de9e601d14c27558a5fa24b64f5c72764315a9` |
| `2026-w51-es-en.text.md` | 52,259 B | `604ef1941a9888cebff41385592ac65e26fe2bddd8187a7e0bafd9b545584492` |
| `ABSTRACT.txt` (unchanged from build 4) | 266 B | `8a531d2bafbf257869030f124b7bda39f276b176f151139bbef8faa8269730be` |

SVG hashes: p1–p7 identical to build 4; p8-ejercicios
`25cabb377d470aa4a8d882c377895046b280197e1a0c3944a4d6ac37255daf1d`
(changed — the two fixed notes only).

## 3. Gates — all re-run on the shipped build-5 artifacts

- run.py: rc=0, TOTAL 150 (A2 48 / B1 74 / B2 28), 0× "FLOW
  OVERFLOW" / "HEAD TOO WIDE" / "NOSPACE"; P8-keys flow ends
  2502/2560 (was 2486; +15.66px = one wrapped answers line).
  P7 col3 ends 1963.89 = core exactly. MODELO 99 words.
- checks.py (edition-local): rc=0, `CHECKS PASS` (phrases [2]×8,
  badge 1, footer ×8, TO-FILL 19, no forbidden strings, CJK-in-SVG 0,
  page lines ×1 each).
- freeze.py baseline: 8/8 SVGs byte-identical; core integrity intact.
- freeze.py diff: TOTAL added Latin 435 (build 4: 434; +1 = the
  wrapped "subject" line), added CJK 9, all U+3000. Delta vs build 4
  adjudicated (`$SCR/freeze-adjudication5b.txt`): only the two fixed
  notes changed.
- p8.py extract: noted set 150/150. Compare vs core: CLEAN,
  missing=[], extra_count=0, keydiff=[137, 138].
- occlusion_audit.py: selftest OK (all 6 planted classes fired),
  0 flags; NEW vs core: 0.
- boxtitle_check.py: 34 titles, 284 body lines, 0 DEFECT, 2 OBSERVE
  (P2 "Markets" +69.0px, P5 "Figures" +55.7px — inherited, land in
  empty next-column space), 0 marginal.
- spill_sweep.py: 30 boxes, 75 candidates, 0 SPILL, 75 OBSERVE.
- style_check.py: rc=0; badges 138 total, 0 mismatches; CJK chars in
  visible text: 0; paper #fbfaf6 present.
- Three-way check: (a) registry keys vs core 148/150, diff=[137, 138]
  (legitimate translation keys); (b) printed keys from the rendered
  print PDF answers block 149/149 (excl. Q150, by design); (c)
  key-in-article 150 checked, missing=[].
- Slimming: print raw 1,558,184 B → jpeg_passthrough (A4×150 q80)
  299,357 B → font_dedup 256,131 B (< 1 MB); web raw 411,965 B →
  flate_to_jpeg q80 275,291 B (no font_dedup on web). Text layer
  byte-identical raw vs slimmed for both PDFs (pdftotext plain +
  -layout). Print vs web slimmed text byte-identical: 49,078 B raw,
  111,691 B (-layout).
- Font minima (PyMuPDF, slimmed print PDF): p1 11.62, p2 12.75,
  p3 11.62, p4 12.75, p5 11.62, p6 12.75, p7 11.62, p8 10.12 pt;
  whole-doc minimum 10.12pt, above the 9.75pt floor. Identical to
  build 4.
- P8 last baseline MEASURED (not the flow cursor): SVG text y=2485.90
  (entry 150); PDF span origin y=1864.43 pt (= 2485.90 × 0.75).
  Footer clearance: 2596 − 2485.90 = 110.10px SVG = 82.58pt.

## 4. Visual check — rendered P8 card

Full P8 card (`$SCR/card-p8-8.png`, slimmed print PDF at 100 dpi)
viewed: no overflow, overlap, footer intrusion, or truncated text.
Crops viewed: `crop-45.png` (note 45, clean 2-line wrap),
`crop-135.png` (note 135, clean 2-line wrap),
`crop-150-footer.png` (entry 150 clear above the footer rule).

## 5. Observations (not issues)

1. The note-135 replacement is longer than the original (source note
   30 chars vs 14); a correct replacement cannot be as short — the
   P8-keys flow absorbs the extra wrapped line with 58px to spare.
2. Note 45's first fix ("complement") was superseded within this
   build by the precise term ("predicative complement"); the
   intermediate render (5a) was never shipped and its PDFs were
   overwritten by the 5b render.
3. Build 4's print PDF was a raw render (1,558,168 B); build 5 ships
   slimmed PDFs. The slimming is the only reason the print SHA
   differs this much from build 4; the content change is the two
   notes only (proven by the SVG hashes: p1–p7 identical).

**Verdict: FINAL — 0 issues.**
