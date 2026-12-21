# Proofread round 1 (builder self-check) — W53 de-fr VOL.10

Date: 2026-12-21. Builder self-proofread, NOT FINAL. A fresh full
independent round is required before FINAL (SOP §8.4), after the
TO-FILL fill.

Scope: full visible text (2026-w53-de-fr.text.md, 1,779 lines) read
page by page with attention to the French explanation layer; all 8
cards viewed individually (P3 re-viewed after fix3/fix4); weekdays
verified with `date -d` Europe/Berlin (28 Dec Mon, 29 Tue, 30 Wed,
31 Thu, 1 Jan Fri, 2 Sat, 3 Sun, 5 Tue, 6 Wed, 8 Fri — all as
printed); mechanical gates re-run (see WEEKLY-KIT.md / gates/).

## French layer
- Furniture: HEBDO ALLEMAND VOL.10, TEXTES EN ALLEMAND /
  EXPLICATIONS EN FRANÇAIS, Page N sur 8, Note — prefix, top strip
  CHAQUE SEMAINE, subtitle LES FEMMES SUR LE TREMPLIN — consistent
  with W52 de-fr precedent.
- Type labels: Texte à trous 55, Choix multiple 52, Construction de
  phrases 13, Appariement 12, Vrai ou faux 8, Dialogue 5,
  Réécriture 4, Rédaction 1 (total 150). Instr verbs: Complétez,
  Calculez, Choisissez, Décidez, Associez, Ordonnez, Reformulez
  (Umschreiben split by context: type Réécriture / instr Reformulez).
- Bridges/glosses: German term kept with article, French explanation;
  every glossed term occurs in its page's German article (checked
  against core-de round-4 gloss coverage; terms unchanged).
  Decimal comma kept in French (14,60 / 13,90 on P7).
- No residual German explanation strings (grep for Ergänzen /
  Antworten auf Seite / Mehr dazu / HINWEIS / ERKLÄRUNGEN / Auswahl:
  / MUSTERTEXT etc.: zero hits in text.md). German remaining is the
  frozen core layer (articles, stems, options, keys, notes, MUSTER,
  captions, heads, box titles) as in de-en.
- ABSTRACT.txt: French, one line, no ASCII double quotes.

## Keys / numbers
Registry vs core-de reg.json: n/page/level/key/note identical
150/150 (only type labels differ, translated). p8.py compare CLEAN,
keydiff=[]. Charts 55/44/41 and 13,90→14,60 as core; verify.py
arithmetic checks pass.

## Fixes during build
1. P7 word-of-week + defer French wrapped one line too many, LINEX
   crossing the Sätze-der-Woche rule — shortened both lines
   (fix1/fix2), occlusion back to 0 flags.
2. P3 gloss split Glücksbringer mid-word at line end — shortened
   gloss (fix3/fix4), word now starts its line; P3 card re-viewed.

## Remaining
- 10 TO-FILL markers verbatim from core (1,2,3,5,6,7,8,9 once,
  4 twice); nothing invented or pre-written.
- Shortfalls inherited from core: P8 answers at 9.75pt floor,
  P5/P8 bottom white space, no P1 drop cap.
- Zero remaining builder findings; not self-certified FINAL.
