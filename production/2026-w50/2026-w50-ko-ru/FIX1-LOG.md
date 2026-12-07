# FIX1 日志 — 2026-W50 ko-ru（round2 修复第 1 轮）

**版本：** 2026-w50-ko-ru（韩语 × 俄语）· VOL.7 · 刊期 2026-12-07–2026-12-13
**修复员：** fix1（源码修复 2026-12-05 ~16:20 UTC；渲染续作 2026-12-05 17:57–18:15 UTC）
**依据：** `proofread-round2.md`（R1/R2/R3）+ `proofread-round1.md` §R1/R2/R3（修复方向）
**范围：** 只修 R1/R2/R3；R4（时态，核心层）未动，另案 core-ko；TO-FILL 占位未动（fill round 2026-12-06 晚）。
未 commit、未 push、未跑 `lint --write`，未碰推循环/stash。

## 源码修复（前任，2026-12-05 ~16:20 UTC）

### R1 — ты/вы ×3 → вы-form（round1 方向，de-ru 先例）
- `content12.py:217,223`（P2 invite box）：«А ты? В эти выходные будешь делать кимчи? Напиши два предложения по-корейски и пришли нам.» → «А вы? В эти выходные будете делать кимчи? Напишите два предложения по-корейски и пришлите нам.»
- `content34.py:60,66`（P3）：«А ты? Что ты больше всего хочешь увидеть…» → «А вы? Что вы больше всего хотите увидеть… Напишите… пришлите нам.»
- `content56.py:63,69`（P5）：«А ты? Какую новую песню ты больше всего хочешь услышать…» → «А вы? Какую новую песню вы больше всего хотите услышать… Напишите… пришлите нам.»
- 标题 «당신은? А вы?» 本已是 вы，未动。改后 `grep -c "А ты" content*.py` = 0（5 文件全 0）。

### R2 — ABSTRACT.txt 重写（round1 方向，按核心 zh-cn 原意）
- «открывается на 52 дня» → «длится 52 дня»（Q139 key 措辞）
- «Каннын и Кванджу встречают лучшее время для кимчжана» → «в Канныне и Кванджу наступает лучшее время для кимчжана»
- 悬空 «а также результаты AAA, 150 упражнений от A2 до B2» → «а также итоги AAA; 150 упражнений от A2 до B2»
- 其余逐字未动。ABSTRACT.txt 655 B（原 675 B）。

### R3 — 4 个框标题补全（round1 方向，缩短措辞 + tsize 20）
框标题 23pt bold 单行不换行；栏框内宽 386.5 px（`bslib4.py:208`）。以本版 `svglib.text_w` 实测 advance width 后定稿：
- P1 `content12.py:45`：«Пятница» → «Пятница в цифрах»（370.6 px @20）
- P2 `content12.py:183`：«Открытия» → «Открытия склонов»（355.3 px @20）。round2 建议全文 «Календарь открытий горнолыжных склонов» 实测 720.3 px @23，任何可读字号都放不下；«Календарь открытий» 381.8 px @20（仅 4.7 px 余量，太紧）。韩语标题已有 스키장 개장 달력，ski + openings 语义无损。
- P2 `content12.py:189`：«Кимчжан» → «Календарь кимчжана»（369.8 px @20）
- P3 `content34.py:32`：«Афиша культуры» → «Календарь культуры»（365.3 px @20）。«Культурный календарь декабря» 556.8 px @23、«Культурный календарь» 393.0 px @20（超宽）；December 由韩语 12월 承载（同 round1 «Числа молодёжи» 去 12월 先例）。
- 四框统一 `tsize=20`；四标题均 ≤ 370.6 px，余量 ≥ 15.9 px。

## 渲染（续作，2026-12-05 17:57–18:11 UTC）

- 前任 17:44:41Z 取锁（token `ko-ru-fix1-20261205T173417Z-pid-83966`），run.py rc=0、dump_reg.py rc=0，render.py 进行中被 17:54:29 运行时重启杀掉。
- 续作复核：holder pid 83966 已死、无 ko-ru render 进程、owner.txt 仍为前任 token，遂按 stale 锁规则移除本版自己的旧锁；17:57:28 重起 `wait-and-render-ru3.sh`，其间另一等锁者先取锁，18:06:35Z 取到本版新锁（token `ko-ru-fix1-20261205T175728Z-pid-3640`，可用内存 1505 MB），全流程重渲染，18:11:56Z 释放锁。run.py / dump_reg.py / render.py / webpdf.py / textmd.py / append_answers_b2.py 全部 rc=0，无 FLOW OVERFLOW，TOTAL 150。
- 渲染前复核源码：R1/R2/R3 三处仍在；R4 未动（`content56.py:31` 나와요×3 + 발매돼요×1；`content34.py:20` 개봉해요×2 + 개봉할 예정이에요×1）；TO-FILL 未动（«인쇄 시점에 채워요» content34 ×2、content56 ×1）；textmd.py md5 仍 `b6efd893d31469da3fa74a4b869e79fa`。

## 成品指纹（fix1 渲染后，实测 2026-12-05 18:11 UTC）

- 印版 `Lucerna-VOL7-ko-ru.pdf`：67,581,452 字节，SHA-256 `8027676cce7fc963471c336839a8f8b3b7f924668536a30e57ad41f5ecdaa4de`
- 网版 `Lucerna-VOL7-ko-ru-web.pdf`：3,811,095 字节（< 7 MB），SHA-256 `1496b7ca12d72ae24d1bcc32b1d835505e02b155530b2b36cd28e5e8d6182b41`
- 文本导出 `2026-w50-ko-ru.text.md`：44,621 字节，1,153 行，SHA-256 `7b55bf86763201a922b7617d1bbf97691c1428e84fa27fce68b68eb817dac292`
- 文字层：pdftotext 印版/网版三模式逐字节一致（default 59,415 / 59,415；-layout 109,557 / 109,557；-raw 58,402 / 58,402）
- 8 张卡面（render.py 18:09–18:10 UTC 重生成，1950px PNG）：
  - `cards/p1-pyoji.png` SHA-256 `725fbfc1c93188ece7e9b579e75d347199b0fb4b63494058e76bc44c9095b028`
  - `cards/p2-saenghwal.png` SHA-256 `7cac4a566634a5b5c4accf2b943ce513da0d0fa5c138870a404b3a21a1ced7d1`
  - `cards/p3-munhwa.png` SHA-256 `ad6ddc2d08247e8ca69d588c362dc02fe7644d80a44963a3e7243bd491c47fdb`
  - `cards/p4-seupocheu.png` SHA-256 `3e62baa8bcabd95d0282ff32376d7709db10e67766e28f0721f6c9d589589a9f`
  - `cards/p5-cheongnyeon.png` SHA-256 `bb17057b66ad7e4a5a509a814f3ff749ce4eb3660e8d0b6e9c2589d6c9ded516`
  - `cards/p6-gipi.png` SHA-256 `ce4cd21a05972b6b9a5288ad20b0897740f1a19f847ea868407c1de0bbb23840`
  - `cards/p7-mal.png` SHA-256 `f09995640c5955fe2ebbb98ae32de4a6b22991504a47bd2f8b661f72559073db`
  - `cards/p8-siheom.png` SHA-256 `e2598a1ce3b2208361505748694f37e76fb48f5266950bedb240ad7fb5cbf3d0`
- fix1 前基线（round2 核验，已作废）：印版 67,581,154 B `7545f5da338128ee45338fa675d0590309cb76d0a0658af37368c1efed7dbf30`；网版 3,810,835 B `089ae6809d1ac5a69a74813a7c59a75574136ebb4ad5660824ff73c3b2e0eaa8`；`.text.md` 44,537 B `b97caee72070dae3b7ea7eb7691441f5aef31d5f9ef9e7049bb23f094cd2563e`

## 门禁（`run-gates-fix1.sh`，2026-12-05 18:12–18:15 UTC，全过）

`ALL GATES ko-ru fix1 DONE 2026-12-05T18:15:50Z`；27 个 RC=0，无非零。日志：`hidden_files/w50/scratch-ko-ru-fix1/gates-ru.log`。

- freeze baseline + diff vs `svg-prefix-fix1`：仅 R1/R3 词串增减（P1 «в/цифрах»、P2 «Календарь/склонов/кимчжана» + вы-form、P3 «Календарь» + вы-form、P5 вы-form）；CJK 各页总数不变，latin_added 0
- p8 extract / compare vs 基线 / self：全过（TOTAL 150）
- keycheck、occlusion（selftest + 全版）、boxtitle（R3 四标题 0 DEFECT）、spill、check_core、check_gloss、f5_svgcheck、f8_check2、p8_fontsize、sweep：全过
- pdftotext print-vs-web ×3 模式：逐字节一致（见上）
- verify_products、check_p8d：全过
- `.text.md` diff（pre-fix1 → fix1）：恰好 7 行改动——4 个框标题（R3）+ 3 处 ты→вы（R1），其余一字未动

## 未做事项

- R4 时态未动（核心层另案，待 core-ko）；TO-FILL 未动（fill round 2026-12-06 晚）。
- 未 commit、未 push、未跑 `lint --write`，未碰推循环/stash，未碰其他版。
- 本版无 WEEKLY-KIT.md（ko-ru 从未建 KIT；ko-en 的 KIT 也只到 §7，无 §9），故无 KIT §9 可更新；本 FIX1-LOG.md 为版内唯一修复日志。
