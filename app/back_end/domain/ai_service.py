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
    YouTube video metadata:
    Title: {metadata.get('title')}
    Description: {metadata.get('description')}

    Transcript:
    {transcript}

    Based on the above information, generate a concise and informative summary of the video in Markdown format.
    """
    response = GenerativeModel(_model_name).generate_content(prompt)
    return response.text

def generate_html(markdown: str, style: str) -> str:
    prompt = f"""
    Convert the following Markdown to a beautiful HTML page.
    Style: {style}

    The page should include a "Share on X" button in the header.
    The button should share the current page URL.
    The share URL is `https://twitter.com/intent/tweet?url={{URL}}&text={{TEXT}}`.
    You can use JavaScript to get the current URL and the page title for the text.

    Markdown:
    {markdown}

    HTML:
    """
    response = GenerativeModel(_model_name).generate_content(prompt)
    return response.text
