import yt_dlp

def get_youtube_metadata(url: str):
    ydl_opts = {
        'quiet': True,  # ログ出力を抑制
        'no_warnings': True,  # 警告メッセージを非表示
        'extract_flat': True,  # プレイリストの基本情報のみ取得（高速化）
        'force_generic_extractor': True,  # 汎用エクストラクター使用（仕様変更耐性）
        'sleep_interval': 1,  # リクエスト間の待機時間（秒）
        'max_sleep_interval': 5,  # 最大待機時間（秒）
        'sleep_interval_requests': 1,  # リクエスト毎の待機時間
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
            info = ydl.extract_info(url, download=False)
            return {
                'title': info.get('title'),
                'description': info.get('description'),
                'thumbnail': info.get('thumbnail'),
                'duration': info.get('duration'),
                'channel': info.get('channel'),
            }
        except yt_dlp.utils.DownloadError as e:
            print(f"Error fetching metadata: {e}")
            return None

