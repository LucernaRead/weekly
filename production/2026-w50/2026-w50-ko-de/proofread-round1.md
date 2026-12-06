# ko-de round1 校对报告 (proofread-round1)

- **版次**: 2026-w50 ko-de（한국어 목표, 독일어 독자 설명）, VOL.7，刊期 2026-12-07–2026-12-13
- **校对**: round1（本版首次校对报告），2026-12-05（UTC）执行，依据 SOP §8（定稿仅当一整轮全量校对零问题）
- **校对范围**: `.text.md` 全文（1129 行）、8 张 SVG、8 张 PNG 卡片、print/web PDF、registry.json（150 题）、core-ko KIT 与 round5 报告

## 结论（中文小结）

**未定稿（미정고）**。本轮发现 **2 项阻断问题（blocking）**，另有 3 处德语小问题（观察项，不改结论）：

1. **昇降 PO 2차전 날짜错误**：正文多处写 12월 13일（일），官方已于 12월 4일 确定为 **12월 12일（토）14:00**，影响 Q55、Q64、Q118 及答案键。
2. **`.text.md` P8 缺少 "D 문장 만들기" 标题**：133–136 题被错归在 "C 읽고 답하기" 下（print PDF 与 SVG 均有 D 标题）。

其余 150 题重推无键错误（除 F1 牵连的三题外）；全部事实用 12월 5日新鲜公开来源再核实，除 F1 外无事实错误；机械门禁全部通过。修复上述两项 + 重新渲染 + 新一轮全量校对后方可定稿。

---

## 1. 校对产物指纹（核实对象即当前这套产物）

| 产物 | 大小 | mtime (UTC) | SHA-256 |
|---|---|---|---|
| `2026-w50-ko-de.text.md` | 41,803 B | 2026-12-02 22:14 | `565f947b615b5a8f7d53d0548fd0edebf267ec0eccb8a89d54e78d3a8c5a8107` |
| `Lucerna-VOL7-ko-de.pdf` (print) | 67,493,665 B | 2026-12-05 01:20 | `ec53e1e4541ef42cf92936d0da6a60242ea2c7eb4245d32648736a6f8ea6455c` |
| `Lucerna-VOL7-ko-de-web.pdf` | 3,718,016 B | 2026-12-05 01:20 | `d61de6443d6edb947310c9be2943bc68154d90fefbe2f2f935f2f51d0752b9` |
| `ABSTRACT.txt` | 443 B | 2026-12-02 22:17 | `2107f8c282752b246de88f5c8107816074d051477d3dc99b762a0d7d8abde0ba` |

另：SVG 8 张（2026-12-02 21:46–21:47）、PNG 卡片 8 张（2026-12-05 01:18–01:19）、`registry.json`（150 条，德语注记）。内容为 12월 2일版本；PDF/卡片为 12월 5일 01:20 用同一批 SVG 重建。**本版无自有 WEEKLY-KIT.md**（与兄弟版不同）；共享核心 KIT 在 `production/2026-w50/core-ko/WEEKLY-KIT.md`；本版无 FIX 日志（round1 为首轮）。

---

## 2. 问题清单

### F1 — 阻断：승강 플레이오프 2차전 날짜错误（12월 13일 → 12월 12일）

**正文写法（错误）**：2차전은 12월 13일 일요일 오후 2시 광주월드컵경기장。

**事实**：한국프로축구연맹이 2026-12-04（11월 30일 제3차 서면 이사회 의결）발표한 2026 승강 PO 요강 — 1차전 12월 9일（수）19:00 K리그2 팀 홈구장，**2차전 12월 12일（토）14:00 광주월드컵경기장**。12월 5일 저녁 K2 PO 결승 결과까지 확인：대구 2-0 서울 이랜드（대구 직접 승격），**서울 이랜드가 승강 PO 상대**，1차전 12월 9일 19:00 목동，2차전 12월 12일 14:00 광주。

来源（2026-12-05 核实）：
- 서울경제：https://www.sedaily.com/article/20122805 — "2차전을 12일 오후 2시 광주월드컵경기장에서 개최한다"（연맹 4일 발표）
- 일간스포츠：https://isplus.com/article/view/isp202612040037 — "2차전은 12일 오후 2시 광주월드컵경기장에서 열린다"
- Korea JoongAng Daily（英）：https://www.koreajoongangdaily.com/sports/k-league-promotionrelegation-playoffs-set-for-next-week/13006246 — "the return leg at 2 p.m. on Dec. 12"
- 서울경제（英）：https://en.sedaily.com/sports/2026/12/04/final-playoff-battles-for-k-league-1-spot-set-for-dec-9-dec
- 서울경제（12월 5일 결승 보도）：https://www.sedaily.com/article/20123157 — "1차전은 9일 오후 7시 목동종합운동장에서, 2차전은 12일 오후 2시 광주월드컵경기장에서 열린다"；대구 2-0 이랜드
- TopStarNews：https://www.topstarnews.net/news/articleView.html?idxno=16293003

**成因说明**：正文写于 12월 2일，当时 12월 13일是旧暂定日程（W49 KIT line 47 亦然；旧版 위키백과仍显示 12월 13일）。但 12월 7일刊行时该日期已是错误——星期本身无误（12월 13日确为周日），日期错误。

**影响位置（`.text.md` 行号实测）**：
- P1 日历（L79）："12월 13일(일) — 승강 PO 2차전, 광주 김장 적기" → PO 部分改为 12월 12일
- P1 Kurzmeldungen（L153）："승강 플레이오프 2차전은 12월 13일이에요. (4면)"
- P4 正文（L479）："2차전은 12월 13일 일요일 오후 2시 광주월드컵경기장에서 열려요."
- P4 "12월의 축구 일정" 表（L507）："12월 13일"
- P4 "K리그 달력" 表（L523）："승강 2차전: 12월 13일"
- P6 "이번 주의 날짜" 表（L789）："승강 2차전 — 12월 13일"
- **Q55**（答案键 13）与 **Q64** 配对题（答案键 a = "12월 13일, 광주월드컵경기장"）—— 均须改为 12일
- **P8 Q118**（答案键 B = 13）及 P8 答案键 118. B. —— 须改为含 12일 的选项并重映射键

**注意（勿改错）**：同一行里的 **광주 김장 적기 12월 13일是正确的，必须保留**（웨더아이 2026 전망：광주 12월 13일；见 §5）。P1 日历行只改 PO 半句。另 L181/L217/L231/L255/L283/L325 的 김장 12월 13일全部正确，不动。

### F2 — 阻断：`.text.md` P8 缺少 "D 문장 만들기" 标题

- print PDF 与 P8 SVG 均有 D 节标题 "문장 만들기"（133–136 题，"Sätze bilden"，徽章 A2/B1/B1/B1）。
- `.text.md` P8 部分从 C 直接跳到 E：133–136 题被列在 "C 읽고 답하기" 之下，无 D 标题。实测：`awk '/^## Page 8/'` 列出 A、B、C、E、F、G、H（无 D）；pdftotext 中 "문장 만들기" 出现 2 次（P5 + P8），`.text.md` 中仅 1 次（P5，L691）。
- P2/P5/P6 的 D 标题在 `.text.md` 中均存在，仅 P8 缺失。
- **同一 bug 存在于 core-ko 的 `2026-w50-ko-zh-cn.text.md`**（亦缺 P8 D 标题）—— 属共享 `textmd.py` 导出 bug，core round5 的 F8 检查只数了考点字符串、未核对标题，因而漏过。但这仍是 ko-de 交付物的真实缺陷：网站正文 P8 分节错误，须修复（建议修 textmd.py 后两版同修）。

### F3 — 观察（德语小问题，P7 "Sätze der Woche" 译文，不改结论）

1. "In der Nacht von Seoul gehen die Lichter an." → 应为 "Nachts in Seoul…" / "In Seoul gehen nachts…"
2. "Wahrscheinlichkeit ist ein Monatsdurchschnitt." → 缺冠词，应为 "Die Wahrscheinlichkeit ist ein Monatsdurchschnitt."
3. "Geplantes und Ergebnisse unterscheiden." → 裸不定式，应为 "Man muss Geplantes und Ergebnisse unterscheiden."

其余德语均核实无误（gloss、练习指令、答案注记、P8 译文 137–139、Q140 源句 "Am Sonntag sehe ich mit meiner Familie den Showcase."）。

---

## 3. 150 题逐题重推小结

- 分布：P1 10 题（1–10），P2–P6 各 18 题（11–28、29–46、47–64、65–82、83–100），P7 12 题（101–112），P8 38 题（113–150）。难度：A2 51 / B1 72 / B2 27（core round5 计数）。
- 全部 150 题的答案均从题干 + 正文独立重推并与 P8 印出答案核对：**除 F1 牵连的 Q55、Q64、Q118 外，实质 0 键错误**。抽查确认：P2 D 配对 25 b / 26 a / 27 c / 28 d；P3 43 b / 44 d / 45 c / 46 a；P4 57–60 过去时转换、61 b / 62 d / 63 c / 64 a；P5 79–82 组句；P6 D 判断 97–100；P7 101–112 三栏；P8 A 113–120、B 121–128、C 129–132、D 133–136、E 137–140、F 141–144、G 145–149、H 150 写作。
- `registry.json` 答案 ≡ `.text.md` 答案（程序比对，150/150 无差异）。
- P7 "이번 주의 문장" 8 句均逐字出自本期正文（check_core.py：短语 8/8 逐字，孤儿 0，gloss 失败 0，日期 13/13 正确）。
- H 写作范文重数：P8 SVG 计 **156 字（不含空白；含空白 195）**，与答案键 "150. ✓ Mustertext (156 Zeichen)" 及 150–200 字范围一致。
- 全部日期星期用 `date -d`（Asia/Seoul）核实无误：11월 22일 일～12월 13일 일等；52 天跨度 12월 11일–1월 31일 = 52 ✓；UnfoldX 11월 26일–12월 9일 = 14 天 ✓。

## 4. 机械门禁（全部通过）

| 门禁 | 结果 |
|---|---|
| P8 提取（`p8.py extract`） | noted set 150/150（1–150 连续） |
| P8 比对 core-ko vs ko-de（`p8.py compare --total 150`） | **CLEAN**；missing=[]，extra=0；keydiff=[137,138,139]——韩→德译文相对 core 韩→中的重定向，属信息性差异，非错误（Q140 两版韩文答案相同） |
| freeze 比对 core-ko SVG vs ko-de SVG | 新增 CJK 共 6 字，均为德语层合法引用韩文词/标题（P7 「12월 11일」拆 월/일；P8 《청어》、「목표」「부터」「에」；P8 答案注记动词原形 이기다/확정하다/넣다/시작하다；栏目名 생활/문화等）；新增拉丁文 423 串 = 德语说明层（fan-out 预期；`--strict-latin` 门不适用于 core-vs-edition 比对）；无新增韩文目标文本 |
| 遮挡审计（`occlusion_audit.py`） | **0 flags**；自检 6 类 planted 全部触发、干净对照静默 |
| 文字层 print vs web（pdftotext 三模式） | raw 51,700 B、-layout 103,583 B、-raw 50,686 B——**三模式逐字节相同**；两 PDF 均为 8 页、1462.5×2025 pt；print 文本中 VOL.7 出现 9 次；无 TO-FILL/TODO/FIXME 泄漏（0 命中） |
| P8 最小字号（PyMuPDF，ko-de print PDF 第 8 页） | 767 spans，最小 **9.975pt**；答案区 319 spans 最小 9.975pt；无汉字 span——通过 ≥9.75pt 下限（注：scratch-core-ko-round5 复制来的 `p8_fontsize.py` 硬编码 core-ko 路径，首次运行误返回 core-ko 的 1352 spans，已纠正为 ko-de 实测值） |
| check_core.py | exit 0，gloss 失败 0，P7 短语 8/8，孤儿 0，日期 13/13 |
| check_gloss.py | 11 处 misses，逐一核对均在合并 SVG 文本中连续存在——**全部为与 core round5 相同的 3 类误报**：练习指令句 ×7（P2/P3/P4/P5/P6 '빈칸에 알맞은 말을 넣으세요'、P5 '말을 바른 순서로 놓아 문장을 만드세요'、P4 '문장을 과거형으로 바꾸세요'、P6 '문장이 맞으면 맞다'）、词典形 vs 屈折形 ×2（'사회를 보다'、'다음 주'）、换行切分（'방청 신청'、'다음 주'）。gloss 门实际干净 |
| P8 答案键德语短注抽查 | 25–28、43–46、61–64、79–82、101–112、133–140、141–144 与 registry/`.text.md` 一致 |

## 5. 事实核实（2026-12-05 新鲜公开来源再核实）

### 5.1 本轮新核实，全部正确（除 F1 外）

| 事实（正文写法） | 核实结果与来源 |
|---|---|
| 김장 적기：서울 11월 30일、강릉 12월 12일、광주 12월 13일、대구 12월 6일、부산 1월 2일；标准 日均 ≤4°C + 清晨最低 ≤0°C | ✓ 웨더아이 2026년 10월 전망。https://choicemon.com/kimjang-timing/ ；https://1stoy.com/266?category=1300303 |
| 스키 개장：모나용평·휘닉스 11월 22일、하이원 11월 24일、무주덕유산 11월 27일、알펜시아·엘리시안강촌 11월 28일、웰리힐리 12월 4일；오크밸리 12월 11일–2027년 2월 20일；곤지암 12월 둘째 주 | ✓ 全部。휘닉스原定 11월 26일、11월 20일改期至 22일（mydaily）。https://english.visitkorea.or.kr/svc/contents/contentsView.do?vcontsId=1596063 ；https://hantabi.org/en/korea/articles/korea-ski-resort-opening-dates-2026-27 ；https://www.mydaily.co.kr/page/view/2026112009275851345 ；https://leisurenews.co.kr/View.aspx?No=4323785 |
| SBS 가요대전：12월 24–25일、킨텍스、30주년、首次两日、44 팀；방청 신청 11월 19일–12월 2일 23:59（SBS play 앱）、当选 12월 8일短信通知；主持 24일 연준·안유진·성찬、25일 운학·지수·신유 | ✓ 全部。https://fanplus.co.kr/en-US/community/misc/138384464 ；https://injoys.com/data/jiih1ctzuz/en/content.html |
| NMIXX 日本出道：12월 9일 베스트앨범 'N=MIXX'（12 曲：日文版 6 + 原版 6）、东京 showcase 11월 7–8일、名古屋 12월 12–13일 | ✓ 全部。https://news.jp/i/1493418926638907719 ；https://m.newsen.com/news_view.php?uid=202611121118330410 ；https://kpopjuice.com/en/article/ddfd29b2a2573d05b7d3144d8a494a76/ |
| 12월 1일 기온：서울 낮 13도、부산 20도；서울 5→13도、부산 13→20도；충청·전북 미세먼지 나쁨 | ✓ KMA 예보/实测：서울 아침 6도·낮 12–13도、부산 13→20도；"대전·세종·충남·전북 미세먼지 '나쁨'"。https://news-s.kr/en/articles/L261201002110999d ；https://m.g-enews.com/article/General-News/2026/11/202611302021211069ea14faf6f5_1 ；https://www.mt.co.kr/society/2026/11/30/2026113017035810031 ；https://www.koreajoongangdaily.com/korea/fine-dust-blankets-seoul-as-december-begins-with-unseasonably-warm-weather/12999625 |
| 대설 안전안내문자：11월 23일부터 전국 227개 시·군·구 확대；시간당 5cm 이상 발송 | ✓ KMA 11월 26일 보도자료。https://www.korea.kr/multi/visualNewsView.do?newsId=148976635 ；https://blockogmedia.com/index.php/2026/11/27/south-korea-expands-heavy-snow-text-alerts-to-227-cities-counties-and-districts/ |
| 언폴드엑스 2026：11월 26일–12월 9일 14일、문화역서울284、주제 '리얼리티 체크'、8개국 28팀 29점、무료、11:00–19:00 | ✓ 全部。https://newsnine.co.kr/article/353269 ；https://www.mt.co.kr/amp/culture/2026/11/26/2026112616004519399 |
| 롯데타운 크리스마스 마켓：11월 19일–2027년 1월 3일、免费须预约、3차 예약 12월 7일 14:00（覆盖 12월 18일–1월 3일）；신세계 미디어파사드 매일 17:00–24:00 | ✓ 全部。https://walkandridekorea.com/lotte-town-christmas-market-booking-guide/ ；https://2beginning.com/entry/%EC%84%9C%EC%9A%B8-%ED%81%AC%EB%A6%AC%EC%8A%A4%EB%A7%88%EC%8A%A4-%EB%A7%88%EC%BC%93-%EA%B0%80%EB%B3%BC-%EB%A7%8C%ED%95%9C-%EA%B3%B3-4%EA%B3%B3-2026-%EC%9D%BC%EC%A0%95%C2%B7%EC%9A%B4%EC%98%81%EC%8B%9C%EA%B0%B4-%EC%A0%95%EB%A6%AC |
| 2027년 9급 공무원 한국사：한능검 3급 이상으로 대체 | ✓ 인사혁신처 2026-11-05 공고。https://blog.theseeker.io/en/posts/korea-2027-civil-service-exam-schedule-guide ；https://www.starteacher.co.kr/blog/24484 |
| FC서울 우승 대관식：11월 28일 대전 4-1、손정범 2골、통산 7번째·2016년 이후 10년 만、33라운드 강원전 1-1로 조기 확정 | ✓ 全部（관중 27,477명은 core round5 已验，本轮未另拉来源，见 §5.3）。https://m.sportsseoul.com/news/read/1652997 ；https://www.xportsnews.com/article/2224059 ；https://news.jkn.co.kr/post/1146016 |

### 5.2 本轮前期已核实，全部正确（事实本身；时态问题见 §6 F3 项）

- **IVE 'Renegade'**：12월 2일 18:00 发售，PUBG THE SQUAD 合作，Tablo 作词（osen 기사 G1112917690；newsen；allkpop）。✓
- **코드 쿤스트 6집 'Prankstar'**：12월 3일 18:00，14 曲，双主打 feat. DPR IAN / Jung Kook（mydaily 2026-12-04；mt.co.kr）。✓
- **마크 정규 2집 'WINDMILL'**：12월 4일 14:00，12 曲（Korea JoongAng Daily 2026-12-04；mydaily）。✓
- **12월 1일 발매**：EXO-KASE 'Waking Up The City' 首张迷你 7 曲 18:00；Apink·휘인·HUI 'Christmas Recipe'（4 曲）；AKMU 'The Guest'——均 12월 1일 18:00（mag.nonol.co.kr 2026-11-27；beautipin）。ONF 'White' 12월 2일、김종현 'Happiness Score' 12월 4일单曲亦与日历一致（kppost；kpopping）。✓
- **영화**：'내일의 민재' + '러브 와이파이 궁' 12월 2일、짱구 극장판 12월 3일、'아기상어 크리스마스 스페셜: 산타 선발 대회' 12월 5일、'청어' 12월 9일、'듄: 파트 3' + '어벤져스: 둠스데이' 韩国 12월 16일——全部正确（matine.day；wikitv；CGV 排片；huvle/The Fact）。✓
- **수능 성적**：12월 11일（금）；在校生 当日学校领取 + 14:00 起网上；毕业生/ 검정고시 09:00 起网上；成绩证明书 18:00 起；网上 발급至 2027-01-07 18:00（KICE 2027 시행세부계획，经 annas.co.kr、make2t.kr、tinytree.co.kr）。✓
- **한능검 제81회**：11월 28일（토） 심화만；结果 12월 11일（금）10:00；이의신청 심의 결과 12월 7일（월）16:00（예정）（thinkenglish.kr/2838；dima.tools；moducbt，引 국사편찬위원회）。✓
- **서울윈터페스티벌**：12월 11일–2027년 1월 31일 52 天，主题 '판타지아 서울 (Fantasia Seoul)'；6 会场（광화문광장、청계천、서울광장、DDP、보신각、뚝섬한강공원）；开幕式 12월 12일（토）18:00 광화문；서울라이트 광화문 12월 11일–1월 10일 主题 '윤슬, 시간의 수면'；광화문 마켓 12월 11일–1월 10일；서울빛초롱축제 12월 11일–1월 31일 청계광장–삼일교 약 1.2km；서울광장 스케이트장 12월 18일–2027년 2월 9일；서울콘 12월 29일–1월 1일（서울시 mediahub；ppss.kr；d-art.co.kr；theseoulist.com）。✓
- **KMA 3개월 전망（11월 23일）**：12월 기온 高 50% / 비슷 40% / 低 10%；1월 高 40% / 비슷 40% / 低 20%；12월 강수 多 40% / 비슷 40% / 少 20%；엘니뇨 2026년 5월 시작（KMA 11월 6일 확인）、12월 정점；북극 해빙 감소 + 유라시아 눈 증가 → 한파 가능성（nongmin.com；2days.kr；fatwagner.com）。✓

### 5.3 本轮未能独立再核实（沿用 core round5 的 12월 2일核实，无反证）

- **겨울방학 "756개교 집계"**：正文称 "초등과 고등은 12월 28일 주가 가장 많고, 중학교는 내년 1월 4일 주가 가장 많아요. 756개교 집계예요。" 本轮以 "756개교" + 겨울방학检索未找到该数据集的公开来源；全国性 NICE 数据（falette.org，11,022 校）口径不同（小学最常见开学 12월 31일/1월 1일），不能据此判定正文错误。**建议 fix 轮注明 756 校样本的范围/出处，或删去该计数**。不计为阻断问题（round5 已验，无反证）。
- **FC서울 대관식 관중 27,477명**：本轮拉取的 12월 5日报导未含该数字，沿用 round5 核实。
- **수시 최초 합격자 발표 "12월 18일 이전"**：沿用 round5 核实（与 KICE 2027 계획一致）；**정시 원서접수 2027년 1월 4–7일**已由 KICE 2027 시행세부계획佐证。✓

## 6. 承接事项（非新问题，按 KIT 与 rounds 3–5 的裁定继续执行）

### 6.1 TO-FILL 占位（印前待填；本轮在 SVG/print/web/`.text.md` 中均确认存在）

- P4 "최종전 결과" 表：3 行 "점수와 순위는 인쇄 시점에 채워요"（Final B/A 比分 + ACL/降级队）。
- P5 "본상" 表："대상 등 본상 수상자는 아직 발표되지 않았어요. 인쇄 시점에 채워요."
- **2026-12-05 晚间更新——#1/#2/#3 现已部分可填**：
  - **#2 已可填**：K2 PO 결승 대구 2-0 서울 이랜드（12월 5일 16:30 목동）—— 대구直接升 K리그1，**서울 이랜드为 승강 PO 对手**。来源：https://www.sedaily.com/article/20123157
  - **#1 部分可填**：Final B 12월 5일结果——안양 1-0 광주、제주 3-0 부천、김천 4-1 포항（均为 12월 5일 14:00；mt.co.kr 2026-12-05；starnewskorea）。**注意**：两家转载的排名位置不一致（MT/英文版：제주 6위·안양 7위；StarNews 韩文版：제주 7위·안양 8위）——比分一致、排名不一致，**填表时只用比分，勿引排名**。Final A 12월 6日尚待。
  - **#3 部分可填**：AAA 2026 12월 5–6일 가오슝 국립경기장、Disney+ 独家全球直播；Day-1 最佳艺人奖 최예나 + Hearts2Hearts（starnewskorea 2026-12-05）。대상（大奖）须等 12월 6日。
- #5（한능검 심의 결과 12월 7일 16:00）、#6（12월 11일结果）、#7（오크밸리 12월 11일 / 곤지암 开张确认）、#8（12월 7–13일实际天气）、#9（读者来信）仍待印前。
- F3 陈旧现在时（KIT 决定留待印前改）：P5 12월 1–4일发售（"발매돼요"/"나와요"）、P3 电影 12월 2/3일（"개봉해요"）与 12월 5일（"개봉할 예정이에요"）。事实本身本轮已全部确认（§5.2），仅时态须在印前改为过去时。

### 6.2 承接的非阻断观察（core round5 同样裁定，不动）

- Q36/Q67/Q71 题干现在时为惯用表达；P7 B2 "예정" 定义措辞（"가까워요"）较松但 Q112 答案唯一；Q110 选项 C（"12월 4일 목표"）已过期但对 오크밸리仍为错误项，答案 A 唯一。
- P4 第 4 个日程表边框较其他三表深（疑为强调，非缺陷）；P3/P5 下栏留白；P4 照片为 1900 年代美国足球队（Bain News Service，公共领域，已标注为资料照片）。

### 6.3 W49→W50 承诺兑现

W49 ko-de P7 预告的 수능 + 한능검 结果（12월 11일）、겨울축제开幕、스키 소식、读者来信 + P8 最佳作文——除读者来信/最佳作文外均已兑现；本期仅示例信 + 披露说明，**读者来信与最佳作文顺延至 VOL.8**（与 core round5 相同裁定）。

## 7. 8 张卡片目检

- **P1**：干净。刊头 "Lucerna"（Fraktur）、kicker "한국어판 VOL.7 수능 성적 윈터페스티벌 스키"、日期行 12월 7–13일、首字下沉 "1" 正确；页脚 "KOREANISCHE WOCHENZEITUNG VOL.7 … Seite 1 von 8"。无溢出/重叠。
- **P2**：干净。스키/김장 日历与 fix4 核实值一致；照片（Anattadairy，CC0）已标注为资料照片。练习 A–D 完整。
- **P3**：干净。"크리스마스 달력" 为真实栏目（非孤儿）；照片诚实标注 "2016년 12월에 찍은 사진"。Q34 底部完整可见。
- **P4**：布局干净；"최종전 결과" 表可见 3 行占位；照片为 1900 年代美国足球队（公共领域，已标注资料照片）；第 4 个日程表边框较深（见 §6.2）。
- **P5**：干净；"본상" 占位表可见；各表与练习完整。
- **P6**：干净；概率表 12월 50/40/10、1월 40/40/20 与正文一致；各表完整。
- **P7**：干净；A2/B1/B2 三栏 101–112；Fehlerklinik、Muster der Woche、Leserecke（示例信 + 披露，顺延 VOL.8）；8 句 "Sätze der Woche" 含德译 + 页码引用；"다음 주 (VOL.8)" 表。
- **P8**：干净、密集但清晰；A–H 各节齐全（含 D "문장 만들기" 133–136）；完整答案键 + 德语注记；H 范文 + 스키照片（용평，2013-03，Kalatpadai CC0）。

## 8. Fix 轮修复清单

1. **F1（阻断）**：全部 9 处 "12월 13일" 涉 PO 日期改为 **12월 12일（토）**，含 Q55、Q64、Q118 及答案键重映射（Q118 键须指向含 12일 的选项）；** 광주 김장 12월 13일不动**。改后重渲染 print/web + 卡片。
2. **F2（阻断）**：修 `textmd.py`，使 P8 导出含 "D 문장 만들기" 标题（133–136 题归 D 节）；core-ko zh-cn 版同修。改后重导 `.text.md`。
3. **F3（可选）**：P7 三处德语译文按 §2 修正。
4. **TO-FILL**：按 §6.1 填 #1/#2/#3 已可填部分（比分只用已确认比分；#2 对手 = 서울 이랜드）；其余按 KIT 时间表印前填；F3 时态印前改过去时。
5. 修复后须**新一轮全量校对**（SOP §8.4）方可定稿；本报告所涉产物（§1 指纹）届时作废。

---

*校对员注：本报告只校对、不改源码、不重渲染、不 commit、不 push、不跑 `lint --write`。Scratch：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-ko-de-round1/`（freeze-diff-ko-de.json、print/web.txt 提取、occlusion-ko-de.json/.log、p8_fontsize.py 副本、check_core/check_gloss 日志）。*
