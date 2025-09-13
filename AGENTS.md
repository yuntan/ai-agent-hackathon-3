# AGENTS.md

## プロジェクト概要

このプロジェクトは、CSVファイルを分析するAIエージェントハッカソン用のフルスタックアプリケーションです。ユーザーがCSVファイルをアップロードし、自然言語でプロンプトを入力することで、Vertex AI Geminiを使用したデータ分析を実行し、結果をHTMLとして生成・表示します。

## アーキテクチャ

### 全体構成

- **フロントエンド**: React + TypeScript (Firebase Hosting)
- **バックエンド**: Python + Google Cloud Functions
- **AI**: Google Vertex AI Gemini API
- **ストレージ**: Google Cloud Storage
- **ホスティング**: Firebase Hosting (フロント), Cloud Functions (API)

### プロジェクト構造

```
ai-agent-hackathon-3/
├── app/
│   ├── front_end/          # Reactフロントエンド
│   │   ├── src/            # TypeScriptソースコード
│   │   ├── public/         # 静的アセット
│   │   └── build/          # ビルド成果物
│   ├── back_end/           # Pythonバックエンド
│   │   ├── main.py         # Cloud Functions エントリーポイント
│   │   └── domain/         # ドメインロジック
│   │       ├── analysis/   # CSV分析（CSVAnalyzer）
│   │       ├── ai_service/ # AI分析（VertexAIService）
│   │       ├── csv_processor/ # CSVファイル処理（CSVFileProcessor）
│   │       ├── html/       # HTML生成（HTMLGenerator）
│   │       └── storage/    # ストレージ操作（StorageUploader）
│   └── testData/           # テスト用データ
└── docs/                   # プロジェクト文書
```

### データフロー

1. **フロントエンド**: ユーザーがCSVファイルとプロンプトを入力
2. **API**: Cloud Functions APIがリクエストを受信
3. **CSV処理**: CSVFileProcessorがファイルを解析・前処理
4. **AI分析**: VertexAIServiceがGemini APIに分析を依頼
5. **HTML生成**: HTMLGeneratorが分析結果を美しいHTMLに変換
6. **ストレージ**: StorageUploaderがHTMLをCloud Storageにアップロード
7. **レスポンス**: 結果URLをフロントエンドに返却

## 開発コマンド

### バックエンド開発

#### 環境セットアップ

```bash
cd app/back_end

# 仮想環境の作成・有効化（macOS/Linux）
python -m venv venv
source venv/bin/activate

# 仮想環境の作成・有効化（Windows）
python -m venv venv
venv\Scripts\activate

# 依存関係インストール
pip install -r requirements.txt
```

#### ローカル開発サーバー

```bash
cd app/back_end

# 仮想環境を有効化してから実行
source venv/bin/activate  # macOS/Linux
# venv\Scripts\activate   # Windows

# ローカルサーバー起動（http://localhost:8080）
python main.py
```

#### テスト・リント

```bash
cd app/back_end

# テスト実行
pytest

# カバレッジ付きテスト
pytest --cov=.

# コードフォーマット
black main.py

# リンター実行
flake8 main.py
```

#### Cloud Functionsデプロイ

```bash
cd app/back_end

# Google Cloud CLI認証・プロジェクト設定
gcloud auth login
gcloud config set project ai-agent-hackathon-3

# APIの有効化（初回のみ）
gcloud services enable cloudfunctions.googleapis.com
gcloud services enable cloudbuild.googleapis.com
gcloud services enable storage.googleapis.com

# デプロイ
gcloud functions deploy analyze-csv \
  --gen2 \
  --runtime=python311 \
  --region=asia-northeast1 \
  --source=. \
  --entry-point=analyze_csv \
  --trigger-http \
  --memory=512Mi \
  --timeout=540s
```

### フロントエンド開発

#### 環境セットアップ

```bash
cd app/front_end

# 依存関係インストール
npm install
```

#### ローカル開発サーバー

```bash
cd app/front_end

# 開発サーバー起動（http://localhost:3000）
npm start
```

#### ビルド・デプロイ

```bash
cd app/front_end

# プロダクションビルド
npm run build

# Firebase Hostingへのデプロイ
firebase deploy
```

#### テスト・リント

```bash
cd app/front_end

# テスト実行
npm test

# TypeScriptコンパイルチェック
npx tsc --noEmit
```

## 重要な設定とファイル

### 環境変数

- `GOOGLE_CLOUD_PROJECT`: Google CloudプロジェクトID
- `REACT_APP_API_ENDPOINT`: APIエンドポイント（フロントエンド用）

### 設定ファイル

- `app/front_end/src/config.ts`: フロントエンドの環境設定
- `app/back_end/requirements.txt`: Pythonパッケージ依存関係
- `app/front_end/firebase.json`: Firebase Hosting設定
- `app/front_end/tsconfig.json`: TypeScript設定

### ドメインサービス

- **CSVAnalyzer**: CSV分析の全体フロー制御
- **CSVFileProcessor**: CSVファイル読み込み・前処理（pandas使用）
- **VertexAIService**: Gemini API呼び出し・AI分析実行
- **HTMLGenerator**: 分析結果のHTML変換
- **StorageUploader**: Cloud Storageへのファイルアップロード

## 開発ガイドライン

### エラーハンドリング

- すべてのドメインサービスで詳細なログ出力を実装済み
- エラーは段階的にキャッチし、ユーザーフレンドリーなメッセージで返却
- Cloud Functions実行時はGoogle Cloud Loggingで詳細ログを確認可能

### セキュリティ

- 現在のCORS設定は開発用（全オリジン許可）- 本番では適切に設定すること
- APIキーや認証情報は環境変数で管理
- ファイルサイズ制限：50MB
- 許可ファイル形式：CSVのみ

### パフォーマンス

- CSVデータは最大1000行にサンプリング（大容量ファイル対応）
- AI分析タイムアウト：5分
- 生成されたHTMLはCloud Storageに保存し永続化

### AI分析の特徴

- Vertex AI Gemini 1.5 Pro使用
- 日本語対応
- 構造化された分析結果（データ概要・分析結果・洞察・推奨事項）
- HTMLレポート自動生成

## デバッグとトラブルシューティング

### ローカル開発でよくある問題

1. **ModuleNotFoundError**: 仮想環境が有効化されているか確認
2. **ポート8080使用中**: `main.py`でポート番号変更
3. **GOOGLE_CLOUD_PROJECT未設定**: `.env`ファイル作成または環境変数設定

### 本番環境での問題

1. **Cloud Functions タイムアウト**: 大容量CSVファイルの場合、行数制限の確認
2. **CORS エラー**: 設定ファイルのドメイン許可設定確認
3. **Vertex AI認証エラー**: サービスアカウントの権限確認

### ログ確認方法

```bash
# Cloud Functionsのログ確認
gcloud functions logs read analyze-csv --region=asia-northeast1

# Firebase Hostingのデプロイ状況確認
firebase hosting:sites:list
```
