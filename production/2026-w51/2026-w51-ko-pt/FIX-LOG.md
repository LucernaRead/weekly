# FIX-LOG — W51 ko-pt fan-out (Portuguese readers)

Fixes made while building this fan-out from the round-3 FINAL core-ko.
Core content was never modified; only the Portuguese explanation layer and
the fan-out's own build artifacts changed. Keys, stems, facts and the model
text are untouched throughout. (This file replaces the core's FIX-LOG.md
carried over by the wholesale copy; the core's fix record lives in the core
KIT.)

## 1. Translation map (2026-12-08)

- Built from the ko-en map (232 entries — same old strings, counts and order)
  with Portuguese new-strings, + 16 extra entries (15 Korean instruction
  headers + the Q150 label) = **248 entries**, no duplicate old strings.
- Folded in from the ko-en fix scripts from the start: P3/P4 match-note heads
  use Korean left terms ('두번째 시그널', 영화 두 편, 동지, FC서울, 이동경,
  김태군, 승강 2차전); pre-shortened date labels and box-title tails
  ("Figuras", "Calendário", "Números"); space goes **before** 「中」.
- First `apply_map.py` run aborted on the first extra entry (Korean headers
  end with ASCII `.`, not `。`); fixed programmatically in `pt_extra.json`
  and re-ran clean. **Applied 248 entries to 7 files.**
- "이번 주의 틀" tail shortened to "A estrutura da semana" (391.4px vs 400.5px
  budget at 23pt bold; "A estrutura desta semana" measured 424.2px OVER).
- Q150 key translated (deviation from ko-en, which froze `(开放题，范文如下)`
  in Chinese): → "(pergunta aberta, ver o modelo abaixo)". Rationale: the
  en-pt reference translated its Q150 label (keydiff=[150] accepted); the key
  prints in the text.md Answers appendix, so Chinese there would be wrong for
  pt readers.
- Q137–139 direction flipped to KO→PT (keys are Portuguese model sentences);
  Q140 flipped to PT→KO (body in Portuguese, key stays Korean) — same as
  ko-en / W50 ko-pt precedent.
- Left untranslated per ko-family precedent: P8 answers separators
  `— 제{pg}면 —` and model prefix `예: `.

## 2. P8-keys overflow (build 1 → build 3)

- **Build 1:** TOTAL 150, correct distribution, but P8-keys FLOW OVERFLOW —
  ended col 3 y=2569 (bottom 2540), 6 overflow warnings.
- **Fix round 1** (`fix_keys.py`): shortened 9 answer notes (8 map entries;
  episode note covers Q5+Q114, word-order note covers Q82 + its P5/P6
  sibling — found only because the first fix run asserted counts): episode
  note → "Episódio 4 de «O Segundo Sinal» a 14 de dezembro."; vaccine →
  "Vacinação gratuita contra a gripe até 30 de abril de 2027."; 김태군 →
  "김태군 = 3 anos na KIA, 2,5 mil milhões de won c"; "Ordem: sujeito +
  objeto + verbo" → "sujeito + objeto + verbo"; "Ordem: sujeito + lugar +
  verbo" → "sujeito + lugar + verbo"; "Ordem: sujeito + tempo + verbo" →
  "sujeito + tempo + verbo"; ciberataque → "Ciberataque confirmado na
  madrugada de 6 de dezembro."; Óscar → "Lista curta do Óscar a 15 de
  dezembro, hora local." Each candidate verified 1-line via `wrap()` before
  writing; map.json kept in sync (map == sources invariant). A
  substring-counting bug was found and fixed mid-run (new string contained
  inside old string — count/replace the quoted form `"old"` instead).
- **Build 2:** still 2 overflow paras; end y still 2569. Diagnosis: `Flow._fit`
  checks `y + nlines*size*lh + gap` but the cursor advances by `size +
  nlines*size*lh + gap`, so the last para in the last column clamps to bottom
  2540 then draws to 2569; the reported end y is NOT a good metric when
  overflowing — count overflow messages instead.
- **Fix round 2** (extended `fix_keys.py`, 7 more entries): Blue Dragon →
  "Jeon Do-yeon venceu o Blue Dragon de melhor atriz." (Q32); playoff →
  "2.ª mão do playoff no Estádio da Taça do Mundo, Gwangju." (Q51); 승강
  2차전 → "승강 2차전 = 12 de dezembro, Estádio de Gwangju a" (Q64 — trailing
  " a" is the match letter from the core note, kept); Q140 note → "Ver P8,
  secção C, n.º 130."; inscrições → "Inscrições para o SBS Gayo Daejeon
  fecharam dia 2." (Q74); Q132 → "Ela faz o plano das férias de inverno na
  escola, 2.ª feira."; Love Is Blind → "«Love Is Blind» n.º 1 do YouTube na
  Coreia a 6 de dezembro." (Q76, 4.8px slack — deterministic wrap, accepted).
- **Build 3:** TOTAL 150, **zero FLOW OVERFLOW / HEAD TOO WIDE /
  BOX TITLE TOO WIDE**; P8-keys ends 2471 (69px margin). Total 17 wraps fixed
  of 26; the remaining 9 notes wrap cleanly inside their columns — verified
  visually on the P8 card.

## 3. Export stub (2026-12-08)

- First `export_text_fanout_pt.py` run failed with `NameError: PAPER` — the
  stub was missing `PAPER` ("#fbfaf6") and `GUT` (28); added both to the stub
  constants and re-ran clean. Output `2026-w51-ko-pt.text.md`: 56,717 B, 150
  exercises, registry keydiff vs core = [137, 138, 139, 150].

## 4. Render (2026-12-08)

- Driver 1 (pid 50709) exhausted 480 attempts 20:57–21:38Z without claiming
  the lock, exited cleanly; driver 2 (pid 107915) killed by a runtime restart
  ~22:03Z (had not claimed the lock); driver 3 (pid 1795) **claimed the lock
  22:20:21Z, render.py rc=0 22:25:00Z, webpdf.py rc=0 22:26:42Z, lock released
  cleanly 22:26:42Z**. Memory available ≥500 MB at every check (574 MB /
  1,257 MB / 1,117–1,142 MB). Lock holders seen queuing: ko-fr, zh-cn-fr,
  pt-de, ko-es, ko-zh-tw, ko-nl, ko-en, ko-it, ko-zh-cn, zh-cn-nl, ko-ru,
  pt-it, pt-ko, zh-cn-pt. One empty-lock-dir incident 21:04–21:05Z (dir
  existed, no owner.txt, pt-de pid dead) — left untouched; it resolved itself
  when ko-es claimed. **No other agent's lock was touched at any point.**

## 5. D2 check script (2026-12-08)

- First version of `d2_gap_check.py` was flawed (would false-positive on
  normal Korean compounds with no source space, e.g. "LG에너지솔루션").
  Rewrote in the en-pt style: hand-picked junction substrings, locate in PDF
  line chars, measure gap = after.x0 − before.x1 (pt ÷ 0.75 = SVG units),
  DEFECT if < 2.0 SVG units. Result: **CLEAN** (19 junctions, gaps 3.18–6.12;
  2 NOT FOUNDs explained — P7 "usa-se 「열리다」" is a line-wrap point; P2
  "독감이 빠르게" spaces render as advances, measured gaps 6.15/8.58).
- Three junction substrings were corrected during the check (my first
  guesses were wrong): Q133–135 notes keep "Ordem: " (only Q79/81/82 dropped
  it); Q136's note is "Use-se 「에」 para a hora da ação"; the P1 footer uses
  U+3000 spaces, so the Latin-Latin control uses "Página 1 de 8" instead.
