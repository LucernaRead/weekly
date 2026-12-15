# Proofread round 2 (independent) — 2026-w52-fr-ko

**Verdict: NOT FINAL — 2 issues** (both in the Korean explanation layer;
French core frozen and clean). Fix in-map, rebuild, re-gate, fresh round.

## Issues

1. **P4, `box_gagne` (PHRASES DU COMMENTATEUR box)** — Korean gloss of
   « C'est gagné ! » reads `경기가 이겼다고 말할 때`. A 경기 (match) cannot
   be the subject of 이기다; the winner is a team/player. Core gloss:
   `pour dire que le match est gagné`. Fix e.g. `이겼다고 말할 때` or
   `팀이 이겼다고 말할 때`. (Same wording carried in W51 fr-ko; precedent
   does not make it correct Korean.)
2. **P8 answer note 92, `n_micro6a`** — `Ifop이 등록 유권자 1 884명에게
   물었습니다` keeps the French space thousand-separator inside a Korean
   sentence. Korean number format is `1,884명`. All other Korean-layer
   numbers are correctly formatted (62%, 21시 05분, 80–100단어, 1~8면,
   dates), so this is the lone outlier.

## Verified clean (full round, independently re-run)

- **SHA (recomputed, match dispatch + KIT §4)**: text
  `43c68356…0fbd` 49,431 B; print `00d884c2…2b48` 871,462 B; web
  `384e8d33…6a76` 732,567 B; ABSTRACT `4c0540ac…89be` 376 B. Core four
  SHA also recomputed and match FINAL round 3.
- **French freeze**: `content12/34/56/7/8.py`, `bslib4.py`, `run.py`,
  `dump_reg.py` byte-identical to core (cmp); assets byte-identical;
  `render.py` differs only in docstring/output name; `svglib.py` diff is
  exactly KR face + D2b/D2c/D2d. TO-FILL = 10 in text.md, SVG (10) and
  pdftotext (10), same dates as core. TOTAL 150 (10/15/18/18/17/18/12/42;
  A2 51/B1 76/B2 23), scratch rebuild 8/8 SVG byte-identical to shipped,
  zero FLOW OVERFLOW / HEAD TOO WIDE / NOSPACE in rebuild log.
- **Registry vs core** (own dump both sides): n/level/page/type identical
  150/150; key diff only #150 (translated writing label); notes translated
  145/150, the 5 identical are French/numeric forms (16, 17, 18, 35, 36).
- **309 expl keys** read item-by-item against core: key set identical,
  `stem_e1`–`stem_e5` frozen French byte-identical. Deadline/closure:
  `ferme le 24 à 18h` → `24일 18시에 닫습니다` everywhere (closing, never a
  deadline); `dernier jour annoncé` stays in frozen French. Order:
  premier tour = 1차 투표, second tour = 최종 투표/결선, première dauphine
  = 1위 준우승 (g5/m_plateau: 대회 2위/2위), moyenne (합계를 개수로 나눈 값)
  vs médiane (가운데 값) distinct in g1/g6, m_censure/m_sondage, Q85–88.
  Modality/scope: prévu = 예정된 일정, 아직 실현되지 않음 vs décidé = 결과가
  알려진 것; peut bouger / susceptible de changer = 바뀔 수 있습니다 (not
  certainty); seulement scope kept (26일 알자스-모젤에서만 vs 25일 어디서나).
  Matching letters (a)–(e) preserved in all m_* notes; fact-box numbers
  unchanged. Dates/weekdays re-verified `TZ='Europe/Paris' date -d`:
  21 Mon … 25 Fri Noël … 27 Sun, 2026-12-12 Sat, 2027-01-06 Wed,
  2027-04-18 Sun — all Korean date strings match.
- **6 HEAD TOO WIDE heads made Korean-only — adjudicated one by one, no
  meaning loss**: head_budget3 세 문장의 크리스마스 (Noël en trois phrases),
  head_dieppe_ex 시장과 영화, head_foot 럭비 사용법 (mode d'emploi),
  head_opinion 의견 표현하기, head_comp6 정치 속 비교급, head_clinic 오류
  진료소. Likewise the occlusion/boxtitle shortenings (dates_box_title,
  head_sortir, head_3dates, head_mots_fetes/zoom/mots_tennis/cine/chiffres)
  keep full meaning; box titles complete on all 8 cards.
- **Mechanical gates re-run**: occlusion_audit 0 flags (selftest fired);
  boxtitle_check 0 DEFECT (54 titles, 649 body lines); p8 compare CLEAN
  121 noted = 121, missing=[] extra=0, keydiff=[150]; freeze diff added
  CJK 2,943 (Hangul + U+3000), added Latin 262 (French fragments in Korean
  notes); spill_sweep 0 SPILL / 143 OBSERVE; checks.py PASS (8 golden
  sentences, badge ×1, footer ×8, TO-FILL 10, page lines ×8).
- **PDFs**: print and web both 8 pages, 1462.5×2025 pt; pdftotext
  print = web byte-identical, 49,410 B each; P8 min font 11.25 pt both.
  Fonts: print KR faces only (`NotoSansCJKkr`/`NotoSerifCJKkr` R+B),
  web `LucernaNotoSansCJKKR`/`LucernaNotoSerifCJKKR` only — 0 SC/TC/JP.
  Hanja scan 0 in SVG text/text.md/ABSTRACT/expl.py.
- **Junction scan (full)**: 542 Latin↔Hangul no-space junctions, min ink
  gap 1.106 px = 0.829 pt, 0 below 0.5 pt, 0 negative.
- **8 cards viewed full-page**: badge P1, footer pairing + 제 n 면/총 8 면
  every page, no overflow/overlap/covered text/lone-punctuation line
  starts; images match captions/credits (Colmar PD, Strasbourg CC0,
  Serre Chevalier PD, Les Menuires PD).
- **ABSTRACT.txt**: single line, Korean, practice framing (연습 150문제),
  no ASCII double quotes, 93 Hangul syllables.
- **KIT is this edition's own** (identity, SHA, gates, TO-FILL list all
  fr-ko/W52; W51 fr-ko used only as furniture reference).

## Observations (not defects)

- Web PDF q85: accepted — q80 render diff 0.000524 > 0.0005, q85 worst
  0.000141 per KIT, 732,567 B, text layer byte-identical to print.
- Core-inherited margins: P1-headline flow ends y=1825 vs bottom 1812,
  P6-ex 2555/2560, P1-quiz 2557/2560 — same in core, visually clear on
  cards; fill round must not add lines there.
- Korean syllable-break wraps inside words (동/지, 완성하/세요, 1차/투표)
  are normal Korean typesetting.
- `head_chart` / `head_phrases` keep the French subtitle plus its Korean
  translation appended (other heads are French title + Korean gloss);
  redundant but no meaning loss or residual untranslated explanation.
- `head_keys` 전 정답과 짧은 해설 is terse shorthand (family wording since
  W50); 전체 정답 would read better but it is intelligible as-is.
- KIT §1 lists only expl/svglib/render as differing from core; the edition
  also carries its own `checks.py` (absent in core). Documentation nit,
  not a product defect.
