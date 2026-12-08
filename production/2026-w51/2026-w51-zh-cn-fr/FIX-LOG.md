# FIX-LOG — W51 zh-cn-fr (VOL.8), fan-out fixes, 2026-12-08

Edition dir: `/home/hatch/workspace/weekly-git/production/2026-w51/2026-w51-zh-cn-fr/`
Scratch: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-fanout-zh-cn-fr-dec08/`
Basis: `proofread-round1-self.md` (self proofread, NOT FINAL — 3 fix
rounds, all from my own build/gate output). No commit, no push.

## Facts re-verified before editing (2026-12-08)

- Weekday check (`date -d`, Asia/Shanghai): Dec 14 Mon, 15 Tue, 16 Wed,
  17 Thu, 18 Fri, 19 Sat, 20 Sun, 2026; Dec 31 Thu. French calendar rows
  and the `12月31日星期四` cross-check all correct.
- The core SVGs re-rendered byte-identical (`freeze.py baseline`,
  core hashes p1 dc4b09fc, p2 ec069fc6, p3 7c6c273d, p4 3f86eedd,
  p5 d364b3a9, p6 107a53f6, p7 e13002f8, p8 b3eb07a5) before any fix.

## F1 — P7 head too wide (found on build 1, `run.log`)

`A2　流行语里的新词　Mots nouveaux` rendered 431.5 px and
`B2　十个词，一张快照　Un instantané` 439.8 px vs 422.5 px column
width (HEAD TOO WIDE ×2). Shortened, keeping the Chinese half frozen:

- `Mots nouveaux` → `Mots neufs` (382.6 px)
- `Un instantané` → `Instantané` (401.0 px)

Added as 2 map rules (310 total); `apply_map.py` re-ran clean.
Rebuild 2: 0 TOO WIDE.

## F2 — P8 keys flow overflow (found on build 2, `run2.log`)

French key notes wrapped to 2 lines on 14 keys; the keys flow held all
150 keys and ended 2588.7 px vs bottom 2560 (FLOW OVERFLOW ×3). The
core fits because its English notes are shorter; French needs the
same one-line discipline per note. Two shortening rounds (each note
measured with `text_w` at the real font/box width before applying):

Round 1 (`fix_notes.py`, 5 rules, 6 key lines) — rebuild 2 still
overflowed at 2588.7: the greedy column packing absorbed the savings
and pulled Q110–112 into the last column.
- Q3/Q9 shared note → `Préventes de plus de 100 millions de yuans
  au 5 déc., 21 h 06.` (414.2 px)
- Q4 → `4,406 milliards de yuans en Chine continentale.` (357.6 px)
- Q11 → `La Cité des glaces: 1,25 million de m², un record.` (346.4 px)
- Q14 → `Cérémonie le 5 janv., pas l'ouverture du parc.` (320.3 px)
- Q150 → `Tâche libre — modèle F (132 caractères).` (415.2 px)

Round 2 (`fix_notes2.py`, 2 rules) — the two notes the column packing
pulled into the last column:
- Q111 → `Son absence a fait débat; les listes ne font pas
  l'unanimité.` (412.2 px)
- Q112 → `Mot nº 10: l'éveil de l'ADN chinois.` (347.5 px)

Rebuild 3 (`run3.log`): 0 OVERFLOW, 0 TOO WIDE, TOTAL 150, P8 keys
end 2521.8 (max keys-column bottom 2554.7 < 2560), P7 teaser ends
2554.1 (footer line 2596).

**Not fixed (deliberate):** Q115's note was never shortened — the
round-1 script fixed Q14, not Q115 (different notes: Q14 is the
Festival opening ceremony, Q115 is the P8 true/false "Jan 5 is the
festival ceremony, not the park opening"). Q115 still reads
`Le 5 janv. est la cérémonie du festival, pas l'ouverture du parc.`
and wraps to 2 lines. Wrapped key paras are the designed behaviour
(split=False paras; the core itself ships 3: Q11, Q14, Q112; mine
has 6: Q21, Q38, Q59, Q60, Q108, Q115) and the flow fits with 38 px
margin. A rebuild + full re-render for one 2-line→1-line key was
judged not worth ~1.5 h of render-queue time. Recorded here honestly
for the independent proofreader.

## F3 — P1 press-time paragraph spilled below its box (found by
`spill_sweep.py` on the first render)

1 SPILL: P1 week box (1439.5, 588.0, 422.5, 770.0, bottom 1358.0),
BELOW +6.30 px at y=1364.3, text `heures sont à l'heure de Pékin.`
The press-time para wrapped to 5 lines; the 5th line spilled below
the box rect (next box 45.7 px below, no collision — cosmetic, but
a spill is a spill).

Fix (`fix_press.py`): shortened the para 5 lines → 4 lines, box
geometry NOT changed (frozen layout):

- Before: `Bouclage: 7 déc. Finales d'esport terminées le 13 déc. ;
  date d'ouverture de la Cité des glaces à confirmer — résultats à
  compléter avant le bouclage. Toutes les heures sont à l'heure de
  Pékin.` (5 lines; the full ending measured 5 lines in both variants
  tried)
- After: `Bouclage: 7 déc. Finales d'esport terminées le 13 déc. ;
  date d'ouverture de la Cité des glaces à confirmer — résultats à
  compléter avant le bouclage. Heures de Pékin.` (4 lines, measured
  18.5 sans / 378.5 width)

Rebuild 4 (`run4.log`): 0 OVERFLOW, 0 TOO WIDE, TOTAL 150. Only
p1 differs between the two renders (p2–p8 SVGs byte-identical).
Final render (lock claimed 20:51:33Z). Spill sweep on the final
build: 0 SPILL, 99 OBSERVE (rc=0). P1 re-checked visually — the para
ends inside its box with clear space below it.

## Build history

| Build | Log | Result |
|---|---|---|
| 1 | `run.log` | TOTAL 150; 2 HEAD TOO WIDE (P7), P8 keys overflow 2588.7 |
| 2 | `run2.log` | heads fixed; keys still overflow 2588.7 (column packing) |
| 3 | `run3.log` | 0 OVERFLOW, 0 TOO WIDE, TOTAL 150, keys 2521.8 |
| 4 | `run4.log` | F3 applied; 0 OVERFLOW, 0 TOO WIDE, TOTAL 150, keys 2521.8 |

## D2 fix (brief §9, mandatory)

Ported verbatim from `core-ko/svglib.py` into this edition's
`svglib.py` `Page.text` run loop (after D1 leading-space handling,
before `if t:`): trailing-space runs advance by unkerned width.
Core-zh-cn's svglib did NOT have it. Eaten-space scan on the final
print + web PDFs: align ratio 1.0000, 40 intended Latin–CJK spaces,
0 EATEN in both, sets identical.
