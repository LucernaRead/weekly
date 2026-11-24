# Lucerna Weekly — Korean core, W49 (VOL.6)

**Issue week:** 2026-11-30 (Mon) – 2026-12-06 (Sun) · **Built:** 2026-11-23 · **Press deadline:** 2026-11-30
**Build dir:** `production/2026-w49/core-ko/` · **Reader:** zh-cn · **Target:** ko
**Pages:** 8 · **Exercises:** 150 · **Levels:** A2 51 / B1 72 / B2 27

## Spec

- Format per SOP §1.1: 1950×2700, newsprint `#fbfaf6`, book-green `#37402f`, olive `#46581f`, goose-yellow `#f6e08e`; Noto Serif CJK KR (Korean), Newsreader (Latin); no gold / red-brown / near-black.
- 8-page ladder (§4): P1 표지 / P2 생활 / P3 문화 / P4 스포츠 / P5 청년 / P6 깊이 읽기 / P7 말 공부 / P8 시험과 답.
- ~150 exercises, unified continuous numbering, P8 answers generated from the registry (§5).
- Images: Public Domain / CC0 only (§6), every licence verified via the Wikimedia Commons API.
- Print PDF: CairoSVG full render. Web PDF: `tools/webpdf.py`, text layer present (pdftotext bytes > 0, identical to print).

## Per-page contents

- **P1 표지 (A2, 10 ex.)** — Lead: 「K리그 최종전 — 12월 5일과 6일, 순위가 정해져요」. Band + numbers box (5 / 6 / 1 / 199,456 / 7). Week calendar 11-30–12-06 + 12-11 note; contents; word of the week 「최종전」; row-B ski photo + 「바쁜 한 주」 + brief box; lightning quiz (7–10). Exercises: 6 completion + 4 quiz.
- **P2 생활 (A2, 18 ex.)** — Kimjang practical guide (dates / prices / discounts, with the 11-30 actual-weather recheck note), winter outlook (KMA 11-23, El Niño), ski season opening. Discount-calendar + shopping-list boxes; kimchi photo col 3; kimjang calendar strip (Suwon 11-27 / Seoul 11-30 / Daejeon 12-02 / Daegu 12-06). A 5 MC + B 5 completion + C 4 completion + D match 4.
- **P3 문화 (A2→B1, 18 ex.)** — Department-store Christmas + Winter Festival preview + Unfold X + December films + BIGBANG 《기립》. Christmas photo col 3. A/B/C/D same shape as P2.
- **P4 스포츠 (B1, 18 ex.)** — K League final (Final B/A fixtures, same-time kickoffs, ACL/relegation, playoff date unpublished) + 37R preview + Samsung Korean Series recap. 38R fixtures diagram: 6 boxes, one match per box, each with date + pairing + venue (김천종합운동장 / 전주월드컵경기장 now shown in their own boxes, not stacked). Soccer photo col 3. A 5 MC + B 5 completion + C 4 past-tense conversions + D match 4.
- **P5 청년 (B1, 18 ex.)** — AAA Kaohsiung + awards-season flow + December comebacks + exam-taker benefits. Youth-numbers box; study photo col 3. A 5 MC / B 5 completion / C 4 completion / D 4 sentence-making.
- **P6 깊이 읽기 (B2, 18 ex.)** — 「김장 적기는 왜 늦어져요?」 (climate deep read: 11-25 → 11-29 → 11-30; El Niño) + 「수능 뒤의 시간표」 + dates box + table 「서울 김장 적기, 어떻게 달라졌어요」 (1920–50s 11-25 / 1981–2010 11-29 / 2026 forecast 11-30). No image. A 5 table-reading MC + B 5 MC + C 4 completion + D 4 true/false.
- **P7 말 공부 (A2→B2, 12 ex.)** — A2 「크리스마스의 말」, B1 「최종전 날짜 세는 말」 (11-30 = D-5 to the 12-05 final), B2 「'예정'과 '결과' 읽는 법」; error clinic (「12월5일」 spacing; 「최종전는」→「최종전은」; 「김장를」→「김장을」; 「서울는」→「서울은」); frame 「〜기 전에」; readers' corner with editor's example letter + Korean/Chinese postponement disclosure, promise carried to VOL.7; kimchi-making2 photo; 8 本周金句, all verbatim from this issue's own articles; next-week preview VOL.7. 4+4+4.
- **P8 시험과 답 (all, 38 ex.)** — A 연표 8, B 일반 8, C mini-reading 4 (민준이 December story), D 造句 4, E 翻译 4 (mixed KO→ZH and ZH→KO), F match 4, G dialogue cloze 5, H writing 1 「12월 첫 주의 하루」 + model text (161 chars, within the 150–200 range).

## Measured counts (fix run 3, 2026-11-23 — after independent-proofread round 3)

- TOTAL 150. By page: 1:10, 2:18, 3:18, 4:18, 5:18, 6:18, 7:12, 8:38.
- By level: A2 51 / B1 72 / B2 27.
- By type: 完成句子 48, 单选 52, 词汇配对 16, 完形单选 13, 造句 8, 句型转换 4, 判断 4, 翻译 4, 写作 1.
- P8 model: 161 chars. P8 answer min font: 9.975pt (floor 9.75pt, measured on the print PDF, 1,353 spans).
- Flow ends (fix run 3, unchanged from fix run 2): P1 headline 1814/1828, P1 quiz 2491/2540; P2 ex 2309/2580; P3 feature 1135/1560, P3 ex 2095/2580 (P3 col3 ends 1123.95); P4 feature 1079/1180, P4 ex 2086/2580 (P4 col3 ends 903.95); P5 ex 2284/2580 (P5 col3 ends 769.3); P6 feature 1046/1180, P6 ex 2194/2580; P7 teaser ends 2488.2 (footer line 2580); P8 ex 531/1252, P8 answers 2351/2540. 0 FLOW OVERFLOW / HEAD TOO WIDE warnings.
- Print PDF `Lucerna-VOL6.pdf`: 75,123,566 bytes, sha256 `ad721fa7001ef54429898b95f9f67e210d1c134661e618f3ab0b5d614300b47e`.
- Web PDF `Lucerna-VOL6-web.pdf`: 3,934,779 bytes (< 7 MB), sha256 `d9df8e2b69bf8c2541e9e7e3124af8b03834e4d63ff823d364e36313218e817e`; 51,677 text bytes. pdftotext print vs web: byte-identical, 51,677 bytes each (raw); 94,247 bytes each with `-layout`.
- Text export `2026-w49-ko-zh-cn.text.md`: 468 items, 955 lines, pages 1–8 (regenerated from source after fix run 2; +2 items / +4 lines vs fix run 1 — the P4 diagram now contributes 6 box strings instead of 4).

## Trend / fact sources

All facts from the trend pool (research 2026-11-23):
`goals/lucernaread-social-media-operations/hidden_files/w49/trend-ko.md`.
No scores or results invented; fixtures are written as scheduled (예정).

- K League 1 final round (K League announcement 10-26): Final B 12-05 Sat 14:00 (Jeju–Bucheon Jeju; Anyang–Gwangju Anyang; Gimcheon–Pohang Gimcheon); Final A 12-06 Sun 14:00 (Daejeon–Ulsan Daejeon; Gangwon–Seoul Gangneung High1 Arena; Jeonbuk–Incheon Jeonju). FC Seoul early champions, 7th title. Final decides ACL (2027-28) spots and relegation. Promotion/relegation playoff dates unpublished as of 2026-11-23 — written as 미발표.
- CSAT (2027학년도, sat 11-19): answers confirmed 12-01 Tue 17:00; scores 12-11 Fri. HanNeungGeom 81st (11-28 Sat): objections 11-30 Mon 10:00 – 12-01 Tue 17:00; review result 12-07 Mon 16:00; results 12-11 Fri 10:00. 수시 first acceptance before 12-18 Fri; 정시 applications 2027-01-04 Mon – 01-07 Thu. From 2027, grade-9 civil-service Korean history replaced by HanNeungGeom level 3+. No grade-cut numbers anywhere.
- Kimjang (Weatheri 2026 forecast): Suwon 11-27, Seoul 11-30, Incheon·Daejeon 12-02, Jeonju 12-04, Daegu 12-06, Gangneung 12-12, Gwangju 12-13, Ulsan 12-23, Mokpo 12-27, Busan 2027-01-02; criterion daily mean ≤4°C + daily min ≤0°C; Seoul normal-year 11-29; 1920–1950s mean 11-25 → 1981–2010 mean 11-29. aT survey 11-09: 4-person cost 199,456원 (−9.0% YoY); cabbage 3,969원 (−23.5%), radish 2,038원 (−9.2%), shrimp paste 1kg 19,025원 (+25.8%). Discounts: farm produce 10-29–12-02 max 40%; fisheries special 10-28–11-29 max 50% (ended); supply-stability measures 11-09–12-06, 64 billion won (record).
- Weather: KMA 3-month outlook 11-23: strong El Niño (from May, peaking December); Dec + Feb warmer-than-normal 50% / near 40% / colder 10%; Jan warmer/near 40% each, colder 20%; Dec precipitation warmer/near 40% each. Caveat: Arctic sea-ice loss + Eurasian snow may bring sudden cold/snow; Seoul metro + Gangwon winter drought possible. Seoul 11-30 forecast high 15°C conflicts with the kimjang standard — paper says check the KMA announcement for the actual day.
- Ski: Phoenix Park + Mona Yongpyong opened 11-22 Sun; High1 opened early 11-24 Tue (20th anniversary; lift day pass 2,000원 11-24–27); O2 Resort target ~11-21; Elysian Gangchon target 12-04; Gonjiam target 2nd week of Dec; Oak Valley target 12-11; High1 student benefit to 12-31 (Water World + 4h lift 10,000원 each). Opening days labelled target days.
- Culture: Unfold X 2026, 11-26–12-09, Culture Station Seoul 284, theme 「리얼리티 체크(Reality Check)」 (corrected 2026-11-23, fix round 2 — the previous theme line was the 2026 Seoul Autumn Festa slogan, not Unfold X's theme; sources: Seoul Foundation press release via onseoul.net, 서울문화투데이, VCN). Shinsegae Myeongdong facade video 11-06–2027-01-31, 17:00–24:00 daily; Lotte main store light street lit 10-30; Hyundai Seoul H Village opened 11-10; Lotte Town Christmas Market (Jamsil) 11-19–2027-01-03, reservation required. Seoul Winter Festival 12-11 Fri–2027-01-31 (preview only): Cheonggye Stream lantern festival 18:00–23:00, Gwanghwamun Market 12-11–2027-01-10, Seoul Plaza ice rink from 12-18, 1,000원/hour. Christmas 12-25 Fri is a public holiday. Films: Crayon Shin-chan movie 12-03 Thu; four Korean films 12-02 Wed (《러브 와이파이 궁》《머지않아, 이별입니다》《완벽한 초대》《내일의 민재》); Baby Shark Christmas Special 12-05 Sat. Avengers: Doomsday 12-16 — one-line preview only. BIGBANG 20th-anniversary single 《기립》 released 11-20 Fri 14:00, first since 《BiiiG》 (Aug); world tour 20 cities / 41 shows, incl. added LA date.
- Sports recap: Samsung Lions won Korean Series 11-08 Sun in Daegu, beat KT Wiz 4–1 (Game 5, 12–1), first in 12 years since 2014, 9th title overall; MVP Koo Ja-wook (avg 0.500, 10 hits in 20 AB, 72 of 97 press votes); manager Park Jin-man first title. Same day Suwon Samsung beat Yongin FC 2–0, confirmed return to K League 1 for 2027.
- Youth: AAA 2026, 12-05 Sat–12-06 Sun, Kaohsiung National Stadium, Taiwan (not Seoul — stated explicitly); hosts Jang Won-young (6th consecutive year), Ji Chang-wook, Sung Han-bin, Tzuyu; performers CORTIS, ATEEZ, RIIZE, NMIXX, ZEROBASEONE, TXT, YENA, ALPHA DRIVE ONE, LNGSHOT, TUIDE; actors Byeon Woo-seok, Kim Seon-ho, Go Yoon-jung; ~100,000 seats over two days sold out. Awards season: MMA 11-14–15 Seoul Gocheok Sky Dome (first two-day); MAMA 11-20–21 Osaka Kyocera Dome (ENHYPEN grand prize); Golden Disc Awards 2027-01-09–10 Hanoi (preview only). Comebacks: EXO-KASE (Kai + Sehun) debut mini 《Waking Up The City》 12-01 Tue, 7 tracks; Mark full album 《WINDMILL》 12-04 Fri; Kim Jong-hyeon single 《행복지수 (Happiness Score)》 12-04 Fri, fan concert 12-13. Exam-taker benefits (all labelled carrier marketing, check 선착순/추첨 terms): SKT SBS Gayo Daejeon 30th anniversary (12-24–25, KINTEX Goyang) 150 audience tickets by lottery, apply by 12-18, announced 12-19; Ground Seesaw exhibitions 30% off to 2027-01-31; Google AI Plus 2-month pass first-come 5,000; Lotte Cinema 2 tickets/person first-come 5,000; KT "Y수능 페스타" to 12-31 (born 2006–2008, Google AI Plus 1 month, apply 12-01–31); LGU+ "Bucket List Challenge" 11-19–12-31 (all participants Daiso 20,000원 voucher, 1 winner HanaTour 5,000,000원 travel voucher).
- Excluded per trend pool §4 (not used): all international politics; 12-03 martial-law 2nd anniversary / film 《비상계엄 12.3》; domestic politics/judicial hot topics; CSAT cheating 108/98 cases (conflicting numbers); 2026 World Cup draw "12-05" (actually 2025-12-05, old news); any grade-cut numbers; KOSPI/data-center/Anthropic IPO; 11-30 K-pop releases from PLAVE/Taeyeon etc. (only in an unverified Japanese fan calendar).

## W48 promises honoured

- K League final 12-05–06: P1 lead + P4 main. CSAT + HanNeungGeom results 12-11: preview/timetable only (P1, P6). Seoul kimjang timing follow-up: P2 (with "예상일 vs 실제 날씨" caveat). Readers' letters + best P8 writing: none arrived → example letter + disclosure again in P7, promise carried to VOL.7 (P7 preview now promises VOL.7: 12-11 results, Winter Festival opening, ski news, letters/best writing).

## Images (6 files, 7 placements; all PD/CC0 — see `assets/CREDITS.md`)

| File | Pages | Licence | Artist |
|---|---|---|---|
| ski.jpg (Yongpyong 2013 panorama) | P1 | CC0 | Kalatpadai |
| christmas.jpg (Yoido Full Gospel Church, Dec 2016) | P3 | CC0 | Striker9498 |
| kimchi-making.jpg | P2, P8 | CC0 | Anattadairy |
| kimchi-making2.jpg | P7 | CC0 | Anattadairy |
| soccer.jpg (early-20th-c. US team, Bain) | P4 | Public domain | Bain News Service, publisher |
| study.jpg | P5 | CC0 | Gary Todd |

All 6 verified via the Wikimedia Commons API on 2026-11-23 (new files ski.jpg, christmas.jpg first verified; the 4 W48 files re-verified the same day). Captions say honestly what each photo is and when it was taken; file photos are labelled 자료 사진.

## Reproduction

```sh
cd production/2026-w49/core-ko
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py          # build SVGs (svg/)
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py       # cards/*.png + Lucerna-VOL6.pdf
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/webpdf.py svg Lucerna-VOL6-web.pdf
/home/hatch/workspace/weekly-git/tools/venv/bin/python textmd.py . 2026-w49-ko-zh-cn 2026-w49-ko-zh-cn.text.md "Lucerna 韩语周报 VOL.6 — K리그 최종전과 김장철"
```

## Gates (fix run 3, 2026-11-23 — all on the rebuilt artifacts)

- `tools/freeze.py baseline`: **8/8** byte-identical. Hashes: p1-pyoji `a35e1d6a5b4c2972`, p2-saenghwal `0ffe8dc03177b813`, p3-munhwa `d92bb15791f54762`, p4-seupocheu `dcbb86ee40ad69ad`, p5-cheongnyeon `88cd76933cb10dd4`, p6-gipi `e186473564d918ac`, p7-mal `7fb403a789f32b1a`, p8-siheom `f79b2d3590d60e63`. (Only p3 changed by this fix; all others identical to fix run 2.)
- `tools/p8.py extract`: noted set **150 of 150**. `compare` (core P8 vs itself): **CLEAN** (missing=[], extra=0, keydiff=[]).
- 150-item three-way check (`scratch-ko-fix-r3/threeway_r3.py`, source level: stem—option—P8 key): TOTAL 150; registry-vs-P8 **KEY MISMATCHES: NONE**; numbering 1–150 continuous; letter-keyed 81 (A 37 / B 31 / C 9 / D 4), longest same-letter run 3 (Q92–Q104, A); match items A4/B4/C4/D4; sequences P1 quiz 7–10 ABCB, P2 A 11–15 ABABC, P8 A 113–120 ABABABAB, P8 G 145–149 ABABA. Q43 key unchanged (date/venue — no key depends on the fixed sentence).
- `tools/occlusion_audit.py`: **0 flags** (selftest OK: all 6 planted classes fired, clean controls silent).
- `check_core.py`: gloss fails **0**; P7 phrases **8/8 verbatim**; orphan issues **0**; dates verified (11-30 Mon = D-5, 12-05 Sat = D-day, 12-06 Sun, 12-01 Tue).
- `check_gloss.py`: 10 misses — the same 10 the independent proofreader already adjudicated as false positives (instruction-line strings, dictionary-form vs inflected form, wrap-split); no new misses.
- Text layer: pdftotext print vs web byte-identical (51,677 bytes raw; 94,247 bytes `-layout`).
- Leakage scan: 0 hits for `VOL.5` / `VOL5` / `2026-w48` / `W48` / `TODO` / `FIXME` in SVG text nodes and in print/web extracted text. `VOL.6` appears 9 times in SVG text.
- Old-error sweep: the pre-fix one-week wording has **0 hits** in SVG text, print text, web text, `.text.md`, `content34.py`, KIT, and `trend-ko.md`. New 「2주일」 prints on P3 (1 hit each in SVG text, print text, web text, `.text.md`; verified by eye at full page and zoom).
- `.text.md` token check: 1,420 distinct body tokens vs joined SVG text (whitespace-insensitive set membership), **0 content tokens missing** (missing tokens are only file-header metadata English words: Slug/exported/manuscript/Page/PDF etc.).
- P7 phrases (verbatim, checked by `check_core.py`): 「서울 김장 적기는 11월 30일이에요」(P1), 「최종전은 12월 5일과 6일에 열려요」(P1), 「배추는 싸졌고, 새우젓은 비싸졌어요」(P2), 「서울윈터페스티벌은 12월 11일 금요일에 열려요」(P3), 「FC서울은 이미 일곱 번째 우승을 확정했어요」(P4), 「AAA는 대만 가오슝에서 열려요」(P5), 「김장 적기는 해마다 늦어지고 있어요」(P6), 「예정과 결과를 나눠야 해요」(P7).
- Visual sweep: all 8 rendered pages read in full (fix run 3, `scratch-ko-fix-r3/pages/p-1.png` … `p-8.png`, 150 dpi from the new print PDF). No overflow, overlap, footer intrusion, or orphan heading on any page; P3 fixed sentence confirmed by eye (zoom crop `p3-2juil-zoom.png`).
- ABSTRACT.txt: 206 bytes, single line, no ASCII double quotes; contains masthead, target language, A2–B2, 150 exercises, real topics (K League final week, kimjang season, CSAT answers 12-01).

## Fix record (independent proofread round 3 → fix, 2026-11-23)

Source: `hidden_files/w49/proof-ko-r3.md` (1 new finding F3, minor; round-2 F1–F2 and round-1 H1–H3 + M1–M8 all re-verified passing). Fixed in `content34.py` only, full rebuild, no insertion, no `lint --write`, no shared-tools changes.

- **F3 (minor)** — P3 Unfold X closing sentence called the exhibition a one-week event while its run is 11-26～12-09 (14 days): `content34.py:19` now reads 「가을의 끝자락을 예술과 함께 보내는 2주일이에요。」 (was the one-week wording). Duration verified independently before the fix: Seoul Foundation press release via onseoul.net — 「11월 26일(목)부터 12월 9일(수)까지 14일간」 and 「11월 26일(목)부터 휴관 없이 12월 9일(수)까지 2주간 계속된다」; `date -d` (Asia/Seoul) confirms 11-26 Thu / 12-09 Wed, 14 days. No new duration wording introduced; KIT and `trend-ko.md` never quoted the sentence, so no sync edit was needed (both checked, 0 hits for the old wording). No exercise key depends on this sentence (Q43 key is date/venue); answer keys verified unchanged (three-way check: 0 mismatches).
- Render lock: shared `render.lock.d`; acquired 16:26:30Z after 2-min polling (holders ahead: 14978, en-proof-r3, ru-fanout-fr), memory 2223MB at render; render.py + webpdf.py + textmd.py + pdftoppm all inside the lock session; released 16:35:16Z by deleting only own owner.txt (lock dir kept).

## Fix record (independent proofread round 2 → fix, 2026-11-23)

Source: `hidden_files/w49/proof-ko-r2.md` (2 new findings F1–F2; round-1 H1–H3 + M1–M8 all re-verified passing). All fixed in `content34.py` + `WEEKLY-KIT.md` + `trend-ko.md`, full rebuild, no insertion, no `lint --write`, no shared-tools changes.

- **F1 (hard)** — P3 Unfold X 2026 theme was wrong: `content34.py:19` now reads 「주제는 '리얼리티 체크(Reality Check)'예요。」 (was the 2026 Seoul Autumn Festa slogan). KIT trend line and `trend-ko.md` P3-1 corrected to the same theme, with official sources (Seoul Foundation press release via onseoul.net, 서울문화투데이, VCN) replacing the W48 self-citation; root cause noted (trend pool cited W48 core text, which itself misprinted the theme). No exercise key depends on this sentence (Q43 key is date/venue); answer keys verified unchanged (three-way check: 0 mismatches).
- **F2 (minor)** — P4 「38라운드 최종전 대진」 diagram: 4 boxes → **6 boxes, one match per box** (`content34.py` steps list; box 210×150, gap 12, single row; date 24pt + pairing/venue 20pt — longest venue 154.5px at 20pt, fits with ~28px margins). Each box now shows its own venue (안양종합운동장, 김천종합운동장, 강릉하이원아레나, 전주월드컵경기장 added where missing); no match added or removed; the olive-highlight convention moved from the old box 2 to the new first 12월 6일 box (대전–울산, index 3). Verified by eye at full page and zoom: no match can be misread as a venue.
- Render lock: shared `render.lock.d`; acquired 15:19:27Z after 2-min polling (holders ahead: core-it-fix-r3, en-proof-r2, then a bare-PID holder), memory 2058MB at render; render.py + webpdf.py + textmd.py + pdftoppm all inside the lock session; released 15:28:18Z by deleting only own owner.txt (lock dir kept; next holder took it immediately after).

## Fix record (independent proofread round 1 → fix, 2026-11-23)

Source: `hidden_files/w49/proof-ko.md` §三 (3 hard defects H1–H3 + 8 minor M1–M8). All fixed in `content*.py` + `assets/CREDITS.md`, full rebuild, no insertion, no `lint --write`, no shared-tools changes.

- **H1** — P3 D 44/45 keys swapped: keys now `["b","d","a","c"]` (44→d 신세계백화점, 45→a 짱구); notes synced.
- **H2** — P4 D: option b replaced with 「하위 6개 팀이 잔류를 두고 싸워요」; keys now `["c","b","a","d"]` (62→b, 64→d; 61→c, 63→a unchanged).
- **H3** — P3 B 38 stem rewritten to 「크리스마스는 12월 ___일이에요。」 (key 25 unchanged).
- **M1** — P3 Q40 replaced: 「12월 2일에는 한국 영화 ___편이 개봉해요。」 key 4 (12월 2일 4 films); P5 Q76 replaced: 「LGU+의 '버킷리스트 챌린지'는 11월 ___일부터 시작돼요。」 key 19. Q35 (11일) and Q73 (18일) untouched; no new duplicates.
- **M2** — P4 soccer caption cut to one sentence 「20세기 초 미국의 축구팀。」; CREDITS.md quote fixed to match print (was misquoted with 「깊어요」).
- **M3** — P5 library caption cut to 「도서관에서 공부하는 학생들。」; CREDITS.md quote synced.
- **M4** — P8 H model essay rewritten as one Saturday (morning kimchi → lunch with friend → afternoon Christmas tree → evening 파이널B with family → warm tea → AAA at home); 161 chars, still in the 150–200 range. Title 「12월 첫 주의 하루」 unchanged.
- **M5** — P8 E Q140 note corrected to 「照第8版D区134题」.
- **M6** — P4 fixture-diagram `>` arrows removed; four boxes now separated by blank space only.
- **M7** — P7 Q106 rewritten as 「D-5는 오늘이 며칠이에요?」 (key B unchanged).
- **M8** — answer letters scattered by option-order swaps only (content and correct answers unchanged): P1 quiz 7–10 A→A,B,C,B; P8 A 113–120 A×8→A,B alternating; P8 G 145–149 A×5→A,B alternating. Extra same-class fix (not in the report, same defect): P2 A 11–15 A×5→A,B,A,B,C (Q12→B, Q14→B, Q15→C).
- Render lock: shared `render.lock.d` held in turn by ja/it/es/pt/zh-cn agents; acquired 13:40:07Z after 2-min polling + foreground 5s tight polling, memory ≥500MB verified (1309MB at render). Lock script bug found during this run: the `ACQUIRED=0` line sat after `ACQUIRED=1`, so the EXIT trap skipped the release; the lock was released by hand immediately after the render (verified gone, no other holder touched). Do not reuse that trap ordering.

## Build history (runs 1–4)

- **Run 1:** TOTAL 150, but P4-feature overflowed (ended 1278 vs bottom 1180), P6-feature overflowed 336px (ended 1516), P7 teaser ended 2608.7 (past the footer line 2580), P8 model 145 chars (below the 150–200 range).
- **Run 2:** removed P4 「축구장의 응원」 section, removed P6 「뉴스의 날짜 찾기」 section (P6 C exercise 「예정」→「한파」), shortened P7 letters box + frame, model 145→155 chars. P6 and P7 fixed; P4 still overflowed by ~128px.
- **Run 3:** merged P4's two 37R paragraphs into one. 0 overflow warnings; all flows within bottoms.
- **Run 4 (final):** P1 calendar note overlapped the fixed source lines (occlusion audit TEXTX ×3, confirmed visually). Shortened the 5 calendar items and made the two source lines flow after the note (now ending 1217.75, inside the 700-high box). Full rebuild: 0 overflow warnings, occlusion 0 flags, all gates green.
- **Fix run (2026-11-23, after independent proofread round 1):** H1–H3 + M1–M8 fixed in source (see Fix record above); full rebuild via `run.py` → `render.py` → `webpdf.py` → `textmd.py`; all gates re-run green (see Gates). Fix scratch: `hidden_files/w49/scratch-ko-fix/`.

## Proofread record (builder self-check, round 1 — NOT final approval)

- Visually read all 8 rendered PNGs in full (run-4 cards): P1 calendar overlap fixed and clean; P2–P8 no overflow, no overlap, no footer intrusion; P4 diagram shows all 6 final-round pairings; P7 letters-box disclosure fully inside its box; P8 all 150 answers printed with one-line Chinese notes; captions honest (2013 ski photo, 2016 church photo, early-20th-century US soccer team).
- Findings in round 1: 0 (the P1 calendar overlap was found by the occlusion audit and fixed before this round; the round itself was zero-finding).
- Final approval is by a separate independent proofreader assigned by the parent — this KIT does not declare the issue final.

## TO-FILL (do not invent; fill at press time)

- **CSAT answers:** confirmed 12-01 Tue 17:00 — fill whether any item was corrected; if none, write "无更正" (do not preset).
- **K League final results 12-05–06:** scores + final standings + ACL/relegation outcomes — paper currently writes fixtures as scheduled (예정) with no scores.
- Supporting rechecks at production time (not in the paper as facts): 37R results 11-28–29 + standings before writing the final preview; 11-30 Seoul actual temperature vs kimjang standard (forecast high 15°C conflicts with the standard); 12-05–06 AAA winners list; EXO-KASE / Mark releases as scheduled; 11-30 K-pop releases only if confirmed by agency/Korean media; reader letters / best P8 writing if any arrive before VOL.6 press; ski opening days vs official announcements.

## Notes / unresolved

- Readers' letters: no real letter arrived (F-MAIL rule — only letters the user sends directly count; email not checked, nothing invented). P7 prints the editor's example letter + bilingual postponement disclosure; promise carried to VOL.7.
- Issue-week perspective: the paper is dated 11-30–12-06, so events before 11-30 are written in the past (e.g. fisheries special "이미 끝났어요", High1 "조기 개장했어요") and events inside the week as present/future. Press-time is 11-23; nothing after 11-23 is presented as already known.
- Print PDF (75.1 MB) is larger than W48's (59.7 MB) because the two new photos (ski.jpg 4.9 MB, christmas.jpg 3.3 MB) are embedded at full resolution; the web PDF is 3.93 MB, within the 7 MB limit.
- No commits were made (task: Korean core only, no insertion). Deliverables live in `production/2026-w49/core-ko/`.
