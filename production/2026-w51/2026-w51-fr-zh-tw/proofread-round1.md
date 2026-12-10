# Proofread — Round 1 (self-review) — 2026-w51-fr-zh-tw

Edition: French text, Traditional Chinese explanations (reader locale TC).
Build: r2 (final). Builder self-review, 2026-12-10 11:08–11:20 UTC.

## Method

- Read the full `.text.md` (1,103 lines, 550 entries, 150 exercises) end to end.
- Verified all 150 answers against the article text on their own pages.
- Verified every weekday/date pair with `date -d` (Europe/Paris): all 29
  checked dates match (Dec 14 Mon, 15 Tue, 16 Wed, 17 Thu, 18 Fri, 19 Sat,
  20 Sun, 25 Fri; Dec 5 Sat, 6 Sun, 7 Mon, 8 Tue, 9 Wed, 11 Fri, 12 Sat,
  13 Sun; Dec 2 Wed, 3 Thu, 4 Fri; Nov 26 Thu, 27 Fri, 29 Sun, 30 Mon;
  Jan 2–3 2027 Sat–Sun, Jan 4 Mon, Jan 15 Fri, Mar 6 Sat, Apr 18 Sun).
- Viewed all 8 rendered cards at full resolution.
- Re-checked the two preemptive layout ports and the two r1→r2 fixes on the
  final render (P1 mot_gloss, P8 key 42 note, P8 key 134).

## Findings

**One genuine defect found during review (fixed in r2):**

1. P8 answer 42 note — my r1 "stricter" edit was wrong. I had changed the
   W50 value `2025 年：遊客數量超過 200 萬` to `2025 年：遊客數量 200 萬`,
   reasoning the core key says "deux millions". The P3 article itself says
   "en 2025, plus de deux millions de visiteurs sont venus" and the P3 ZOOM
   box repeats "2025 : plus de deux millions de visiteurs". "超過" is
   correct; the edit was reverted in `reuse2.json` + `expl.py` (`n_lyon5`)
   and the edition re-rendered as r2. Verified on the final P8 card:
   "42. 2 (2025 年：遊客數量超過 200 萬)".

**Verified clean (no issue):**

- All 150 answers correct against article text. Spot-checked in detail:
  Q1–Q10 (Téléthon 83 819 032, deadline 17 Dec, PSG 32, MD13 21 buts,
  Toulouse–PSG 0-2); Q11–Q18 (mardi/jeudi/vendredi/samedi; futur proche
  forms); Q19–Q21; Q26–Q43 (Lyon 27 œuvres, Miss France 12 Dec, montée
  8 Dec, Avengers/Dune 16 Dec, 6 vitraux, gratuite, 2 millions, 38 ans);
  Q44–Q61 (scores, standings, derby samedi, Pologne, 14e journée,
  Milizac); Q62–Q78 (samedi, Brieuc, 9 élèves, Soprano/Angèle, vendredi
  11 Dec, 21 h 10); Q79–Q96 (CMP échoué 26 nov., 49.3 autorisé 2 déc.,
  vote solennel 9 déc., deadline 17 déc., prime 15 déc., 18 avr. 2027;
  comparatifs; micro-drills); Q97–Q104 (grammar sentences verbatim from
  articles); Q105–Q108 (error-clinic corrections); Q109–Q129 (mardi, Lyon,
  résultats, goûté, propose, aimé, jouent, écrit; lecture passage);
  Q130–Q134 (futur proche, si + imparfait, passé composé, Selon moi,
  subjonctif vote); Q135–Q139 (reformulations, incl. stems verbatim);
  Q140–Q144 (matching a–e); Q145–Q149 (quelle heure / 21 h 10 /
  un téléphone / devant la / prime); Q150 open question, label translated.
- Model essay (P8 MODÈLE): same core text as fr-zh-cn, 91 words, within
  the 80–100 requirement.
- P1 mot_gloss: the gap fix (10→16) works — the gloss
  "譯注｜le 49.3 憲法第49條第3款 une ordonnance 政府法令 une loi spéciale
  特別法案 le déficit 財政赤字 une motion de censure 不信任動議。"
  is not struck through by any rule (verified visually on the P1 card).
- P8 key 134: "Il est prévu que le Sénat vote le budget. (prévu que 從句用
  虛擬式)" — no orphaned `)` at a line start (verified visually on the
  P8 card at 1×; P8 keys end y=1999).
- P5 cine_note is date-last from the first draft (fr-ko preemption):
  "《Avengers: Doomsday》與《Dune : troisième partie》，12月16日星期三上映。"
  — no orphaned ». Verified on the P5 card.
- No TO-FILL markers anywhere (checks.py FORBIDDEN 0).
- No overlaps, truncation, or missing blocks on any of the 8 cards.
  Footers "第N版／共8版" on all 8 pages; badge "法語正文 繁體中文講解"
  on P1; kicker and pagelines correct.
- Kinsoku sweep (edition's own `text_w`): 1,873 visual lines, 0 CJK
  violations. The only 3 flags are `:` line-starts in frozen French
  article text (P2/P4/P6) — core-fr's own sweep has the same 3 lines among
  its 5 violations; renderer behaviour on frozen text, not edition defects.
- Fonts: print 24 CJK faces, all `NotoSerifCJKtc`/`NotoSansCJKtc`
  (TTC index 3); web 24 CJK faces, all `LucernaNotoSerifCJKTC` /
  `LucernaNotoSansCJKTC`; 0 JP/KR/SC faces in either PDF. Glyph
  spot-check on web text: 68 Traditional-form chars (國/學/説/發/讀/
  簡/體/給/為/話/長/們), 0 Simplified-form chars, 0 Japanese-only ー/ヶ.
  `.text.md`: 60 TC-form, 0 SC-form.
- Gates (§4 of WEEKLY-KIT.md): freeze exit 0, p8 CLEAN, occlusion
  0 flags, checks.py PASS, three-way PASS, text layers byte-identical,
  render diff max 0.000206 ≤ 0.0005.

## Verdict

**Verdict: FINAL-candidate — 0 issues.**

Awaiting independent round-2 proofread.
