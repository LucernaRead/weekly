# Independent proofread round 2 — 2026-w51-pt-zh-cn

Independent proofreader (round 2). Full re-read from scratch; builder
self-check (round 1, CLEAN) and the Q150 export fix were treated as
reference only — every gate below was re-run by me, and every conclusion
is my own.

Edition: Portuguese target × Chinese (Simplified) reader, VOL.8,
week 14–20 December 2026. Core: `core-pt` (independent proofread
round 3, FINAL — 0 issues).

## 1. SHA verification (four files, as briefed)

| File | Bytes | sha256 | Match |
|---|---|---|---|
| `2026-w51-pt-zh-cn.text.md` | 50,651 | `5a7b0b2388f9db372388562199710c8ecdc1409f7c0b8c11c0ad70327cbd97c3` | yes |
| `Lucerna-VOL8.pdf` (print) | 11,069,947 | `f9c83297cadc381e99205abe94951afb12d013bca4517598ec9a5aa720d32ea0` | yes |
| `Lucerna-VOL8.web.pdf` | 1,318,896 | `f95d841840837b3d920d9ad8beb9dfe79f6a3087cb649816b7d2befa67438c93` | yes |
| `ABSTRACT.txt` | 224 | `cb9a6558ba278d1860eb6fc63b338b7678c18f6f6a8c95631bf870ea532c6d83` | yes |

All four match the brief exactly (size + sha256). No stop condition hit.

## 2. Core reference used for the freeze baseline

- On-disk `core-pt/svg` SHAs match core KIT §4 exactly, all 8 pages,
  including p8 `aba91276bff825bb831611f54aad4929fd25d943b347f75c31d325ea6ffaa985`
  (the version restored by the coordinator 2026-12-08 23:38 UTC from
  three independent build-copies). No stale snapshot was used.
- `freeze.py baseline` on core-pt in my scratch: **8/8 byte-identical**;
  rebuilt core p8 = `aba91276…`, reproducing from core sources.
- All rebuilds were separate `freeze.py baseline` invocations (separate
  processes); no two editions' content modules were ever loaded in one
  process and no SVG was re-saved by hand.

## 3. Gates re-run (all by me, in my scratch)

Scratch:
`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-pt-zh-cn-r2-dec08/`

- **freeze baseline (edition)**: **8/8 SVGs byte-identical** — shipped
  SVGs reproduce from the edited sources.
  (`086d749e…`, `550a88d7…`, `f1320958…`, `168c3390…`, `51e155b7…`,
  `924a1b45…`, `f4d8882e…`, `1d16aafe…`)
- **freeze diff `--strict-cjk`** (rebuilt core vs shipped edition):
  per-page added CJK 228/173/216/174/174/109/270/1583 = **2,927 total**;
  removed strings 37/33/42/34/38/27/43/204 = 374; added Latin strings 304.
  `STRICT-CJK FAIL` is the expected trip on the intended Chinese
  explanation layer. **Adjudicated PASS** (my scripts
  `adjudicate_freeze_r2b.py`, `adjudicate_freeze_r2c.py`,
  `adjudicate-freeze-c19.log`):
  - all **412 added CJK strings** are whitespace-normalised substrings
    of map new-strings (the Chinese explanation layer);
  - all **374 removed strings** are fragments of map old-strings, full
    core P8 registry lines (`{n}. {key} — {note}`), or furniture
    renderings (`Página N de 8`, `— Página N —`,
    `Texto modelo abaixo (100 palavras)`). **No article text removed.**
  - all **304 added Latin strings** are re-wrap fragments of core
    strings (19 apparent exceptions are key-prefix + translated-note
    starts of edition P8 lines, each verified against the edition
    registry, e.g. `113. A — 12` → `113. A — 12月7日星期一…`);
  - **0 removed CJK content** (the core's counted CJK is only U+3000
    ideographic-space separators in furniture).
  - Note: my first diff invocation pointed at
    `freeze-baseline-core/svg`, which is an empty repoint dir (the
    rebuilt SVGs land in `build-copy/svg`); it returned void numbers
    (+231/−0) and I discarded it, re-ran with the correct dir, and
    reproduced the builder's numbers exactly.
- **p8.py compare** (rebuilt core p8 vs edition p8): **CLEAN**,
  150/150 noted both sides, `missing=[] extra_count=0 keydiff=[]`.
- **occlusion_audit.py** (real run, not selftest): selftest OK (all 6
  planted classes fired, clean controls silent); **0 flags**.
- **boxtitle_check.py**: 20 titles, 289 body lines, **0 DEFECT,
  0 OBSERVE, 0 marginal**.
- **spill_sweep.py**: 31 boxes, 82 candidates, **0 SPILL, 82 OBSERVE**.
  All 82 OBSERVE items adjudicated visually on the cards (below) —
  neighbouring boxes/headers, all inside their own boxes, no spill.
- **pdftotext print vs web**: **byte-identical** (48,553 B raw;
  106,011 B `-layout`). Both PDFs 8 pages, 1462.5 × 2025 pt.
- **P8 last line** (PyMuPDF span origins on the print PDF, not flow
  cursor): last answer baseline **y = 1912.94 pt = 2550.59 SVG px**
  (Q118 note, 2nd line); footer hline 2596 px → **45.4 px clear**.
  Zoom crop of the P8 bottom visually confirms the last line clear of
  the footer rule.
- **P8 min font**: **10.125 pt** (PyMuPDF, p.8); whole-document min
  font also 10.125 pt (same as core).
- **Q150 ✓ in the rendered P8**: print PDF text line 2621
  `150. ✓ 范文见下（100 词）`; SVG `p8-avaliacao.svg` carries the ✓
  (x=1479.1, y=2283.26); `content8.py:139` is
  `if e_["type"] == "写作":` → `f"{e_['n']}. ✓ {e_['note']}"`,
  matching the `:111` type `"写作"`. Zoom crop confirms ✓ in place.
- **Answers zone (text.md)**: 150 lines, numbering 1–150 continuous;
  exactly one ✓ form (Q150); the other 149 match
  `{n}. [LEVEL] TYPE — KEY (NOTE)`; types 完成句子 74 / 选择题 49 /
  词语配对 12 / 造句 7 / 判断正误 3 / 改写 4 / 写作 1. No
  `Texto modelo` / `modelo abaixo` anywhere in the Answers zone — the
  Q150 raw-key defect is fixed and has **no sibling**.
- **Model text**: 101 whitespace tokens, **100 words** excluding the
  standalone em dash, per the code's stated convention
  (`NWORDS = len([w for w in MODELO.split() if w != "—"])`); MODELO is
  byte-identical to the core's.
- **Three-way key check** (my own script `checks_r2.py`):
  (a) edition registry vs core registry 150/150, key diffs `[]`;
  (b) printed P8 keys parsed from the print PDF text 150/150,
  0 mismatches (Q150 parsed as ✓ by design);
  (c) first word of every key present in the edition text, 0 missing.
- **Gloss headwords**: every gloss word occurs in its page's article
  text (SOP §8.1), 0 missing.
- **D2 CJK↔Latin boundaries** (my own scan): 0 tight junctions inside
  any SVG `<text>` node. In the rendered PDF text, 79 CJK↔Latin
  adjacencies — **all legitimate full-width-punctuation boundaries**
  (`译注｜parcela`, `；a`, `（pretérito perfeito）`, `：compara`,
  `、Slayer`), i.e. the source strings as written, not eaten spaces.
  Checked sites: P7 A2/B2 teaching paragraphs, P1 + P2 gloss boxes,
  P8 keys — spaces preserved at every junction.
- **F1 furniture** (line-by-line, not trusting the map): masthead
  (`VOL. 8　第八期`, `每周一期　葡萄牙语正文　简体中文讲解`,
  `葡萄牙语周报　VOL.8　电影　13薪　跨年大奖`), footer
  (`A Lucerna 葡萄牙语周报 VOL.8 正文葡萄牙语 讲解简体中文`,
  `第{n}版／共{total}版`), gloss prefix (`译注｜`), separators
  (`— 第 {pg} 页 —`) are all Simplified Chinese. Leftover Portuguese
  furniture: `SEMANÁRIO` 0, `OITAVA EDIÇÃO` 0, `TODA SEMANA` 0,
  `EXPLICAÇÕES EM PORTUGUÊS` 0, `Nota — ` 0, `Leia a capa` 0,
  `As respostas estão` 0, `Texto modelo abaixo` 0. The 8 remaining
  `Página` occurrences are core article/attribution text
  (P1 `(Página 2)` cross-reference; P7 quote attributions
  `(Página 1)`–`(Página 7)`), correctly kept in Portuguese. No
  English leak: the only suspect word is `for` ×2, both the Portuguese
  verb in the P7 B2 paragraph (`ser → for; ter → tiver`).
- **Dates/weekdays** (`TZ='America/Sao_Paulo' date -d`, all checked):
  14 Mon, 15 Tue, 16 Wed, 17 Thu, 18 Fri, 19 Sat, 20 Sun, 21 Mon,
  25 Fri, 26 Sat, 31 Thu; 6 Sun, 7 Mon, 13 Sun, 5 Sat, 4 Fri, 3 Thu,
  2 Wed, 9 Wed (Multishow); 29 Nov Sun (1st Advent); 21 Nov Sat,
  2 Dec Wed, 5 Dec Sat, 6 Dec Sun; 1 Jan 2027 Fri, 24 Jan 2027 Sun,
  26 Jan 2027 Tue, 27 Jan 2027 Wed, 18 Jan 2027 Mon — all match the
  edition. 50.4% + 49.6% = 100%; the 10-state list is exactly ten
  states + DF.
- **TO-FILL**: exactly **1** — P3 `[TO-FILL: vencedores do Prêmio
  Multishow 2026, 9 de dezembro]`, verbatim from the core, no winners
  filled (ceremony Wed 9 Dec, after press time). Visible on the P3 card.
- **P7 golden sentences**: 8/8 verbatim from this issue's articles,
  page attributions 1/1/2/3/4/5/6/7 all correct.
- **W50 pt promises** (§9, 7 items): 4th Advent candle Sun 20 Dec
  purple (promises file says pink; the edition is correct); summer
  Mon 21 Dec 17h50; Enem reapplication Tue 15 + Wed 16; cinema Thu 17
  (Avengers Wed 16, Dune Thu 17); Encontro de Natal Sat 26 Dec Palco
  Rio Copacabana; Christmas Fri 25 Dec; reader letters — editor
  example + disclosure, promise carries to VOL.9. All honoured.
- **ABSTRACT.txt**: one line, Simplified Chinese, no ASCII double
  quotes; facts match the issue (two films, 13th salary 18 Dec, Mega
  da Virada > R$ 1 bi, 150 A2–B2 exercises, answers p.8).
- **Mojibake**: U+FFFD 0 in both PDF text layers and in text.md
  (the single `EF BF BD` byte run in each PDF binary sits inside
  embedded font/image data, not rendered text).
- **Internal labels**: no `SOP`/`XXX`/`TBD`/`KIT`/`Lorem`/`TODO` in any
  visible `<text>` node — all raw hits are inside base64 image data.
- **Counts**: 150 exercises; by page 10/18/18/18/18/18/12/38;
  A2 48 / B1 71 / B2 31 (registry tally, matches KIT).

## 4. Full read

Read the whole `text.md` (all 8 pages + 150 answers) and the rendered
print PDF text. Spot-verified answers against stems/articles/charts:
Q11/Q22/Q32/Q56–59/Q66/Q80–82/Q83–92/Q113–123/Q126–128/Q133–140
all correct; P8 re-test items agree with their P2–P7 originals
(Q121/Q122 vs P2 Q7/Q8; Q123 quina rule; Q130 Rafael/Unesp Mon 7).
No spelling, agreement, punctuation, truncation, or cross-reference
error found. No international politics; EN non-US rule N/A (pt target).

## 5. Eight cards viewed (p1–p8, full page)

- P1: masthead/kicker Chinese, headline, article, gloss box, numbers
  box, AGORA VOCÊ 1–6, day-by-day, directory, word box, photo +
  Chinese caption + credit, two-tempos, EM POUCAS PALAVRAS, quiz 7–10.
- P2: article, VOCÊ SABIA? / E VOCÊ? (Chinese), gloss box, day strip,
  exercises 11–28 with Chinese instructions.
- P3: article with TO-FILL in place, show photo + Chinese caption +
  CC0 credit, Advent box, E VOCÊ?, gloss box, exercises 29–46.
- P4: article, numbers box, E VOCÊ?, gloss box, day-by-day table +
  Nota, exercises 47–64.
- P5: article, waiting-plan + numbers boxes, E VOCÊ?, gloss box,
  library photo + Chinese caption + CC0 credit, exercises 65–82.
- P6: article, timeline + LER OS NÚMEROS boxes, gloss box, 50.4% /
  49.6% bar chart (bars correctly proportioned), numbers-say box,
  exercises 83–100.
- P7: A2/B1/B2 columns with Chinese paragraphs, exercises 101–112,
  ERROS COMUNS (4 items, corrections correct), A PALAVRA box,
  CARTAS DOS LEITORES (editor example + Chinese disclosure),
  Nast image + Chinese caption, 8 quotes, VOL.9 preview band.
  Spill OBSERVE items (A PALAVRA lines above the CARTAS box) visually
  confirmed inside their own box.
- P8: exercises 113–150, writing task + 100-word model text,
  Copacabana photo + Chinese caption, RESPOSTAS 1–150, `150. ✓`
  in place, last line clear of the footer (zoom-verified).

No overflow, overlap, truncation, orphan, wrong image, or footer
intrusion on any page.

## 6. Observations (not defects, no change made)

1. P7 B2 Chinese paragraph condenses the Portuguese
   `«quando», «se» e «quem»` to `«quando»«se»«quem»` (no enumeration
   commas). Readable as written; the condensed form is the map's own
   new-string, not a rendering defect. Left as-is (same as round-1
   observation 1).
2. P1 `AGORA VOCÊ Vamos praticar` keeps the Portuguese
   `Vamos praticar` beside the box title — core design, same as
   pt-en/pt-de (round-1 observation 2).
3. Print PDF is the raw CairoSVG render (11,069,947 B), not slimmed —
   carried as a coordinator decision item from the KIT, not a
   proofread defect.

## 7. Issues

None.

**Verdict: FINAL — 0 issues.**
