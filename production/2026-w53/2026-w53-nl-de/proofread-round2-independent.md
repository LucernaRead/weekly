FINAL

# Proofread round 2 (independent) — W53 nl-de, De Lucerna VOL.10

Date: 2026-12-21. Independent proofreader, full round, zero findings.
Object: 2026-w53-nl-de (Dutch core frozen from core-nl, German
explanation layer). Read in full: SOP.md, brief-proofreader.md, this
edition's WEEKLY-KIT.md and SYNC-LOG.md, builder proofread-round1.md
(not FINAL), and the complete text export (2,008 lines, P1–P8).
All 8 cards viewed page by page. No source changed, no git, nothing
published. Scratch (gate logs, registry dumps, pdftotext):
hidden_files/w53/scratch-proof-nl-de-ind/.

## Four SHA (recomputed, all match dispatch/KIT exactly)
- text 2026-w53-nl-de.text.md 52,691 B
fc198e1afc38f6bb2cfd409dda67ad7929fae5377235e909a59fc6921c2e82a2 ✓
- print De-Lucerna-VOL10.pdf 876,798 B
290d0a46a1a78cdeb1741f6f5e9be3151a7320a21684cdf31889c5f8d0a94e14 ✓
- web De-Lucerna-VOL10-web.pdf 465,525 B
27511683c97c8370ea78f6758d93ead0df8c15b6eef0e2b8d994c55d372586f5 ✓
- ABSTRACT.txt 582 B
4d3835f9a1cc28a6a426af46793316c836db9edfa0ee530c87f4a550098209a5 ✓
Core-nl four SHA also recomputed and match its KIT exactly
(text cfed4e31… 51,165 B; print a3c6c290… 2,299,383 B;
web 370eab49… 825,757 B; ABSTRACT 5bfda891… 531 B).

## Fan-out gates (re-run by proofreader, shared tools)
- freeze.py diff (core svg vs edition svg): added CJK characters 15,
every one U+3000 (p1 ×3, p2–p6 ×2, p7 ×1, p8 ×1); no added CJK
letters. Visible CJK letters in text export: 0 (only the TO-FILL
brackets, as core). Added Latin strings 453 = German
explanation layer. Removed Latin strings adjudicated: all are
furniture (badge/footer/page line, LUCERNA DUTCH WEEKLY), gloss-line
rewraps with Dutch gloss heads retained, P1 figures / P5 step-4 /
P6 F1–F2 lines retained with German parentheticals, P7 golden/clinic
rewraps, and P8 answer notes re-set in German with Dutch keys
retained. No Dutch article, stem or key text lost.
- p8.py compare --total 150: CLEAN, core 150 noted, edition 150
noted, missing=[], extra_count=0, uncertain=[], keydiff=[137, 138]
— exactly the sanctioned translation keys. Stems 139/140 in German
with Dutch keys frozen verbatim and matching the stems; 150
model-text note in German (model recounted: 90 words).
- occlusion_audit.py (edition svg, --core core svg): selftest OK,
0 flags, NEW vs core 0.
- boxtitle_check.py: 25 titles, 239 body lines, 0 DEFECT, 0 OBSERVE.
- spill_sweep.py: 26 boxes, 0 SPILL, 69 OBSERVE (all adjudicated on
the cards as neighbouring-column/box-title text, no overflow).
- Registry (dump_reg.py run on scratch copies of edition and core,
never in the edition dir): TOTAL 150 both, numbering 1–150
continuous, levels A2 46 / B1 72 / B2 32, pages
10/18/18/18/18/18/12/38, page/level 150/150 vs core, keydiff
[137, 138, 150] — the sanctioned exceptions only (137/138 German
translation keys, 150 German open-task note).
- pdftotext print == web byte-identical, 53,429 B each (cmp clean);
both PDFs 8 pages, 1462.5×2025 pt. pdffonts: Newsreader /
UnifrakturMaguntia / Noto Serif+Sans CJK SC subsets, all embedded
with ToUnicode in both files (web subsets renamed Lucerna…);
CJK subsets carry only U+3000/brackets/symbols, German layer is
Latin/Newsreader — no CJK glyph forms in visible text.

## Content checks
- German explanation layer read in full in situ (band subs, kickers,
box titles, glosses, instructions, type labels, answer notes,
golden-sentence translations, ABSTRACT): native German throughout,
no residual Dutch/Chinese/English explanation. Furniture verified
against tables.py furniture de --target nl --week 2026-w53:
badge, footer, page line "Seite {n} von 8", gloss prefix HINWEIS　,
VOL.10 throughout (VOL.11 only as next-issue preview). P8 answer
separators print the retained Dutch "— PAGINA n —" as in core and
in the FINAL nl-en sibling; the answer header itself is German.
- Glossed Dutch words all occur in the article text on their page
(P1 jaarwisseling/vuurwerkverbod/sterretjes/Nieuwjaarsduik; P2
oliebol/poedersuiker/carbidschieten/melkbus/loterij; P3
oudejaarsconference/cabaretier/podium/eindstand/laatste uur — bare
forms printed for layout, articles in the article; P4
finale/titelverdediger/veldrijden/kwartfinale/uitverkocht; P5
Mol/saboteren/hint/voornemen/volhouden; P6
ontheffing/boete/bezuiniging/jaaroverzicht/kans; P7 sterretjes).
- All 150 answers rechecked against stems, articles and the P6
chart: matching 25–28 and 141–144, arithmetic 98−10=88 (45),
30+15=45 (87), last hour 9 songs (46), perfect/präteritum/modal/
inversion forms, waar/niet-waar set, dialogue 145–149 — all
correct. Contents page levels and cross-references (pagina 1–8)
correct; every exercise carries its level badge.
- Dates/weekdays verified TZ=Europe/Amsterdam date -d: 24 Dec Thu,
28 Dec Mon, 30 Dec Wed, 31 Dec Thu, 1 Jan Fri, 2 Jan Sat,
3 Jan Sun, 4 Jan Mon, 8 Jan Fri — Dutch text and German notes agree.
- TO-FILL: 8 printed markers (T1×2, T2×2, T3, T4, T5, T6), verbatim
from core, no results pre-written. Reader-letter example +
disclosure retained as core; VOL.11 promise stated.
- ABSTRACT.txt: German, single line, no ASCII double quotes, facts
only from this issue, names De Lucerna VOL.10, A2–B2, 150 Übungen.
- No internal semantics on the printed pages (no week/slug/process
labels; the text.md export preamble matches the nl-en sibling
pattern). Image captions match the pictures, archiefbeeld marked,
CC0/public-domain credits printed on every photo.

## Cards
8/8 viewed: no overflow, overlap, footer intrusion or clipped
descenders; P7 golden block and P8 answer block clean to the footer
rule. Photo/credit placement correct on P1–P8.

Verdict: FINAL — one full independent proofreading round, zero
findings. (TO-FILL T1–T6 fill and the post-fill re-proof remain
before any insert/publish, as recorded in the KIT.)
