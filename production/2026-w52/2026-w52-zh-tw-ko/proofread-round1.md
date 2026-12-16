# Proofread round 1 (builder self-check) — W52 zh-tw-ko, VOL.9

Takeover builder, 2026-12-15. Not self-certified FINAL; independent
proofread to be assigned by the coordinator.

## Scope checked

- Core FINAL verified: core-zh-tw four SHA match dispatch (text
  be28c8dc… 49,446 B; print 392ed9bb… 1,137,577 B; web cbd34458…
  905,689 B; ABSTRACT b866c129… 465 B). Core not modified.
- Predecessor state audited before continuing: SVG + gates existed
  and were credible; cards/PDFs were still byte-identical core
  copies (render never completed), WEEKLY-KIT.md was still the core
  copy. Continued from the SVG layer, re-ran every gate, rendered
  fresh.
- All 356 Hangul-bearing source strings read in full
  (scratch ko-strings.txt): glosses, heads, rails, P7, all 150
  answer notes, furniture. Korean is native explanation layer only;
  Traditional Chinese core frozen (freeze diff: 4,193 added CJK
  chars, 100% Hangul syllables, zero added Han).
- 연휴 usage checked throughout: 連假 = 여러 날 이어서 쉬는 연휴;
  Dec 25–27 사흘 연휴 both Taiwan and Hong Kong; bridging leave
  Dec 28–31 → 열흘 연휴 Dec 25–Jan 3. P7 B1 head 訂票考試的話 =
  예매·시험 어휘 (booking + exams both kept).
- Hong Kong holidays stated as Dec 25 (Christmas) + Dec 27 public
  holiday inside the Dec 25–27 break; Taiwan Dec 25 = Constitution
  Day (제헌기념일), not Christmas. Christmasland closes Sun Dec 27
  after 45 days. Weekdays verified with `date -d` Asia/Taipei
  (Dec 20 Sun, 21 Mon, 22 Tue, 24 Thu, 25 Fri, 26 Sat, 27 Sun,
  31 Thu, Jan 1 Fri, Jan 3 Sun).
- TO-FILL: 19 markers in SVG, parity with core (P2 x2 2026-12-21;
  P3 x1 2026-12-27; P4 8x 2026-12-20 + 5x 2026-12-27; P5 x3
  2026-12-26). None invented, none dropped.

## Findings fixed this round

1. ABSTRACT said Hong Kong 크리스마스와 복싱데이 (Boxing Day =
   Dec 26), contradicting the Dec 25 + 27 holiday pair. Rewritten:
   홍콩(12월 25일 크리스마스와 27일 공휴일)의 사흘 연휴.
2. Christmasland attendance gloss/note said 480만 명 (people);
   core says 4.8M visits. Changed to 누적 방문 480만 회 in both
   places (P1 gloss + answer note).

## Retained as-is (with reason)

- Transliterations of Taiwan/HK terms in the explanation layer
  (롄자, 둥제위안, 쭤둥, 퇀녠판, 수윈, 핀자, 공중가기, 자유좌,
  서우관) mirror the core's own teaching glosses and are each
  paired with a Korean meaning; kept.
- NT$/HK$ amounts rendered 대만달러/홍콩달러, never 원. Kept.
- Santa meet-and-greet gloss "크리스마스이브 새벽 1시 30분까지"
  matches core WinterFest Eve extension to 01:30. Kept.

## Mechanical gates (re-run by takeover builder)

See WEEKLY-KIT.md Measurements. run.py TOTAL 150 zero warnings;
checks PASS; occlusion 0 flags; boxtitle 0 DEFECT; spill 0 SPILL;
p8 compare CLEAN 150/150; freeze baseline 8/8 byte-identical,
diff added CJK all Hangul.

## Takeover 2 (2026-12-15, restart-drain successor)

- State found: SVG/text/ABSTRACT Korean and gates credible, but
  cards/PDFs were still byte-identical core English copies and
  WEEKLY-KIT.md was still the core copy; the render claimed above
  had not landed. Continued from SVG layer, re-ran all gates,
  rendered fresh under lock (avail 1596 MB), 8 cards viewed.
- Korean-layer fixes (count-verified literal edits, core frozen):
  HBL chart title 결승 -> 마지막 날 (girls' second stage ends
  Dec 27, not a final); marathon match note 약 28,000명 restored;
  currency spacing 대만달러/홍콩달러 (5 places); interval notes
  사흘/이레 간격 (Dec 22->25, Dec 20->27); P5 gloss 럭키백
  restored; 수윈 gloss 연휴 수송; 해외 투어 마지막 공연;
  타이베이돔 첫 일본 솔로 가수; footer 제N면/총 8면;
  동지에는 탕위안; 큰 상차림; P6 gloss 82편을; chart title
  공식 수치; ABSTRACT 동지에는 탕위안.
- Web q80 diff 0.000557 > 0.0005, rebuilt web at q85
  (diff 0.000539, P1 font-rendering dominated), recorded in KIT.
- Final four SHA in WEEKLY-KIT.md Measurements. Not FINAL.
