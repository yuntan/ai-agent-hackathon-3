import google.generativeai as genai
import os

genai.configure(api_key=os.environ["GEMINI_API_KEY"])
model = genai.GenerativeModel('gemini-1.5-flash')

def generate_markdown(metadata: dict, transcript: str) -> str:
    prompt = f"""
    YouTube video metadata:
    Title: {metadata.get('title')}
    Description: {metadata.get('description')}

    Transcript:
    {transcript}

    Based on the above information, generate a concise and informative summary of the video in Markdown format.
    """
    response = model.generate_content(prompt)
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
    response = model.generate_content(prompt)
    return response.text
