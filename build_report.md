# 構築レポート：プロパンガス料金の見直し台帳

作成日：2026-12-04
企画正本：~/workspace/new_site_proposals_20261204/proposals.md「2位：プロパンガス料金の見直し台帳」

## 結果サマリー

- サイトを新規構築し、ローカルビルド成功（13ページ）。初期記事10本＋ブリーフ10本（PG-01〜PG-10）を含む
- GitHubリポジトリ作成・pushとCloudflareプロジェクト作成は、サインインを伴うためメイン側のデバイスブラウザセッションへ引き継ぐ（本レポート末尾の残ステップ参照）。本構築ではGitHub/Cloudflareの操作は行っていない
- ローカルgitリポジトリを初期化し、初期コミットを作成した

## サイト情報

- サイト名：プロパンガス料金の見直し台帳
- 仮URL：https://propane-minaoshi.pages.dev（Cloudflareプロジェクト名 propane-minaoshi、未作成）
- 置き場所：~/workspace/propane_gas_site_20261204/
- 技術：Astro 5＋@astrojs/sitemap。学校職員キャリアナビのテンプレートを流用し、配色を暖色オレンジ系（accent #b45309）に変更。募集一覧データ等の流用はなし
- 柱：検針票の読み方／料金の仕組み／契約の確認／見直しの手順／実家の確認

## ビルド結果

- `npm run build` 成功：13ページ出力
  - トップ（/）、料金の確認手順（/guide/）、記事一覧（/articles/）、記事10本
- 検証済み項目（distで確認）：
  - canonical が全ページ https://propane-minaoshi.pages.dev 配下で出力
  - sitemap-0.xml に13 URLすべて収録、sitemap-index.xml 生成
  - JSON-LD：記事に Article／BreadcrumbList／FAQPage（FAQのある記事）／HowTo（手順のある記事）、/guide/ に HowTo（5ステップ）
  - llms.txt・robots.txt（GPTBot／ClaudeBot／PerplexityBot 等を明示許可、Sitemap行は新URL）を配置
  - og:image は記事ごとに eyecatch、トップは og-default.png
  - テンプレート由来の旧サイト名・旧URLの残存なし（grep確認）

## ファイル構成

- plan.md（企画メモ）／本レポート／README.md
- briefs/：PG-01〜PG-10 の記事ブリーフ10本（article_brief_template.md 準拠。検索ボリューム・競合性は全本「未取得（キーワードプランナー実測は未実施）」と明記し、数値は作っていない）
- src/content/articles/：記事10本（frontmatter に summary／faq／howtoSteps／sources／checkedDate 2026-12-04）
- src/pages/：index.astro（台帳の使い方＋記事一覧）、guide/index.astro（料金の確認手順5ステップ）、articles/
- src/layouts/：BaseLayout.astro／ArticleLayout.astro（サイト名・タグライン・フッター・PR開示文を差し替え）
- src/styles/global.css：ボタン風ナビ（44px以上）・カード全体タップ等の仕様は継承し、配色のみ変更
- public/：favicon.svg、og-default.png、apple-touch-icon.png、eyecatch/（記事別PNG 10点。scripts/make_images.py で生成したオリジナルの抽象デザイン。公式ロゴ・写真は不使用）
- docs/：CLOUDFLARE_SETUP.md（メイン側向け手順）、HOW_TO_ADD_ARTICLE.md
- scripts/make_images.py：画像生成スクリプト

## 記事10本

1. kenshinhyo-yomikata：検針票の読み方（基本料金と従量単価への分解）
2. ryokin-kimarukata：プロパンガス料金の決まり方（自由料金）
3. musho-taio-keiyaku：無償貸与契約とは何か、自宅が該当するかの確認手順
4. chiiki-kokai-ryokin：地域別の公表料金の調べ方と、自分の料金との比べ方
5. tekisei-kakaku-keisan：適正価格の目安を自分で計算する手順
6. gas-kaisha-kaekata：ガス会社を変える手順（設備の所有権の確認から）
7. mochiie-chintai-chigai：持ち家と賃貸で違う、見直しできる範囲
8. toshigas-hikaku：都市ガスとプロパンの総額比較の計算方法
9. neage-tsuchi：値上げ通知が来たときに確認すること
10. jikka-checklist：実家のガス代チェックリスト（帰省時に見る項目）

## 数値・出典の扱い（重要）

- 記事に入れた制度的事実は、経済産業省・資源エネルギー庁の公開情報に基づく検証済みのものだけ：
  - LPガスは自由料金（事業者が決める）
  - 三部料金制（2025年4月2日施行、液石法施行規則改正）：請求時に基本料金・従量料金・設備料金＋算定根拠を通知。設備料金がない場合も「0円／該当なし」明記。LPガス消費と関係ない設備費用の計上禁止（新規契約）。賃貸向けは消費設備費用も計上禁止
  - 無償貸与・貸付配管が事業者変更を難しくする商慣行であること（資源エネルギー庁「エネこれ」の説明）
  - 石油情報センターが一般小売価格（LPガス）を調査・公表していること（金額は引用せず、調べ方の手順のみ案内）
- 計算例はすべて「想定例」と明記した仮の数字（基本料金1,800円／従量料金9,000円／使用量10m3 等）で、検算済み
- 公表価格の具体的な金額、都市ガスの熱量換算係数は未確認のため、記事に一切入れていない（ブリーフにも明記）

## 一次情報の取得に関する注記（ギャップ）

- 経済産業省プレスリリース（2025-04-02）https://www.meti.go.jp/press/2025/04/20250402001/202500402001.html は、テキスト取得（browser.open）では403で直接開けなかった。内容は、実際に開けた資源エネルギー庁「エネこれ」ページ（https://www.enecho.meti.go.jp/about/special/johoteikyo/lpgas_business_practice_02.html ）および検索スニペットで裏付けた範囲のみを使用し、出典として両方を記事に併記した
- 石油情報センターの価格ページの直接取得も行えなかったため、公表金額は引用していない（上記のとおり）

## 残ステップ（メイン側）

1. ~~GitHubリポジトリ作成とpush~~ → 完了（2026-12-04、eigoyuyu-ship-it/propane-minaoshi-site、初期コミット 6a73270 を push 済み）
2. Cloudflare Pagesプロジェクト作成（プロジェクト名 propane-minaoshi、デバイスブラウザのサインイン済みセッションで実施。手順は docs/CLOUDFLARE_SETUP.md）。実際のURLが仮URLと異なる場合は astro.config.mjs の site と robots.txt・llms.txt のURLを差し替えて再push
3. GSC（Search Console）／Bing Webmaster Tools 登録とサイトマップ送信
4. GA4プロパティ作成と測定ID設定（BaseLayout.astro のプレースホルダ箇所）
5. afb エネピの提携申請：初期記事10本で「対象テーマ10本到達」の条件は満たした。ただし申請自体はOwner/mainゲートのため未実施。承認後に記事へリンクを後付けし、PR表記を確認すること
6. キーワードプランナーでの主要クエリ実測（現状は全ブリーフ未取得）

## 90日判定（proposals.md 正本）

- 30日＝Search Consoleで表示発生、60日＝クリック10件、90日＝成果1件以上
- 90日で成果0かつクリック10件未満なら凍結。エネピの募集停止が分かった時点で即座に凍結判定
