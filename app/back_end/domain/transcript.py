import yt_dlp
import os

def get_transcript(url: str):
    output_dir = '/tmp'
    ydl_opts = {
        'quiet': True,
        'no_warnings': True,
        'skip_download': True,
        'writeautomaticsub': True,
        'subtitleslangs': ['ja', 'en'],
        'outtmpl': os.path.join(output_dir, 'subtitles'),
    }
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        try:
            ydl.download([url])
            transcript_file_ja = os.path.join(output_dir, 'subtitles.ja.vtt')
            transcript_file_en = os.path.join(output_dir, 'subtitles.en.vtt')

            if os.path.exists(transcript_file_ja):
                with open(transcript_file_ja, 'r', encoding='utf-8') as f:
                    return f.read()
            elif os.path.exists(transcript_file_en):
                with open(transcript_file_en, 'r', encoding='utf-8') as f:
                    return f.read()
            else:
                return None
        except Exception as e:
            print(f"Error fetching transcript: {e}")
            return None

