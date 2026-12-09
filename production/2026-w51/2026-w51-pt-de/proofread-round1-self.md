# Proofread round 1 (self) — 2026-w51-pt-de

**Verdict: CLEAN — 0 issues.**

Builder self-proofread, resume run 2026-12-08 ~22:09–23:13 UTC. Fan-out of
core-pt (round-3 FINAL, 2026-12-07). Target Portuguese, reader German.
**Not FINAL** — an independent proofreading round follows.

## What the resume builder found on disk vs what it did

On disk at takeover (predecessor killed by the runtime restart ~22:03 UTC):
print + web PDFs + text.md + FIX-LOG.md existed, but the PDFs were
**pre-fix** (build 1, 21:02/21:04 UTC): the post-fix rebuild had regenerated
the SVGs (21:10–21:11 UTC) and re-run the SVG gates green, but its render
drivers never claimed the lock — driver2 aborted after 360 attempts
(21:43:37Z), driver3 was still waiting when killed at 22:03. No
WEEKLY-KIT.md, no proofread-round1-self.md. Stale-copy check: nothing to
delete — no core-named files, no core proofread copies in the edition dir
(FIX-LOG.md is the edition's own; `gates_core.py` contains no `pt-pt`
string).

What I did: re-ran **all** gates independently on the build-2 SVGs; ran
the strict key-in-article check (all 150 keys, article body only);
read the full 1,333-line text export; rendered the post-fix build under
the lock (driver resume1 aborted 360 attempts 22:39:59Z; driver resume2
killed by a second runtime restart ~23:05 UTC; driver resume3 claimed
23:08:37Z, render.py exit 0 23:09:47Z, webpdf.py exit 0 23:10:22Z, lock
released by owner); re-verified the fresh PDFs (text layer, Q150, P8
font); viewed all 8 fresh cards; wrote WEEKLY-KIT.md (adapted from
core-pt KIT, ko-en pattern) and this file. No content fix was needed
beyond the predecessor's F1, which was already in the SVGs.

## Full text read (1,333 lines, 2026-w51-pt-de.text.md)

- Read P1–P8 + all 150 answers in full. Portuguese article prose,
  headlines, stems and keys verified against the core (registry keys
  150/150 match core; freeze diff build 1 → build 2 is exactly Q150).
- Every answer re-checked against its stem and the article: numbers
  (82 pts, 75 pts, 21 goals, 65,706/5,850, 8,193, 50.4%/49.6%, R$ 691,
  +34%, 363k, 31.7k/8,147), dates and weekdays (Wed 16, Thu 17, Fri 18,
  Sun 20, Mon 7, Tue 15, 1 Jan, 24 Jan 2027), and the Rafael text
  (Q125–132) all agree with the articles.
- German explanation layer read in full: glosses, instructions, type
  names, P7 teaching translations, reader-letter disclosures, answer
  notes — all grammatical German, no spelling errors found. (Examples:
  «die erste Aufführung eines Films», «die Online-Warteschlange fürs
  Ticket», «fünfmal Meister», «die Liste der Zugelassenen»,
  «eine weitere Impfdosis», «der registrierte Todesfall».)
- Model text (Q150) is 100 words, as the core counts it; the P8
  exercise prints the model text in full below the key line.

## Gates (all re-run independently by the resume builder)

| Gate | Result |
|---|---|
| `run.py` (build 2) | TOTAL 150; A2 48 / B1 71 / B2 31; by page 10/18/18/18/18/18/12/38; 0 FLOW OVERFLOW / 0 HEAD TOO WIDE / 0 BOX TITLE TOO WIDE; P8-keys col 3 y=2299 |
| `p8.py extract` | noted set **150 of 150** |
| `p8.py compare` (core-rebuild ref) | **CLEAN** — missing=[] extra_count=0 uncertain=[] keydiff=[] |
| `freeze.py diff` (core-rebuild vs edition) | added CJK = 6 × U+3000 only (one full-width-space separator per page P1–P6, e.g. after the «HINWEIS» box label — SOP §1.1 separator style, invisible blank, same element class as the 73 in core; verified in SVG: `<text>　</text>` right after «HINWEIS»); added Latin strings 421, all German explanation layer / P8 German notes / re-wrap fragments |
| `occlusion_audit.py` | **0 flags** (selftest OK, 6 classes fired; core: 0 flags; NEW vs core: 0) |
| `boxtitle_check.py` | **0 DEFECT**, 0 OBSERVE, 0 marginal (20 titles, 237 body lines) |
| `spill_sweep.py` | **0 SPILL**, 71 OBSERVE (all below-threshold candidates; none is a spill) |
| Three-way check | (a) registry keys vs core **150/150**; (b) printed keys **149/150** — only Q150, which prints `✓` by design; (c) key-in-article (first word, 64 checked) 0 missing |
| Strict key-in-article (mine) | all 150 keys, article body only (text.md before RESPOSTAS), case/punct/thousands-insensitive, no skips: 13 misses — **all also missed in core-pt under the identical check** (core: 15 misses), zero edition-only misses. Classes are by design: conjugated verb forms (Q18/40/76–79), composed sentences (Q44/45/133/135/136), tense rewrites (Q137–140), `Falso` (Q81/82), Q150 writing placeholder. No fan-out defect. (The predecessor's (c) check searches the whole text.md including the Answers section, so it cannot fail; the strict check above is the real one.) |
| ABSTRACT.txt | present, German, 235 B, single line, no ASCII double quotes; facts from this issue (cinema, 13th, Mega, Fuvest, flu; 150 exercises A2–B2; 14–20 Dec 2026). No abstract section in text.md — same as core-pt and ko-en exports (abstract lives in ABSTRACT.txt + insert-time frontmatter). |
| Leakage scan | TO-FILL once (P3 Multishow, carried from core — see below); no TODO / FIXME / VOL.7 / W50 / 2026-w50 / VOL.6 / W49 in edition text or SVG text |
| Text export | 1,333 lines; 0 U+FFFD |

## Post-render verification (fresh PDFs, 23:09–23:10 UTC)

- Print PDF 9,430,376 B, web PDF 937,923 B, 8 pages each.
- `pdftotext` print vs web: 48,680 bytes each, **byte-identical**
  (plain and `-layout`).
- Q150 in fresh print text: `150. ✓ Modelltext unten (100 Wörter)`.
  The old defective line (`Texto modelo abaixo — …`) is gone (0 hits).
- P8 min font 10.125 pt (PyMuPDF; floor 9.75 pt; = core's 10.125 pt).
  Whole-doc min font 10.125 pt.
- Visual: all 8 fresh cards viewed (P1–P8) — no overflow, overlap,
  truncation, orphan, wrong image, or footer intrusion. P8 Q150 `✓`
  verified on the card; P5 «8.147 vagas» visible; P7 Thomas Nast image
  + German caption clear of the FRASES rule; footers intact on all pages.

## Notes (not defects)

- **P3 TO-FILL carried from core** (`[TO-FILL: vencedores do Prêmio
  Multishow 2026, 9 de dezembro]`): the ceremony is Wed 9 December,
  after the 7 December press time and after this 8 December build, so
  it cannot be filled now. Honest placeholder, same class as ko-en's
  relegation-playoff TO-FILL. Recorded in WEEKLY-KIT.md §10.
- **P7 A2 column** repeats the «em»-with-date point twice (deliberate
  recapitulation, noted in core round 3). **P3 «PALAVRAS DA MÚSICA»**
  and «Nota» boxes use «·» as list separator (established
  glossary-box style, noted in core round 2). Both inherited from the
  FINAL core, unchanged.
- **Q56–59 comparatives** compare goals to points (21 goals vs 82
  points) — number-only practice, as core.
- **P1 «(Página 2)»** in EM POUCAS PALAVRAS wraps to its own line —
  as core (kept where it fits per core round 1).
- **Fix F1 (predecessor, build 2)** — Q150 printed the key instead of
  ✓ (map translated exercise type `Escreva` → `Schreiben`, but the
  keys-flow branch still tested `== "Escreva"`). Fixed in-map via the
  map (207 entries, regenerated + re-applied), rebuilt; `p8.py
  compare` went from keydiff=[150] to CLEAN. Verified in the fresh
  render (see above). No other `[\"type\"] == …` comparisons exist in
  content*.py / bslib4.py (predecessor's grep, confirmed by the freeze
  build 1 → build 2 diff being exactly Q150).
- **Render-lock incidents (process, not content)** — the post-fix
  render waited through 3 drivers: resume1 aborted after 360 attempts
  (22:39:59Z); resume2 was killed by the runtime restart ~23:05 UTC
  (which also wiped the lock dir — the lock was free on relaunch, and
  the next claimants were pt-es 23:06:04Z, pt-nl 23:07:20Z); resume3
  claimed 23:08:37Z and rendered cleanly, releasing the lock by owner
  at 23:10:22Z. The stale pre-fix PDFs on disk at takeover were the
  reason the render was required at all.

## Files verified (SHA-256)

- `2026-w51-pt-de.text.md` (51,640 B):
  `fb7a3f3b27f9612d1204663a9fe247c539d666d3843aaa1f050056ec2f1f006c`
- `Lucerna-VOL8.pdf` (9,430,376 B):
  `21ab40c913a28ffee95add0a45dc1aa924da389dcd1fc2374f099f9a574d3c42`
- `Lucerna-VOL8.web.pdf` (937,923 B):
  `9ca92e5f31d340069713cdd932b7e7f0b98e275bfb6095303d6a79159de2a8fc`
- `WEEKLY-KIT.md` (17,813 B):
  `7f6230ee79dcc7a99f898b480a34db555c68e19472c47e5b27ab053bb9071010`
