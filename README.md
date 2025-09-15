# YouTubeLM

YouTubeのURLを入力しスタイルを選択するだけで、動画の内容を分析し要点をまとめた見やすく映えるWebページを自動生成するAIエージェント。

## 使い方

### バックエンド (Flask)

1. **バックエンドディレクトリに移動**:
   ```bash
   cd app/back_end
   ```

2. **仮想環境の作成と有効化**:
   ```bash
   # For macOS/Linux
   python3 -m venv venv
   source venv/bin/activate

   # For Windows
   python -m venv venv
   venv\Scripts\activate
   ```

3. **依存関係のインストール**:
   ```bash
   pip install -r requirements.txt
   ```

4. **開発サーバーの起動**:
   ```bash
   python main.py
   ```
   バックエンドは `http://localhost:8080` で起動します。

### フロントエンド (Next.js)

1. **フロントエンドディレクトリに移動**:
   ```bash
   cd app/front_end
   ```

2. **依存関係のインストール**:
   ```bash
   npm install
   ```

3. **開発サーバーの起動**:
   ```bash
   npm run dev
   ```
   フロントエンドは `http://localhost:3000` で起動します。

## スケジュール

```mermaid
gantt
    title AIエージェントハッカソン スケジュール
    dateFormat  YYYY-MM-DD
    axisFormat %_m/%_d %a
    tickInterval 1week
    weekday saturday

    提出締切                :vert, v1, 2025-09-24, 1d
    GENKaigi 2025 in Osaka :vert, v2, 2025-08-30, 1d

    section 企画
    チームビルディング      :a1, 2025-08-23, 1w
    アイデア出し           :a2, 2025-08-23, 1w
    顧客を見つける          :a3, 2025-08-27, 2025-08-30

    section イテレーション
    スプリント1             :s1, after a3, 1w
    スプリント2             :s2, after s1, 1w
    スプリント3             :s3, after s2, 1w

    section 提出準備
    リリース準備            :c1, after s3, 4d
    Zenn記事作成            :c2, after s3, 4d
    デモ動画作成            :c3, after s3, 4d
```

## セキュリティ

### Pre-commit Hook

このプロジェクトには、Gemini CLIを使用した機密情報検出のpre-commit hookが実装されています。

**機能：**
- Gemini AIによる機密情報の自動検出
- パターンマッチングによるバックアップ検出
- APIキー、トークン、データベース接続文字列などの検出
- 多層防御によるセキュリティ強化

**使用方法：**
- 通常のコミット時に自動実行されます
- チェックを一時的にスキップする場合：`git commit --no-verify`

**設定方法：**
```bash
# git hooksディレクトリを使用するように設定
git config core.hooksPath git-hooks/
```