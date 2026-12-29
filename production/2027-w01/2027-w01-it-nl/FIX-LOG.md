# FIX-LOG — 2027-w01-it-nl (VOL.11)

- Builder self-fix 2026-12-28 after first card view: P4 matching option a
  «de atletes leren de piste kennen voor de wedstrijd» crossed into the
  D column; shortened to «de atletes leren de piste kennen» (content34.py,
  Dutch explanation layer only). Rebuilt TOTAL 150 zero warnings, gates
  re-run zero (occlusion/boxtitle/spill/p8 CLEAN/freeze diff), re-rendered
  under lock 17:59:42Z–18:00:11Z, P4 card re-viewed clean.
- No git/publish/insert. Awaiting fresh independent zero-finding round.
- Round2 fix 2026-12-28 (independent proofread-round2.md, 1 finding): P5 band
  subtitle «Januarieexamens en Sanremo» -> «Januari-examens en Sanremo»
  (content56.py, Dutch layer only; januari takes no linking -e, i+e vowel
  clash takes hyphen). Same-class sweep of Dutch compounds (januaricijfers,
  examenkalender/-periode/-datum, winterexamenperiode, belastingtarief,
  heffingsgrondslag, inkomensschijf, Befana-*/Lotteria-*/Sapienza-examens,
  winteruitverkoop): all correct, no other change. Core it text SHA
  575fa8f7...66b re-verified unchanged; TO-FILL 8 kept.
  Rebuilt in scratch-fix-it-nl-r2 (run.py TOTAL 150, zero warnings; only
  p5 SVG + text.md line 861 differ), re-rendered under render.lock.d
  18:09:09Z-18:10:39Z (avail 952 MB), webpdf + flate q80 both PDFs.
  Gates re-run: freeze diff added CJK 44 all U+3000 / Latin 466; p8 CLEAN
  150=150; occlusion 0 flags; boxtitle 28/203 0 DEFECT/OBSERVE; spill
  29/93 0 SPILL; pdftotext -layout print=web byte-identical 109,824 B;
  8 cards viewed clean, P5 subtitle correct.
  New hashes: text 7a0dd1e1...cee (50,276 B), print 1d1c211c...4d1
  (459,240 B), web dbe602d3...ffe (356,714 B), ABSTRACT 3b77c4f0...b46
  (592 B, unchanged). Not FINAL: awaiting fresh independent round.
