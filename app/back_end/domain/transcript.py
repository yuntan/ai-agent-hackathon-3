import yt_dlp
import os

def get_transcript(url: str):
    output_dir = '/tmp'
    ydl_opts = {
        'quiet': True,
        'no_warnings': True,
        'skip_download': True,
        'writeautomaticsub': True,  # 自動生成字幕を取得
        'writesubtitles': True,     # 手動字幕も取得（利用可能な場合）
        'subtitleslangs': ['ja', 'en'],  # 日本語と英語の字幕を取得
        'subtitlesformat': 'vtt',   # VTTフォーマットで取得（推奨）
        'outtmpl': os.path.join(output_dir, 'subtitles'),
        # レート制限対策パラメータ
        'sleep_interval': 2,  # ダウンロード間の待機時間（秒）
        'max_sleep_interval': 10,  # 最大待機時間（秒）- sleep_intervalとの組み合わせでランダム待機
        'sleep_interval_subtitles': 1,  # 字幕ダウンロード間の待機時間（秒）
        'retries': 3,  # リトライ回数
        'socket_timeout': 180,  # ソケットタイムアウト（秒）- 長い動画対応
        
        # Bot検出対策パラメータ（改善版）
        'extractor_args': {
            'youtube': {
                'player_client': ['android', 'web'],
                'skip': ['dash', 'hls'],  # DASH/HLSマニフェストをスキップ
            }
        },
        'headers': {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
        }
    }
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        try:
            ydl.download([url])
            
            # 字幕ファイルのパスを確認（手動字幕と自動生成字幕の両方をチェック）
            transcript_files = [
                os.path.join(output_dir, 'subtitles.ja.vtt'),      # 日本語手動字幕
                os.path.join(output_dir, 'subtitles.ja-auto.vtt'), # 日本語自動生成字幕
                os.path.join(output_dir, 'subtitles.en.vtt'),      # 英語手動字幕
                os.path.join(output_dir, 'subtitles.en-auto.vtt'), # 英語自動生成字幕
            ]
            
            for transcript_file in transcript_files:
                if os.path.exists(transcript_file):
                    try:
                        with open(transcript_file, 'r', encoding='utf-8') as f:
                            content = f.read()
                            if content.strip():  # 空でない場合のみ返す
                                print(f"Successfully loaded transcript from: {transcript_file}")
                                return content
                    except UnicodeDecodeError:
                        # UTF-8で読めない場合は他のエンコーディングを試す
                        try:
                            with open(transcript_file, 'r', encoding='cp932') as f:
                                content = f.read()
                                if content.strip():
                                    print(f"Successfully loaded transcript with cp932 encoding from: {transcript_file}")
                                    return content
                        except UnicodeDecodeError:
                            print(f"Failed to decode transcript file: {transcript_file}")
                            continue
            
            print("No transcript files found or all files were empty")
            return None
            
        except yt_dlp.utils.DownloadError as e:
            print(f"yt-dlp Download Error: {e}")
            return None
        except yt_dlp.utils.ExtractorError as e:
            print(f"yt-dlp Extractor Error: {e}")
            return None
        except Exception as e:
            print(f"Unexpected error fetching transcript: {e}")
            return None

