# Cloudflare Pages 接続手順（メイン側のデバイスブラウザセッションで実施）

このサイトの公開には、Cloudflare側の操作が1回だけ必要です。
コード・ビルド設定はすべて準備済みで、残っているのは **GitHubリポジトリの作成・push** と
**CloudflareダッシュボードでのPagesプロジェクト作成（GitHub連携）** です。
サインインを伴うため、本手順はメイン側のデバイスブラウザセッションで実施してください
（サブエージェント側では実施していません）。

## 手順

1. **GitHubリポジトリを作成してpushする**
   - リポジトリ名の候補：`propane-minaoshi-site`
   - ローカルの `~/workspace/propane_gas_site_20261204/` を初期コミット済みの状態からpushする

2. **Cloudflareダッシュボードを開く**
   - https://dash.cloudflare.com/ に既存アカウントでログインする。無料プランで足ります。

3. **Pagesプロジェクトを作り、GitHubとつなぐ**
   - **Workers & Pages** → **Create application** → **Pages** → **Connect to Git**
   - リポジトリ一覧から上記リポジトリを選ぶ

4. **ビルド設定を入れる**

   | 項目 | 値 |
   | --- | --- |
   | Project name | `propane-minaoshi`（これがそのまま `propane-minaoshi.pages.dev` になります） |
   | Production branch | `main` |
   | Framework preset | `Astro` |
   | Build command | `npm run build` |
   | Build output directory | `dist` |
   | Environment variable | `NODE_VERSION` = `22` |

5. **Save and Deploy** を押す。初回デプロイ後、`https://propane-minaoshi.pages.dev` で公開されます。
   - プロジェクト名が既に使われていて作れない場合は、代替名を決めてから `astro.config.mjs` の `site`、`public/robots.txt`・`public/llms.txt` のURLを差し替えてpushしてください。

## デプロイ後にやること

- Search Console（ut98777）とBing Webmaster Toolsへ登録し、サイトマップ（`/sitemap-index.xml`）を送信
- GA4プロパティを作成し、測定IDを `src/layouts/BaseLayout.astro` のプレースホルダ箇所へ設定（AI参照チャネル区分つき）
- afb エネピの提携申請（記事10本到達済み。申請・承認はOwner/mainゲート。承認後にリンクを後付けし、PR表記を確認）

## 注意

- Wrangler CLIでの直接アップロードも可能ですが、初回にブラウザ認可が必要で、結局サインイン操作が要ります。Git連携の方が、以後の公開が「pushするだけ」で完結するため本命です。
