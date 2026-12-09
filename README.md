# scrap_onair

[公開サイト](https://bowzstandard.github.io/scrap_onair/)の原稿とビルド設定です。公開リポジトリなので、ブランチや PR に置くファイルも公開済みとして扱ってください。

## 投稿

投稿は管理元リポジトリの `published/` に公開対象を入れ、PR を `main` に取り込むと始まります。詳しい投稿手順は管理元の README を参照してください。このリポジトリでは記事と画像を `docs/articles/published/` で、トップページの記事一覧を `docs/index.md` で受け取ります。

記事一覧は管理元で生成された Markdown を使います。手元で公開サイトをプレビューする場合は次を実行します。

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m mkdocs serve
```

## デプロイ

リポジトリの Settings → Pages → Build and deployment → Source で **GitHub Actions** を選びます。Settings → Environments → `github-pages` では、デプロイを許可するブランチを `main` に設定します。

同期結果が変わると、このリポジトリの `main` に push されます。`main` への push ごとに **Publish Pages** が `python -m mkdocs build --strict` を実行し、成功したビルドの `site/` を `github-pages` 環境へ公開します。プロジェクトサイトのパスは `/scrap_onair/` です。公開状態と公開先は [Publish Pages の実行履歴](https://github.com/bowzstandard/scrap_onair/actions/workflows/pages.yml) の `deploy` ジョブで確認できます。
