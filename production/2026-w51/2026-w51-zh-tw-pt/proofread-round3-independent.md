# Proofread round 3 (INDEPENDENT) — W51 zh-tw-pt (VOL.8)

- Date: 2026-12-07 ~17:50–21:30 UTC. Proofreader: independent subagent
  (did NOT build this edition, did NOT apply the D2 or D3 fix).
- Method: verified all three artifact SHAs before starting; verified the
  D3 fix in `svglib.py` by diff against the fix agent's pre-fix copy and
  by an independent ink-gap measurement on the rendered P8 card at 4×
  (the three fixed junctions, the marginal key 79, the P5 gloss), plus a
  full re-scan of all 484 spaced junctions; diffed all 8 SVGs against
  the pre-D3 copies; re-ran every gate myself (edition re-run in a
  scratch copy with the venv python, core freeze baseline, freeze diff
  --strict-cjk, p8 extract + compare, occlusion audit + selftest,
  boxtitle, spill sweep, print-vs-web extracted text); diffed content
  sources core-vs-edition; re-derived keys 113–118 from the stems;
  re-checked all arithmetic and the model-essay character count from
  source via AST; re-verified headline facts and all three P5 dates
  against fresh 2026-12-07 web sources; viewed all 8 rendered cards
  full-page.
- Scope files: this edition dir + `core-zh-tw/` + W50 same-pair
  reference (consulted, not needed for any verdict call).
- Gate logs + crops for this round:
  `goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-zh-tw-pt-r3-dec07/`
  (`run-r3.log`, `run-r3-venv.log`, `checks-r3.log`,
  `checks-r3-venv.log`, `freeze-baseline-r3.log`,
  `freeze-diff-r3.log/.json`, `p8-extract-r3.log/.json`,
  `p8-compare-r3.log/.json`, `occlusion-r3.log/.json`,
  `occlusion-selftest-r3.log`, `boxtitle-r3.log`, `spill-r3.log`,
  `print-r3.txt`, `web-r3.txt`, `gap-r3.log`, `gap_measure_r3.py`,
  `svg_compare_r3.log`, `shipped-svg-sha256.txt`,
  `shipped-svg-restored.txt`, `shipped-svg-before-venv-run.txt`,
  `shipped-svg-after-venv-run.txt`, `crop-r3-p8-a/b/c-4x.png`,
  `crop-r3-p8-marginal-4x.png`, `crop-r3-p5-feira-4x.png`,
  `r3-edition-copy/`).
- No commit, no push. No edition source edited. Render lock never
  touched. No changes under `production/2026-w50/`, `issues/`,
  `covers/`, or `hidden_files/w50/`.

## §1 Products and SHA-256 (verified by me, before starting)

| Product | Bytes | SHA-256 |
|---|---|---|
| print `Lucerna-VOL8-zh-tw-pt.pdf` | 11,687,310 | `627821cc01e40769992fa5a19e357e17e2856084c2b4fc118d1d548ffd487868` |
| web `Lucerna-VOL8-zh-tw-pt-web.pdf` | 2,089,224 | `9699e08908c5f421ec8f5cceb3a38a047faa2d24135f4b92eeb9e2e516359c33` |
| text `2026-w51-zh-tw-pt.text.md` | 56,769 | `b2083462df2a21bd9a5005b9c54b77a2b716757d1b7e11d6dfea0f4852e305f8` |

All three match the task brief exactly. Both PDFs 8 pages.
`.text.md` SHA is unchanged from the pre-fix build (same full hash).
The print/web PDFs differ from round 2 only by the D3 P8 effect
(+7 bytes print, +16 bytes web) — consistent with §4.

## §2 The D3 fix — VERIFIED FIXED

- `svglib.py` vs the round-2 fix agent's `svglib.py.before-d3`: the
  ONLY difference is the D3 additions (import line + helper block
  lines 194–265 + D3 block lines 539–553 in `Page.text()`); 94 diff
  lines, all additions. Nothing else in the file changed.
- **Three fixed P8 junctions (13 pt), measured by me on the rendered
  card (`cards/p8-test.png`, threshold 128):**
  - (a) key 103 `muitas vezes 火流星`, y=2271.1 — **6 px**;
  - (b) key 56 `defrontam os 領航猿`, y=1986.1 — **6 px**;
  - (c) key 141 `de dezembro, 小美`, y=2214.0 — **5 px**.
  All ≥ 4 px. My own 4× crops (`crop-r3-p8-a/b/c-4x.png`) show a
  clear visible space at each junction.
- **Marginal junction, untouched as required:** key 79
  `de dezembro; 周杰倫`, y=1514.0 — **3 px** (my crop
  `crop-r3-p8-marginal-4x.png`); small but visible gap, acceptable
  per brief.
- **P5 gloss, untouched as required:** `A feira 工展會`, 18 pt,
  y=400.6 — **8 px** (my crop `crop-r3-p5-feira-4x.png`).

## §3 Full-junction re-scan

- Re-ran the round-2 proofreader's junction-scan script (copied as
  `gap_measure_r3.py`, threshold 128) over all **484 spaced
  junctions**: **minimum 3 px; below-4px count exactly 1** (the
  marginal key 79). Requirement met.

## §4 Blast radius

- P1–P7 SVGs **byte-identical** to the pre-D3-fix copies
  (`svg_compare_r3.log`).
- P8 differs in exactly **8 text elements**, all rightward (CJK runs
  +5.20/+4.20/+3.90 and their 5 followers); element counts, y
  positions, and text content identical.
- No element starts past x=1862 (max text x per page ≤ 1845.0).

## §5 Gates, re-run by me (venv python unless noted)

- `run.py` (scratch copy, `tools/venv/bin/python`): rc=0,
  **TOTAL 150 (A2 44 / B1 74 / B2 32)**, 0 FLOW OVERFLOW,
  0 HEAD TOO WIDE; **all 8 rebuilt SVGs byte-identical to shipped**,
  shipped SVGs unchanged by the run. (The earlier system-python run
  also gave TOTAL 150 — the counts pass under either Python; only the
  D3 firing differs, see §11.)
- `checks.py` (venv): **PASS** (chart dots P4
  `[188.0, 483.88, 1075.62, 1371.5]`, P6
  `[188.0, 385.25, 582.5, 977.0, 1371.5]`, identical to core).
- `freeze.py baseline` (core build dir): **8/8 SVGs byte-identical**,
  rc=0; core integrity OK. Core P5 hash `8b70013a7358a8cd`.
- `freeze.py diff --strict-cjk`: rc=1, exactly as rounds 1–2 —
  added CJK total **29**, every one 葡/萄/牙/語 furniture (per-page
  counts identical to round 2; P5 just 牙/語; P5 removed strings 132).
  Adjudicated, same as W50.
- `p8.py extract`: **150/150**, rc=0. `p8.py compare` core-vs-edition
  with `--total 150`: **CLEAN**, missing=[] extra_count=0 keydiff=[],
  rc=0. (Without `--total 150` the tool exits rc=2 — tool quirk, not
  a gate failure.)
- `occlusion_audit.py`: selftest OK (all 6 planted classes fired),
  **0 flags**.
- `boxtitle_check.py` (edition dir as arg): **0 DEFECT** (49 titles,
  810 body lines, 0 OBSERVE, 0 marginal).
- `spill_sweep.py` (edition dir as arg): **0 SPILL** (42 boxes,
  171 candidates, 171 OBSERVE — same tool noise as before).
- Print vs web PDF: `pdftotext -layout` output **byte-identical**
  (115,389 bytes each).

## §6 Visual check — all 8 cards viewed full-page by me

No overflow, overlap, clipping, footer intrusion, or missing credit
on any page. Timeline dots align on P4/P6. P8 keys end well above the
footer. Carried-over observations (not defects, same as rounds 1–2):
P4 HBL paragraph flows across columns 2→3 leaving `到27日也在新竹。`
atop column 3; P5 lucky-bag article splits `福袋一袋` / `袋249元`
across columns; P1/P6 bylines end in bare date fragments (`12月初`,
`2026年12月`) — house byline style.

## §7 Content — keys, counts, language, dates

- Read all 8 pages end-to-end (from `web-r3.txt`, 115,389 bytes,
  917 lines). All glosses, key notes, instructions, box titles, badge
  (`TEXTO EM CHINÊS TRADICIONAL EXPLICAÇÕES EM PORTUGUÊS`), footers
  (`Página N de 8`) in Portuguese; no Traditional Chinese residue
  except quoted target words; no Portuguese inside target content.
- Keys 113–118 re-derived by me from stems+articles: 113. A 錯 (peak
  22:00, not daytime) · 114. A 錯 (bag 249元, not 231元) · 115. B 錯
  (IMAX to 《沙丘》) · 116. A 對 (cold-air-mass definition) · 117. A
  錯 (marathon Dec 20; Dec 19 is breakfast run) · 118. B 對
  (57 works). All correct.
- Arithmetic re-checked: 23. 32−17=15 · 24. 40+5=45 · 42. 500−400=100
  · 77. 249+249=498 · 78. 10×5=50. Day counts: 41. 1 day (Dec 15→16)
  · 60. 4 days (Dec 16→20) · 84. 1 day · 86./126. 6 days (Dec 14→20)
  · 59. C, Dec 19 has 3 events (2 basketball + breakfast run). All
  correct.
- Model essay ex. 150: counted from source via AST
  (`len(MODELO.replace(" ", ""))`) = **140 chars**; printed
  `140 caracteres` exact; printed model text matches source verbatim.
- `.text.md` contains all 150 keys (line-start numbers 1–150, none
  missing) + model text.
- TO-FILL: exactly **1** in web text and 1 in `.text.md` (P2 weather
  box, Dec 14–20 daily temperatures pending CWA forecast; no
  temperatures invented anywhere).
- F-MAIL (P7 readers' corner): editor's example letter in Chinese,
  unchanged; disclosure in Portuguese (`Aviso: o VOL.7 prometeu… A
  promessa passa para o VOL.9.`). No letter invented.
- Internal-label sweep of web text: only VOL.7/VOL.9 references in
  the readers'-corner disclosure + next-week preview (legitimate
  reader-facing content) and VOL.8 furniture. No codes, week numbers,
  "cover", SOP/proofread language.
- Weekdays via `date -d` (Asia/Taipei): Dec 14 Mon – Dec 20 Sun;
  Dec 21 Mon, Dec 24 Thu, Dec 30 Wed, Dec 31 Thu; Jan 3 2027 Sun,
  Jan 4 2027 Mon, Feb 19 2027 Fri — all as printed.
- Min font per page (PyMuPDF, print = web): [12.0, 11.62, 11.62,
  11.62, 11.62, 12.75, 11.62, 9.75]; 0 spans below 9.75 pt.
- ABSTRACT.txt (Portuguese, single line, real topics, VOL.8, A2–B2,
  150 exercises) — correct.
- Content diff core-vs-edition: `content56.py` diff shows only the
  explanation-layer translation plus the 3 P5 date differences (core
  now has 11月13日 / 2027年1月4日 / 12月9日; edition still has
  12月4日 / 12月13日 / 12月1日 — see §10).

## §8 Fresh fact-checks (2026-12-07 sources, by me)

- **Geminids**: peak Dec 14 ~22:00, ZHR up to 150, moonset ~21:33,
  best until 02:00 Dec 15, fireballs, naked-eye — confirmed
  (tiandiren.tw, travel.taipei / Taipei Astronomical Museum, CWA).
  Also confirms P7 preview: **Dec 24 largest full moon since 2018**
  and **Dec 21 冬至**.
- **Dune 3 / Avengers**: Taiwan Dec 15 / Dec 16, US Dec 18 both;
  IMAX to Dune; Avengers first non-IMAX with INFINITY VISION;
  Villeneuve "deeply disappointed" — confirmed (managertoday
  2026-12-04, FanPiece, Variety via BunCho).
- **Taipei Marathon**: Sun Dec 20, 06:30, City Hall Plaza, 9,000 full
  / 19,000 half, ~28,000 total; breakfast run Dec 19 (9 km 7,000 +
  3 km 5,000 = 12,000); bib collection Dec 17–19 Expo Dome —
  confirmed (asiaruncalendar/rundida organiser regulations, Taipei
  Wanhua District Office notice).
- **Monet exhibition**: Fubon Dec 12 2026 – Apr 13 2027, 57 works by
  53 artists, presale 400 / full 500 — confirmed (anthology-art.org,
  工商時報, La Vie, WalkerLand).
- **LINE**: Sep 4 announcement, only-Facebook-linked + no-phone
  accounts must bind a phone number by Dec 31 23:59 (Taiwan time) or
  be deleted — confirmed (數位時代, 經理人, 4gTV).
- **健康幣**: redemption from Dec 1 10:00, ~960k participants as of
  Nov 27, ~299k reached the 1,000-coin threshold, 15,000+ partner
  locations — confirmed (MOHW press release Dec 1, 青年日報, 工商時報).
- **50嵐**: north-region stores raise prices Dec 30, most items +5元
  — confirmed (工商時報 Dec 4).
- **Spotify Wrapped / YouTube Recap**: Spotify Wrapped 2026 out
  Dec 2; YouTube Recap rolled out Dec 1 (some regional reports say
  Dec 2) — the edition's hedged "12月2日到3日陸續上線" is within
  reporting variance; not flagged.
- **Concerts**: 劉德華 Dec 18, 20 shows at 紅館, dates Dec 18–21 /
  23–26 / 28–31 / Jan 2–5 / 7–10 — confirmed (Wikipedia, Klook).
  MIRROR 14 shows Dec 11–26 AsiaWorld-Arena — confirmed (Kakiout,
  Klook). 張杰 Dec 20 Kai Tak Stadium — confirmed (The Beat, KMB
  notice). 陳奕迅 26 shows from Dec 12, 香港演藝學院歌劇院 —
  confirmed (UHK, 南方都市報 via syndication).
- **台中耶誕嘉年華**: Dec 14 (Mon) – Jan 3 2027, 17 m "童話奇想曲"
  tree at 舊台中火車站前廣場, 綠川/柳川, lights 17:30–22:00 —
  confirmed (青年日報, WalkerLand, Nini and Blue).
- **HBL**: boys' 12-team 複賽 Dec 14–20, girls' 預賽第二階段
  Dec 19–27, both at 新竹縣立體育館 — confirmed (高中體總 via
  basketball.biji.co, kikinote.net).
- **WTT Finals Hong Kong**: Dec 9–13, Kai Tak Arena — confirmed
  (Kakiout, Kai Tak Sports Park listing).
- **Anime exhibitions**: Frieren Nov 24 – Jan 3 2027, 旺角 INCUBASE
  Arena B2; DoReMi 25th anniversary Dec 4 – Jan 3 2027, INCUBASE
  Arena B1; 工展會 (60th) Dec 12 – Jan 4 2027, 900+ stalls, $10 —
  confirmed (UHK 港生活 Dec guide, Trip Moments).
- **大館**: Dec 1 – Jan 3 2027, 12 m Christmas tree — confirmed
  (UHK 港生活 Dec guide).
- **P5 dates**: all three re-confirmed wrong in the edition, correct
  values as in §10 — Bocchi Nov 13 – Dec 13, 2026 at SOGO Kai Tak
  (GNN, UHK guide); Leslie Cheung 「風華70・設計共鳴」 extended to
  Jan 4, 2027, Sep 12 2026 – Jan 4 2027 (HKDI official news, iplayhk,
  booking form noting Dec 6/13/20 closed); Hi-Life Dec 9, 2026
  on-sale, sale period Dec 9 2026 – Feb 14 2027, registration to
  Feb 17, draw Feb 19 2027, 249元福袋 + 100元發財卡 + 3C福袋 all
  Dec 9 (WalkerLand Dec 4 article, Gooo News).
- Not freshly re-verified by me in this round (rests on rounds 1–2
  + core round 3): the blueberry viral post's "超過6萬讚,
  ETtoday熱門第1" — my search on it returned unrelated results and
  I did not chase it further; no evidence it is wrong.

## §9 Issues (1)

### Issue 1 — P3 caption dates Monet's Water Lilies "1906"; the exhibited work is c. 1922

- **Location:** P3 image caption. Source `content34.py:96–97`
  (byte-identical in `core-zh-tw/content34.py:96–97` — inherited from
  core, fix belongs in core and cascades). Rendered in
  `svg/p3-test.svg`, `cards/p3-test.png`, both PDFs (p. 3), and
  `2026-w51-zh-tw-pt.text.md` (caption lines).
- **Printed text:** `莫內《睡蓮》，1906年。真跡正在富邦美術館展出，展到2027年4月13日。`
  / `Claude Monet, Water Lilies (1906) — Public domain (Wikimedia Commons)`
- **Evidence (fresh, 2026-12-07):** the Water Lilies on show at
  Fubon is the Toledo Museum of Art's painting, object 1981.54.
  Toledo's own eMuseum record:
  `emuseum.toledomuseum.org/objects/54776/water-lilies` — "Date about
  1922", "Painting: 79 × 84 in. (200.7 × 213.4 cm)", "Painted about
  1922", "On Loan". The Fubon exhibition guide (anthology-art.org):
  "Monet's Water Lilies of about 1922, 200.7 cm high and 213.4 cm
  wide". Same Toledo loan show at AGSA: "Water Lilies, c. 1922, oil
  on canvas, 200.7 × 213.4 cm". Wikidata: 1922, object 1981.54.
  The 1906 Water Lilies is a *different* painting (89.9 × 94.1 cm,
  Art Institute of Chicago). The image actually used
  (`assets/monet.jpg`, 1000×961) is an all-over pond with no horizon
  line — matching Toledo's own label text ("lack of horizon line or
  spatial depth") — i.e. the pictured work is the Toledo c. 1922
  painting, and its caption year is wrong. (Under the alternative
  reading — the picture being the 1906 Chicago painting — the
  sentence "真跡正在富邦美術館展出" would be wrong instead, since
  that original is in Chicago; either way the caption as printed
  contains a factual error.)
- **Why it was missed before:** neither round 1 nor round 2 of this
  edition mentions the 1906 year, and the core's round-3 report
  (`core-zh-tw/proofread-round3.md`) mentions Monet only for the
  exhibition dates (correct) and the image credit — the caption year
  was never checked in any round.
- **Fix suggestion:** in core `content34.py:96–97`, change `1906年`
  to `約1922年` and `Water Lilies (1906)` to `Water Lilies (c. 1922)`;
  cascade to every zh-tw edition sharing the caption; rebuild and
  re-proof. No other change needed — the image itself is the correct
  (Toledo) painting.

## §10 P5 dates (known, cascade pending)

NOT counted in the verdict. All three re-confirmed wrong in this
edition by my fresh checks today; all three are already fixed in the
core source and will be cascaded to this edition with a fresh re-proof
afterwards.

1. Bocchi the Rock! exhibition start — edition says "12月4日",
   correct **Nov 13, 2026** (Nov 13 – Dec 13, 2026, SOGO Kai Tak).
2. Leslie Cheung exhibition end — edition says "12月13日", correct
   **Jan 4, 2027** (Sep 12, 2026 – Jan 4, 2027, extended).
3. Hi-Life 2027 lucky bag on-sale — edition says "12月1日", correct
   **Dec 9, 2026** (sale period Dec 9, 2026 – Feb 14, 2027).

## §11 Observations (not issues)

- **D3 is Pillow-version-sensitive — build-path warning.** My first
  `run.py` re-run (scratch copy, system `python3`, Pillow 10.2.0)
  **overwrote the edition's `svg/p8-test.svg` with the pre-D3
  version** (hash became `21cbad9a…`, 領航猿 x=874.5), because
  `content*.py` hardcode `OUT` to the edition dir. P1–P7 were
  rewritten byte-identical; cards/PDFs/text were untouched (SHAs
  still matched the brief). Root cause: under Pillow 10.2.0,
  `_junction_gap` returns mid-predictions 3.36/4.81/3.13 (D3 does not
  fire); under Pillow 13.0.0 (`tools/venv/bin/python`) it returns
  0.86/1.81/2.13 (fires, matching the fix agent's claimed
  predictions). The canonical build path per repo `AGENTS.md` is
  `tools/venv/bin/python` — **never rebuild with system python3**.
- **Restoration, byte-exact.** I copied the scratch copy's untouched
  `p8-test.svg` (hash `e3fb369f…`) back over the edition file.
  Verified: all 8 shipped SVG hashes match the pre-run record exactly
  (`shipped-svg-sha256.txt` vs `shipped-svg-restored.txt`, diff
  empty); all 3 product SHAs still match the brief. Edition
  `__pycache__` untouched (svglib pyc 17:22:26, verified to contain
  `_junction_gap` with matching recorded mtime/size). The venv
  re-run then produced 8/8 byte-identical SVGs and left shipped SVGs
  unchanged.
- **D3 fragility for the cascade (carryover warning).** The P5
  cascade re-fan-out copies `svglib.py` from the core, which has
  NEITHER D2 nor D3 — the cascade MUST re-apply both to the edition's
  `svglib.py` (or copy the edition's current `svglib.py` over the
  fan-out one) and re-measure the P8 junctions, or the three fixed
  junctions will regress to 0/1/1 px. Same warning as in FIX-LOG.md.
- **Issue 1 is also a cascade item, but not yet fixed in core.**
  Unlike the §10 dates, the Monet year is still wrong in
  `core-zh-tw/content34.py:96–97`; the core fix + cascade should carry
  it together with the P5 dates, followed by a fresh re-proof of this
  edition.
- **YouTube Recap date variance (not flagged).** Sources place
  YouTube Recap 2026 on Dec 1, with some regional reports saying
  Dec 2; the edition's hedged "12月2日到3日陸續上線" covers the
  range. Spotify Wrapped Dec 2 confirmed.

**Verdict: NOT FINAL — 1 issue.**
