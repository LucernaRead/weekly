# 校对报告 round3 — 2026-w50-ja-nl（日语→荷兰语，M1 fix 后重校）

- 校对员：W50 ja-nl round3（独立于 M1 builder）
- 校对时间：2026-12-07 08:20–08:30 UTC
- 结论：**FINAL — 0 issues。M1 后定稿。**
- 校对范围：M1 重渲染后三产物（print / web PDF / .text.md）+ 源码 5 文件 + 8 张 SVG，对照 M1 后核心 core-ja；全部机械门禁独立重跑；全部 150 题重推；M1 14 处逐层核验；时态一致性全扫；P1/P5/P7 目检。
- Round2 的 FINAL 确认已被 M1 重渲染作废；本轮为 post-fix 确认。未做：无 commit / push / lint --write / 源码修改；无重渲染（未取 render 锁）。

## 0. 三产物 SHA 重测（与 M1 基线逐位一致）

| 产物 | SHA-256 | 大小 |
|---|---|---|
| print `Lucerna-VOL7-JA-NL.pdf` | `e887243c23ca5df66102ee14526c795d00246034412a09d5ad4242d8c4ebf65d` | 19,430,122 B |
| web `Lucerna-VOL7-JA-NL-web.pdf` | `edcd687ed43f5b9a01852b2a1d647f3d6e5e4b047cf8cc92c3aee6f75a576769` | 2,364,135 B（< 7MB ✓） |
| `2026-w50-ja-nl.text.md` | `261b42d211409626d1d421444b4bc38f459ffb68831754f591fcdfe49347bc06` | 53,240 B，3992 行 |

核心对照亦一致：core-ja print `c74bb155…` / 19,578,412 B、web `6f80eda6…`、text `a3bc85ac…` / 52,006 B。KIT §3 三行 SHA/字节/行数与本轮实测逐位一致。

## 1. M1 核验（14 处，源码 / SVG / print / web / .text.md 五层全在位）

| 位置 | 改后形态 | 层核验 |
|---|---|---|
| content12.py:27 封面横幅 | 発表されました | ✓ |
| content12.py:40 P1 第1段 | 発表されました ×3 | ✓ |
| content12.py:42 P1 第3段 | 発表されました | ✓ |
| content12.py:54 练习1题干（键 1） | 発表されました | ✓ |
| content12.py:58 练习3题干（键 7） | 発表されました | ✓ |
| content12.py:127 P1 mini-feature | 発表されました | ✓ |
| content12.py:151 Q7（键 A） | 発表されましたか | ✓ |
| content12.py:76 趋势框 | 31組が挑んだ | ✓ |
| content7.py:33 P7 B1 导语 | 発表されました | ✓ |
| content7.py:116 P7 引言 + 荷兰语 gloss | 発表されました / `werd bekendgemaakt` | ✓ |
| content56.py:17–18 P5 导语 | 開かれました / ありました | ✓ |

五层计数完全一致：`発表されました` ×10、`挑んだ` ×1、`werd bekendgemaakt` ×1（源码 occurrences / SVG occurrences / text.md / print raw / web raw 均为此数）。键未变：ex_audit 重推 Q1=1、Q3=7、Q7=A。

**KEEPERS 仍为将来时（未误改）**：content12.py:64（今年の漢字练习，12月14日）、:173（slot-6 冬奖，12月10日）、content7.py:123（今年の漢字引言）。text.md 剩余 `発表されます` ×4 逐行核对均为 keeper（L220 漢字练习、L2411 冬奖、L2933 漢字练习 P7、L3090 漢字引言）；荷兰语 `wordt bekendgemaakt` ×3 亦全为 12月14日 keeper（content12.py:63、content7.py:123、content8.py:30）。其余源码将来时同为 keeper：content7.py:56（漢字练习）、content56.py:133（冬奖 12月10日）、content34.py:21（漢字 12月14日）。

## 2. 时态一致性全扫（CLEAN，无其他已发生事件用将来时描述）

text.md 全部 `されます`（11 处）逐一裁定：除 §1 的 4 个 keeper 外，余为 12月10日冬奖支給されます（×3）、FNS 第2夜 12月9日放送されます、紅白 12月31日放送されます——均为真将来。其余将来形：`開かれます` ×2 为 GP Final 12月10日重庆；`始まります` 为年賀状 12月20日、J1 冬休 12月19日、J1 2027年2月13日再开、敗者復活 12月20日 15时——均为真将来；P3 正文第1夜已为 `放送されました`。荷兰语 `wordt` 仅见于 12月10日冬奖 / 12月14日漢字 / FNS 12月9日 / 紅白 12月31日；`zal/zullen/gaat` 0 命中。Q74 题干 `ライブビューイングは、全国 ___ 館のイオンシネマであります` 为现在时系词、与 core-ja content56.py:96 逐字相同（核心共用措辞，考数字 98，非“即将发生”的通告），不记缺陷。

## 3. TO-FILL 恰为 2 处

源码 content12.py:174（slot-6 冬奖平均额）+ content56.py:20（M-1 敗者復活）；text.md L553 / L2007 对应一致。`___` 76 处全为练习填空。

## 4. 门禁（独立重跑，全绿；日志与产物存于 `scratch-ja-nl-round3-dec06/`）

`run-gates-r3.sh`（改编自 round2 脚本，TAG `r3-nl`），`rc=0`，`== ALL GATES r3-nl DONE 2026-12-07T08:23:08Z`。freeze baseline 重建跳过（有据）：源码 mtime 2026-12-06 18:00 UTC < 渲染 23:45–23:46 UTC，三产物 SHA 与 M1 基线逐位一致，M1 已在 23:47 对同一批源码与产物跑出 baseline 8/8。

| 门 | 本轮重测 | round2 / sync 值 | 比对 |
|---|---|---|---|
| ex_audit TOTAL | 150（A2 48 / B1 75 / B2 27） | 150 | ✓ |
| freeze diff vs core | CJK 18 / Latin 418 | 18 / 418 | ✓ 一致 |
| p8 extract | 150/150 | 150/150 | ✓ |
| p8 compare vs core | CLEAN，keydiff [137–140]（荷兰语译文，预期） | 同 | ✓ |
| p8 compare self | CLEAN，keydiff [] | 同 | ✓ |
| occlusion | 0 flags | 0 | ✓ |
| checks.py | BARE 2，KINSOKU 0（见 §6 观察） | 同 | ✓ |
| bandscan / sweep | 0 flags / 0 flags | 同 | ✓ |
| wrap-check R4 | 0 remaining（28/28） | 同 | ✓ |
| lines | 1213 | 1213 | ✓ |
| pdf-check print=web | 每页相等，total 27970（round2 为 27958；+12 恰为 M1 的 12 处 されます→されました各 +1 字，:76 挑む→挑んだ等长） | — | ✓ 已解释 |
| boxtitle | 0 DEFECT（44 titles / 525 lines） | 同 | ✓ |
| spill | 0 SPILL（36 boxes / 127 OBSERVE） | 同 | ✓ |
| verify_fanout_ja nl | problems=0 | 0 | ✓ |
| pdftotext 三模式 print=web | 51003 / 105690 / 50020 逐字节一致 | 同模式一致 | ✓ |
| verify-fill | problems=0 | 0 | ✓ |

- **freeze diff 裁定**：CJK 18 与 Latin 418 的构成与 round2 完全相同（填数引入的日文标点/词尾 + 荷兰语层），无 M1 新增差分——M1 改动与核心侧逐字同向，差分不变。
- P7 页脚净空：未改动，沿用 round1/round2 实测 39.9px。

## 5. 目检（print PDF 72dpi，M1 改动页 P1 / P5 / P7）

- P1：横幅 `12月1日（火）午後2時、東京會舘で発表されました。` 在位；趋势框 `2. M-1準決勝 — 3日（木）31組が挑んだ` 在位；Q1/Q3 题干过去时、Q6 keeper 将来时、Q7 `いつ発表されましたか` 均在位；无溢出、无遮挡。
- P5：导语 `16時から、東京のNEW PIER HALLで開かれました。全国98館のイオンシネマでライブビューイングもありました。` 在位；TO-FILL 敗者復活桥接保留在位；Q65–Q82 在位，无溢出。
- P7：B1 导语 `12月1日に、両方が発表されました。` 在位；引言 `「流行語の大賞は、1日（火よう日）に発表されました。」` + `werd bekendgemaakt op dinsdag 1 december` 在位；漢字引言 keeper 将来时 + `wordt bekendgemaakt op 14 december` 在位；`今週のフレーム Structuur` 标题在位；页脚清晰。
- P2 / P3 / P4 / P6 / P8 未被 M1 改动（content34.py / content8.py 仅 mtime 11:08 的填数版），round2 已目检，门禁重跑全绿，不重复贴图。

## 6. 观察（非 blocking）

- checks.py（Q51 时代共享 harness）内含硬编码探针句 `「流行語の大賞は、1日（火よう日）に発表されます。」`，M1 改为过去时后该探针 PHRASE/BARE 由 1/2 变 0/0——探针过期，非产品缺陷；脚本仍 exit 0，KINSOKU 0。其余 7 条探针与 round2 完全相同。
- Round1 修复仍在位：宝くじ释义 `Lot dat uitbetaalt bij de juiste cijfers`（源码 + p2 SVG 各 1 处）、P7 标题 `今週のフレーム　Structuur`（全角空格，源码 :84 + SVG）、FIX1 `2戦`（content56.py:155 + content8.py:80）、Q51 限定语（content34.py:199）；旧串 0 命中。
- Round2 §7 观察沿用：Q139 模范译文略写 `Nominaties: 5 november.`（content8.py 未被 M1 动）。

## 结论

**ja-nl 定稿（M1 后）。** 阻塞问题 0 条；观察 2 条（§6，均非 blocking）。
