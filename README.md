# scrap_onair

[公開サイト](https://bowzstandard.github.io/scrap_onair/)の原稿とビルド設定です。公開リポジトリなので、ブランチや PR に置くファイルも公開済みとして扱ってください。

## 投稿

1. 公開を確認した原稿を `docs/articles/記事名.md` に置き、先頭の見出し（`# タイトル`）に記事名を書きます。画像も公開を確認してから `docs/images/` に置きます。
2. 本文では `![説明](../images/photo.png)`、同じフォルダーの記事には `[関連記事](other.md)` のように相対パスでリンクします。
3. 次のコマンドでプレビューし、記事一覧から本文、画像、関連記事を確認します。

   ```sh
   python3 -m venv .venv
   source .venv/bin/activate
   python -m pip install -r requirements.txt
   python -m mkdocs serve
   ```

4. 公開対象の差分を確認してコミットし、main に push またはマージします。記事一覧はファイル名順で自動生成されます。

## デプロイ

リポジトリの Settings → Pages → Build and deployment → Source で **GitHub Actions** を選びます。main への push ごとに Actions の **Publish Pages** が `python -m mkdocs build --strict` を実行し、成功したビルドの `site/` を github-pages 環境へ公開します。プロジェクトサイトのパスは `/scrap_onair/` です。公開状態は Actions の deploy ジョブで確認できます。

ビルド元はこのリポジトリの `docs/` です。下書きからの転記は手動で行い、リポジトリ間の同期や資格情報の設定は不要です。
