# SYNC-LOG — de-sync-C（W50，C 组三版：de-zh-cn / de-zh-tw / de-ko）

同步刷新：core-de round7 定稿（2026-12-01，print
`ca9f8cdc29655ba35d3dc1571e1812244e99d736dd19c15c4e4af4f2f2467248`、
web `896e6717ac40999c29769bf0a08b3c4a354f78d1bc4a14f86daea54f604c243c`、
`.text.md` `370a0feb64f4c245dc499cf951d6c7c48eef5fa6c646809b90a3db3df72fd568`；
接续员 2026-12-02 04:08 UTC 实测，核心未动）→ 三版 de 扩散版。
执行：de-sync-C 接续，2026-12-02 04:07–04:27 UTC（前任已完成内容同步与
zh-cn/zh-tw 渲染、ko print 渲染；接续员核验、补 ko web PDF、重导三版
`.text.md`、重跑全部标准门禁、写本日志、更新三版 KIT）。

## 核心改动落地（fix1–fix4）

| 改动 | 位置 | 新文 |
|---|---|---|
| fix1 | P2 正文 / P2 框 / P2 Achtung 段 | Donnerstag, dem 10. Dezember（×3） |
| fix2 E1 | P6 | 560,92 出自 Haushaltsausschuss Beschlussempfehlung（Drucksache 21/9062）；已表决 555,94 Mrd. |
| fix2 E1 | P7 金句 7 | „Wer 560,92 zitiert, zitiert einen alten Stand.“ + 读者语 gloss |
| fix2 E2 | P4 | DFB-Pokal「Das Achtelfinale wird am 1. und 2. Dezember gespielt」 |
| fix2 E3 | P6 + Q91 | Bundesrat「befasst sich am Freitag, dem 18. Dezember … Zustimmung nicht nötig, nur Einspruch」；Q91 键 A |
| fix2 E4 | P5 词框 + Q75 答案注 | der Pfeil — der Wurfpfeil |
| fix3 | P4 | 手球：Deutschland spielt am Freitag；die Ergebnisse erscheinen in VOL.8 |
| fix4 | P5 框题 | WRAPPED & DSCHUNGELCAMP 24→23pt |

读者语注按 B 组先例译出（不用德语原文）：

| 版 | Q75 注 | Q91 注 | P7 gloss |
|---|---|---|---|
| de-zh-cn | 飞镖 | 日期已定 | 560,92 不是决议。 |
| de-zh-tw | 飛鏢 | 日期已定 | 560,92 不是決議。 |
| de-ko | 다트 | 날짜 확정 | 560,92는 결정이 아니에요. |

另按各版 round1：P7 工具箱 `die Kerze = 蜡烛 / 蠟燭 / 양초`（旧
`蜡做的光 / 蠟做的光 / 밀랍으로 만든 빛` 已删）。

## 方式

手术式精确字符串替换（`scratch-de-sync-C/apply_sync_C.py`，每处 old
恰出现 1 次，断言通过；ko 版首轮曾因一句全角句号旧串断言失败，
后已按实际旧串修好并重跑）。未重跑 `apply_fanout_de.py`。
`work/` 副本（zh-cn/zh-tw/ko）原为同步前快照，接续员已把
content56.py、content7.py、render_serial.py 按版目录同步
（diff 现为空）。内容一致性由 `verify_sync_C.py` 独立核验：
接续员 2026-12-02 04:08 UTC 重跑，**78 项全过**（fix1 星期四 ×3、
E1/E2/E3/Q91 键 A、E4 Pfeil gloss、fix3 手球 spielt、fix4 框题、
各版新注在位、全部旧串 0 残留；唯一残留 `spielte` 为 Q118 选项 C，
语法练习题，有意不动，与核心一致；其余 Mittwoch 均为正文合法内容，
如欧冠赛程与 Spotify 预测句）。

## 渲染记录

- de-zh-cn：`run.py` rc=0、TOTAL 150、零 OVERFLOW；`render.py` +
  `webpdf.py` 2026-12-01 22:29–22:30（print 22:29:59、web 22:30:50）。
  接续员 04:11 重跑 `run.py` rc=0、150 题、0 OVERFLOW，SVG 汇总
  `d8e7a268429c96cc` 不变；04:14:29 `export_de_c.py` 重导 `.text.md`，
  SHA 不变。
- de-zh-tw：`run.py` rc=0、TOTAL 150、零 OVERFLOW；`render.py` +
  `webpdf.py` 2026-12-02 01:39–01:41（取锁 01:38:33，首轮 20 分钟
  超时后第二轮取锁成功，锁按 token 校验释放；print 01:39:42、
  web 01:41:15）。接续员 04:12 重跑 `run.py` rc=0、150 题、0 OVERFLOW，
  SVG 汇总 `13a62fa95454f085` 不变；04:14:38 重导 `.text.md`，SHA 不变。
- de-ko：`run.py` rc=0、TOTAL 150、零 OVERFLOW；`render.py`
  2026-12-02 01:57:38 取锁、01:58:46 rc=0（print 01:58:45），随后
  `webpdf.py` 进行中被取消，web PDF 仍为 12-01 02:19 旧版。
  接续员 04:13 重跑 `run.py` rc=0、150 题、0 OVERFLOW，SVG 汇总
  `ebdcbe3d3c407caf` 不变；04:14:51 重导 `.text.md`，SHA 不变；
  04:15:44 起 `ko-webpdf-driver.sh` 等锁（锁主 ko-fanout-A-en →
  en-es-fix1 轮转），04:20:12 取锁（token
  `de-sync-C-2026-12-02T04:15:44Z`，noclobber 原子建锁、读回校验；
  取锁时可用内存 868MB ≥500MB），仅跑 `webpdf.py`（print 已是
  同步后成品，不重渲），04:22:36 rc=0，04:22:38 按 token 校验释放。
  无删他人锁、无 stale 删除、时间戳可解析。
- 渲染前均查 `free -m`（接续员实测 560–1277MB，<500MB 时只轮询等待，
  不开渲染；04:07 初查仅 310MB，故先做核验与重导、后取锁渲染）。

## 门禁（接续员 2026-12-02 04:19–04:27 UTC 全部独立重跑）

| 门禁 | de-zh-cn | de-zh-tw | de-ko |
|---|---|---|---|
| freeze baseline | 8/8 ✓ | 8/8 ✓ | 8/8 ✓ |
| freeze diff（core vs 版） | rc=0；新增 CJK 2140、Latin 231；旧德语串 0 残留 | rc=0；新增 CJK 2142、Latin 231；旧串 0 残留 | rc=0；新增 CJK 2430、Latin 223；旧串 0 残留 |
| p8 extract | 150/150 ✓ | 150/150 ✓ | 150/150 ✓ |
| p8 compare | CLEAN，missing=[]、extra=[]、keydiff=[] ✓ | CLEAN ✓ | CLEAN ✓ |
| occlusion_audit | 自检 OK，0 flags ✓ | 自检 OK，0 flags ✓ | 自检 OK，0 flags ✓ |
| boxtitle_check | 0 DEFECT（35 titles, 300 body lines）✓ | 0 DEFECT（35 titles, 300 body lines）✓ | 0 DEFECT（43 titles, 427 body lines）✓ |
| spill_sweep | 0 SPILL，84 OBSERVE ✓ | 0 SPILL，84 OBSERVE ✓ | 0 SPILL，106 OBSERVE ✓ |
| sweep_text_overflow | 0 flags ✓ | 0 flags ✓ | 0 flags ✓ |
| 冻结裁决 adjudicate | 工具 FAIL，人工 PASS：Layer B 渲染串 0 未解释；Layer A 仅 3 删 + 4 增，全部是本次同步有意的新译文 | 同左（繁体新译文） | 同左（韩语新译文） |
| print/web 文字层 | 各 8 页，各 46,757 B，pdftotext 逐字节相同 ✓ | 各 8 页，各 46,757 B，pdftotext 逐字节相同 ✓ | 各 8 页，各 48,476 B，pdftotext 逐字节相同 ✓（见注） |
| P8 最小字号 | 9.75pt ✓ | 9.75pt ✓ | 9.75pt ✓ |

注：ko 的 PyMuPDF 位置排序逐页比对报 P8 差 4 字符（print 18,169 /
web 18,173），实测为同一折行处空白符重排——去空白后逐字相同
（非空白字符 7579 = 7579），pdftotext 48,476 B 逐字节相同。
按 SOP 附则四验收口径（pdftotext 字节 > 0 且与 print 一致）通过。
zh-cn/zh-tw 的 PyMuPDF 比对 8 页全同。

门禁日志：`hidden_files/w50/scratch-de-sync-C/`（`gates-C-rerun.log`、
`gates-{zh-cn,zh-tw,ko}.json`、`pdf-gates-C-rerun.log`、
`pdf-gates-{zh-cn,zh-tw,ko}.json`、`freeze-c-*.json`、
`adjudicate-*.log`、`ko-webpdf.log`、`*-run3.log`、
`export-*-run3.log`、`verify_sync_C-rerun.log`）。

## 最终文件（2026-12-02 04:27 UTC 实测）

| 版 | print PDF | web PDF | .text.md |
|---|---|---|---|
| de-zh-cn | `Die-Lucerna-VOL7-de-zh-cn.pdf`：15,653,992 B，SHA-256 `ae2fae9cae61ac3e07d1a80181762ca2f7669171cfd27a77a0426cf21168e7ff` | `Die-Lucerna-VOL7-de-zh-cn-web.pdf`：1,997,653 B，SHA-256 `af7c2b445dd7fb7c0960a67e81f369ac44539245228c5042b461f739c60ed745` | `2026-w50-de-zh-cn.text.md`：45,983 B，1193 行，SHA-256 `3dd069b9bc9601bf5226ae76cda5340a04334f717e26e7b587076c60526b190b` |
| de-zh-tw | `Die-Lucerna-VOL7-de-zh-tw.pdf`：16,111,865 B，SHA-256 `e00a13c8885b416441018a5ea3c6b7f9ed64ecebed8c29577a432fe503b66ffd` | `Die-Lucerna-VOL7-de-zh-tw-web.pdf`：2,129,683 B，SHA-256 `8999eed1d04681117ea9fedf6d6454ef35e3444958f0a1c41db7035cb2f8fa31` | `2026-w50-de-zh-tw.text.md`：45,984 B，1193 行，SHA-256 `578b1889bc1ae6fc520ec66995cb4aeff55611760a09a51ea1dfc7529257ebff` |
| de-ko | `Die-Lucerna-VOL7-de-ko.pdf`：16,539,695 B，SHA-256 `1ac61998eab381f71dce3717bad8773f53040e53f4bae9853ea29ecd244834ad` | `Die-Lucerna-VOL7-de-ko-web.pdf`：1,954,446 B，SHA-256 `0a0d405c7daf58952ef9d65c63fc20c976df7fdefff2135b347d1641141c7d9e` | `2026-w50-de-ko.text.md`：47,597 B，1191 行，SHA-256 `7f02da834648c2d7ddc6160307d4c3f280ce3295b63b40681dc69e589da0f22c` |

### SVG SHA-256（freeze baseline 8/8 自复现后实测）

de-zh-cn：p1 `a723168120abe5d76e8786d228ec9cc73394c62fa40688b182246621d2d8eef8`、
p2 `973faf35a510748f3b81357931807f1bbc86d1ec9c86300e8a9336de98e5244b`、
p3 `83c24023735d3741ec7325b6386627576d32ebc2e64d89bc874cb47e586fb610`、
p4 `6e4c26518a7f647603a44afe4752d40050ad9159bfe2c67df32f7123f2886cdb`、
p5 `74c75958adb95418b1650107a31794e45639c8149b9c7b9f68fdad3f5c86f884`、
p6 `aebe040bdbeb2e5a0ce73b19caffb98e9d4d7c6a3f6d8420b4d85d733f457c7a`、
p7 `97f60d43d0bdaceed2a10360ac0d664d847df8f61410c64ab37fe73a2cf1e037`、
p8 `7f405246ce08bb0426357c15a08912b2088c77ccd510e944ff65dca1a03f0e92`。

de-zh-tw：p1 `8d6acd611b63e791e92490c4da6ec70de425f0f093badc58f6e632c2f09803cb`、
p2 `2d990b0138ede303b90a85bda258e38a4cf1ad6dfdbe9e61d11f652155de9192`、
p3 `a05f1c50f1ebcaec21356610f81c260bfa1334fb9dbbd81e6281386d6c55ba3d`、
p4 `433cb44d1310032d33cda66ab14a83ba4dec37f39fd53e44d285dd629a9cb7f2`、
p5 `67b973b505ebfe60f3a87c2826d702d0dffeb98baff603e4e440e237bf732b35`、
p6 `77fe266483d5e4bbacf00f83a286638d5e7b3ee0f617dd30ad547324a3a96731`、
p7 `a9ca31a817c3d36c9d82d179434f11f204d632fbc35534ac569f0de4bccb3077`、
p8 `d5bf8d02cd3560729f7e8af27796bd8274ddedbf39b9b7875cb31afbc3a3afc6`。

de-ko：p1 `7a1c2a68080ada88e4c987b3f3db84c7949f2b23c9812ffae77aee865d3acf47`、
p2 `3115c8b48e796fbfe9250f75d89af4d42cec9d2303948b4af28da0c18208ed6a`、
p3 `92dc5c092b7286e81a085429f2f7a7404e7e060a091ddfc28b731589559ad11b`、
p4 `c945309140e2881ef5f85a4a3ad4969b11160ca46f0e878f9acd444ef142a9bd`、
p5 `fee658725f77e09d968518f7b77827cf811c2b5302619275f05535eb3436afd3`、
p6 `a9eba9e076b83de4e17f5d295954997168028b5f30bafd593f001771109057a4`、
p7 `91033607f7f9e8e0a9de376968c65cbdd2d7cfc216204548126011155079f68d`、
p8 `6bea61e68130aac5bf82c74aba48a00b4a38d85422b10db420c7b0e12ff8fe17`。

## 未改事项（留给协调员 / 重校轮）

1. **ABSTRACT「555.94 亿欧元」**：核心裁决由填数轮统一修，本次不动
   （三版 ABSTRACT.txt 未动）。
2. **TO-FILL 9 项**：第 3 项（手球结果仍未出，措辞已按 fix3 改）、
   第 7 项（联邦参议院日期已填：2026 年 12 月 18 日周五全会，Q91 键 A）
   已在三版 KIT 中更新；其余项与核心同数，原样保留。
3. **同步完不等于定稿**：各版 round2 全量校对由协调员另派（SOP §8.4）。
   本轮未跑 insert.py，未 commit，未 push，未跑 lint --write，未发 Discord。
   KIT 已同步更新：zh-cn/zh-tw 两版前任已更新、接续员核对无误；
   ko 版由接续员补更新（见 KIT「同步」一节）。
