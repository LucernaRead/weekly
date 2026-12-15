# Self-proofread round 1 — W52 zh-tw-ja (builder, not FINAL)

Full read of the Japanese explanation layer against the frozen
Traditional Chinese core (glosses, heads, rails, P7, all 150 answer
notes, ABSTRACT), plus mechanical gates. Findings fixed during build:

1. P7 B1 head too wide with 予約と試験のことば — shortened to
   予約・試験語彙, keeping both 予約 and 試験 (core head is
   訂票考試的話; the core English "Travel words" was not followed).
2. Core punctuation (、。etc.) was initially routed to the JP face by
   an unconditional Japanese-punctuation rule — restricted to kana
   unconditional + reader-layer Han/punctuation; TC-face diff then
   shows core text frozen.
3. Chart captions (P4/P6) and kanji-only Japanese glosses
   (正誤問題/作文/来週/予約・試験語彙/日本語解説) were on the TC
   face — seg_title/mark_reader choke points fixed; JP nodes 819.
4. Defect-class sweep, all kept with qualifiers (no shorten-dropping):
   Hong Kong holidays Dec 25 Christmas + Dec 27 (the Sunday after
   Christmas) inside the Dec 25-27 break; 連假 glossed as
   数日続く休み / 3日間の連休; NT$ and HK$ kept, never 円;
   故宮 = 故宮博物院; HBL boys' last eight = ベスト8, girls'
   preliminary second stage Dec 19-27 in Hsinchu to the final day
   with progress TO-FILL (no champion
   claim); answer 66 keeps 大巨蛋初の日本人ソロ歌手; TRA/HSR
   spelled 台湾鉄路（台鉄）/台湾高速鉄道（高鉄） at first gloss;
   自由座 = 座席指定なし (not free); 福袋 kept beside 商品カード
   as the safe pick; full/half marathon フル9,000人/ハーフ19,000人,
   合計約28,000人 with 約; 延べ480万回 is 12月4日までに; tree 22m超;
   northern lows 14度近くまで下がる可能性; winter 平均は正常～暖かい.
5. Dates/weekdays verified with `date -d` Asia/Taipei (Dec 20 Sun …
   Dec 27 Sun, Dec 31 Thu, Jan 1 Fri, Jan 3 Sun).
6. Leakage scan: no English explanation strings remain in content
   sources (only proper nouns, credits, TO-FILL, code); ABSTRACT is
   Japanese, single line, no ASCII double quotes.

Gates at self-proofread: run.py TOTAL 150 zero warnings; checks.py
PASS (quotes 2x, SIMP_ONLY_HITS [] on TC-face nodes, charts exact);
occlusion 0 flags; boxtitle 49 titles 0 DEFECT/0 OBSERVE/0 marginal;
spill 0 SPILL; p8 compare CLEAN keydiff=[]; freeze baseline 8/8,
diff --strict-cjk rc=1 adjudicated (added CJK 4,227 = Japanese
explanation layer; TC-face diff proves core frozen).
Independent full proofread still required (SOP 8.4). NOT FINAL.

Fix round (independent round 1, 10 findings): all fixed in Japanese
layer + ABSTRACT only, Traditional Chinese core frozen, TO-FILL 19
unchanged; clean re-render print+web+8 cards, gates re-run
(150, checks PASS, occlusion 0, boxtitle 0, spill 0 SPILL,
p8 CLEAN keydiff=[]), 8 cards viewed. Awaiting independent
re-proofread; NOT FINAL.
