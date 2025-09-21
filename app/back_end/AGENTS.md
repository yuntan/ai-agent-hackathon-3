# AGENTS.md (/app/backend)

## アーキテクチャ

### 構成

- **言語**: Python 3.11
- **フレームワーク**: Flask + functions-framework
- **AI**: Google Vertex AI Gemini API
- **API**: YouTube API
- **ダウンローダー**: youtube-dl
- **ホスティング**: Google Cloud Functions (Gen2)
- **ストレージ**: Google Cloud Storage
- **ストリーミング**: Server-Sent Events (SSE)

### プロジェクト構造

```
backend/                # Cloud Functionsバックエンド
├── .gcloudignore       # Cloud Functions デプロイ除外ファイル
├── main.py             # Cloud Functionsエントリーポイント
├── domain/             # ドメインロジック
|   ├── youtube.py      # YouTube処理
|   ├── ai_service.py   # AI分析
|   └── storage.py      # GCS操作
└── scripts/            # 開発用スクリプト（ビルドに含まれない）
```

### データフロー

1. Cloud Functionsがリクエストを受信
2. リクエストをバリデーション
3. SSEストリーミング開始
4. YouTube URLの正規化とバリデーション
5. 並行処理:
   - YouTube APIで動画メタデータを取得
   - yt-dlpでオリジナルのトランスクリプトを取得
7. Geminiでメタデータとトランスクリプトから構造化Markdownを生成
8. GeminiでMarkdownとスタイル値から美しいHTMLを生成
9. HTMLと入力データ、中間ファイルをGCSにアップロード
10. HTMLのGCS URLをフロントエンドに返却

## 開発

### コマンド

- `uv run python3 main.py`: ローカル開発サーバー起動
- `uv run pytest`: テスト実行
- `uv run pytest --cov=.`: カバレッジ付きテスト実行
- `./deploy.sh`: Cloud Functionsにデプロイ
