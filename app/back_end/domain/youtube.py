import logging

import yt_dlp
import logging

# ロガーの設定
logger = logging.getLogger(__name__)


logging.basicConfig(level=logging.DEBUG)
logger = logging.getLogger(__name__)


def get_youtube_metadata(url: str):
    ydl_opts = {
        'verbose': True,
        'logger': logger,
        'extract_flat': True,  # プレイリストの基本情報のみ取得（高速化）
        'force_generic_extractor': True,  # 汎用エクストラクター使用（仕様変更耐性）
        'sleep_interval': 1,  # リクエスト間の待機時間（秒）
        'max_sleep_interval': 5,  # 最大待機時間（秒）
        'sleep_interval_requests': 1,  # リクエスト毎の待機時間
        'retries': 3,  # リトライ回数
        'socket_timeout': 180,  # ソケットタイムアウト（秒）- 長い動画対応

        'listsubtitles': True,
        
        # Bot検出対策パラメータ
        # 'extractor_args': {
        #     'youtube': {
        #         'player_client': ['android', 'web'],
        #         'skip': ['dash', 'hls']
        #     }
        # },
        # 'headers': {
        #     'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
        # },

        # cookie指定
        'cookiefile': 'cookies.txt',
    }
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        try:
            info = ydl.extract_info(url, download=False)
            if not info:
                logger.error(f"URLから情報を取得できませんでした: {url}")
                return None
            return ydl.sanitize_info(info, remove_private_keys=True)
        except yt_dlp.utils.DownloadError as e:
            logger.error(f"yt-dlp Download Error - URL: {url}, エラー: {e}")
            return None
        except yt_dlp.utils.ExtractorError as e:
            logger.error(f"yt-dlp Extractor Error - URL: {url}, エラー: {e}")
            return None
        except Exception as e:
            logger.error(f"予期しないエラー - URL: {url}, エラー: {e}")
            return None

