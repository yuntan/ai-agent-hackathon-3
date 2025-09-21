# analyze (Google Cloud Functions Gen2)

## 開発

### セットアップ

```sh
uv install
```

### 環境変数 (`.env`)

Cloud Functions に設定が必要なもの；

- `GOOGLE_CLOUD_PROJECT`: Google Cloud プロジェクトID
- `GCS_BUCKET_NAME`: Google Cloud Storage バケット名

ローカル環境でのみ必要なもの：

- `FUNCTION_TARGET`: Cloud Functionsのエントリーポイント関数名（例: `analyze`）

### コマンド

- `uv run python3 main.py`: ローカル開発サーバー起動
- `uv run pytest`: テスト実行
- `uv run pytest --cov=.`: カバレッジ付きテスト実行
- `./deploy.sh`: Cloud Functionsにデプロイ

## デプロイ

### 前提条件

- Google Cloud プロジェクトが作成されていること
- gcloud CLI がインストールされていること

#### gcloud CLI のセットアップ

```sh
gcloud auth login
gcloud config set project ai-agent-hackathon-3

# 現在のプロジェクト確認
gcloud config get-value project
```

#### 必要なAPIの有効化（初回のみ）

```sh
# Cloud Functions API を有効化
gcloud services enable cloudfunctions.googleapis.com

# Cloud Build API を有効化
gcloud services enable cloudbuild.googleapis.com

# Cloud Storage API を有効化
gcloud services enable storage.googleapis.com
```

### Cloud Functions へのデプロイ

```sh
./deploy.sh
```
