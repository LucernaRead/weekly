# WEEKLY-KIT — La Lucerna · VOL.6 · スペイン語（日本語解説版 2026-w49-es-ja）

刊期：2026-11-30（月）〜2026-12-06（日）。目標語：スペイン語（es）。
読者語：日本語（ja）。構築者自查本（builder self-check）であり最終定稿ではない
——最終定稿は独立校対員が判定する。未 insert、未 push、核心未改。

## 1. 規格

- 版式：8 ページ、4 欄、1950×2700 px/ページ。SOP §1.1（新聞紙 #fbfaf6、
  書衣緑 #37402f、オリーブ #46581f、等級バッジ A2 #5c6e30 / B1 #46581f /
  B2 #37402f）。刊名 La Lucerna。VOL.6（台帳 `production/volumes.json`）。
- 核心 `production/2026-w49/core-es/`（zh-cn 読者版、填数輪＋独立校対
  第四輪 PASS）を丸ごと複製し、解説層のみ日本語で原生重写した。
  スペイン語本文・題干・選択肢・数字・答案鍵は凍結（翻訳題 137/138 の
  読者語訳鍵と 150 の開放題注のみ読者語、W53 es-ja 先例どおり）。
- ファイル：`content12.py`（P1+P2）、`content34.py`（P3+P4）、
  `content56.py`（P5+P6）、`content7.py`（P7）、`content8.py`（P8）；
  `bslib4.py`（頁脚・訳注接頭辞を日本語化）、`svglib.py`（JP 字形：
  TTC index は JP 面を選択、family は Noto Serif/Sans CJK JP、
  `_D5_READER="cjk"`、kern-off 度量＋禁則処理を W53 es-ja から移植）、
  `run.py`、`render.py`（出力名に `-es-ja` 後綴、web は
  `tools/webpdf.py`）。
- 練習：実測 150 問（統一番号 1–150、登録表から答案生成）。
  級別 A2 47 / B1 75 / B2 28。ページ別 P1 10、P2 18、P3 18、P4 18、
  P5 18、P6 18、P7 12、P8 38。モデル文 99 語（実測）。
- P8 答案最小字号：10.12 pt（print/web 一致、SOP §1.1 下限 9.75 pt 以上）。
- 出力：print PDF `La-Lucerna-VOL6-es-ja.pdf`（CairoSVG 全量描画、8 ページ）；
  web PDF `La-Lucerna-VOL6-es-ja-web.pdf`（`tools/webpdf.py`、文字層あり）；
  テキスト書き出し `2026-w49-es-ja.text.md`（SVG 生産源から読み順に書き出し、
  PDF からの逆抽出ではない）；`ABSTRACT.txt`（日本語 1 行、ASCII 二重引用符なし）。

## 2. ページ別内容（核心と同一、解説のみ日本語）

- P1 表紙（A2）：「España votó el 29-N」。29-N 総選挙（PP 9.203.551 票 /
  132 議席、投票率 79,52 %、絶対多数 176 に単独到達なし、PP＋Vox＝184、
  UPN-PP 加えて 186；議席は公式集計、得票・投票率は内政部暫定 99,99 %、
  出典 JEC / Interior を紙面に明記）。今週の単語 «el puente»。
- P2 暮らし（A2）：今週の暦 11-30〜12-06、マドリードのクリスマスの灯り、
  El Gordo（12-22 抽選）。
- P3 文化（A2→B1）：Teatro Real が International Opera Awards 世界最優秀
  歌劇場賞を再受賞（11-21 ウィーン、2 回目）＋待降節・belén。
- P4 スポーツ（B1）：リーガ第 15 節全 10 試合（結果入り、計 44 ゴール、
  Atlético–Betis 5-6、Sevilla–Málaga 6-1、Athletic–Real Madrid 1-1、
  出典 LaLiga）、国王杯 2 回戦、チャンピオンズリーグ予告。
- P5 若者（B1）：スペイン TikTok（#gta6、«Dame Hombro»、Karol G
  «BbY WOW»、#larevuelta、試験シーズン）。
- P6 深掘り（B2）：29-N 結果の読み方（ドント式、3% 条項、350/176、
  世論調査 40dB / Data10 / CIS の教訓、結果表）。
- P7 ことば（A2→B2）：現在完了形／線過去と点過去／接続法、よくある間違い、
  今週の文 8 句（本号記事から一字一句）、読者の手紙（見本の手紙＋
  スペイン語・日本語二言語の延期開示 H-01：実際の手紙も P8 優秀作文も
  未着のため 2 つの約束は VOL.7 へ、受賞者は捏造していない）、次号予告。
- P8 練習と解答（38 問）：A〜H、答案はページ順、各問に日本語解説 1 文、
  モデル文 99 語。

## 3. 趨勢 / 事実出典・画像許可

核心 KIT（`core-es/WEEKLY-KIT.md` §4–§6）をそのまま継承し、再調査していない。
29-N 数字とリーガ第 15 節結果は核心の填数輪（2026-12-23、公式集計
JEC Acuerdo 567/2026＋内政部暫定、LaLiga 公式）による。
画像：P1 編集部線画投票箱（写真でない旨明記）、P3 1890 年 Teatro Real
版画（PD、Narciso Méndez Bringa、Wikimedia Commons）、P7 中世祈祷書
（PD）、P8 白鳥のペン（PD、Wikimedia Commons）。

## 4. 構築と門禁（実測、2026-12-23）

```sh
cd /home/hatch/workspace/weekly-direct/production/2026-w49/2026-w49-es-ja
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py
/home/hatch/workspace/weekly-git/tools/venv/bin/python \
  /home/hatch/workspace/weekly-direct/tools/occlusion_audit.py svg \
  --json <scratch>/occlusion.json
/home/hatch/workspace/weekly-git/tools/venv/bin/python \
  /home/hatch/workspace/weekly-direct/tools/p8.py extract \
  --p8 svg/p8-ejercicios.svg --total 150
/home/hatch/workspace/weekly-git/tools/venv/bin/python \
  /home/hatch/workspace/weekly-direct/tools/p8.py compare \
  --core-p8 <core-es>/svg/p8-ejercicios.svg \
  --edition-p8 svg/p8-ejercicios.svg --total 150
/home/hatch/workspace/weekly-git/tools/venv/bin/python \
  /home/hatch/workspace/weekly-direct/tools/freeze.py diff \
  --core-svg <core-es>/svg --edition-svg svg --json <scratch>/freeze-diff.json
```

- 描画ロック：`hidden_files/w49/render.lock.d/owner.txt` を原子作成＋
  pid 読み戻し確認、自分のロックのみ削除。描画前空きメモリ実測
  1,777 / 1,136 / 1,562 MB（≥500 MB 門）。同一プロセスで 2 版を
  連続構築していない（本版のみ）。
- `run.py`：exit 0、FLOW OVERFLOW / HEAD TOO WIDE 0 件、TOTAL 150
  （A2 47 / B1 75 / B2 28、ページ別 10/18/18/18/18/18/12/38）、
  MODELO 99 語、ALL DONE。
- `render.py`：print PDF 8,372,309 バイト；web PDF 907,116 バイト
  （`tools/webpdf.py`、文字層 48,395 バイト、<7 MB）。
- `occlusion_audit.py`：陽性対照 selftest OK、**0 flags**
  （初回 3 flags：P1 連休注の折り返しが罫線に接触、P7 今週の文 3 の
  日本語注が次句に重なった。注を短縮して再描画し 0 にした）。
- `p8.py extract`：noted set = 150 of 150。`p8.py compare`：**CLEAN**、
  missing=[]、keydiff=[137, 138]（読者語翻訳題の鍵のみ）。
- 150 問逐題鍵核対（text.md 答案行を核心と対照）：差は 137/138
  （日本語訳鍵）と 150（開放題注）のみ、他 147 問の鍵は核心と一致。
- `freeze.py diff`：追加 CJK 2,868 字＝日本語解説層。追加 Latin
  116 文字列は CJK 境界の断片・数字の再配置・家具であり、新規スペイン語文なし
  （Latin 語多重集合対照でも差分は解説層の数字・家具のみ）。
  ソース差分監査：content*/bslib4 の変更行は全て CJK を含み、
  スペイン語行は無変更。
- print/web 文字層：`pdftotext -layout` 両版 109,146 バイト、逐バイト同一、
  語多重集合 diff 双方向 0。両 PDF 8 ページ、1462.5×2025 pt。
- P8 最小字号 10.12 pt（PyMuPDF 実測、print/web 一致、850 spans）。
- フォント：print/web とも Newsreader＋UnifrakturMaguntia＋
  Noto Serif/Sans CJK **JP のみ**（SC 0 件、pdffonts 実測）。
  紙 #fbfaf6、バッジ三色、TO-FILL 残留 0（SVG/text.md/PDF）。
- 8 ページ描画図（cards/*.png）逐ページ目視：溢出・重なり・頁脚圧迫・
  豆腐なし、JP 字形を確認（P1 刊頭、P7 延期開示、P8 答案含む）。
- 全文自読：text.md 1,478 行を通読。中文解説残留 0
  （自読で見つけた P8 Q135 注の中文 1 件を修正し再描画済み）。
- 門禁ログ：`goals/lucernaread-social-media-operations/hidden_files/w49/scratch-es-ja/`
  （run.log、render.log、extract.log、occlusion.log/json、p8extract.log、
  p8compare.log、freeze-diff.log/json、gates.log、keycheck.log、
  source-diff-audit.log、print.txt、web.txt）。

- 修正輪（2026-12-23、独立校対 proof-es-ja F-01–F-03）：P8 答案 135 の
  成分注記を「時が先、動詞は2番目（時間状語＋述語＋主語）」に訂正、
  P1 目次 Pág. 7 行の題字を 15.5 pt に縮小（バッジとの間隔約 28 px）、
  P7 枠題を「ERRORES TÍPICOS　よくある誤り」22 pt に短縮。整期再描画し
  上記門禁を全て再実測（occlusion 0、p8 150/150・CLEAN、8 ページ目視、
  F-02/F-03 裁図再確認）。詳細は `KIT/FIX-LOG.md`。

## 5. 最終ファイル（実測）

- `La-Lucerna-VOL6-es-ja.pdf`（print）：8,372,309 バイト、
  SHA-256 `a4027eced83ba8c0301e329f6d57e2251c75a9cd09fa3263e7c3ea3b61e4eebc`
- `La-Lucerna-VOL6-es-ja-web.pdf`（web）：907,116 バイト、
  SHA-256 `4164136c52ee59c26b3ad21faad73d34ae16baff2ac6b9a1edf000eef55b1030`
- `2026-w49-es-ja.text.md`：47,795 バイト / 1,479 行、
  SHA-256 `189e02440bf1ab2b7e6e790a25e28238ef7afd6a3cc478556969714167afacf2`
- `ABSTRACT.txt`：424 バイト、1 行、日本語、ASCII 二重引用符なし、
  SHA-256 `ddf083226d4c35b1ae1a1f0cb1a8908e1328bbe0e3edf0ffba06e6ac96eeb5fe`
- SVG 8 件（`svg/p1-portada.svg` … `svg/p8-ejercicios.svg`）、
  cards PNG 8 件（1950×2700）、構築ソース一式、assets（核心と同一）。
- 未 insert、未 push、index.json 未変更、核心未改。
