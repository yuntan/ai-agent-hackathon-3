from flask import Flask, request, Response
from app.back_end.src.domain.youtube import get_youtube_metadata
from app.back_end.src.domain.transcript import get_transcript
from app.back_end.src.domain.ai_service import generate_markdown, generate_html
from app.back_end.src.domain.storage import upload_html
import json

app = Flask(__name__)

@app.route('/analyze', methods=['POST'])
def analyze():
    data = request.get_json()
    youtube_url = data.get('youtube_url')
    style = data.get('style')

    def generate():
        yield "event: message\ndata: " + json.dumps({"status": "Fetching metadata..."}) + "\n\n"
        metadata = get_youtube_metadata(youtube_url)
        if not metadata:
            yield "event: error\ndata: " + json.dumps({"error": "Failed to fetch metadata."}) + "\n\n"
            return

        yield "event: message\ndata: " + json.dumps({"status": "Fetching transcript..."}) + "\n\n"
        transcript = get_transcript(youtube_url)
        if not transcript:
            yield "event: error\ndata: " + json.dumps({"error": "Failed to fetch transcript."}) + "\n\n"
            return

        yield "event: message\ndata: " + json.dumps({"status": "Generating summary..."}) + "\n\n"
        markdown = generate_markdown(metadata, transcript)

        yield "event: message\ndata: " + json.dumps({"status": "Generating web page..."}) + "\n\n"
        html_content = generate_html(markdown, style)

        yield "event: message\ndata: " + json.dumps({"status": "Uploading to cloud..."}) + "\n\n"
        gcs_url = upload_html(html_content)

        yield "event: done\ndata: " + json.dumps({"url": gcs_url}) + "\n\n"

    return Response(generate(), mimetype='text/event-stream')

if __name__ == '__main__':
    app.run(debug=True, port=8080)

