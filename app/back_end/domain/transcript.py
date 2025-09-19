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
        # レート制限対策パラメータ
        'sleep_interval': 2,  # リクエスト間の待機時間（秒）
        'max_sleep_interval': 10,  # 最大待機時間（秒）
        'sleep_interval_requests': 2,  # リクエスト毎の待機時間
        'retries': 3,  # リトライ回数
        'socket_timeout': 180,  # ソケットタイムアウト（秒）- 長い動画対応
        
        # Bot検出対策パラメータ
        'extractor_args': {
            'youtube': {
                'player_client': ['android', 'web'],
                'skip': ['dash', 'hls']
            }
        },
        'headers': {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
        }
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

