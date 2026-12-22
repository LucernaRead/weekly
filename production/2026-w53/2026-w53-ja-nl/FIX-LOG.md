# FIX-LOG — W53 ja-nl VOL.10, proofread-round2 findings 1–6

Dutch explanation layer only; Japanese frozen layer untouched.
Source edits via exec + Python literal replace with count assertions
(no muse.write/edit on .py, no append_answers.py). Scratch:
`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w53/scratch-fix-ja-nl/`
(all gate logs there). Render under atomic lock
`tools/render.lock.d` (owner.txt written and read back, memory
≥500 MB checked before render.py/webpdf.py, only own lock
released). Not FINAL — fresh independent proofread required
(SOP §8). No git/insert/index.json change.

## Fixes applied (coordinator ruling, verbatim)

1. `content8.py` P8 H bridge (count 1):
   `Schrijfopdracht (geen enkel antwoord)` →
   `Schrijfopdracht (geen eenduidig antwoord)`.
2. `content8.py` answer note 147 (count 1):
   `laat betekent erg druk` →
   `als je laat bent, wordt het erg druk`.
3. `content56.py` answer note 73 (count 1):
   `middelbare scholieren: ¥9.001–10.000` →
   `scholieren van de bovenbouw (高校生): ¥9.001–10.000`.
   Chosen variant: the one with the frozen Japanese citation.
   freeze `--strict-cjk` added CJK = 0 with it (core P8 carries
   高×8/校×2/生×4, edition now 高×2/校×2/生×2), so the pure-Dutch
   fallback was not needed.
4. 初詣 gloss `eerste tempelbezoek` →
   `eerste bezoek aan heiligdom of tempel`, 5 occurrences
   (content12 ×2, content7 ×2, content8 ×1, count-asserted).
   Layout note: with the original suffix the P2 word-box gloss
   `…van het jaar` wrapped and spilled below its box
   (spill_sweep 1 SPILL, `het jaar`/`jaar` below box bottom).
   The prescribed short form `eerste heiligdom-/tempelbezoek`
   was tried: it still spilled in the P2 box with the suffix,
   and its slash made textmd.py drop the P2 gloss line and the
   whole P7 bridge line from the text.md. Final form therefore
   keeps the full ruling gloss everywhere and drops only the
   extra suffix `van het jaar` in the P2 word box
   (`eerste bezoek aan heiligdom of tempel`, one line, in-box);
   the two answer notes keep `…van het jaar = hatsumode`.
   spill_sweep back to 0 SPILL, text.md items 506.
5. 帰省 gloss (content12 ×2): `terug naar je geboorteplaats` →
   `terug naar het ouderlijk huis` (word box, count 1) and the
   answer-note variant `naar je geboorteplaats = kisei` →
   `naar het ouderlijk huis = kisei` (count 1), so no
   `geboorteplaats` remains.
6. `content56.py` answer note 86 (count 1):
   `furusato nozei telt naar betaaldatum` →
   `furusato nozei wordt bepaald door de betaaldatum`.

## Gates re-run (evidence in scratch logs)

- run.py rc=0, zero warnings (grep warn/overflow/too-wide = 0),
  TOTAL 150 (A2 48 / B1 75 / B2 27).
- freeze diff vs core-ja `--strict-cjk` rc=0, added CJK = 0
  (added Latin strings 413).
- p8.py compare CLEAN, 150/150 noted both sides,
  keydiff [137, 138, 139, 140].
- occlusion_audit 0 flags, NEW vs core 0.
- boxtitle_check 0 DEFECT (35 titles, 480 body lines).
- spill_sweep 0 SPILL (114 OBSERVE).
- style_check rc=0 (8 pages, P8 min font 9.98pt).
- pdf_edge_scan 0 TOUCH, 0 NEAR (8 pages).
- ja-core-checks: kinsoku [], TO-FILL=6, VOL.10=10, VOL.9=0.
- pdftotext print = web byte-identical, 51,241 B each (>0);
  both PDFs 8 pages, 1462.5×2025 pt.
- pdffonts print/web: Noto Sans/Serif CJK JP (jp/JP) +
  Newsreader (+ masthead) only, no SC face.
- All 8 cards viewed full-size: the 6 fixes on the page, no
  overflow (P2 word boxes in-box; P7 bridge wraps cleanly; P8
  notes 17/18/26/73/86/102/142/147 and H bridge fit, answer
  block ends well above the footer), Japanese glyphs JP forms.
- Old strings absent from print text and text.md
  (`geen enkel antwoord`, `laat betekent`,
  `middelbare scholieren`, `eerste tempelbezoek`,
  `geboorteplaats`, `telt naar betaaldatum`).

## New four SHA-256

- `2026-w53-ja-nl.text.md` 37,424 B
  `3ae161d4d3bcc81647f2f1fb68e376375f2533331c62c1d0b782983643991524`
- `Lucerna-VOL10-JA-NL.pdf` 725,191 B
  `8c849a6b3a66901f3c6b2a98a6b85d0ab1ff7630f06c00adf0a6d786e765f663`
- `Lucerna-VOL10-JA-NL-web.pdf` 1,385,141 B
  `ab03834d81e1477529ba6831460b73b4f919425bd2a79c1de7096d0e3aaa30b6`
- `ABSTRACT.txt` 467 B (unchanged)
  `8b4be25a39bcf2347ccd19ee9b18240a97597059dd8773615d54ac42eb7954f7`
