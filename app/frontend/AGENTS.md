# AGENTS.md (/app/frontend)

## アーキテクチャ

### 構成

- **言語**: TypeScript
- **フレームワーク**: Next.js (App Router)
- **CSSライブラリ**: Tailwind CSS
- **UIコンポーネントライブラリ**: Shadcn
- **AI UIコンポーネントライブラリ**: AI Elements
- **API**: YouTube API
- **ホスティング**: Firebase App Hosting (フロント), Google Cloud Functions Gen2 (API)
- **ストリーミング**: Server-Sent Events (SSE)

### プロジェクト構造

```
frontend/                # Next.jsフロントエンド
├── src/                 # Next.js src dir
│   ├── app/             # Next.js App Router
│   ├── components/      # UIコンポーネント
|   |   ├── ui/          # shadcn UIコンポーネント
|   |   └── ai-elements/ # AI Elementsコンポーネント
│   └── lib/             # ユーティリティ関数
├── tests/               # テストコード
├── public/              # 静的アセット
└── build/               # ビルド成果物
```

## 開発

### MCPサーバー

- shadcn MCPサーバー

### コマンド

`package.json` を参照。

- `pnpm dev`
- `pnpm build`
