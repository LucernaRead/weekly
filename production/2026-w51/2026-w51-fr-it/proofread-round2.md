# Proofread round 2 — 2026-w51-fr-it (French target, Italian explanations)

**Verdict: FINAL — 0 issues.**

Independent full round from scratch on the rendered product (print PDF 8 pages at 110 dpi, web PDF text layer, `.text.md` export, SVG sources, registry). 2026-12-10, 02:02–02:35 UTC. The builder's round-1 report was used only as a checklist of claims to re-verify, never as evidence. Every number below was measured by this round.

## 0. Files verified (SHA-256 re-computed by this round, all match the brief)

| File | Bytes | SHA-256 |
|---|---|---|
| `2026-w51-fr-it.text.md` | 51,679 | `8c5e32b16baf3dffea9ebc5d6db487d6aee16c034d5e23dc7285a7ddd3903d37` |
| `ABSTRACT.txt` | 328 | `364ae4788482200a3631222e9ae6317a37f897187534da2ee78b7357a879900e` |
| `La-Lucerna-VOL8-fr-it.pdf` (print) | 14,713,864 | `5a912dba4969059d04079b37f0e9a1fab7a016fffe7c820dd5f3a965321c56ea` |
| `La-Lucerna-VOL8-fr-it-web.pdf` (slimmed web) | 379,606 | `a8cebd51d5cf4ae461894a1780e8312c9bc44be923b414bf0f8c922050bfc6d5` |

Both PDFs 8 pages, 1462.5 × 2025 pts. Print vs web text layer byte-identical (plain `pdftotext`, 51,920 B each; `-layout` mode also byte-identical, 109,604 B). Web PDF: 7 images, all JPEG (pdfimages + pikepdf `{'/DCTDecode': 7}`, 0 Flate).

## A. Translation layer (the only thing this edition changes vs the core)

- Core files `cmp`-identical to `core-fr` (verified by this round, not taken from the builder): `content12.py`, `content34.py`, `content56.py`, `content7.py`, `content8.py`, `bslib4.py`, `run.py`. Only deliberate differences: `expl.py` (replaced), `svglib.py` (`_D5_READER` `cjk` → `latin`), `render.py` (BASE path + print PDF name).
- `expl.py` key set: 309 keys, byte-identical set to the core (0 missing, 0 extra — verified programmatically by this round). `stem_e1`–`stem_e5` frozen French.
- No English/French furniture leftovers in the printed text (grep 0 each): `EXPLANATIONS IN ENGLISH`, `Page 1 of 8`, `Read the front page`, `NOTE　`, `EXPLICATIONS EN FRANÇAIS`, `Page 1 sur 8`, `Réponses page 8`, `Lisez la une`. Italian furniture present with expected counts: `SPIEGAZIONI IN ITALIANO` 9, `Pagina 1 di 8` 1 (one `Pagina N di 8` per page, 8/8), `TOCCA A TE!` 4, `Nota —` 9, `Punto di grammatica` 8.
- No literal `TO-FILL` in SVGs or `.text.md` (grep 0). `2026-w51`/`W51` hits in the SVGs are base64 image data inside embedded JPEG data URIs, not visible text. No literal `cover` in SVGs.
- Two apparent translation issues checked and cleared (both are faithful to the source, not fan-out errors):
  - `une bougie — una piccola fiamma`: the fr-en donor has exactly `une bougie — a small flame` (`expl.py:149`); the Italian is a faithful translation of the donor gloss.
  - `DOVE USCIRE — Vendredi 11 : Star Academy (la tournée, 21 h 10)`: verbatim core text (`core-fr` line 649, `OÙ SORTIR CETTE SEMAINE`). The Dec-11 prime allocates the last six tour places, which is what the line refers to. Core-frozen wording, not a fan-out error.
- `DIRE LA DATE` structure matches the core exactly (intro line + French/Italian pairs, same order, same notes, including `premio dell'umorismo politico` on the 15th).
- P8 section headers A/B/E (`TEXTE À TROUS`, `CHOIX MULTIPLE`, `REFORMULATION`) are hardcoded French in `content8.py` — identical in the core and in fr-en; the reader-language words appear beside them where `expl.py` supplies them (`C LECTURE Lettura`, `D PHRASES Frasi`, `F LES MOTS Parole`, `G DIALOGUE Dialogo`, `H ÉCRITURE Scrittura`, `MODÈLE Modello`, `Scelte:`). Not a translation gap.

## B. Weekday/date verification (`date -d`, Europe/Paris — re-run by this round)

All weekday/date pairs in the printed text verified: samedi 5, dimanche 6, lundi 7, mardi 8, mercredi 9, vendredi 11, samedi 12, dimanche 13, lundi 14, mardi 15, mercredi 16, jeudi 17, vendredi 18, samedi 19, dimanche 20 décembre 2026; vendredi 25 décembre 2026; lundi 4 janvier 2027; vendredi 15 janvier 2027; dimanche 18 avril 2027. All match `date -d`. No weekday error introduced by the translation (Italian `Lunedì 14 … Domenica 20 dicembre` all match as well).

## C. Exercises and answers (150) — all re-verified, not spot-checked

- Numbering: all 150 answers present in the RÉPONSES block (verified programmatically; the 8 page-section first answers 1/11/26/44/62/79/97/109 sit at line starts). No gaps, no duplicates. By page 10/15/18/18/17/18/12/42; by level A2 51 / B1 76 / B2 23 (registry counts, re-computed).
- Registry vs core (re-computed by this round from `registry.json` vs `core-registry.json`): 150/150 keys; the single differing key is #150, the translated writing label (`writing_key`), not an answer key. Page and level assignments identical to the core. Ex. 71 key `Dune` unchanged vs core.
- Every answer re-checked against its article/stem by this round:
  - P1 quiz 7–10 and fill-ins 1–6: all correct (83 819 032; 5 %; 17; 32; 21; 0-2; B/A/B/C).
  - P2: 11–14 weekdays (mardi/jeudi/vendredi/samedi) correct; 15–18 futur proche (`va être versée`, `allons fêter`, `vas prendre`, `allez partir`) correct; 19 C, 20 B (a préavis, not a strike), 21 C; matching 22–25 correct.
  - P3: 26 Vrai, 27 Faux, 28 Vrai, 29 Faux, 30 Vrai; 31–34 (27/19/12/16) correct; 35–37 negations correct (`ne commence jamais`, `ne sort jamais de films`, `n'est pas une fête d'été`); 38 Lyon, 39 8, 40 6, 41 gratuite, 42 2, 43 38 ans.
  - P4: 44 A, 45 B, 46 C, 47 B, 48 A; matching 49–52 correct; 53 `moins vite` (the core's key; the rugby ball moves slower than in football), 54 `plus grand`, 55 `moins longue`; micro-drills 56–61 (32 / 0-2 / 4-3 / Katowice / 14e / Milizac) correct.
  - P5: 62 B, 63 A (eliminated by the public's vote — the new rule saves two, the rest go), 64 B, 65 A, 66 C; 67 samedi, 68 Brieuc, 69 Soprano, 70 9, 71 Dune, 72 2; matching 73–76 correct; 77 `quoi` (read as `le prime` in the key: `77. le prime (Guardare la Star Academy)` — the dialogue blank is the object of `regardes`, answered `le prime` in the registry; the printed key matches the core), 78 `21 h 10`.
  - P6: 79 B, 80 B, 81 B, 82 C, 83 B, 84 C; matching 85–88 correct; 89 `plus long`, 90 `moins simple`, 91 `aussi important`; 92–96 (`a échoué` / `ont adopté` / `a autorisé` / `peut` / `18 avril 2027`) correct.
  - P7: 97 `expire`, 98 `a recueilli`, 99 `est versée`, 100 `s'est illuminée`, 101 `la plus âgée`, 102 `vote` (subjunctive), 103 `était utilisé`, 104 `a inauguré`; corrections 105–108 correct (`a recueilli`; `commencent`; `déposerait`; `le 12 décembre`).
  - P8: 109 mardi, 110 Lyon, 111 résultats, 112 goûté, 113 propose, 114 aimé (COD follows the verb, no agreement), 115 jouent, 116 écrit; 117 A, 118 B, 119 C, 120 B (`irais`), 121 A, 122 B, 123 A, 124 B; 125–129 A/B/A/A/A; 130 `va revenir`, 131 `venais … verrais`, 132 `a goûté`, 133 `Selon moi`, 134 `vote`; 135 `c'est déjà apprendre`, 136 `court plus vite que son frère`, 137 `suivons … depuis lundi`, 138 `Ce soir, nous allons préparer nos affaires`, 139 `ne connaît pas encore`; matching 140–144 correct; dialogue 145 `quelle heure`, 146 `21 h 10`, 147 `un téléphone`, 148 `devant la`, 149 `prime`; 150 open question with model text.
- Model text « Mon Noël »: 91 words by whitespace split (requirement 80–100). ✓
- Arithmetic re-checked: Ligue 1 J13 goals 2+2+1+3+0+2+3+7+1 = 21 ✓; Ifop second round 47 + 53 = 100 ✓; Téléthon 83 819 032 ≈ 83,8 M ✓ (quiz option A).
- External fact check (this round, web): all 9 Ligue 1 J13 scores verified against multiple sources (psg.fr, fortmaillot.com, scoretable.live, and others): Toulouse–PSG 0-2, Lille–Auxerre 1-1, Lens–Le Havre 0-1, Monaco–Angers 2-1, Paris FC–Le Mans 0-0, Strasbourg–Lorient 0-2, Troyes–Lyon 1-2, Rennes–Brest 4-3, Marseille–Nice 1-0; 21 goals in 9 games; PSG 32 points; Marseille and Paris FC level on 24, Marseille 2nd on goals scored — which confirms the paper's `le premier contre le troisième` (PSG vs Paris FC) is correct. Sources: https://www.psg.fr/content/les-resultats-de-la-13e-journee-de-ligue-1-2026-2027 , https://www.scoretable.live/blog/ligue-1-matchday-13-report
- 8 golden sentences verbatim in both core and edition (verified programmatically).
- ABSTRACT.txt: Italian, practice-framed (`150 esercizi basati sui temi della settimana`), names the week's real topics (budget deadline 17 December, Fête des Lumières, Ligue 1, handball final, Miss France), A2–B2, dates 14–20 December 2026, no ASCII double quotes. ✓

## D. The #138 artifact — verified independently, not a defect

The builder's claim was re-verified from scratch by this round:

- In the edition P8 SVG, exercise 138's stem is split across two `<text>` elements by line wrap: `138. Ce` and `soir, nous allons préparer nos affaires. (Futuro prossimo + …`. In the core SVG the same stem is a single element: `138. Ce soir, nous allons préparer nos affaires.` The split happened because the Italian note is longer than the French note, so the line wrapped differently. Content is unchanged; only the wrap differs.
- In the print PDF text layer both halves are present (`138. Ce` and `soir, nous allons préparer nos affaires. (Futuro prossimo + préparer)`), with the Atget caption between them in pdftotext's column order. The answer key #138 is identical to the core: `138. Au futur proche : ce soir, nous préparons nos affaires.`
- In the rendered P8 page (viewed at 110 dpi), item 138 reads complete: `Au futur proche : ce soir, nous préparons nos affaires.` and the RÉPONSES block reads complete: `138. Ce soir, nous allons préparer nos affaires. (Futuro prossimo + préparer)`.
- Conclusion: a pdftotext column-order artifact, not a PDF defect. The three-way check's (b) prefix mismatch on #138 is explained; exact equality is already proven by `p8.py compare` CLEAN (which parses the SVG directly).

## E. Mechanical gates — all re-run by this round (not copied from the builder's logs)

| Gate | This round's result |
|---|---|
| `p8.py extract` (edition P8) | noted set 121/150 (design value) |
| `p8.py compare` (core vs edition) | **CLEAN** (`missing=[]`, `extra_count=0`, `keydiff=[150]` — #150 is the translated writing label, confirmed above) |
| `occlusion_audit.py` selftest | OK: 6 classes fired, clean controls silent |
| `occlusion_audit.py` (edition svg/) | **0 flags** |
| `freeze.py diff` (core vs edition) | Added CJK: 22 total, **all U+3000** (ideographic-space furniture separator, same as the core's usage); added Latin 504 — all Italian translation-layer strings (sampled P1/P8: `17 DICEMBRE`, `IL BILANCIO IN TRE FRASI`, `Nota — le 49.3: …`, all Italian). No new French target-language text added: removed French strings are the core's French notes/keys, replaced by Italian notes; the French article text is byte-identical (see §A). |
| `checks.py` (edition self-checks) | **PASS** (re-run by this round: `CHECKS PASS`) |
| Print vs web text layer | byte-identical (51,920 B plain `pdftotext`) |
| P8 minimum font (PyMuPDF) | 11.25 pt print and web (≥ 9.75 pt floor) |
| Web PDF images | 7/7 JPEG, 0 Flate (pdfimages + pikepdf) |

## F. Visual check (8 pages, print PDF at 110 dpi — all viewed by this round)

- P1–P8: no overflow, no overlap, no truncation, no orphan lines, no line-struck text, no footer pressure. Images in place with captions + credits (Palais Bourbon/Atget P1, Bouisset P2, Fourvière postcard P3, 1924 Colombes P4, Lumière film strip P5, Vaugelas portrait P7, Atget Paris P8). Footers `Pagina N di 8` on all 8 pages; P1 pairing badge visible (`TESTI IN FRANCESE　SPIEGAZIONI IN ITALIANO — L'EDIZIONE PER I LETTORI ITALIANI`).
- P1: `IL BILANCIO IN TRE FRASI` fits at 23 pt, no overflow. P2: third-column whitespace after the NOTE box — same structure as the core (observation, not a problem). P5: `Dix-sept élèves` and the grand-oral postponement to Friday 15 January 2027 in place; ex. 71 in place. P6: calendar 9 rows + `Programma previsto, soggetto a cambiamenti — non sono risultati.` + `Il voto del Senato del 9 dicembre e la decisione del 17 dicembre saranno completati.`; ex. 95/96 inside the page. P7: teaser box white text only (no yellow duplicate line — the core round-2 fix holds); F-MAIL box (editor's example + disclosure) complete; VOL.9 teaser complete. P8: all 150 answers printed and readable, including #138 complete (see §D).
- W50 promises (fr, 10 items): 10/10 carried as in the core. TO-FILL: 9 items, all future tense, unfilled; no literal `TO-FILL` string in the printed text.
- Red line: no international politics; all political content is French domestic politics (budget, 2027 election polls). F-MAIL: editor's example + disclosure present; no invented reader letter.

## G. Non-blocking observation (not an issue)

- P4 box header `LES CHIFFRES DU SPORT　CIFRE`: the final `E` of `CIFRE` extends ~6 px at 110 dpi (~1.5 mm) past the beige box's right edge (measured: box edge x=1862 SVG units; green header ink reaches ~1868). The word is fully legible, not covered, not struck through; all mechanical gates pass. The published fr-en donor has the same bilingual-header pattern overflowing far more (46 px, `FIGURES`). This is an inherited design quirk of the donor pattern, strictly smaller here than in the published reference. Noted for a possible future header-width fix; it does not block this edition.

## H. No issues found in this round

**Verdict: FINAL — 0 issues.**
