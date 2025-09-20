import yt_dlp

def get_youtube_metadata(url: str):
    ydl_opts = {
        'quiet': True,  # ログ出力を抑制
        'no_warnings': True,  # 警告メッセージを非表示
        'sleep_interval': 1,  # ダウンロード間の待機時間（秒）
        'max_sleep_interval': 5,  # 最大待機時間（秒）- sleep_intervalとの組み合わせでランダム待機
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
            info = ydl.extract_info(url, download=False)
            if not info:
                print("Error: No information extracted from URL")
                return None
                
            return {
                'title': info.get('title', 'Unknown Title'),
                'description': info.get('description', ''),
                'thumbnail': info.get('thumbnail', ''),
                'duration': info.get('duration', 0),
                'channel': info.get('channel', 'Unknown Channel'),
            }
        except yt_dlp.utils.DownloadError as e:
            print(f"yt-dlp Download Error: {e}")
            return None
        except yt_dlp.utils.ExtractorError as e:
            print(f"yt-dlp Extractor Error: {e}")
            return None
        except Exception as e:
            print(f"Unexpected error fetching metadata: {e}")
            return None

