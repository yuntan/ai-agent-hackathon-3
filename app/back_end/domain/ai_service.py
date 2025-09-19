import os

import vertexai
from vertexai.generative_models import GenerativeModel

# Vertex AI 初期化とモデルの用意
_project_id = os.environ.get("GOOGLE_CLOUD_PROJECT")
_location = os.environ.get("GOOGLE_CLOUD_LOCATION", "us-central1")
_model_name = os.environ.get("GEMINI_MODEL", "gemini-2.5-pro")

if _project_id:
    vertexai.init(project=_project_id, location=_location)

def generate_markdown(metadata: dict, transcript: str) -> str:
    prompt = f"""
    YouTube動画の情報を分析して、簡潔で分かりやすいMarkdown形式の要約を生成してください。

    ## 動画情報
    タイトル: {metadata.get('title')}
    説明: {metadata.get('description')}

    ## トランスクリプト
    {transcript}

    ## 生成指示
    以下の要件に従って、動画の内容を構造化されたMarkdownで要約してください：

    1. **読みやすさ**: 3分で読める分量にまとめる
    2. **構造化**: 適切な見出し（#, ##, ###）を使用
    3. **要点抽出**: 動画の核心的な内容を漏らさず整理
    4. **視覚的**: 箇条書き、番号付きリスト、引用を効果的に活用
    5. **日本語**: 自然で読みやすい日本語で記述

    ## 推奨構造
    - # メインタイトル
    - ## 概要・要約
    - ## 主要なポイント（複数のセクション）
    - ## まとめ・結論

    美しく、SNSで共有したくなるような魅力的な要約を作成してください。
    """
    response = GenerativeModel(_model_name).generate_content(prompt)
    return response.text

def generate_html(markdown: str, style: str) -> str:
    prompt = f"""
    以下のMarkdownを美しいインフォグラフィック風のHTMLページに変換してください。

    ## スタイル指定
    {style}

    ## デザイン要件
    1. **インフォグラフィック風レイアウト**: 
       - モダンでクリーンなパステルカラーを使用
       - 背景色: #f8f9fa
       - キーカラー: #f58b1e, #f0b865, #fbc30e, #c1c936, #a1cca1
       - 角丸の四角形（border-radius: 12px）で主要ポイントをグリッド式に配置

    2. **視覚的要素**:
       - 各セクションの左側に円形のアイコン（番号または関連アイコン）を配置
       - カードスタイルのレイアウト（box-shadow使用）
       - 適切な余白とパディング

    3. **フォント設計**:
       - タイトル: 24px、濃い色（#2c3e50）
       - セクション見出し: 20px、濃い色（#34495e）
       - 本文: 16px、黒色（#333333）
       - 日本語フォント対応（Noto Sans JP, sans-serif）

    4. **レスポンシブ対応**:
       - モバイル・デスクトップ両対応
       - グリッドレイアウト（CSS Grid使用）

    5. **SEO・アクセシビリティ**:
       - 適切なmeta要素（title, description, og:tags）
       - alt属性、aria-label等の配慮

    ## 対象Markdown
    {markdown}

    完全なHTMLドキュメントを生成してください（<!DOCTYPE html>から</html>まで）。
    スタイリングは<style>タグ内に記述し、外部依存を避けてください。
    見た目が美しく、魅力的なインフォグラフィック風ページを作成してください。
    """
    response = GenerativeModel(_model_name).generate_content(prompt)
    return response.text
