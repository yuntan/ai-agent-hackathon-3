
## システムアーキテクチャ図
![システムアーキテクチャ図](ArchitectureDiagram.png)

- フロントエンド
	- Next.jsで構築
	- FirebaseAppHostingでデプロイ
	- YoutubeのURLをバックエンドに送信
	- バックエンドの進捗状況を表示
	- バックエンドから受け取った分析結果のHTMLのURLを表示
- バックエンド
	- Cloud Run FunctionsでPython環境をホスト
	- フロントエンドからYoutubeのURLを受け取る
	- Youtube動画を分析する
	- Youtube動画の分析結果をHTML化し、Cloud Storageに保存する
	- 保存したHTMLのURLをフロントエンドに返す

## 処理の流れ
```mermaid
sequenceDiagram
  participant F as フロントエンド
  participant B as バックエンド
  participant Y as YouTube
  participant G as Vertex AI
  participant S as GCS

  F ->> B: POST: YouTube URL
  activate B
  
  B ->> F: SSE: "Fetching metadata..."
  B ->> Y: メタデータ取得
  Y ->> B: 動画情報（タイトル、説明等）
  
  B ->> F: SSE: "Fetching transcript..."
  B ->> Y: トランスクリプト取得
  Y ->> B: 字幕データ
  
  B ->> F: SSE: "Generating summary..."
  B ->> G: Markdown生成（メタデータ + トランスクリプト）
  G ->> B: 動画まとめMarkdown
  
  B ->> F: SSE: "Generating web page..."
  B ->> G: HTML生成（Markdown）
  G ->> B: HTML
  
  B ->> F: SSE: "Uploading to cloud..."
  B ->> S: HTMLアップロード
  S ->> B: GCS URL
  
  B ->> S: 分析ログ保存
  B ->> F: SSE: "done" + GCS URL
  deactivate B
  
  F ->> S: 生成されたページに遷移
```

 1. フロントエンドからYoutubeのURLをバックエンドに送信
 2. Youtubeの情報を取得
 3. AIがMarkdownにまとめる
 4. Markdownを元にHTMLに成形
 5. HTMLをCloudStorageに保存
 6. 分析ログを保存
 7. HTMLのURLをフロントエンドに返す
 8. 生成されたページに遷移
 