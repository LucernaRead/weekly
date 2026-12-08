# Proofread round 1 (INDEPENDENT) — W51 zh-tw-pt (VOL.8)

- Date: 2026-12-07 ~15:30–16:50 UTC. Proofreader: independent subagent
  (did NOT build this edition, did NOT do the builder's round 1).
- Method: verified all three artifact SHAs before starting; diffed every
  content source file core-vs-edition line by line (all 1,028 diff lines
  read); ran `freeze.py diff --strict-cjk` and `freeze.py baseline` on the
  edition; ran `p8.py extract` + `compare`, `occlusion_audit.py`,
  `checks.py`; compared print/web PDF extracted text byte-for-byte;
  read all 8 pages of extracted web text end-to-end; hand-verified the
  §A keys 113–118 and the model-essay character count from source;
  re-verified headline facts against fresh web sources; viewed all 8
  rendered cards (full page + full-resolution crops of the reported
  space-artifact spots).
- Scope files: this edition dir + `core-zh-tw/` (FINAL, independent
  round 3, 0 issues) + SOP at
  `goals/lucernaread-social-media-operations/hidden_files/w51/SOP-2026-w51.md`.
- Gate logs + crops for this round:
  `goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-zh-tw-pt-dec07/`
  (`freeze-diff.log/.json`, `freeze-baseline.log`, `p8-extract.log/.json`,
  `p8-compare.log/.json`, `occlusion.log/.json`,
  `occlusion-selftest.log`, `checks.log`, `print.txt`, `web.txt`,
  `diff-*.txt`, `junction*.py`, `view-p*.png`, `crop-p3-gloss.png`,
  `crop-p5-gloss3.png`, `crop-p5-feira-4x.png`).
- No commit, no push. Render lock never touched (no re-render done or
  needed for this round).

## §1 Products and SHA-256 (verified by me, before starting)

| Product | Bytes | SHA-256 |
|---|---|---|
| print `Lucerna-VOL8-zh-tw-pt.pdf` | 11,687,323 | `36386cf5982d10e2fc52eb6faf7e260c268acb4d59584dc28fd42650d9a1decf` |
| web `Lucerna-VOL8-zh-tw-pt-web.pdf` | 2,089,229 | `223d1a9a1c0c1c5da3827983431be8315ff0c8175226aa9043ff832198547f7c` |
| text `2026-w51-zh-tw-pt.text.md` | 56,769 | `b2083462df2a21bd9a5005b9c54b77a2b716757d1b7e11d6dfea0f4852e305f8` |

All three match the task brief exactly. Both PDFs 8 pages; per-page
minimum font (PyMuPDF, print = web): [12.0, 11.62, 11.62, 11.62, 11.62,
12.75, 11.62, 9.75] pt; 0 spans below 9.75 pt.

## §2 Target identity — core vs edition source diff (all lines read)

I diffed all 7 differing source files core-vs-edition and read every
changed line (1,028 diff lines: content12 204, content34 236,
content56 236, content7 146, content8 188, bslib4 10, render 8).
`svglib.py`, `run.py`, `checks.py` are byte-identical.

Every changed line falls into an explanation-layer category only:

- `f.gloss(...)` bodies → Portuguese (with quoted target words kept in
  Chinese: 《沙丘：第三部》, 流星雨, 50嵐, 健康幣, 工展會, 萊爾富 …).
- Exercise-note argument (4th arg of `f.ex` / `q.ex` / `e.ex`) → Portuguese.
  Stems (the `___` sentences), keys (3rd arg), levels, `instr` values
  except the label itself (`Fill in` → `Completar`) are unchanged.
- Section heads, box titles, band lines, badge, footers, page lines
  (`第N版／共8版` → `Página N de 8`), `Notes` → `Notas`, key-note
  header (`全部用繁體中文寫` → `Todas as notas em português`).
- P7 vocab-column definition paras and `a.expl` lines → Portuguese
  (the four taught words stay in Chinese). This is 詞表注釋, listed as
  explanation layer in SOP §3.
- Error-clinic notes, sentence-frame explanation (`wt`/`wcn`), 金句
  glosses (quotes verbatim Chinese), readers'-corner disclosure lines
  (`lcn`/`lt2`) → Portuguese. The editor's example letter body itself
  is unchanged (not in the diff).
- `f.box` practice-example first lines (`算一算：…` → `Calcula: …`)
  and the grey second lines of boxes → Portuguese.
- `你呢？ Over to you` box bodies (INK serif 22.5 pt) on P2/P3/P4/P5
  → Portuguese. This is the one change that looks like target text by
  styling. It is NOT counted a defect: it is the established,
  adjudicated fan-out convention for this family — W50 zh-tw-pt did
  exactly the same (same box, same treatment) and passed independent
  round-3 proofread as FINAL, with the freeze CJK additions explicitly
  adjudicated. The box is a reader prompt/instruction, not an article.

Unchanged (absent from the diff, verified): all articles, headlines,
exercise stems, keys, model text, captions, file-box/fact-box/weather-box
bodies (Chinese), TO-FILL lines, the P7 下期預告 body, the P8 F-section
stem `(開放題，範文如下)`.

`freeze.py diff --strict-cjk`: added CJK characters total 29, and every
one is 葡/萄/牙/語 — the word 葡萄牙語 in the footer/badge furniture
(`繁體中文正文　葡萄牙語講解`, once per page; P5 contributes 牙/語 only
because the other two chars fall on a shared element). No other CJK was
added. Removed CJK is exactly the core's Chinese explanation strings.
Added Latin strings (605) are all Portuguese explanation/furniture.
(The tool exits 1 on `--strict-cjk` for the 葡萄牙語 furniture alone;
that furniture is required by the badge rule and was adjudicated for
W50 — see above.)

## §3 Explanation layer — full read of the rendered text

Read all 8 pages of extracted web text end-to-end (1,338 lines):

- All glosses (`Notas｜`), key notes, instructions (`Completar`,
  `Relacionar`, `Calcula`, `Percebeste?`, `Lê o gráfico`, `Escrever`),
  box titles (`Ficha meteoros`, `Caixa de factos`, `E tu?`, `O tempo`,
  `Os jogos da semana`, `Retrospetiva`, `Os números`, `3 perguntas`,
  `Clínica de erros`, `Estrutura`, `Canto dos leitores`,
  `As frases da semana`, `Antevisão do próximo número`,
  `Teste e respostas`, `Verdadeiro ou falso`, `O grande quiz`,
  `Lê e responde`, `Dizê-lo no contexto`, `Respostas`), badge
  (`TEXTO EM CHINÊS TRADICIONAL　EXPLICAÇÕES EM PORTUGUÊS`), footers
  (`Página N de 8`) are in Portuguese.
- No Traditional Chinese residue in any gloss box, key note, or
  instruction other than quoted target words being explained
  (film titles, terms, names, and the answer keys themselves, e.g.
  `71. 周杰倫 — 周杰倫 lidera a tabela local.`).
- No Portuguese inside target content (articles, stems, model text,
  captions, file-box bodies all Chinese as in the core).
- No internal labels, codes, week numbers, or "cover" on reader-facing
  pages. Only VOL.8 and page furniture appear.
- Key-note wording varies between items for the same fact (ex. 19
  `O prazo para a LINE apagar contas é 31 de dezembro.` vs ex. 124
  `A LINE apaga as contas a 31 de dezembro às 23h59.`) — both correct,
  not an inconsistency.

## §4 Keys — all 150 verified

- `p8.py extract`: 150/150 noted. `p8.py compare` core-vs-edition:
  **CLEAN**, missing=[], extra_count=0, keydiff=[] — every printed key
  is byte-identical to the FINAL core's printed key.
- Hand re-derivation from stems + articles (sample the brief named):
  113. A 錯 (peak 22:00, not daytime) · 114. A 錯 (bag 249元, not 231元)
  · 115. B 錯 (IMAX went to 《沙丘》, not 《復聯5》) · 116. A 對
  (cold-air-mass definition) · 117. A 錯 (marathon Dec 20; Dec 19 is the
  breakfast run) · 118. B 對 (57 works). All correct.
- Ex. 71 key stays 周杰倫 (stem `年度回顧本地榜單，___稱霸。` unchanged;
  the 周杰倫/MrBeast ambiguity was adjudicated in core round 3, not a
  defect).
- Arithmetic re-checked: 23. 32−17=15 B · 24. 40+5=45 A · 42. 500−400=100 A
  · 77. 249+249=498 B · 78. 10×5=50 C. Match sets pair correctly:
  25–28 a/b/c/d, 43–46 a/b/c/d, 61–64 a/b/c/d, 79–82 a/b/c/d.
- Model essay ex. 150: counted from the source string in `content8.py`
  (`len(MODELO.replace(" ", ""))`) = **140 chars**; the printed
  `140 caracteres` is exact, and the printed model text matches the
  source string verbatim.
- `.text.md` contains the full P8 key list (1–150) and the model text;
  1 TO-FILL line, same as the PDF.

## §5 TO-FILL and F-MAIL

- Exactly **1 TO-FILL**, P2 weather box: title `O tempo　Weather（待補）`,
  Chinese body unchanged from the core
  (`12月14日到20日逐日氣溫，待中央氣象署一週預報公布後補上。`), grey
  line ends `TO-FILL após a previsão semanal da CWA.` No Dec 14–20
  temperature is stated anywhere in the issue. No invented temperatures.
- F-MAIL (P7 readers' corner): editor's example letter in Chinese,
  carried over unchanged; disclosure in Portuguese
  (`Aviso: o VOL.7 prometeu… A promessa passa para o VOL.9.`).
  No letter invented.
- Red line: no international politics anywhere in the issue.

## §6 Gates re-run by me (on the final artifacts)

- `freeze.py baseline` (edition build copy, scratch only): **8/8 SVGs
  byte-identical**, rc=0; shipped SVGs unchanged by the run.
- `freeze.py diff --strict-cjk`: see §2 — only 葡萄牙語 furniture added
  (adjudicated, same as W50).
- `p8.py extract`: 150/150; `compare`: CLEAN, keydiff=[].
- `occlusion_audit.py`: selftest OK (all 6 planted classes fired);
  **0 flags** on the edition SVGs.
- `checks.py`: **PASS** — 8 quotes exactly 2×, SIMP_ONLY_HITS [],
  chart dots P4 `[188.0, 483.88, 1075.62, 1371.5]`, P6
  `[188.0, 385.25, 582.5, 977.0, 1371.5]`, identical to the core.
- Print vs web PDF: `pdftotext -layout` output **byte-identical**
  (115,412 bytes each).
- Exercise totals match the KIT/registry: 150 total (A2 44 / B1 74 /
  B2 32).

## §7 Visual check — all 8 cards viewed

Viewed `cards/p1-front.png` … `p8-test.png` (full page, downscaled +
full-resolution crops where noted). No overflow, overlap, clipping,
footer intrusion, or missing credit on any page. Timeline dots align
with date labels on P4/P6. P8 keys end well above the footer.

- P3 space artifact (builder §7): **confirmed extraction artifact, not
  a defect.** On the rendered card the gloss reads
  `…de 11 a 26. 張杰 em Kai Tak a 20.` with clear spaces around 張杰
  (crop `crop-p3-gloss.png`). pdftotext drops those spaces; the card
  has them.
- Core round-3 observations carried over, not defects: P4 HBL paragraph
  flows across columns 2→3 leaving `到27日也在新竹。` atop column 3;
  P5 lucky-bag article splits `福袋一袋` / `袋249元` across columns;
  P1/P6 bylines end in a bare date fragment (`12月初`, `2026年12月`)
  — house byline style.
- One junction is NOT an extraction artifact — see §9 (the single issue).

## §8 Facts re-verified against fresh sources (2026-12-07)

- Weekdays via `date -d` (Asia/Taipei): Dec 14 Mon – Dec 20 Sun;
  Dec 21 Mon, Dec 24 Thu, Dec 30 Wed, Dec 31 Thu — all as printed.
- Geminids: peak Dec 14 ~22:00, ZHR up to 150, moonset ~21:33, best
  until 02:00 Dec 15, parent asteroid 3200 Phaethon, naked-eye visible
  — confirmed against Taipei Astronomical Museum via travel.taipei and
  CNA/Youth Daily (same facts as core round 3, re-checked fresh).
- Dune 3 Taiwan Dec 15 / Avengers Dec 16 / both US Dec 18; IMAX to
  Dune; Avengers first non-IMAX with INFINITY VISION; Villeneuve
  disappointed — confirmed against managertoday (2026-12-04) and
  Wikipedia. Dec 24 largest full moon since 2018 (P7 preview) also
  confirmed by the same Taipei source.
- All other facts were verified fresh by core round 3 earlier today and
  are byte-identical here (see §2); no fact in this edition differs
  from the core.

## §9 Issue — 1

### Issue 1 — Missing space between `feira` and `工展會` on the rendered P5 card

- **Location:** P5, column 2, `Notas｜` gloss for the Hong Kong anime /
  工展會 article, 5th line of the gloss:
  `…no Twin Towers de Kai Tak. A feira工展會 é de 12 de dezembro…`
  Source: `content56.py` line 30 (`f.gloss("…A feira 工展會 é de 12 de
  dezembro…")`); SVG `svg/p5-youth.svg`, line y=400.6
  (`Towers de Kai Tak. A feira ` at x=556.5, `工展會` at x=776.5);
  card `cards/p5-youth.png`, same line.
- **Evidence (on the rendered card, not on pdftotext):** dark-ink gap
  between `feira` and `工展會` measures **1 px** (last Latin ink x=776,
  first CJK ink x=778, threshold 128), while normal word spaces on the
  same line measure 5–7 px (`會`→`é` 6 px, `de`→`12` 5–6 px). The 4×
  crop (`scratch-proof-zh-tw-pt-dec07/crop-p5-feira-4x.png`) shows the
  `a` of `feira` touching the left edge of `工`, while `A feira` and
  `會 é` on the same line have clear spaces. The space character IS in
  the source string and its advance WAS allocated (PIL-measured width
  220.0 px for `Towers de Kai Tak. A feira ` = the 776.5 placement), but
  the rendered Latin runs wider than measured, so the space advance is
  entirely consumed and the words touch. This is the exact case the
  brief told me to flag only if genuinely missing on the card — it is.
- **Why it is isolated:** I measured 8 other Latin→CJK junctions in
  this edition the same way — P2 `As 健康幣` 6 px, P6 `de 七股` 7 px,
  P1 `com 《沙丘》` 17 px, P7 `aprende 漲價` 10 px, P3 `26. 張杰` 3 px /
  `張杰 em` 7 px — all read as spaces. Only this junction collapses.
  (Control: the core's own deliberate no-space junctions such as
  `IMAX廳` measure 2 px — this 1 px junction is tighter than even a
  deliberate no-space junction.)
- **Non-defect note:** the same phrase in the P8 key note
  (`74. 900 — A feira 工展會 tem mais de 900 bancas.`, 13 pt) measures
  2 px against a ~3 px expected space at that size — within tolerance,
  not flagged.
- **Fix:** re-flow the P5 anime gloss so `工展會` no longer sits
  mid-line immediately after `feira` — e.g. shorten the preceding
  clause so the line wraps with `工展會` at a line start, or widen the
  space at that junction — then re-render P5 (and the PDFs) and verify
  on the rendered card that the ink gap at that junction is ≥ 4 px.
  Per SOP §8, after the fix the edition needs a fresh full proofread
  round before it can be called FINAL.

## §10 Observations (not defects, no fix)

1. Builder round-1 §7 claim that "the spaces ARE present in the SVG
   and the rendered PNGs" is true for every junction I checked except
   Issue 1 above. The builder's check compared pdftotext against the
   SVG source; the P5 junction fails only at render time (metric drift),
   which only a card-level measurement catches.
2. `export_zhtw_textmd.py` bare-command KIT doc bug noted in core
   round 3 (needs 3 args) also applies to this edition's KIT — doc
   only, shipped `.text.md` is complete and correct.
3. The P8 key-note wording for ex. 19 vs ex. 124 differs (see §3) —
   both correct, not an inconsistency.

## Verdict

**Verdict: NOT FINAL — 1 issue.**

1. P5 gloss line `A feira工展會 é de 12 de dezembro…` — the space between `feira` and `工展會` is genuinely missing on the rendered card (1 px ink gap vs 5–7 px normal word spaces on the same line; glyphs touch at 4×). Source: `content56.py` line 30; SVG `p5-youth.svg` y=400.6. Fix: re-flow that gloss so the junction gets a real space, re-render, verify ≥ 4 px gap on the card, then run a fresh full proofread round.
