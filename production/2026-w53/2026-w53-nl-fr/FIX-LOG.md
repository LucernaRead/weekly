# FIX-LOG — W53 nl-fr round-2 fix (2026-12-22)

Independent proofread round 2 (`proofread-round2-independent.md`) was
NOT FINAL: 4 findings + 2 ambiguities, all in the French explanation
layer. Coordinator rulings applied verbatim; Dutch frozen layer and
the 150 answer keys untouched. Not published (no insert/commit/push,
index.json untouched); no self-certification — fresh independent
proofread required.

## Changes (build source, count-asserted replaces)

1. P1 top strip: `PAR SEMAINE` → `CHAQUE SEMAINE`
   (`ELKE WEEK IN HET NEDERLANDS　CHAQUE SEMAINE`). The longer word
   left ~1px to the week line at letter-spacing 1.7 (zoom crop caught
   `SEMAINEWEEK` touching); top-strip letter-spacing 1.7 → 1.0 on all
   three segments, gap restored, zoom re-viewed clean.
2. P7 band sub: `Langue　Drie niveaus…` →
   `Gros plan sur la langue　Drie niveaus, drie gereedschappen　Trois niveaux, trois outils`.
3. P2 four-words ETEN box: `Oliebol : sucre glace, on fait la queue` →
   `Oliebol : beignet rond, on fait la queue` (sucre glace =
   poedersuiker, consistent with the P2 Note and answers 20/130).
4. knalerwten/trektouwtjes + missing "all year":
   - P6 box: `(cierges magiques, pétards)` →
     `(cierges magiques, pois fulminants)`.
   - P7 golden gloss: `F1 seulement : cierges magiques, pois fulminants, tirettes, petites fontaines, toute l'année, dès 12 ans.`
5. Ambiguity A (ABSTRACT): `sans feux d'artifice à soi` →
   `sans feux d'artifice privés`; `les Pays-Bas passent l'année avec` →
   `les Pays-Bas changent d'année avec`. Rest of ABSTRACT unchanged,
   framework sentence kept.
6. Ambiguity B (P7 golden glosses restored to full equivalence):
   - `Lundi 28 décembre : jour des finales du NK Allround & Sprint à Thialf, Heerenveen.`
   - `Commencer petit vaut mieux que promettre grand.`
   - `Un humoriste seul sur scène raconte des blagues sur l'année écoulée.`
   Layout: the F1 gloss now wraps to two lines (+1 line in the right
   column). The other right-column glosses are already single-line, so
   shortening them cannot free a line; inter-quote spacing trimmed
   8px per quote (offsets +14/+13 → +10/+9) instead. No content
   dropped. Last gloss baseline clears the VOLGENDE WEEK box; its
   title `VOLGENDE WEEK　La semaine prochaine (VOL.11)` stays one line
   (card + bottom crop viewed).
7. KIT count: pre-fix freeze diff measured added Latin 449 against a
   recorded 450. After the fix the two-line F1 gloss adds one string;
   final freeze diff measures **450**, which is what KIT now records
   (measured value, with the pre-fix discrepancy noted in KIT).

## Rebuild / render

- `run.py`: TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE / BOX TITLE
  TOO WIDE. `.text.md` re-exported.
- Render under render lock (atomic mkdir, owner.txt self-checked, own
  lock released, memory gate ≥500MB): cards + print PDF, web PDF via
  `tools/webpdf.py`, both slimmed flate_to_jpeg q80.
  Print raw 2,650,163 B → 878,820 B; web raw 1,052,308 B → 467,527 B.

## Self-check gates (final build)

- freeze baseline 8/8 core SVGs byte-identical, core integrity OK.
- freeze diff: added CJK 9, all U+3000; added Latin 450.
- p8 compare CLEAN, 150/150 noted, missing=[], extra=0,
  keydiff=[137, 138].
- occlusion_audit 0 flags, NEW vs core 0. boxtitle 25 titles,
  0 DEFECT / 0 OBSERVE. spill 26 boxes, 0 SPILL, 68 OBSERVE.
- pdftotext print == web byte-identical, 53,873 B; both 8 pages,
  1462.5×2025 pt.
- .text.md internal-semantics grep 0 (standalone serif 0; standalone
  sans = 1, the legitimate French `Sans feux d'artifice à nous`;
  hex/font names/build fragments/flow tags/wrap literal 0; CJK
  letters 0, U+3000 0 in text export).
- 7 rulings: old strings 0 residual, new strings in place (standalone
  `Langue` line now ×1, the TAAL band title only).
- 8 cards viewed individually + crops (P1 top, P7 band, P7 bottom,
  P2 words, P6 box): no overflow/overlap/footer intrusion.
- TO-FILL 8 markers unchanged (T1×2, T2×2, T3, T4, T5, T6).
- Source qualifiers kept: one-bakery oliebol price
  (`Bij één bakkerij… geen landelijke prijs`, answer 23 `à cet endroit`),
  NOS review `volgens mediaberichten` / answer 91 `(selon la presse)`.

## Four SHA (final)

- text `2026-w53-nl-fr.text.md` 53,217 B
  `9dccf2e62dcb38346f482e2e9585c644632250450c5482a0aceb592e40ab889c`
- print `De-Lucerna-VOL10.pdf` 878,820 B
  `33a5c6d1079a15de0dd73b9b2a7bff7ead7ec4d1350be24277b27dd0bffbab03`
- web `De-Lucerna-VOL10-web.pdf` 467,527 B
  `a0b34635c8467930858bd9d247cce6af3c566cd4ca3d5f080844852c736d88f1`
- `ABSTRACT.txt` 657 B
  `9689554778ec65b95d347f6cea6d471d137ed2f123937f0e049b59b4a216959e`
