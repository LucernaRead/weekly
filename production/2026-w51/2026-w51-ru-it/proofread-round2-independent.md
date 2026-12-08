# Independent Proofread — Round 2 — 2026-w51-ru-it

- **Edition:** 2026-w51-ru-it (Russian target text, Italian reader explanations), Lucerna Weekly VOL.8
- **Proofreader:** independent (fresh agent, skeptical view) — round 2, after the palladium cascade fix. This is NOT the builder's self-proofread and NOT a re-read of round 1's conclusions: every gate below was re-run and every check re-measured by me.
- **Date:** 2026-12-07
- **Scope:** SOP §8 full round on the RENDERED product — cards (all 8 viewed), print + web PDFs, text export — not just sources
- **Core compared against:** `production/2026-w51/core-ru/` (FINAL round 4, 0 issues)
- **Reference:** `production/2026-w50/2026-w50-ru-it/` (same pair, W50 precedent)
- **Scratch:** `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-ru-it-r2-dec07/`
- **Prior rounds:** builder self-proofread `proofread-round1.md` (FINAL — 0 issues); independent round 1 `proofread-round1-independent.md` (FINAL — 0 issues, palladium date excluded as known-pending cascade). The cascade has now landed; this round verifies the fix fresh and re-does the full round.

## 1. Products verified (SHAs measured independently)

| Product | Size | SHA-256 | Matches FIX-LOG / KIT claim |
|---|---|---|---|
| Print `Lucerna-VOL8-ru-it.pdf` | 16,996,956 B | `04c0414011f014e869d1ad4b0e1b06e0950dd1653766ff31461187ac661bd6a9` | ✓ |
| Web `Lucerna-VOL8-ru-it-web.pdf` | 2,465,528 B | `3fab36f0fbdb1461c8e2bda09b3c5dd5a5afc35969d45056d821b4872c05e586` | ✓ |
| Text `2026-w51-ru-it.text.md` | 66,144 B | `d55c021735513f22d00056ceef4c7bbb25fc93de95e290ced2702909a8a06f68` | ✓ |
| `ABSTRACT.txt` | 398 B | `9534649ccbe765fd4b831584ce69b7eb7fb70cbb6b53f89efdef3b36dec7625c` | ✓ |

`ABSTRACT.txt`: Italian, single line, practice framing, real topics + A2–B2 + 150 esercizi, no ASCII double quotes. ✓

## 2. Palladium date cascade — verified FRESH (the point of this round)

**Fresh source check (my own, 2026-12-07, not relying on round 1 or the cascade agent):**

- Nature Communications article page (preview-www.nature.com/articles/s41467-026-77431-1): **"Published: 11 September 2026"**, DOI 10.1038/s41467-026-77431-1, Gurevich et al., "Automatic recognition of Pd ions in high-resolution mass spectra…". Confirmed.
- **2 December 2026 is the Skoltech news date:** techandbusiness.org story dated "Wednesday, December 2, 2026"; soz6.com "Published: 2026-12-02T19:00:04+04:00" (Skoltech + Zelinsky Institute announcement). Confirmed.
- Other paper facts in the paragraph check out: 10 nanomoles/litre detection, ~8× faster, graph + neural-network two-stage method, Skoltech + Zelinsky Institute authors.

**Fix verified in this edition (all counts mine):**

- NEW sentence «О работе сообщили 2 декабря: она вышла в журнале Nature Communications 11 сентября.» — present 1× in `content56.py:130`, 1× in `2026-w51-ru-it.text.md:469`, 1× in each PDF (fragment greps «О работе сообщили» 1×, «Communications 11 сентября» 1× per PDF). Byte-identical to core-ru `content56.py:130` (diffed the two lines directly — identical).
- OLD sentence «Работа вышла 2 декабря…» — **0×** in all `.py` sources, 0× in `.text.md`, 0× in both PDFs.
- The other two "2 декабря" are correct and untouched: `content34.py:18` (Nutcracker dates, "19–22 декабря") and `content34.py:119` (Kornev's 50 m butterfly gold, "2 декабря — 50 метров баттерфляем (21,31 секунды, рекорд чемпионатов)"). Both present, unchanged.
- Note: `proofread-round1-independent.md:124` and `FIX-LOG.md` still contain the old sentence as **historical record text** (round-1 §11 quote; FIX-LOG FIX2 OLD line) — that is documentation, not edition content. Not flagged, per task instruction.
- No exercise key/stem depends on the journal date: re-checked — `content7.py`/`content8.py` "декабря" hits are all 14–20 Dec dates; the only palladium exercise refs are the date-free headline «Нейросеть нашла палладий». No key changes needed, none made.

## 3. Gates re-run independently (all in scratch dir; read-only runs in edition dir where noted)

| Gate | Result |
|---|---|
| `run.py` in scratch build copy | rc=0, **TOTAL 150**; levels A2 41 / B1 84 / B2 25; by page 10/18/18/18/18/18/12/38; by type Completamento 54 / Scelta multipla 55 / Abbinamento 20 / Costruzione 12 / Riscrittura 4 / Parafrasi 4 / Tema 1; model essay 86 words; **0 FLOW OVERFLOW / 0 HEAD TOO WIDE**. All 8 SVG hashes from the scratch run MATCH the edition dir SVGs. p6 hash `9a3a4d93ed1f71e9…` matches FIX-LOG. |
| `freeze.py baseline` (edition sources, scratch) | **8/8 SVGs byte-identical**; shipped SVGs unchanged by the run. |
| `freeze.py diff` core vs edition, adjudicated by me | **PASS.** Added CJK 51, all U+3000 separators. Added Latin **382** — equals the KIT's 382 (see §9.3: this resolves round 1's 383 observation). **0 long-Cyrillic strings removed, 0 added** (my own adjudication pass over the full diff JSON: every removed string is an explanation-layer fragment or wrap-split piece; no article text removed). |
| `p8.py extract --total 150` | **150/150 noted** |
| `p8.py compare --total 150` | **CLEAN**, missing=[] extra_count=0 uncertain=[] keydiff=[] |
| `occlusion_audit.py` | **0 flags**; selftest OK (all 6 classes fired on planted flags, clean controls silent). Core 0, NEW vs core 0. |
| `checks.py` (edition dir, read-only) | **PASS** — 8 golden phrases 2× each, topstrip 1, footer 8, TO-FILL 10, pagelines 1–8, no forbidden strings |
| `gates.py` (edition dir) | **17/17 PASS**, rc=0, FAILURES: none |
| `check_core.py .` (edition dir) | rc=0 — **GOLDEN 8, golden BAD 0**, gloss fails 0, P8 svg text chars 9140, orphan line-starts [], same-baseline collisions 0 |
| `boxtitle_check.py` (edition + core) | 1 DEFECT + 1 OBSERVE in edition; core itself 2 DEFECT at the same two places with the same values — see §5 |
| `spill_sweep.py` | **0 SPILL, 203 OBSERVE** (35 boxes, 203 candidates) |
| `dump_cjk.py` | 76 lines, only U+3000 separators, no other CJK |
| `pdftotext` print vs web | **byte-identical** (plain 59,175 B each; `-layout` 113,387 B each) |
| `svglib.py` | byte-identical to core (`cmp` clean) — no D2/D3 port |

## 4. P8 last baseline — measured independently on the rendered card

My own SVG parse (footer texts at y=2624 excluded — they are exempt by design) + pixel probe on the re-rendered card:

- **Edition LAST KEY BASELINE y = 2547.28** (`119. A — 11 gennaio`, col 3, x=989.0); clearance to footer hline 2596 = **48.72 px**; inside the 2560 guide. Pixel probe: lowest dark-ink row in keys area **2549** — consistent with baseline + descender. NOT the flow cursor 2275.34.
- **Core (comparison):** last key baseline 2546.33; same pattern, ~1 px apart.
- Re-rendered P8 card in scratch is byte-identical to the shipped card (see §7).

✓ Passes the guide; matches the builder's 2547.28 exactly.

## 5. Inherited boxtitle overflow — observed, NOT flagged (re-measured by me)

- **P5 title** `«ПРОСТОКВАШИНО»: КТО ЕСТЬ КТО`: ink ends +40.3 px past its cream box edge; **P1** `2026 `: +16.7 px.
- My own direct measurement of both SVGs (svglib `text_w`, per-run): edition and core are **byte-identical geometry** — КТО#1 x=1735.0 right=1783.6, КТО#2 x=1853.3 right=1901.9, y=738.5, size 24.0, in both files. The `boxtitle_check.py` label "regression vs core (core -78.0px)" is the tool's first-КТО mismatch (it matched the FIRST КТО at -78.0 while the flagged element is the SECOND КТО at +40.3) — confirmed by my measurement, same as round 1 found.
- Core run in the same invocation: 2 DEFECT, P1 +16.7px / P5 +40.3px — same shape, nothing else.
- **P5 title is 24 pt** in `content56.py:51` — no shrink was made. ✓
- W50 precedent (`2026-w50-ru-it/proofread-round2.md:60`): boxtitle 0 DEFECT + 1 OBSERVE in W50, P1 +16.7px inherited from core, observed not fixed. Same handling here; the extra P5 flag in W51 comes from the W51 core itself, which carries it identically.

## 6. D2 watch — spot re-verified on the rendered cards

I viewed full-resolution crops of the known marginal spots (the builder's/round-1's 17 zero-gap hits + the 2 px marginal):

- P2 band title `ЖИЗНЬ　VITA`, P6 band title `БОЛЬШОЙ РАЗБОР　IN PROFONDITÀ`, P7 next-week band `СЛЕДУЮЩАЯ НЕДЕЛЯ (VOL.9)　LA PROSSIMA SETTIMANA (VOL.9)` — all show **clear visible gaps**; the zero-gap readings are dark-band probe artifacts (light text on dark green).
- P8 y=874.9 `В университет · В. В Большой` (ex. 130) — clear visible gap around the `·` separator.
- No D2/D3 port needed; `svglib.py` byte-identical to core. ✓

## 7. Cards viewed — all 8 (re-rendered in scratch, byte-identical to shipped)

`render.py` re-ran in the scratch copy only (rc=0); all 8 re-rendered PNGs are **byte-identical to the shipped cards**, and the scratch print PDF is 16,996,956 B — exactly the shipped size. I viewed the re-rendered cards:

- **P1:** clean — masthead, headline 42 chars, lead article, `СЕЙЧАС ВЫ ORA TOCCA A TE`, `О ЧЁМ ПИШУТ I MEDIA`, `В ЭТОМ НОМЕРЕ SOMMARIO`, `СЛОВО НЕДЕЛИ LA PAROLA`, `КОРОТКО IN BREVE`, `БЛИЦ-ВИКТОРИНА QUIZ LAMPO`, weather TO-FILL box, Red Square photo + caption + credit, footer `Pagina 1 di 8`. "Стр. 8 Тест и все ответы все" — trailing «все» is the level label, inherited from core (same W50 precedent, `content12.py:93` pattern).
- **P2:** clean — word card `cartolina gratuita in piazza Manezhnaya` fits on ONE line inside its box (FIX1 holds). Gloss boxes with `Nota — ` prefix, `А ВЫ? E TU?`, rink photo + caption + credit, exercises 11–28.
- **P3:** clean — gloss boxes, `ГЛАВНОЕ — КОРОТКО`, `КАК ПРОВЕСТИ ВЕЧЕР`, exercises 29–46. Nutcracker dates line intact (incl. "19–22 декабря").
- **P4:** clean — First Channel Cup table (`Coppa del Primo Canale: 9–13 dicembre`) and KHL table (`KHL: 15–17 dicembre`) with TO-FILL markers, `КОРНЕВ: ТРИ ЗОЛОТА` / `ОВЕЧКИН: ЦИФРЫ` side boxes, exercises 47–64. Kornev "2 декабря — 50 метров баттерфляем" intact.
- **P5:** clean except the inherited КТО title overhang (§5) — gloss boxes, `КИНО 17 ДЕКАБРЯ`, `«ПРОСТОКВАШИНО»: КТО ЕСТЬ КТО`, `ИГРЫ И «АЛИСА»`, exercises 65–82.
- **P6:** clean — **new palladium sentence intact and clean** («О работе сообщили 2 декабря: она вышла в журнале Nature Communications 11 сентября.»), calendar strip 14–20 with weekdays пн вт ср чт пт сб вс correct, chart bars 34/27/21/18% (sum 100), practice-data disclosure in Italian, `ЗА И ПРОТИВ PRO E CONTRO`, exercises 83–100. No overflow/overlap from the longer sentence (reflow verified: only p6 SVG differs from the pre-fix build).
- **P7:** clean — three levels A2/B1/B2, `ОШИБКИ ERRORI` with Italian notes, `СЛОВО LA PAROLA`, `ПИСЬМА ЧИТАТЕЛЕЙ` with editor's examples + Italian disclosure, Pushkin portrait (Kiprensky 1827) + caption + credit, `ФРАЗЫ НЕДЕЛИ FRASI DELLA SETTIMANA (CITATE ALLA LETTERA)` 8/8 quotes with page tags, next-week band.
- **P8:** clean — test 113–150, Masha reading, model essay, `ОТВЕТЫ – RISPOSTE – IN ORDINE DI PAGINA; CERCA IL NUMERO DELL'ESERCIZIO` with right note, answers in 4 columns, page separators `— СТРАНИЦА 1 —` … `— СТРАНИЦА 8 —`, footer `Pagina 8 di 8`. Keys end well above the footer (§4).

## 8. Confirmation items (all verified fresh)

- **TO-FILL ×10 verbatim from core, all future tense, unfilled:** count 10 in this edition; the set is identical to the core's set (compared sorted, exact match). Per-file: content12 2, content34 7, content56 1, content7 0, content8 0.
- **150 keys, all verified mechanically + by full read:** body keys 1–150 vs the answers section — 149 parseable keys match exactly (137–139 Parafrasi sentences verified character-for-character against the answers lines, which append only the Italian note); ex. 150 is the open Tema, whose key correctly points to the 86-word model essay (word count re-counted: 86). Numbering continuous 1–150. Ex. 71 key `трилогия` unchanged. ✓
- **Weekdays re-checked with `date -d` (Europe/Moscow):** 14 Dec Mon, 15 Dec Tue, 16 Dec Wed, 17 Dec Thu, 18 Dec Fri, 19 Dec Sat, 20 Dec Sun, 30 Dec Wed, 11 Jan 2027 Mon, 10 Dec Thu, 11 Dec Fri, 12 Dec Sat, 13 Dec Sun, 2 Dec Wed, 3 Dec Thu, 4 Dec Fri, 5 Dec Sat, 1 Dec Tue — every printed label matches, including P4 tables (Чт 10.12, Пт 11.12, Сб 12.12, Вс 13.12, Вт 15.12, Ср 16.12, Чт 17.12), `lunedì 14 dicembre` (ex. 113), "18 декабря, в пятницу", "среда, 30 декабря", "понедельник, 11 января 2027 года", Masha reading weekdays.
- **F-MAIL:** editor's examples + Italian disclosure carried over, no reader letter invented. ✓
- **Italian footer + `Pagina N di 8` on all 8 pages:** confirmed via checks.py PASS and gates.py 17/17. ✓
- **Model essay byte-identical to core, 86 words** (re-counted from the text). ✓
- **P2 weather box verbatim:** `[TO-FILL: прогноз погоды в Москве на 14–20 декабря — проверить перед печатью.]` identical in both text.md files. ✓
- **Full text read:** all 880 lines of `2026-w51-ru-it.text.md` read fresh; all 150 keys consistent with stems/articles; Italian notes correct (grammar notes, dates in Italian, proper names kept Russian); no Russian/Italian spelling errors spotted.
- **Fact spot-checks (fresh, this round):** palladium paper (§2); Dune Russian Dec-17 date (see §9.1); Ovechkin/Kornev/figure-skating/genomes/cinema facts were freshly checked by independent round 1 on the same day (2026-12-07) and the target text is unchanged since except the palladium sentence — I did not re-run that whole battery, and I am not claiming it as my own fresh check.

## 9. Observations (NOT issues — no fix required for FINAL)

1. **Dune Russian Dec-17 date remains contested (carried from round 1, updated sourcing):** tvmag.ru (Dec 2) and brodv.ru (Dec 2) still list Russia Dec 17, and kinoafisha.info lists 17 December 2026 for Dune Messiah in Russia. BUT newer reports (Dec 4–5: MK Novosibirsk, Sport-Express, archynewsy) quote the cinema-owners association (Voronkov) saying no major foreign releases are planned in Russia in December/January, aiming March–April 2027, and that Dec-17/Jan-14 dates are unofficial/parallel screenings (some cinemas opened ticket sales, then refunded). The paper's claim matches the Dec-2 listings that were current at press time; the evidence is genuinely split between listings and the association's statement, and the target text is inherited core content (core FINAL). Observation only, not a verdict issue — same adjudication as round 1.
2. **KIT bookkeeping is stale on one line:** `WEEKLY-KIT.md` "Proofread record" still says "Independent proofread: pending (this edition is ready for it)" — round 1 independent has since landed (FINAL). KIT prose, not edition content; the builder updates it at finalization. Not a defect.
3. **Round 1's Latin-count observation is resolved:** my fresh freeze diff counts **382** added Latin strings, exactly the KIT's 382 (round 1 counted 383 pre-cascade; the cascade's p6 rewrap accounts for the 1-string difference). Not a defect.
4. **Ex. 110 key "загадал"** (masculine past, speaker gender unspecified): masculine is the generic default. Not an issue (same as round 1).
5. **Ploshchad Iskusstv compression (text.md:204):** "Открыли фестиваль Денис Мацуев и Третья симфония Рахманинова" — Matsuev played Schumann's piano concerto while the orchestra played Rachmaninoff's Third Symphony. Fair compression, not an error; ex. 32 key B (Мацуев) correct (same as round 1).

## Issues

None. All gates pass; the palladium cascade fix is verified fresh against the Nature article and the Skoltech news date, with zero residue of the old sentence in sources, text export, or either PDF; all 8 cards viewed clean; all 150 keys verified; inherited geometry observed, not flagged.

**Verdict: FINAL — 0 issues.**
