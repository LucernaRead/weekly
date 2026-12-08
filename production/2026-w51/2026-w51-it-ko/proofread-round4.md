# Round-4 Independent Proofread — 2026-w51-it-ko (Italian × Korean)

- **Edition:** `2026-w51-it-ko` — Italian target, Korean native (VOL.8, 14–20 December 2026)
- **Date:** 2026-12-07
- **Proofreader:** independent (did not build or fix this edition)
- **Scope:** full round-4 proofread per SOP §8 — verify the round-2 fix (P8 keys 105–110) on the rendered product, re-run every gate, fresh fact check against core-it, all 8 cards viewed.
- **Scratch:** `goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-it-ko-r4-dec07/` (gate logs, pdftotext exports, zooms, print renders). No re-render done, no render lock touched. Nothing committed or pushed; no edition sources edited.

## 1. SHAs / sizes — all four match the build-2 claim

| File | SHA-256 | Size | Claim |
|---|---|---|---|
| Print PDF `Lucerna-VOL8-it-ko.pdf` | `5715330cb5c92454743b8587349e0de3735f169f0254522cbd3b7619212ee59d` | 385,075 B | match |
| Web PDF `Lucerna-VOL8-it-ko.web.pdf` | `9436b81805952cf97561679730166233ab08be300a5c901994ee5f10ba0aa5aa` | 1,318,166 B | match |
| Text `2026-w51-it-ko.text.md` | `8d6df3f0bf601ede106e5f35cc9de4374add668ca8eae1e5536482a3dc9191fe` | 47,959 B | match |
| `ABSTRACT.txt` | `2fed491d22fb28953ef8a59aae3b87e16e32c10f4dff77e981ccbd8304beca20` | 373 B | match, unchanged |

SVG SHAs all match KIT §8, including p8 `af5e9b9d202a9f667f4eaa9e989637aab962a280b89b63dbbda236309bc72b6c`; p1–p7 byte-identical to the build-1 hashes recorded in the KIT (only p8 changed).

## 2. The fix — verified verbatim in every layer

`content7.py` lines 36, 38, 40, 52, 54 carry 접속법/조건법; 0 `subjunctive`/`conditional` in all `.py`, all 8 SVGs, the `.text.md`, `ABSTRACT.txt`, and both PDFs' text layers (grep, exit 1 = no match).

| Key | Rendered (SVG `<text>`, joined in x order; card 2× zoom; `.text.md` ll. 1235–1245; both PDF text layers) |
|---|---|
| 105 | `porti — è bello che + 접속법: porti` (SVG y=2306.20) |
| 106 | `vinca — pensare che + 접속법: vinca` (SVG y=2334.52) |
| 107 | `sia — spero che + 접속법: sia` (SVG y=2362.84) |
| 109 | `cambierebbero — se + 접속법 → 조건법` (SVG y=2419.48) |
| 110 | `leggeremmo — se + 접속법 → 조건법: leggeremmo` (SVG y=2447.80) |

Neighbours 104, 108, 111, 112 unchanged and clean at 2× zoom (108 and 112 already used 접속법/조건법 correctly). Italian `congiuntivo`/`condizionale` untouched where the Italian layer uses them (keys 93–96, 111, P7 B1/B2 notes). P8 SVG counts: 접속법 ×7, 조건법 ×3 (5 fixed keys + notes 108/112) — consistent.

## 3. Cards — all 8 viewed, no defects

P1–P8 viewed at full size; P8 keys 105–112 at 2× zoom (scratch `p8-keys105-112-zoom.png`). No overflow, overlap, clipped text, orphans, wrong images, or tofu. Pairing badge visible (P1 masthead `OGNI SETTIMANA IN ITALIANO 매주 이탈리아어로`; every footer `La Lucerna 이탈리아어 주간지 VOL.8 텍스트는 이탈리아어 해설은 한국어`).

- **P8 last baseline (measured, not flow cursor):** key 150 at SVG `<text y>` = **2483.66**; PDF span origin 1862.746 pt × 2700/2025 = 2483.66, identical in both PDFs. Max non-footer text baseline 2536.40 (PDF origin 1902.301 pt); separator `— 제 8 면 —` at 2533.76; footer baseline 2624; guide 2560. PASS.
- **P8 min answer font: 9.75 pt** (PyMuPDF p. 8 span sizes, both PDFs; SVG min font-size 13.0 px × 0.75 = 9.75 pt).
- **Slim print PDF images:** all 7 embedded images at exactly 1.00× the A4×150 PPI requirement (measured placed size vs embedded px). Side-by-side 150 dpi renders vs core-it print PDF (dune p1, Vermeer p8): clean, no blocking/banding/artifacts; only the expected mild softening of fine detail from the A4×150/q80 downscale (e.g. dune track-marks fainter), invisible at normal A4 viewing distance. Print text renders crisp; font dedup did not damage glyphs.

## 4. Fresh fact check vs core-it

- **Weekday/date pairings — all verified with `date -d` (Europe/Rome):** 1 Dec Tue, 3 Dec Thu, 5 Dec Sat, 6 Dec Sun, 7 Dec Mon, 11 Dec Fri, 13 Dec Sun, 14 Dec Mon, 15 Dec Tue, 16 Dec Wed, 17 Dec Thu, 18 Dec Fri, 19 Dec Sat, 20 Dec Sun, 25 Dec Fri, 7 Jan 2027 Thu, 16 Feb 2027 Tue, 20 Feb 2027 Sat. Every Italian pairing in the edition matches; every Korean restatement matches (e.g. 12월 16일 수요일, 12월 18일 금요일, 12월 13일 일요일, 12월 3일 목요일).
- **Apparent mismatches are the planted ERRORI TIPICI errors, not defects:** `«Il Dunesday è martedì 16 dicembre.»` (P7 box + ex. 137) and `«Lo sciopero è venerdì 19 dicembre.»` (P7 box + ex. 139) are the deliberate wrong sentences, corrected by the exercises and their keys (137: `Mercoledì — 2026년 12월 16일은 수요일이지 화요일이 아니에요`; 139: `18 dicembre — 파업은 12월 18일 금요일이지 19일이 아니에요`). Both inherited verbatim from core-it.
- **Numbers:** all key figures present and correct in article + stems + keys — €17.8bn +8.4%, 9.2bn, 216 euro/persona, 74 euro cenoni, panettone 5.49–13.99, +26% heating, 57.4bn tredicesima, Sanremo 23 Big / 6 Giovani / 77ª ed. / 16–20 Feb 2027, Serie A Lazio 36 / Roma 33 / Inter 33 / Milan 33 / Como 29 / Frosinone 24 / Juventus 24, X Factor 27 anni / 7,500 spettatori / 3 Dec, Ballando 100 punti bonus / 5 Dec semifinal, manovra ~26bn / 157 articoli / 6,558 emendamenti / ~700 segnalati / Irpef 33% to €55,000 / health fund €146.3bn +€3.4bn, Moretti 144,028 presenze / €1,061,425 vs Ficarra e Picone 142,325 / €1,062,022. Small count diffs vs core are explained, not errors: keys 16/17 notes use the short grammar form (`spendere: noi → spendiamo`, `il panettone → costa`) with the numbers preserved in the article and stems; Korean lines write `3.4%` with a decimal point where Italian writes `3,4%`.
- **Model text (H, ex. 150):** 87 words, counted from the export — matches the claim; full text present in the P8 SVG and card.
- **Korean layer:** no English leaks. Function-word and grammar-term sweeps of Korean lines return only Italian words (`in`, `a`, answer letters A–D, quoted Italian terms) and the Italian noun `film` (`Il film di Moretti…`, standard Italian). Explanations fully in Korean.

## 5. Gates re-run by this proofreader (`tools/venv/bin/python`)

- `run.py`: **TOTAL 150**, 0 overflows (A2 46 / B1 71 / B2 33; pages 10/18/18/18/18/18/12/38; types 문장을 완성하세요 62 / 객관식 61 / 단어 짝짓기 12 / 문장 만들기 7 / 참 거짓 판단 3 / 오류 찾기 4 / 쓰기 1).
- `checks.py`: **PASS** (FOOTER 8, TO-FILL 8, FORBIDDEN 2026-w51/W51/TODO/cover all 0, PAGELINE 1 each).
- `freeze.py baseline`: **8/8 byte-identical** (p8 now `af5e9b9d…`); core SVGs unchanged by the run.
- `p8.py extract`: **150/150**. `p8.py compare` vs core-it P8: **CLEAN, keydiff=[]**.
- `occlusion_audit.py`: **0 flags** (selftest OK, flag_count 0).
- `boxtitle_check.py`: **0 DEFECT, 0 OBSERVE** (32 titles, 336 body lines).
- `spill_sweep.py`: **0 SPILL** (29 boxes, 135 OBSERVE).
- Print vs web text: `pdftotext` plain **byte-identical** (48,790 B) and `-layout` **byte-identical** (103,672 B).

## 6. Reader-facing hygiene

- **150 exercises:** 150 numbered answer keys 1–150 in RISPOSTE, unique, none missing, no duplicates. Matching groups 25–28, 52–55, 141–144 present as group stems with the four items each; answer mappings verified correct (25 b / 26 d / 27 a / 28 c; 52 b / 53 a / 54 d / 55 c; 141 b / 142 d / 143 c / 144 a).
- **ABSTRACT.txt:** one line, Korean, practice framing, no masthead name, no ASCII double quotes (373 B).
- **Title / H1:** the `.text.md` H1 `# La Lucerna · VOL.8 — 14–20 dicembre 2026` carries the masthead name — established export format, byte-identical in shape to the it-en sibling (`# La Lucerna · VOL.8 — 14–20 dicembre 2026` + `Edition \`2026-w51-it-en\`…` header line); adjudicated as not a defect in rounds 2–3, not re-litigated here. No week numbers, language codes, TODO, or `cover` in any rendered page text (checks.py FORBIDDEN all 0; the 14 `W51` hits in raw SVG bytes are random substrings inside base64 image data, not text).
- **TO-FILL:** 8 markers, 5 items, unchanged from core — awaiting the fill round, no results invented. Noted, not an issue.

## Issues

None. Zero issues found.

**Verdict: FINAL — 0 issues.**
