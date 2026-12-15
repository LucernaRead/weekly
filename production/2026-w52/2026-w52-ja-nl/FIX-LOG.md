# FIX-LOG — W52 ja-nl VOL.9, independent round 2 (NOT FINAL, 4 issues)
Date: 2026-12-15. Dutch layer only; Japanese frozen (freeze added
CJK 13 / Latin 412, unchanged). TO-FILL 5 unchanged.

1. text.md export: textmd.py now unwraps seg_title/mark_reader (Dutch
   box titles: Hoofdnieuws, In dit nummer, En jij? ×3, Oefeningen
   pagina 2–6, Antwoorden…zoek jouw nummer, etc.), collects instr=
   labels (invullen/combineren/meerkeuze/vertalen/waar of onwaar/
   zinnen bouwen/schrijven), e.bridge instructions, Uitleg gloss
   prefix, f-string Schrijfopdracht line, and all 150 P8 answer
   key+note lines numbered in registration order grouped by source
   page (— Pagina N —). Stub + headings Dutch (## Pagina 1–8).
   Same-class sweep: Bronnen en data, Bij elke vraag…, per-page
   Antwoorden-op-pagina-8 lines now present; no English stub/Page.
2. Person: P7 clinic gebruik je → gebruik jij; P8 zoek je nummer →
   zoek jouw nummer. Sweep: zero bare `je` in content*.py/ABSTRACT/
   text.md Dutch layer; jij/jouw throughout (En jij?, jouw favoriet,
   jouw land/jaar). KIT claim now true as printed.
3. Note 96: "4.144 prijsstijgingen bekend voor tot en met april
   2027" → "…bekend tot en met april 2027" (scope kept).
4. Note 93: "kreeg 20,8%" → "kreeg 20,8% van alle stemmen" (cf. 35).

Rebuild: run.py TOTAL 150 (A2 48/B1 75/B2 27), zero warnings in tail;
render under atomic lock (claim avail 1,379 MB, own lock released
after owner.txt check): 8 cards + print (jpeg_passthrough +
font_dedup) + web (webpdf + flate q80).
Gates: p8 compare CLEAN 150/150 keydiff [137,138,139,140];
occlusion 0 flags NEW 0; boxtitle 0/0 (35/448); spill 0/119 OBSERVE;
freeze CJK 13 Latin 412; ja-core-checks PHRASE=1, kinsoku [],
TO-FILL=5, VOL.9=10/VOL.8=0; pdftotext print=web 52,687 B, 8 pp;
web q80 diff 0.000076 ≤ 0.0005 (no q85). P7/P8 cards viewed: clinic
jij line and notes 93/96 fit, no overflow.
SHA: text 55bfd2ceb5c4266527db75b4cea1ab98fa73f00e2b36e88057e8fe2d2e1fdf11 49,449 B;
print 04e5b76777f35443bc316688d69757f301aa5655c27687aa9dddd12e82fa53a2 701,107 B;
web q80 380ca6102e9335ae3548d78020040355045080e448302b15aaebbc8f92601306 1,344,062 B;
ABSTRACT 6d4caa927256841567ebb4ad873d6ce73b23bd136a1a313467d316b2f3f5f2aa 314 B (unchanged).
No insert/commit/push. Awaiting independent re-proofread.

# FIX-LOG addendum — independent round 3 (NOT FINAL, 1 issue)
Date: 2026-12-15. Dutch layer only; Japanese frozen; TO-FILL 5.
1. P7 Foutenkliniek line 1: "Voor een uiterste datum gebruik jij
   までに: uiterlijk op die dag." (colon orphaned at line start)
   -> "Voor een deadline gebruik jij までに: uiterlijk die dag."
   Colon now on the までに line; jij kept; inclusive sense kept.
   Same-class sweep: visual-line scan of all 8 SVG (1,469 lines):
   pre-fix sole hit was this colon; post-fix 0 line-initial
   punctuation/closing symbols, 0 line-final option labels.
Rebuild: run.py TOTAL 150 zero warnings; textmd re-exported;
render under atomic lock (claim avail 1,235 MB, own lock released
after owner.txt check): 8 cards + print (jpeg_passthrough +
font_dedup) + web (webpdf + flate q80, diff 0.0000759 ≤ 0.0005).
Gates: p8 CLEAN 150/150 keydiff [137,138,139,140]; occlusion 0
NEW 0; boxtitle 0/0 (35/449); spill 0/119 OBSERVE; freeze added
CJK 13 / Latin 412 (unchanged); ja-core-checks PHRASE=1,
kinsoku [], TO-FILL=5, VOL.9=10/VOL.8=0; pdftotext print=web
52,677 B byte-identical, 8 pp; pdffonts JP faces only (no SC/TC/KR);
P8 max baseline 2516.68, min font 13.3 px; 8 cards viewed, P7
clinic colon on the までに line, no overflow/orphans.
SHA: text 6e0948bb8109e7124aa6c98e45e65eecff592a546e3b3f47f1cabf99f793a7aa 49,440 B;
print 84fcde45161a3d0b8493dd49bc841e55011dde3bb14efb83dce1cda79213518b 701,108 B;
web q80 fe4d71a76377fc004a0b4317776da1d7c32a6cb48562c8882b0458f84be72424 1,344,054 B;
ABSTRACT 6d4caa927256841567ebb4ad873d6ce73b23bd136a1a313467d316b2f3f5f2aa 314 B (unchanged,
Dutch single line, no ASCII double quotes).
No insert/commit/push. Awaiting independent re-proofread.
