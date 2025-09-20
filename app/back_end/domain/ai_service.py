import os
import re
from pathlib import Path

import vertexai
from vertexai.generative_models import GenerativeModel

# Vertex AI 初期化とモデルの用意
_project_id = os.environ.get("GOOGLE_CLOUD_PROJECT")
_location = os.environ.get("GOOGLE_CLOUD_LOCATION", "us-central1")
_model_name = os.environ.get("GEMINI_MODEL", "gemini-2.5-pro")

if _project_id:
    vertexai.init(project=_project_id, location=_location)

def _load_prompt_template(filename: str) -> str:
    """プロンプトテンプレートファイルを読み込む"""
    prompt_dir = Path(__file__).parent.parent / "prompt"
    prompt_file = prompt_dir / filename
    
    try:
        with open(prompt_file, 'r', encoding='utf-8') as f:
            return f.read()
    except FileNotFoundError:
        raise FileNotFoundError(f"プロンプトファイルが見つかりません: {prompt_file}")
    except Exception as e:
        raise Exception(f"プロンプトファイルの読み込みに失敗しました: {e}")

def _extract_html_content(response_text: str) -> str:
    """AI応答からHTMLコンテンツのみを抽出する"""
    # <!DOCTYPE html>から</html>までを抽出
    html_pattern = r'<!DOCTYPE html>.*?</html>'
    match = re.search(html_pattern, response_text, re.DOTALL | re.IGNORECASE)
    
    if match:
        return match.group(0)
    
    # パターンが見つからない場合は、<html>から</html>を試す
    html_pattern = r'<html.*?</html>'
    match = re.search(html_pattern, response_text, re.DOTALL | re.IGNORECASE)
    
    if match:
        return match.group(0)
    
    return response_text

def generate_markdown(metadata: dict, transcript: str) -> str:
    """Markdownテンプレートを使用して動画要約を生成する"""
    template = _load_prompt_template("generate_markdown.md")
    
    # テンプレート内の変数を置換
    prompt = template.format(
        title=metadata.get('title', ''),
        description=metadata.get('description', ''),
        transcript=transcript
    )
    
    response = GenerativeModel(_model_name).generate_content(prompt)
    return response.text

def generate_html(markdown: str, style: str) -> str:
    """HTMLテンプレートを使用してWebページを生成する"""
    template = _load_prompt_template("generate_html.md")
    
    # テンプレート内の変数を置換
    prompt = template.format(
        style=style,
        markdown=markdown
    )
    
    response = GenerativeModel(_model_name).generate_content(prompt)
    
    # HTMLコンテンツのみを抽出してトリミング
    html_content = _extract_html_content(response.text)
    return html_content
