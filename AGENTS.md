# AGENTS.md

## 言語

応答やドキュメント作成、ソースコードのコメントには、常に日本語を使ってください。

## プロジェクト概要

このプロジェクトは、YouTubeLM（仮称）というYouTube動画から簡潔かつ美しいWebページを自動生成するAIサービスです。YouTubeのURLを入力しスタイルを選択するだけで、動画の内容を分析し要点をまとめた見やすく映えるWebページを自動生成するAIエージェントハッカソン用のフルスタックアプリケーションです。

## アーキテクチャ

### 全体構成

- **フロントエンド**: Next.js (Firebase App Hosting)
- **バックエンド**: Python + Flask + Google Cloud Functions Gen2 (Google Cloud Run)
- **AI**: Google Vertex AI Gemini API
- **ホスティング**: Firebase App Hosting (フロント), Google Cloud Functions Gen2 (API)
- **ストレージ**: Google Cloud Storage
- **ストリーミング**: Server-Sent Events (SSE)

### プロジェクト構造

```
ai-agent-hackathon-3/
├── app/
│   ├── frontend/           # Next.jsフロントエンド
│   ├── backend/            # Flaskバックエンド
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

1. **フロントエンド**: ユーザーがYouTube URLをペースト
2. （オプション）**フロントエンド**: ユーザーがスタイルを選択
3. **フロントエンド**: ユーザーが「Generate」ボタンをクリック
4. **フロントエンド**: APIエンドポイントにPOSTリクエストを送信
5. **バックエンド**: Cloud Functionsがリクエストを受信しSSEストリーミング開始
6. **バックエンド**: Cloud Functionsが処理過程をストリーミングでフロントエンドに送信
7. **フロントエンド**: ストリーミングで進捗を受信しリアルタイム表示
8. **バックエンド**: 生成したHTMLのGCS URLをフロントエンドに返却
9. **ユーザー**: 「Open」ボタンで生成ページに遷移

## 開発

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
- バックエンドタイムアウト：10分（600秒）
- ストリーミングでユーザーエクスペリエンス向上
- 生成されたHTMLはCloud Storageに保存し永続化
- （目標）30秒以内での処理完了

### ログ確認方法

```sh
# Cloud Functionsのログ確認
gcloud functions logs read analyze --region=asia-northeast1

# Firebase Hostingのデプロイ状況確認
firebase hosting:sites:list

# YouTube APIのクォータ使用状況確認
gcloud logging read "resource.type=cloud_function AND resource.labels.function_name=youtube-lm" --limit=50
```
