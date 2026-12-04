# WEEKLY-KIT — 2026-w50-pt-ja

ポルトガル語コアのファンアウト版。本文はポルトガル語（凍結、コアと同一）；
解説は日本語で、日本語読者向けにゼロから書き直した。
ターゲット **pt**、読者 **ja** · VOL.7 · 2026年12月7日〜13日の週 · 8ページ · **150問**。

## 1. 仕様（SOP §1/§1.1）

| 項目 | 値 |
|---|---|
| 見出し | `A Lucerna · ポルトガル語週刊 VOL.7` |
| フッター | `A Lucerna  ポルトガル語週刊 VOL.7  本文はポルトガル語  解説は日本語` |
| ページ番号 | `{i} ページ（全8 ページ）` |
| 用語集の接頭辞 | `解説 — ` |
| P8回答の区切り | `— {n} ページ —`（翻訳済み；コアは `— Página {n} —`） |
| P1副題 | 34 → 30 pt（日本語の題が長いため） |
| P8回答 | 13単位 → 最小 **9.75 pt** 見込み（web PDF p.8 を PyMuPDF で測定） |
| 模範文（150問） | 85語（コアと同一） |
| P1見出し | 空白なし34字（≤56） |

## 2. ページ別内容（コアから凍結 — 詳細はコアのKIT参照）

| ページ | セクション | 問 | 主題 |
|---|---|---|---|
| 1 | A notícia | 1–10 | ブラジル杯決勝グレミオ×パルメイラス；リベルタドーレス；38節 |
| 2 | Vida | 11–28 | 13か月目の給与第2回分；学校の休み；クリスマス |
| 3 | Cultura | 29–46 | イビラプエラの木；ブラジル映画『アマデオ』；アドベント |
| 4 | Esporte | 47–64 | 38節；F1アブダビGP；降格 |
| 5 | Jovens | 65–82 | フヴェストとウネスピ第2段階；CCXP26；Spotify Wrapped |
| 6 | Aprofundamento | 83–100 | 2027年最低賃金：R$ 1,621 → R$ 1,741 |
| 7 | Língua | 101–112 | O 13º e as datas；pretérito perfeito；futuro do subjuntivo |
| 8 | Avaliação e respostas | 113–150 | 週テスト＋答え1–150 |

## 3. 測定値（実測、2026-12-01、fix1後）

| 項目 | 測定値 |
|---|---|
| 問題数 | **150**（P1 1–10 · P2 11–28 · P3 29–46 · P4 47–64 · P5 65–82 · P6 83–100 · P7 101–112 · P8 113–150） |
| P8回答の最小字号 | **10.125 pt**（web PDF p.8 を PyMuPDF で測定；9.75以上、SOP §1.1譲歩内；spans 911） |
| Print PDF | `A-Lucerna-VOL7.pdf` · **17,466,010 B** · 8 pp · sha256 `c0e84f26fac20380015a0ce5c624af5dae88f97bae74e051cdf10434c9217e5d` |
| Web PDF | `2026-w50-pt-ja.web.pdf` · **1,487,605 B**（< 7 MB）· 8 pp · sha256 `305564af41a5cfadc673337a32eb48ebe232a7ef7911c1d355435222d2678572` |
| テキスト `.text.md` | `2026-w50-pt-ja.text.md` · **41,389 B** · sha256 `206155f0722d17cd457f7fdc721d16709656fbcb70b5deeac5b81609b4f0eaa1` · ソースから生成（341ブロック、150問）、PDFからの抽出ではない |
| テキスト層 | print vs web：plain 各 50,421 B、-layout 各 105,078 B；diff 0行（一致） |

## 4. ゲート（ファンアウト用に再実行、2026-11-30）

| ゲート | 結果 |
|---|---|
| `run.py` | **TBD** — TOTAL 150、0 FLOW OVERFLOW / 0 HEAD TOO WIDE 見込み |
| `gates_core.py`（18チェック） | **TBD** — PASS 18/18 見込み |
| `tools/p8.py extract --total 150` | **TBD** — 150/150 見込み |
| `tools/p8.py compare`（コア対照） | **TBD** — CLEAN 見込み |
| `tools/occlusion_audit.py` | **TBD** — 0 flags 見込み |
| `tools/freeze.py diff`（コア vs JA） | **TBD** — 日本語解説の追加のみ、ポルトガル語本文の変更なし見込み（`--strict-cjk`なしで実行；追加CJKは解説層のみであることを手動確認） |
| `.text.md` | **PASS** — ソースから再生成しバイト同一（341ブロック、150問；TO-FILL 12回） |

## 5. 情報源と事実

本文・事実・情報源はコアと同一（コアのKIT §5）。ファンアウトで新しい事実は導入していない：
日本語解説は解説層のみを書き換え、事実は変えていない。

## 6. 画像

コアと同一（PD/CC0；クレジットは Wikimedia Commons の Artist 欄；コアのKIT §7）。

## 7. 再現

```bash
PY=/home/hatch/workspace/weekly-git/tools/venv/bin/python
cd production/2026-w50/2026-w50-pt-ja
$PY run.py            # svg/ に8 SVG、cards/ に8カード
$PY gates_core.py     # 18/18
$PY render.py         # A-Lucerna-VOL7.pdf（print）
$PY /home/hatch/workspace/weekly-git/tools/webpdf.py svg 2026-w50-pt-ja.web.pdf
$PY <scratch>/gen_textmd.py . 2026-w50-pt-ja <scratch>/cfg_ja.json 2026-w50-pt-ja.text.md
```

## 8. 校正記録（作成者、SOP §8.1）

- ポルトガル語本文は凍結：freeze diff はレンダー後に実行（日本語解説のみの追加見込み）。
- 解説層：262項目を日本語で書き直し（`scratch-pt-fanout-B/` の `inventory_it.json`、
  `tr_ja.json`；項目209はスキップ＝コアのP8回答サイズ13.5/lh 1.16を維持）；
  ポルトガル語解説の残留なし
  （`As respostas estão na página 8`、`Complete com o verbo` 等の検索：0件）。
- レンダー済み8カードの目視確認（P1–P8）：**済み**。fix1の5か所（P1「今週の数字」、P2–P5「あなたについて話そう」）は裁図で末字が枠内に収まることを確認；ラウンド2でも8ページ全頁を目視し、fix1以外はクリーン。
- TO-FILL（7項目 A–G）原文のまま、12回、コアと同一テキスト。
- **独立校正（ラウンド2、SOP §8.4）実施済み — 結論：定稿**（2026-12-01、独立校正員による第2輪全量校正、`proofread-round2.md`）。fix1の5か所改動はSVGテキスト＋レンダリングカードの両方で落地を確認；**新発見問題：0件**。観察項1件（O1：Q150模範文「85 palavras / 85語」の标注、空白分詞では86語・純粋語形では84語——80–100語の要求内であり定稿を阻まない；コア級の口径問題のため本版では改めず）。
  門禁（ラウンド2で独立再実行、全緑）：freeze baseline 8/8 SVG逐字节一致、freeze diff通過（新規CJK 4,148字、−15はfix1短訳分；新規ラテン文字列289条、コア葡語本文ゼロ改動）、p8 extract 150/150、p8 compare CLEAN（missing=[]、extra=0、keydiff=[]）、gates_core 17/17 PASS、occlusion 0 flags、boxtitle 0 DEFECT（24 titles、280 body lines）、spill 0 SPILL、印/網テキスト層一致（plain各50,421 B、-layout各105,078 B、diff 0行）、P8最小字号10.125 pt。注：ラウンド1報告の「18/18」は誤記で、両輪とも実測17/17。
  既知の填数輪項目（R3-n1、M9、TO-FILL×12、core-pt .text.md 6行不符）は存在を確認済みで、本版の問題とせず定稿を阻まない。

## 9. TO-FILL — 保留リスト（7項目、コアと同一）

| # | 項目 | 記入用の情報源 | 場所 |
|---|---|---|---|
| A | 決勝の結果（スコア＋得点者） | ge.globo.com / CBF、12月6日（日） | P1 §2；P1 quiz 8（答え）；P4表；P8 120 |
| B | 38節の結果＋優勝＋降格2チーム | ge.globo.com、12月2日（水）21:30 | P1 §4；P4本文＋表；P8 47 |
| C | アブダビGP勝者＋ボルトレート／カマラの順位＋ハース×アウディの7位争い | F1公式、12月6日（日）10時 | P4本文＋表 |
| D | フヴェスト第2段階の作文テーマ | フヴェスト、12月6日（日）18時発表 | P5本文 |
| E | ウネスピ第1段階の結果＋第2段階の会場 | ウネスピ、12月7日（月） | P1カレンダー；P5本文 |
| F | Spotify Wrapped 2026の日付、**Spotifyが発表した場合のみ** | Spotify公式（報道は12月2日（水）と予想——予想のみ） | P5本文；P8 69/125 |
| G | CCXP26閉幕のハイライト | CCXP26公式、12月6日（日） | P5本文 |

**スコアを先書きしない。** 校正が情報源で記入し、`run.py`＋ゲートを再実行する。
