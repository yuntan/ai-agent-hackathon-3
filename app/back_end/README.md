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
# Google Cloud プロジェクト設定
GOOGLE_CLOUD_PROJECT=<プロジェクトID>

# ローカル開発用設定
FUNCTION_TARGET=<関数名>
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

##### 初回デプロイ・更新デプロイ
```powershell
# 新規デプロイまたは既存関数の更新（推奨）
gcloud functions deploy analyze-csv --gen2 --runtime=python311 --region=asia-northeast1 --source=. --entry-point=analyze_csv --trigger-http --memory=512Mi --timeout=540s
```

##### 完全な再デプロイ（問題がある場合のみ）
```powershell
# 既存関数を削除（通常は不要）
gcloud functions delete analyze-csv --region=asia-northeast1

# 削除後の再デプロイ
gcloud functions deploy analyze-csv --gen2 --runtime=python311 --region=asia-northeast1 --source=. --entry-point=analyze_csv --trigger-http --memory=512Mi --timeout=540s
```

## 🧪 ローカルテスト方法

サーバーが起動したら、以下の方法でテストできます：

### ブラウザでのテスト
python main.py を実行でサーバー起動
ブラウザで `http://localhost:8080` にアクセスしてGETリクエストをテスト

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
