# FIX-LOG — 2026-w52-it-ru

## 2026-12-14 — round-2 independent proofread, 1 blocking finding fixed

Finding (P1 IN BREVE / SANREMO brief, Russian grammar): «победить у +
genitive» means "to defeat someone"; Giovani is the competition
category, not an opponent. Fixed in `content12.py:123`
(count-verified replacement, old ×1 → new ×1):

- Old: «Primogenito и Santamarea победили у Giovani; Campioni — 25 (стр. 3).»
- New: «Primogenito и Santamarea победили среди Giovani; Campioni — 25 (стр. 3).»

Same-class sweep (whole Russian layer, `content12/34/56/7/8.py`,
`bslib4.py`, `svglib.py`): pattern победить/побеждать/выиграть/
обыграть/проиграть + «у» — no other hits. All побед/выигр/обыгр/
проигр occurrences adjudicated: «победитель получает трофей»,
«победитель поднимет Суперкубок», «Среди Giovani победили
Primogenito и Santamarea» (P8 note 31), «выиграл дерби 2–1»,
«никогда не проигрывала» ×2, «Два победителя среди Giovani» (P7),
«ни разу не проиграл», «побеждают среди Giovani» (note 69) — all
correct; «среди Giovani» now appears 4×. Possessive «У «Лацио» (39)
больше очков…» etc. are correct and untouched.

Non-blocking observations retained per coordinator adjudication,
unchanged: P7 FRASI «(Pagina 1…6)» family convention;
«настоящее время condizionale» W51 precedent; LETTERE «настоящее
письмо» (context disambiguates); P2–P6 bare vocabulary lists
(core design).

Rebuild: render lock claimed atomically (`render.lock.d` +
owner.txt, agent w52-fix-it-ru, 2026-12-14T14:58:23Z, own lock
released 15:00:18Z; MemAvailable 2173 MB at claim, 2029 MB before
render). `run.py` TOTAL 150, 0 FLOW OVERFLOW / 0 HEAD TOO WIDE /
0 NOSPACE. `render.py` 8 cards + print + web (fat print 1,732,612 B,
fat web 1,328,329 B). `flate_to_jpeg.py --quality 80` on both
(q85 not needed): print 781,986 B, web 625,664 B; text layer
byte-identical fat vs compressed and print vs web (plain 56,665 B,
-layout 118,180 B); render mean-abs-diff worst page print 0.000019,
web 0.000312 (gate ≤0.0005). `dump_reg.py` re-exported
`2026-w52-it-ru.text.md` (2,690 lines, SVG unchanged by the dump).

Gates after fix: `checks.py` PASS (TO-FILL == 11, forbidden 0, page
lines 1–8); occlusion audit 0 flags (selftest OK); boxtitle 24
titles / 289 body lines, 0 DEFECT / 0 OBSERVE / 0 marginal;
spill sweep 0 SPILL (90 OBSERVE, as before); `p8.py extract`
150/150, `p8.py compare` CLEAN missing=[] extra=0 uncertain=[]
keydiff=[]; both PDFs 8 pages 1462.5×2025 pt, fonts embedded;
P1 card viewed — IN BREVE brief fits, no overflow. Italian core
untouched (four SHA re-verified, see WEEKLY-KIT §1); ABSTRACT
untouched (one Russian line, no ASCII double quotes).

New four SHA (see WEEKLY-KIT §5):
- text `2026-w52-it-ru.text.md` 55,743 B
  `8ff72505850adbc0daa2aeb29e9c00fdb3b4e1abb6e86859258455d9858e5076`
- print `Lucerna-VOL9-it-ru.pdf` 781,986 B
  `0970bdc2440e3be673419fde0112b66b7edffd9aedf33c36d4b344a6ada55cda`
- web `Lucerna-VOL9-it-ru.web.pdf` 625,664 B
  `b3b8138558b6e2b2b45f8ab29ce089a6ab01ef5f456f3edda71033d51433da27`
- `ABSTRACT.txt` 484 B (unchanged)
  `121015622a60a235bdc7e2347c68cf228d0f8ba1b55580f2ae4b64a72604eb93`

Not published: no insert/commit/push; weekly-direct untouched.
Scratch: `hidden_files/w52/scratch-fix-it-ru/` (claim/render logs,
fat/comp PDFs, gate logs).
