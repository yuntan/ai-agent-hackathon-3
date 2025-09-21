# YouTubeLM (Firebase App Hosting)

## 開発

### セットアップ

```sh
pnpm install
```

### 環境変数 (`.env`)

- `YOUTUBE_API_KEY`: YouTube APIキー
- `NEXT_PUBLIC_API_BASE_URL`: バックエンドAPIのベースURL (例: `http://localhost:8080`)

### コマンド

`package.json` を参照。

- `pnpm dev`
- `pnpm build`

## デプロイ

GitHub のCD設定で Firebase App Hosting に自動デプロイされる。

### 環境変数の設定

```sh
firebase apphosting:secrets:set youtubelm-youtube-api-key
# シークレットを入力
# 環境変数名を入力： `YOUTUBE_API_KEY`

firebase apphosting:secrets:set youtubelm-api-base-url
# シークレットを入力
# 環境変数名を入力： `NEXT_PUBLIC_API_BASE_URL`
```
