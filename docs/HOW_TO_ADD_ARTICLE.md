# 記事の入れ方（手順メモ）

プロパンガス料金の見直し台帳（`propane-minaoshi-site`）に記事を追加する手順です。
公開は「GitHubへpush → Cloudflare Pagesが自動ビルド・公開」の流れで、手作業のデプロイはありません。

## 1. ブリーフを作る

- `~/workspace/article_brief_template.md` の雛形で `briefs/` にブリーフを作成する
- 必須：狙うクエリ＋検索ボリューム・競合性（未取得なら「未取得」と明記し、数値を創作しない）、独自性4点チェック

## 2. 記事ファイルを作る

- 置き場所：`src/content/articles/<slug>.md`（slugは英小文字とハイフン）
- 先頭に次のfrontmatterを付ける（`src/content.config.ts` のスキーマが正本）:

```yaml
---
title: "記事タイトル"
description: "検索結果と一覧に出る1〜2文の説明"
pillar: "検針票の読み方"  # 5つの柱のどれか：検針票の読み方 / 料金の仕組み / 契約の確認 / 見直しの手順 / 実家の確認
pubDate: 2026-12-04
checkedDate: 2026-12-04        # 制度・料金情報を出典で確認した日（必須）
eyecatch: "/eyecatch/<slug>.png"
summary:                       # 原則入れる。記事冒頭の「結論ボックス」
  - "……"
faq:                           # 任意。FAQセクション＋FAQPage構造化データ
  - q: "……"
    a: "……"
howtoSteps:                    # 任意。手順記事のみ（手順セクション＋HowTo構造化データ）
  - name: "……"
    text: "……"
sources:                       # 記事末尾の出典リスト（公的機関等の一次情報）
  - label: "……"
    url: "https://……"
---
```

## 3. 数値のルール

- 料金の金額・係数は、一次情報で裏取りした場合だけ書く。未確認なら書かず、公表元での確認手順を案内する
- 計算例は「想定例」と明記し、検算できる数字の組にする

## 4. アイキャッチ

- `scripts/make_images.py` の EYECATCH に slug と短いラベルを追加して再実行し、`public/eyecatch/<slug>.png` を生成する（オリジナルの抽象デザインのみ。公式ロゴ・写真は使わない）

## 5. ビルド確認とpush

- `npm run build` が成功することを確認してからpushする
- `public/llms.txt` の記事一覧にも1行追加する
