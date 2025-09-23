# YouTubeLM（仮称）

## 企画概要

**YouTube動画から簡潔かつ美しいWebページを自動生成するAIサービス**

YouTubeのURLを入力しスタイルを選択するだけで、動画の内容を分析し要点をまとめた見やすく映えるWebページを自動生成するAIエージェント。

## マーケティング戦略

### WHO（ターゲット）

- 戦略ターゲット：タイパを重視する動画視聴者
- C1：普段YouTubeの対談動画やノウハウ動画を視聴しているカジュアル層
- C2：タイパを重視するビジネスパーソン

**<u>消費者インサイト</u>**

**「動画は情報豊富だけど、理解するのに集中力と時間がかかる」** という現代人の悩み

- タイパを重視したい（時間をかけたくない（リソース）、1時間も集中していられない（エネルギー）、短時間でより多く情報を摂取したい（生存確率）という自己保存の本能）
- NotebookLMのようなテキストでの要約では味気ない、読むのがめんどくさい（ぱっと見で理解できたふりがしたい）
- 見栄えがいい情報をSNSに投稿したくなる（映え意識、井戸端会議の欲求）

### WHAT（便益）

- 動画コンテンツ摂取のタイパを劇的に向上
- その場で分かったふり＆後で見返して理解を深める・記憶
- SNSで共有したくなる美しいインフォグラフィックス

### HOW（プロダクト）

YouTube動画**分析** → 簡潔かつ美しく**可視化** → サッと**共有**

### マーケット（競合）

- NotebookLM
- Chrome拡張
  - [YouTube Summary with ChatGPT & Claude](https://chromewebstore.google.com/detail/youtube-summary-with-chat/nmmicjeknamkfloonkhhcjmomieiodli)
- 汎用AIチャット
  - Gemini
  - ChatGPT
  - Claude

出力が文章だけで、じっくり読み込まないと理解できない、結果的に時間を取られるという共通の課題を抱えている。

- 汎用AIチャットのファイル作成機能
  - Gemini Canvas
  - ChatGPT Canvas
  - Claude Artifact
- 汎用AIエージェント
  - [manus](https://manus.im/)
  - Devin
- パワポ作成AIサービス
  - ChatGPT（PowerPoint出力機能）
  - [Gamma](https://gamma.app/)
  - [Canva Magic Write](https://www.canva.com/)

可視化が得意だが、多機能ゆえ複雑な操作が必要で、操作に時間を取られてしまう。

**<u>差別化戦略</u>**

- 操作を極限まで簡単にし、2クリックで生成できること
- ぱっと見ただけでざっと理解できる＆内容を思い出せること
- 結果が美しく思わずSNSで共有したくなるインフォグラフィックスであること

## 要件定義

### フロントエンド

- モダンでおしゃれなインタフェースであること（PCのみ）
  ChatGPT・ClaudeのパクリでOK
- クリップボードからYouTubeのURLを入力できること（1クリック）
  - 入力をバリデーションすること
  - YouTube APIで動画のメタデータを取得し、サムネイルとメタデータを表示すること
- ドロップダウンでWebページのスタイルを選択できること
- 生成ボタンで処理を開始できること（2クリック）
- 結果を生成する様子が見えること
  ChatGPTの思考過程みたいなイメージ、生成過程をストリーミング（WebSocket or SSE）で受信してかっこよく表示する
- Webページの生成が完了したら自動で遷移すること
- 生成したWebページのヘッダにXへの共有用リンクがあること

### バックエンド

- YouTubeのURLとスタイル値（選択肢固定）を入力とすること
  - 入力をバリデーションすること
- YouTubeから動画のメタデータを取得できること
- YouTubeから日本語のトランスクリプトを取得できること
- Geminiでメタデータとトランスクリプトから構造化されたMarkdownを生成できること
- GeminiでMarkdownとスタイル値からHTMLを生成できること
  - スタイルテンプレートが定義されていること
  - （精度指標）**出力されたHTMLが3分でざっと読める分量であること**
  - （精度指標）**見栄え良くSNSで共有すると映える見た目であること**
- 規定のテンプレートにHTMLを埋め込めること
  - SNS用メタデータが設定されていること
  - （可能であれば）WebページのサムネイルがSNS用メタデータに設定されていること
- 入力データ、中間データ、HTMLをGCSに格納できること
  - （省略）データ保持期間設定・削除ポリシー
- GCSのURLを出力とすること
  - GCSのURLは推測できないこと
- 全ての処理過程をフロントエンドにストリーミングすること

**<u>非機能要件</u>**

- （可能であれば）30秒以内に処理が完了すること

## 設計

### バックエンド

```mermaid
flowchart TB
  S((Start)) --> I([YouTubeのURLとスタイル値の入力])
  I -->|URL| F1[F1: URLを正規化]
  F1 -->|URL| F2[F2: YouTube APIで<br>動画のメタデータを取得]
  F1 -->|URL| F3[F3: yt-dlpで<br>動画のトランスクリプトを<br>取得]
  F2 -->|メタデータ| A1{{A1: Gemini APIで<br>メタデータと<br>トランスクリプトを<br>Markdownに構造化}}
  F3 -->|トランスクリプト| A1
  A1 -->|Markdown| A2{{A2: Markdownから<br>HTMLを生成}}
  I -->|スタイル値| A2
  A2 -->|HTML| F4[F4: ヘッダ付きテンプレートに<br>HTMLを埋め込み]
  F4 -->|HTML| F5[F5: GCSに入力データ、中間データ、HTMLを格納]
  F5 -->|URL| O([GCSのURL])
  O --> E(((End)))
```

### 結合

```mermaid
sequenceDiagram
  participant F as フロントエンド
  participant B as バックエンド
  participant S as GCS
  F ->> B: YouTube URL,<br>スタイル値
  activate B
  par メイン
    B ->> S: 入力データ,<br>中間データ,<br>HTML
  and ストリーミング
    B ->> F: 処理過程をストリーミング
  end
    B ->> F: GCS URL
  deactivate B
  F ->> S: ページ遷移
```

## 調査事項

- [ ]  （ゆんたん）Agent Development Kit：マルチエージェントシステム構築
- [ ]  （ゆんたん）Google AI Studio：プロンプト構築・検証
- [ ]  （かぐさん）ストリーミング（SSE）：処理過程のストリーミング
