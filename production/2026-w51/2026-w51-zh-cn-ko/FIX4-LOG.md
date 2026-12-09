# FIX4-LOG — 2026-w51-zh-cn-ko · ABSTRACT 一词修复（round-4 唯一问题）

- 版：`2026-w51-zh-cn-ko`（简体中文目标语 × 韩语读者母语）
- 日期：2026-12-08（EST 18:32 派单，round-4 fix agent）
- 依据：coordinator 盘上核实 + round-4 校对报告 `proofread-round4.md` §6 Defect 1

## 缺陷

`ABSTRACT.txt:1` 写着 "설상 월드컵과 CBA"，但本期 P4 事件是雪橇世界杯（luge，延庆）。

- Luge 是冰道雪橇项目（썰매/빙상 종목），不是 설상（滑雪/单板）项目；标准韩语词是 "루지 월드컵"。
- 本期正文本身一律用 루지：`2026-w51-zh-cn-ko.text.md` 中 루지出现 4 次（行 1796、1938、2173、5547）；P4 中文正文用 "雪橇世界杯"（延庆，北京冬奥会场馆）。
- "설상" 在全版构建内容中仅出现 1 次——只在 `ABSTRACT.txt` 里（core-zh-cn 中无；版目录内其他出现均在校对记录/旧 FIX 日志对该缺陷的引用中，非构建内容）。其他 W51 ABSTRACT 均无 "설상"。
- 摘要是读者可见内容（frontmatter/SEO），这是真语言错误，与 round-3 的 "중찬" 同类。

## 修复（唯一改动）

只改 `ABSTRACT.txt` 一处：

- 改前：`… 중식의 유네스코 등재, 설상 월드컵과 CBA, 대학원 입시와 …`
- 改后：`… 중식의 유네스코 등재, 루지 월드컵과 CBA, 대학원 입시와 …`

即 "설상 월드컵" → "루지 월드컵"。未改任何其他文件；未重建（ABSTRACT.txt 不进 PDF/text.md）。

## 新 ABSTRACT SHA（修后）

- `ABSTRACT.txt`：328 B（不变），SHA-256 `dfee8aee83c3cd9d104474dfc9b426781f71c393c3a18f73ca28457e3d9627cd`
- 旧 SHA：`9b58b3e8b8055a826690bd98dbc92dc4cf88ee4ed1b6db91d5cccaba4b515823`（328 B）
- 修后 `설상` 在 ABSTRACT.txt 中出现 0 次；`루지 월드컵` 出现 1 次。

## 其余三件未变 SHA 复核（修后实测，与任务给定值逐项一致）

| 文件 | 字节数 | SHA-256 | 结果 |
|---|---|---|---|
| `2026-w51-zh-cn-ko.text.md` | 50,661 B | `88686a6b6fd812828e4c40685e266289f8a29b9b1626a5faff236cd1feb4a128` | 未变 ✓ |
| `Lucerna-VOL8-zh-cn-ko.pdf`（print） | 26,436,519 B | `7ded0df305d89c2a73f2e055a0f781bd2872374172613f11da03cf38bd42b98a` | 未变 ✓ |
| `Lucerna-VOL8-zh-cn-ko-web.pdf`（web） | 3,137,166 B | `13ce6ac79194377d1fd771f881347be2cb8027e1ab4c21ee91d4a50ef3492cbc` | 未变 ✓ |

## 未动项

- 未改核心 `core-zh-cn/`（只读，仅 grep 核查，无写入）。
- 未碰其他版；未做任何 git 操作；未发布；未碰 weekly-direct；未删任何东西。
- scratch：本日志位于 `hidden_files/w51/scratch-fix-zh-cn-ko-abstract-r4-dec08/FIX4-LOG.md`。

## 下一步

修完后由 coordinator 另派全新 round-5 全量校对（SOP §8）。
