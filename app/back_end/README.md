# Google Cloud Functions バックエンドプロジェクト

このプロジェクトは、Google Cloud Functions を使用したPythonバックエンドアプリケーションです。

## 🚀 セットアップ手順

### 1. 仮想環境の構築

#### Windows (PowerShell) の場合:
```powershell
# PowerShellスクリプトを実行
.\scripts\setup_venv.ps1
```

#### macOS/Linux の場合:
```bash
# セットアップスクリプトを実行
chmod +x scripts/setup_venv.sh
./scripts/setup_venv.sh
```

#### 手動セットアップ:
```bash
# 仮想環境の作成
python -m venv venv

# 仮想環境の有効化 (Windows)
venv\Scripts\activate

# 仮想環境の有効化 (macOS/Linux)
source venv/bin/activate

# 依存関係のインストール
pip install -r requirements.txt
```

### 2. 環境変数の設定

```bash
# .env.example をコピーして .env ファイルを作成
cp .env.example .env

# .env ファイルを編集して適切な値を設定
```

### 3. ローカル開発サーバーの起動

#### 仮想環境の有効化
```powershell
# Windows PowerShell の場合
venv\Scripts\activate

# macOS/Linux の場合
source venv/bin/activate
```

プロンプトの先頭に `(venv)` が表示されれば仮想環境が有効になっています。

#### サーバーの起動
```bash
# 仮想環境が有効化されていることを確認してから実行
python main.py
```

#### 起動確認
サーバーが正常に起動すると以下のようなメッセージが表示されます：
```
 * Debug mode: on
 * Running on all addresses (0.0.0.0)
 * Running on http://127.0.0.1:8080
 * Press CTRL+C to quit
```

サーバーは `http://localhost:8080` または `http://127.0.0.1:8080` でアクセスできます。

#### サーバーの停止
- `Ctrl + C` でサーバーを停止できます

## 📁 プロジェクト構造

```
back_end/
├── main.py              # メインのCloud Function
├── requirements.txt     # Python依存関係
├── domain/              # ドメインロジック
│   ├── ai_service/      # AI関連サービス
│   ├── analysis/        # CSV分析ロジック
│   ├── csv_processor/   # CSVファイル処理
│   ├── html/            # HTML生成
│   └── storage/         # ストレージ操作
├── scripts/             # 開発用スクリプト（ビルドに含まれない）
│   ├── setup_venv.ps1   # Windows用セットアップスクリプト
│   └── setup_venv.sh    # Unix用セットアップスクリプト
├── .gcloudignore        # Cloud Functions デプロイ除外ファイル
├── .gitignore           # Git無視ファイル
└── README.md            # このファイル
```

## 📦 依存関係の管理

### 依存関係のインストール・更新

```bash
# requirements.txtに基づいて依存関係をインストール
pip install -r requirements.txt

# 既存のパッケージもアップグレード
pip install -r requirements.txt --upgrade
```

### ModuleNotFoundError が発生した場合

1. **仮想環境が有効化されているか確認**（プロンプトに `(venv)` が表示されているか）

2. **依存関係を再インストール**
```bash
pip install -r requirements.txt --upgrade
```

## 🛠 開発

### コードフォーマット
```bash
# コードフォーマット
black main.py

# リンター実行
flake8 main.py
```

### テスト実行
```bash
# テスト実行
pytest

# カバレッジ付きテスト
pytest --cov=.
```

## 🚀 デプロイ

### Google Cloud Functions へのデプロイ

#### 1. 事前準備

##### Google Cloud CLI のセットアップ
```powershell
# Google Cloud CLI のインストール（未インストールの場合）
# https://cloud.google.com/sdk/docs/install からダウンロード・インストール

# 認証とプロジェクトの設定
gcloud auth login
gcloud config set project ai-agent-hackathon-3

# 現在のプロジェクト確認
gcloud config get-value project
```

##### 必要なAPIの有効化（初回のみ）
```powershell
# Cloud Functions API を有効化
gcloud services enable cloudfunctions.googleapis.com

# Cloud Build API を有効化
gcloud services enable cloudbuild.googleapis.com

# Cloud Storage API を有効化
gcloud services enable storage.googleapis.com
```

#### 2. Cloud Functions へのデプロイ

##### 初回デプロイ・再デプロイ共通
```powershell
# back_endディレクトリで実行
# 1st gen Cloud Functions として認証なしでデプロイ
gcloud functions deploy analyze-csv --runtime python311 --trigger-http --source . --entry-point analyze_csv --memory 512MB --timeout 540s --region asia-northeast1 --allow-unauthenticated --no-gen2
```

**重要な設定**:
- `--allow-unauthenticated`: 認証なしでアクセス可能（CORS設定でセキュリティ制御）
- `--no-gen2`: 1st gen Cloud Functions を使用（権限エラー回避）

#### 3. セキュリティ設定

**CORS設定による制限**:
- Firebase Hostingドメインからのみアクセス可能
- 許可されたドメイン:
  - `https://ai-agent-hackathon-3.web.app`
  - `https://ai-agent-hackathon-3.firebaseapp.com`
- 他のドメインからのアクセスは403エラーで拒否

#### 4. デプロイ確認

```powershell
# デプロイされた関数の確認
gcloud functions describe analyze-csv --region=asia-northeast1

# IAM権限の確認
gcloud functions get-iam-policy analyze-csv --region=asia-northeast1

# ログの確認
gcloud functions logs read analyze-csv --region=asia-northeast1
```

#### 5. デプロイ完了後のURL

```
https://asia-northeast1-ai-agent-hackathon-3.cloudfunctions.net/analyze-csv
```

**重要**: このURLは誰でもアクセス可能ですが、CORS設定により**ブラウザからはFirebase Hostingドメインからのみ**アクセス可能です。

#### 6. 既存関数がある場合のトラブルシューティング

2nd gen関数が既に存在する場合、以下のエラーが発生します：
```
function already exists under '2nd gen' environment
```

この場合は、既存関数を削除してから再デプロイしてください：
```powershell
# 既存関数を削除
gcloud functions delete analyze-csv --region=asia-northeast1

# 1st genで再デプロイ
gcloud functions deploy analyze-csv --runtime python311 --trigger-http --source . --entry-point analyze_csv --memory 512MB --timeout 540s --region asia-northeast1 --allow-unauthenticated --no-gen2
```

## 🧪 ローカルテスト方法

サーバーが起動したら、以下の方法でテストできます：

### ブラウザでのテスト
ブラウザで `http://localhost:8080` にアクセスしてGETリクエストをテスト

### PowerShell でのテスト（新しいウィンドウで実行）

**GET リクエスト:**
```powershell
Invoke-RestMethod -Uri "http://localhost:8080" -Method Get
```

**POST リクエスト:**
```powershell
$body = @{
    name = "テストユーザー"
    data = "サンプルデータ"
} | ConvertTo-Json

Invoke-RestMethod -Uri "http://localhost:8080" -Method Post -Body $body -ContentType "application/json"
```

### curl でのテスト（WSL/Git Bash使用時）

**GET リクエスト:**
```bash
curl http://localhost:8080
```

**POST リクエスト:**
```bash
curl -X POST http://localhost:8080 \
  -H "Content-Type: application/json" \
  -d '{"name": "テストユーザー", "data": "サンプルデータ"}'
```

## 📊 API エンドポイント

### GET /
基本的なヘルスチェックエンドポイント

**レスポンス例:**
```json
{
    "message": "Hello from Google Cloud Functions!",
    "timestamp": "2024-01-01T12:00:00.000000",
    "method": "GET",
    "environment": "local",
    "query_params": {}
}
```

### POST /
データを受信して処理するエンドポイント

**リクエスト例:**
```json
{
    "name": "test",
    "data": "sample"
}
```

**レスポンス例:**
```json
{
    "message": "POST request processed successfully",
    "timestamp": "2024-01-01T12:00:00.000000",
    "method": "POST",
    "received_data": {
        "name": "test",
        "data": "sample"
    },
    "environment": "local"
}
```

## 🔧 トラブルシューティング

### よくある問題

1. **仮想環境が有効化されない**
   - Windowsの場合: `venv\Scripts\activate.bat` を実行
   - macOS/Linuxの場合: `source venv/bin/activate` を実行

2. **パッケージインストールエラー**
   - pipを最新版にアップデート: `python -m pip install --upgrade pip`

3. **ポート8080が使用中**
   - 他のプロセスがポートを使用している可能性があります
   - `main.py` の最後の行でポート番号を変更してください

## 📝 ライセンス

このプロジェクトはMITライセンスの下で公開されています。
