NOT FINAL

# Proofread round 2 (independent) — 2026-w53-en-ko

Independent full round on the rendered edition (8 cards viewed in full,
P7 passive + P8 answers crops in scratch qc/, .text.md read end to end,
Korean explanation layer read page by page against core-en). Two defects;
everything else below passed. No edition file changed, nothing published.

## Defects

1. **P7, GRAMMAR B2 the passive (3 occurrences) — "doer" mistranslated
   as 한 사람.**
   - Printed: 「해설 — the passive는 be + 과거분사예요. 한 사람이
     중요하지 않을 때 써요.」
   - Printed: 「수동태는 한 사람이 아니라 사물을 먼저 놓아요.」
   - Printed: 「규칙은 be + 과거분사예요. … 한 사람이 중요하지 않을 때
     수동태를 써요.」
   - Core: "Use it when the doer does not matter." / "The passive puts
     the thing first — not the person who did it."
   - 한 사람 means "one person", not "the doer"; as printed the rule
     teaches the wrong condition. Should be 행위자 (W52 en-ko shipped
     wording: 「행위자가 중요하지 않을 때 씁니다」), e.g. 「행위자가
     중요하지 않을 때 써요」 / 「수동태는 행위자가 아니라 사물을 먼저
     놓아요」. Crop: scratch-proof-en-ko/qc/crop-p7-passive.png.

2. **.text.md — 8 build-log lines left in the public body export.**
   Lines 251/535/791/1049/1301/1565/1835: 「P1 saved, exercises so
   far:」 … 「P7 saved, exercises so far:」; line 2209: 「P8 saved,
   TOTAL exercises:」. Internal build semantics on the reader-facing
   text (SOP: no internal structure semantics on public pages). The
   builder KIT's internal-semantics grep did not include this class.
   W52 en-ko and W53 de-ko exports have no such lines (the W53 en-family
   siblings shipped with them, which does not make them reader text).
   Should be deleted from the export; header slug line and the answers
   appendix are precedent and not flagged.

## Verified clean

- Four SHA recomputed, byte-identical to dispatch/KIT: text 67,062 B
  2f70a7df…c1e4e; print 827,551 B 559b4686…dda4c; web 698,833 B
  36ecb55f…e345; ABSTRACT 495 B 58316f41…fc40.
- Korean layer: 해요체 throughout, 합니다/입니다 0 in text and build
  sources; bridges all Korean (past-simple ×2 P3/P4, present-continuous
  P5 fixes present; no English instruction residue — grep for Note:/
  Fill in/Match the words/Read the…/Options: etc. hits only article
  prose); gloss headwords (countdown, fireworks, vantage point,
  resolution, challenge, bank holiday, Hogmanay, the bells, first
  footing, ceilidh, fixture, transfer window, quarter-final, comeback,
  tie, vineyard, honour, citation, medal, service) all occur in the
  article body; qualifiers kept (at least 60시간, nearly nine in ten →
  열 명 중 거의 아홉 명, about 5:46 → 오전 5시 46분쯤, more than six
  months in article, only/just conditions in notes). Captions match
  images and credits on P1/P2/P3/P4/P5/P7.
- Narrow-column syllable breaks: 72 block-internal Hangul-end/next-line
  pairs incl. furniture; true mid-word breaks include 예요/이에요 splits
  (P2 공휴일이에/요, P3·P4 일이/에요, P5 경기/예요·농장이에/요, P6
  상이/에요·글이에/요·공식적이에/요, P7 존슨이/에요·거예/요, P8
  써/요·주어/예요·금요일이/에요·받아/요) and 약속/어려운/불꽃놀이/
  수동태/상상하는 etc. Same wrap class and comparable density as
  shipped W52 en-ko (58 pairs, incl. 공휴/일, 행위자/가) and W53 de-ko
  (50 pairs, incl. 고르세/요, 있어/요) — accepted as shipped precedent,
  not a defect; this does not cover defect 1, which is wording, not wrap.
- Fonts: pdffonts print = NotoSansCJKkr/NotoSerifCJKkr Regular+Bold
  only (+ Newsreader/UnifrakturMaguntia); web = LucernaNotoSansCJKKR/
  LucernaNotoSerifCJKKR only. No SC/TC/JP face; emb/sub/uni yes/yes/yes
  throughout. KR glyph forms correct on cards.
- freeze.py diff (own run): added CJK 3,019 = Korean layer; added Latin
  165, each adjudicated — gloss headwords, quoted English examples,
  VOL.9/10/11, punctuation/rewrap fragments at Hangul boundaries,
  "3인칭" abbreviation fragments (starts/writes/watches = 3…), case
  variants (AND YOU?, keep a resolution). No new English core text.
  Removed strings inspected page by page: English explanation layer,
  furniture, bridges, captions, P8 note rewrap only; no headline,
  article, stem, option or key removed. English freeze zero drift.
- Seam scan (own run, bidirectional, SVG run coordinates, true ink):
  414 Hangul↔Latin/digit/punctuation junctions, minimum ink gap
  1.12 units = 0.84 pt, none below the 0.5 pt gate. Crops viewed:
  qc/crop-p7-passive.png, qc/crop-p8-answers.png,
  qc/crop-p2-gloss-andyou.png — no eaten spaces at junctions.
- occlusion_audit.py (own run): selftest OK (6 planted classes fired),
  0 flags. boxtitle_check.py: 29 titles, 470 body lines, 0 DEFECT /
  0 OBSERVE / 0 marginal. Cards: no overflow, overlap, footer intrusion;
  badge/footer pairing visible every page; P8 answers crop shows
  1–150 complete, clear of footer.
- p8.py compare (own run): CLEAN, noted 73/150 = core 73, missing=[],
  extra_count=0, uncertain=[], keydiff=[].
- Answers three-way 150/150: printed P8 keys = core (keydiff []),
  .text.md appendix 150 entries = registry 150 (level/type/key/note,
  zero diffs), numbering continuous; by page 10/17/18/18/18/18/12/39,
  levels A2 60 / B1 68 / B2 22. All 150 keys rechecked against stems,
  articles and chart (incl. 1,157, nearly nine in ten, £5m/£1m,
  at least 60 hours, 31 days, 107th, match letters).
- TO-FILL: 8 boxes, lines byte-identical to core and in the same order
  (T1/T2 P1, T7 P1, T2 P3, T1 P4, T6/T7 P4, T3/T4 P4, T5 P5, T8 P6);
  nothing pre-written; no answer depends on a TO-FILL result.
  pdftotext print = web byte-identical, 53,676 B each, TO-FILL 8 each;
  both PDFs 8 pages, 1462.5×2025 pt.
- .text.md internal-semantics grep (standalone serif/sans, colour
  codes, font names, flow tags, build file names, SOP/proofread/lint/
  scratch/registry, EXERCISE:/MATCH:): 0 hits — except defect 2 above.
- Insert seed: excerpt verbatim from donor 2026-w53-en-de frontmatter
  ("On Thursday, December 31, four cities count down to midnight.
  Auckland goes first: lights on the Sky Tower from 9 p.m., then
  fireworks at midnight, in summer."); exercises=150.
- Dates/weekdays `date -d` Europe/London: Dec 21 Mon, 25 Fri, 26 Sat,
  28 Mon, 29 Tue, 30 Wed, 31 Thu, Jan 1 Fri, 2 Sat, 3 Sun, 4 Mon,
  5 Tue — all match print, ABSTRACT and answers. ABSTRACT single line,
  no ASCII double quotes, topics/150/A2–B2 accurate.
- Furniture vs W52 en-ko / de-ko Korean-column precedent: badge
  본문은 영어　해설은 한국어 — 한국인 독자를 위한 판, footer, 제 n 면 /
  총 8 면, gloss prefix 해설 —, 정답은 8면에 있어요, type labels and
  bridges all match precedent with target swapped to English.

Observation (not counted as defect): P8 writing box 「가장 좋은 글은
VOL.11에 실려요. 7면 "Readers' Corner"예요.」 is elliptical for the
core's "(page 7, Readers' Corner)" but readable; P7 Readers' Corner
qualifier 「이름과 도시를 주실 때만 함께 실어」 preserves the core's
"only if you give them" on the name/city, not on publication.

Scratch: /home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w53/scratch-proof-en-ko/
(occlusion/p8/freeze/boxtitle logs, checks.log, breaks.txt, qc/ crops).
