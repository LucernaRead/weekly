# Proofread round 1 (builder self-check, NOT independent, NOT FINAL) — 2026-w53-ru-es

Method: SOP + fan-out brief; full read of the Spanish explanation
layer in 2026-w53-ru-es.text.md against the frozen Russian core;
150 registry notes checked against keys (keys identical to core
except #150 writing label); weekdays `date -d` Europe/Moscow
(28 Dec Mon, 31 Dec Thu, 1 Jan Fri, 3 Jan Sun, 7 Jan Thu,
14 Jan Thu — all as printed); 8 cards viewed in full; zoom crops
in scratch qc/; mechanical gates re-run (see WEEKLY-KIT.md).

Findings, all fixed and re-rendered/re-gated:
1. P1 badge (W52 long form) collided with the date line
   (same-baseline collision) → short badge
   `TEXTO EN RUSO　EXPLICACIONES EN ESPAÑOL`.
2. Boxtitle DEFECTs: EN ESTE NÚMERO (+61.4px), CLÍNICA DE
   ERRORES (+3.6px), PALABRA DE LA SEMANA (+23.4px) →
   SUMARIO / ERRORES / LA PALABRA; boxtitle now 0 DEFECT.
3. P2 word-box spill (example wrapped one line over) →
   «suenan las campanadas a medianoche»; spill now 0.
4. P7 disclosure line crossed the golden-phrases rule (LINEX;
   clinic note wrapped one line more than core geometry) →
   «Tras «обещаю» hace falta un verbo.»; occlusion now 0 flags,
   P7 col3 ends 1812.88.
5. Q1 answer note grammar «once veces medianoche» →
   «la medianoche, once veces».

Checked clean: Russian stems/lefts/rights/keys frozen (source
diff explanation-only; freeze diff added CJK = U+3000 ×47 only);
matching/cloze stem dates untranslated; source qualifier
«По российским СМИ, декабрь 2026 г.» verbatim; qualifiers
preserved (unos 5,2 millones, a partir de los seis años, hasta
el 27 de junio / 10 de enero, todavía no es un hecho); golden
phrases verbatim ×2 with Página N sources; TOC page numbers
present; text.md internal-semantics grep 0; Cyrillic seam scans
(pattern + geometry, both PDFs) 0 collapsed/glued except 2
frozen core `___ .` stems; P8 note-set 150/150 CLEAN; pdftotext
print = web byte-identical; TO-FILL ×10 verbatim; ABSTRACT
Spanish single line with «150 ejercicios hechos a partir de los
temas de esta semana».

Conclusion: builder self-check complete; NOT independent, does
not certify FINAL. Independent proofread round still required.
