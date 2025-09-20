# AGENTS.md

## 言語

応答やドキュメント作成、ソースコードのコメントには、常に日本語を使ってください。

## プロジェクト概要

このプロジェクトは、YouTubeLM（仮称）というYouTube動画から簡潔かつ美しいWebページを自動生成するAIサービスです。YouTubeのURLを入力しスタイルを選択するだけで、動画の内容を分析し要点をまとめた見やすく映えるWebページを自動生成するAIエージェントハッカソン用のフルスタックアプリケーションです。

## アーキテクチャ

### 全体構成

- **フロントエンド**: React + TypeScript (Firebase Hosting)
- **バックエンド**: Python + Google Cloud Functions
- **AI**: Google Vertex AI Gemini API
- **ストレージ**: Google Cloud Storage
- **ホスティング**: Firebase Hosting (フロント), Cloud Functions (API)
- **YouTube API**: 動画メタデータ取得
- **yt-dlp**: 動画トランスクリプト取得
- **ストリーミング**: WebSocket または Server-Sent Events (SSE)

### プロジェクト構造

```
ai-agent-hackathon-3/
├── app/
│   ├── frontend/           # Reactフロントエンド
│   │   ├── src/            # TypeScriptソースコード
│   │   ├── public/         # 静的アセット
│   │   └── build/          # ビルド成果物
│   ├── back_end/           # Pythonバックエンド
│   │   ├── main.py         # Cloud Functions エントリーポイント
│   │   └── domain/         # ドメインロジック
│   │       ├── youtube/    # YouTube処理（URLProcessor、MetadataFetcher）
│   │       ├── transcript/ # トランスクリプト取得（TranscriptFetcher）
│   │       ├── ai_service/ # AI分析（MarkdownGenerator、HTMLGenerator）
│   │       ├── template/   # HTMLテンプレート処理（TemplateEmbedder）
│   │       └── storage/    # ストレージ操作（StorageUploader）
│   └── testData/           # テスト用データ
└── docs/                   # プロジェクト文書
```

### データフロー

1. **フロントエンド**: ユーザーがYouTube URLとスタイルを入力（2クリック）
2. **API**: Cloud Functions APIがリクエストを受信しストリーミング開始
3. **URL処理**: YouTube URLの正規化とバリデーション
4. **並行処理**:
   - YouTube APIで動画メタデータを取得
   - yt-dlpで日本語トランスクリプトを取得
5. **AI分析**: Vertex AI Geminiでメタデータとトランスクリプトから構造化Markdownを生成
6. **HTML生成**: GeminiでMarkdownとスタイル値から美しいHTMLを生成
7. **テンプレート処理**: SNS共有用メタデータ付きテンプレートにHTMLを埋め込み
8. **ストレージ**: 入力データ、中間データ、HTMLをCloud Storageに格納
9. **レスポンス**: GCS URLをフロントエンドに返却し自動遷移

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

# yt-dlpのインストール（YouTubeトランスクリプト取得用）
pip install yt-dlp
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
gcloud services enable youtube.googleapis.com

# デプロイ
gcloud functions deploy youtube-lm \
  --gen2 \
  --runtime=python311 \
  --region=asia-northeast1 \
  --source=. \
  --entry-point=analyze \
  --trigger-http \
  --memory=1Gi \
  --timeout=540s
```

### フロントエンド開発

#### 環境セットアップ

```bash
cd app/frontend

# 依存関係インストール
npm install
```

#### ローカル開発サーバー

```bash
cd app/frontend

# 開発サーバー起動（http://localhost:3000）
npm start
```

#### ビルド・デプロイ

```bash
cd app/frontend

# プロダクションビルド
npm run build

# Firebase Hostingへのデプロイ
firebase deploy
```

#### テスト・リント

```bash
cd app/frontend

# テスト実行
npm test

# TypeScriptコンパイルチェック
npx tsc --noEmit
```

## 重要な設定とファイル

### 環境変数

- `GOOGLE_CLOUD_PROJECT`: Google CloudプロジェクトID
- `REACT_APP_API_ENDPOINT`: APIエンドポイント（フロントエンド用）
- `YOUTUBE_API_KEY`: YouTube APIキー

### 設定ファイル

- `app/frontend/src/config.ts`: フロントエンドの環境設定
- `app/back_end/requirements.txt`: Pythonパッケージ依存関係
- `app/frontend/firebase.json`: Firebase Hosting設定
- `app/frontend/tsconfig.json`: TypeScript設定

### ドメインサービス

- **URLProcessor**: YouTube URLの正規化とバリデーション
- **MetadataFetcher**: YouTube APIで動画メタデータ取得
- **TranscriptFetcher**: yt-dlpでトランスクリプト取得
- **MarkdownGenerator**: Gemini APIで構造化Markdown生成
- **HTMLGenerator**: Markdownから美しいHTMLへの変換
- **TemplateEmbedder**: SNSメタデータ付きテンプレート処理
- **StorageUploader**: Cloud Storageへのファイルアップロード

## 開発ガイドライン

### Gitコミットメッセージフォーマット

Conventional Commitsに基づいたコミットメッセージフォーマットを使用してください。

#### フォーマット

```
<type>(<domain>): <subject>

<body>
```

#### Type（必須）

- **feat**: 新機能の追加
- **fix**: バグ修正
- **chore**: ビルドプロセスや補助ツールの変更、依存関係の更新、AI指示ファイルの変更
- **add**: ファイルや設定の追加
- **update**: 既存機能の更新や改善
- **refactor**: リファクタリング（機能変更なし）
- **docs**: ドキュメントの変更
- **style**: コードスタイルの変更（フォーマット、セミコロン等）
- **test**: テストの追加や修正
- **perf**: パフォーマンス改善
- **ci**: CI(Continuous Integration)構成の変更
- cd: CD(Continuous Delivery)

#### Domain（オプション）

- frontend: `app/frontend` の変更
- backend: `app/back_end` の変更
- ai: `AGENTS.md` 等AI指示ファイルの変更
- deps: パッケージの依存関係関連の変更

#### Subject

変更内容を簡潔に（50文字以内）、日本語で記述してください。

#### Body

変更の詳細(WHAT)や理由(WHY)を、日本語で記述してください。複数の変更がある場合は箇条書きにしてください。

#### 例

```bash
# 新機能追加
feat(frontend): YouTube URL入力フォームを追加

# バグ修正
fix(backend): トランスクリプト取得エラーのハンドリングを修正

# 依存関係更新
chore(deps): パッケージの依存関係を更新
- react: 19.1.0 → 19.1.1
- @types/node: ^20 → ^24

# ファイル追加
add(ai): AI分析用のプロンプトテンプレートを追加

# 機能更新
update(backend): Gemini APIのレスポンス処理を改善
```

### エラーハンドリング

- すべてのドメインサービスで詳細なログ出力を実装する
- エラーは段階的にキャッチし、ユーザーフレンドリーなメッセージで返却
- Cloud Functions実行時はGoogle Cloud Loggingで詳細ログを確認可能
- YouTube APIのレート制限エラーを適切にハンドリング

### セキュリティ

- 現在のCORS設定は開発用（全オリジン許可）- 本番では適切に設定すること
- APIキーや認証情報は環境変数で管理
- YouTube URLの適切なバリデーションとサニタイゼーション
- 悪意あるURLやコンテンツのフィルタリング

### パフォーマンス

- メタデータ取得とトランスクリプト取得の並行処理
- AI分析タイムアウト：9分（540秒）
- ストリーミングでユーザーエクスペリエンス向上
- 生成されたHTMLはCloud Storageに保存し永続化
- （目標）30秒以内での処理完了

### AI分析の特徴

- Vertex AI Gemini 1.5 Pro使用
- 日本語対応のYouTube動画を主ターゲット
- 動画の内容を簡潔に構造化（3分で読める分量）
- 美しくSNSで映えるデザインのHTMLページ生成
- スタイルテンプレートに基づいたカスタマイズ

## デバッグとトラブルシューティング

### ローカル開発でよくある問題

1. **ModuleNotFoundError**: 仮想環境が有効化されているか確認
2. **yt-dlpインストールエラー**: `pip install yt-dlp`で再インストール
3. **ポート8080使用中**: `main.py`でポート番号変更
4. **GOOGLE_CLOUD_PROJECT未設定**: `.env`ファイル作成または環境変数設定
5. **YOUTUBE_API_KEY未設定**: YouTube APIキーが設定されているか確認

### 本番環境での問題

1. **Cloud Functions タイムアウト**: 長時間のYouTube動画の場合、タイムアウト値の調整
2. **YouTube APIクォータ超過**: レート制限の確認と待機処理の実装
3. **yt-dlpエラー**: トランスクリプトが利用できない動画のハンドリング
4. **CORS エラー**: 設定ファイルのドメイン許可設定確認
5. **Vertex AI認証エラー**: サービスアカウントの権限確認
6. **ストリーミング接続エラー**: WebSocket/SSEの接続の確認

### ログ確認方法

```bash
# Cloud Functionsのログ確認
gcloud functions logs read youtube-lm --region=asia-northeast1

# Firebase Hostingのデプロイ状況確認
firebase hosting:sites:list

# YouTube APIのクォータ使用状況確認
gcloud logging read "resource.type=cloud_function AND resource.labels.function_name=youtube-lm" --limit=50
```
