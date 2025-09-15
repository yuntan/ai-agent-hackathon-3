# Data Model for YouTubeLM

## Entities

### YouTubeVideo

ユーザーが分析対象として指定するYouTube動画を表します。

- **Fields**:
  - `url` (string, required): YouTube動画のURL。
  - `video_id` (string): 動画のID。
  - `channel_id` (string): 動画のチャンネルID。
  - `channel_name` (string): 動画のチャンネル名。
  - `thumbnail_url` (string): 動画のサムネイルURL。
  - `title` (string): 動画のタイトル。
  - `description` (string): 動画の概要欄。
  - `duration` (number): 動画の再生時間(秒)。
  - `published_at` (string): 動画の公開日時。
  - `transcript` (string): 動画の日本語トランスクリプト。

### GeneratedPage

分析結果として生成されたWebページを表します。

- **Fields**:
  - `html_content` (string): 生成されたページのHTMLコンテンツ。
  - `style` (string): 適用されたデザインスタイル名。
  - `gcs_url` (string): Google Cloud Storageに保存されたページの公開URL。

### StyleTemplate

生成されるWebページの見た目を定義するテンプレートです。

- **Fields**:
  - `name` (string, required): スタイル名 (例: "スタイリッシュ", "ミニマル")。
  - `template_file` (string): スタイルを定義するテンプレートファイルのパス。

## Relationships

- `GeneratedPage` は一つの `StyleTemplate` を持ちます。
- `GeneratedPage` は一つの `YouTubeVideo` の分析結果です。
