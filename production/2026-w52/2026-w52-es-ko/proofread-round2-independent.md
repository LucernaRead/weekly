# NOT FINAL — 2026-w52-es-ko 独立校对 round 2（VOL.9，es×ko）

结论：NOT FINAL。机械门全绿、8 卡目检无溢出/压脚，但韩语讲解层有多处
限定语丢失（décimo 每份金额、And-you、PARA SEGUIR），须修后整轮重校。

## 四 SHA 复核（亲自 sha256sum，与构建方报告一致）
- text.md 56,297B c9ab8bcf…a36 ✓
- print 526,050B f0db4d12…c88 ✓
- web q80 639,622B c37cc875…979 ✓
- ABSTRACT 395B 8a2d8e3f…b78 ✓（单行、无 ASCII 双引号）
核心四 SHA 亦复核一致（text 57d9c792…/print b0b9ba23…/web be76b5d6…/ABSTRACT 4d55d5eb…）。

## 问题清单（位置 + 证据）
1. décimo「10분의 1 몫 한 장당」限定在金额处多处丢失（构建方称 10 处已全，
   实测 print 仅 10 处含该串，以下金额处均无）：
   - P1 LOS PREMIOS：2등 12만 5천 유로／3등 5만 유로／4등 2만·5등 6천·소액상 100
     （正文：el segundo premio son 125.000 euros por décimo，余类推每份）。
   - P7 金句 8 韩注：1등 40만 유로, 세후 수령액 32만 8천（P6 cálculo 明言
     Quedan 328.000 euros por décimo）。
   - P8 题注 Q8 2등 12만 5천 유로；Q86/Q127 1등 세후 수령액 328,000유로；
     Q88 원천징수 72,000유로；Q96 2등 세후 108,000——均为每份金额，韩注无限定。
2. And-you 韩注丢限定/改义：
   - P2：西语 las mejores salen en la página 7, «Cartas de los lectores»
     （最佳作品登 P7）韩注整句丢失，只剩 스페인어 두 문장을 편집부에 보내세요。
   - P3：¿Compartes tu décimo con alguien? 韩注 누구와 복권을 함께 사요?
     ——décimo 限定丢、compartir 变 함께 사다；Escribe dos frases en español
     韩注 두 문장을 보내세요——en español 丢、凭空加 보내세요。
   - P5：esta Navidad 韩注 올해（范围放宽）；Escribe dos frases en español
     同 P3 丢 en español、加 보내세요。P4 亦加 보내세요（西语仅 Escribe…en español）。
3. PARA SEGUIR 韩注丢限定：
   - P3：busca la palabra corazón dentro de corazonada 韩注只剩 광고에서 단어 찾기
     （corazón 丢）；visita un mercado、el viernes 25 的 viernes 丢；
     Escribe tus tres palabras y envíalas a la redacción 整句丢失。
   - P5：Escribe el precio de cada uno y el total 韩注只剩 총액 계산
     （cada uno 每件价格丢）；el viernes 25 的 viernes 丢；
     mira un episodio en español con subtítulos en español 韩注只剩
     스페인어 자막으로 한 회 보기（西语音轨限定丢）；lista de Navidad 变 선물 목록。
4. 读者来信披露韩语层不完整：P7 韩注 마감까지 실제 편지가 없어 예시 편지를
   실어요. 약속은 VOL.10으로 이어져요 有示例/未收到真信/顺延 VOL.10，
   但 ¡Escríbenos! 未译；最佳作品承诺见问题 2（P2 韩注丢失），
   下期新主题（VOL.10 预告正文 Y tus cartas 等）无韩语注。VOL.10 本身未断行 ✓。
5. P5 数字框韩注范围弱化：31 % (OBS; 구매 어느 단계에서 AI 사용)——
   en algún paso 应为 어느 한 단계에서，韩注丢「한」且语序生硬；
   70,4 % regalará（将来时）韩注 옷이나 액세서리 선물 变名词短语、时态丢；
   177 presupuesto medio joven 韩注 젊은이 평균 예산 丢 선물 范围（Q67 注有）。
6. P7 韩语表述：미래시제 应 띄어쓰기 미래 시제；cuando + 미래에는 접속법
   表述错误/生硬（应 cuando 뒤 미래 맥락에서는 접속법 之类，两处）；
   he 뒤에는 과거분사 缺谓语（应 과거분사가 와요）。

## 门禁复核摘要（自跑）
occlusion 0 flags/NEW 0（selftest OK）；boxtitle 69/740 0 DEFECT；
spill 38 框 0 SPILL；p8 CLEAN 150/150 keydiff=[137,138] note-set 相等；
freeze diff 新增 CJK 3,386/Latin 116（与 KIT 一致，Han 0）；
checks.py PASS（金句 8×2、footer×8、TO-FILL 10）；style rc=0 P8 最小 10.12pt；
pdftotext print=web 56,514B 逐字节同、TO-FILL 各 10、与核心逐字同；
pdffonts 双 PDF 仅 KR 面（无 SC/TC/JP）；8 页 1462.5×2025pt；
date 核：12-22 Tue El Gordo、12-23 Wed 新国会、12-25 Fri、12-27 Sun、
12-31 Thu、2027-01-05 Tue/01-06 Wed/03-22 Mon 均对；
presidir 三处均为 주재（无「成为议长」错义）；연휴 0 处，fiesta=공휴일、
parón=휴식기；29-N 未宣告、无官方席位（P6 明言不印、Q91 注 12월 14일 마감 때
선포 아직 미완료）；人称 해요체/-세요 全版一致；text.md 首行含刊名/VOL.9、
次行主题/日期/150문제/A2–B2，8 节标题齐；150 题编号连续，税算
400,000−40,000=360,000×20%=72,000、净 328,000，2등净 108,000 均对；
8 卡逐张目检：badge/页脚不压图、无溢出、无行首标点/孤字。
