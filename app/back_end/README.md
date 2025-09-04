# Google Cloud Functions バックエンドプロジェクト

このプロジェクトは、Google Cloud Functions を使用したPythonバックエンドアプリケーションです。

## 🚀 セットアップ手順

### 1. 仮想環境の構築

#### Windows (PowerShell) の場合:
```powershell
# PowerShellスクリプトを実行
.\setup_venv.ps1
```

#### macOS/Linux の場合:
```bash
# セットアップスクリプトを実行
chmod +x setup_venv.sh
./setup_venv.sh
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
├── setup_venv.bat      # Windows用セットアップスクリプト
├── setup_venv.sh       # Unix用セットアップスクリプト
├── .env.example        # 環境変数テンプレート
├── .gitignore          # Git無視ファイル
└── README.md           # このファイル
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

1. Google Cloud CLI のインストールと認証
```bash
# Google Cloud CLI のインストール（未インストールの場合）
# https://cloud.google.com/sdk/docs/install

# 認証
gcloud auth login
gcloud config set project YOUR_PROJECT_ID
```

2. Cloud Functions へのデプロイ
```bash
gcloud functions deploy hello-world \
    --runtime python311 \
    --trigger-http \
    --allow-unauthenticated \
    --source .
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
