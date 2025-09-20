import os
import logging
import tempfile
import uuid
import shutil

import yt_dlp

logging.basicConfig(level=logging.DEBUG)
logger = logging.getLogger(__name__)

def get_transcript(url: str, lang: str):
    # 一意な作業ディレクトリを作成（Cloud Functions対応）
    unique_id = str(uuid.uuid4())[:8]
    output_dir = tempfile.mkdtemp(prefix=f'youtube_transcript_{unique_id}_')
    ydl_opts = {
        'verbose': True,
        'logger': logger,
        'skip_download': True,
        'writeautomaticsub': True,  # 自動生成字幕を取得
        'writesubtitles': True,     # 手動字幕も取得（利用可能な場合）
        'subtitleslangs': [lang],   # 指定言語の字幕を取得
        'subtitlesformat': 'vtt',   # VTTフォーマットで取得（推奨）
        'outtmpl': os.path.join(output_dir, 'subtitles'),
        # レート制限対策パラメータ
        'sleep_interval': 2,  # ダウンロード間の待機時間（秒）
        'max_sleep_interval': 10,  # 最大待機時間（秒）- sleep_intervalとの組み合わせでランダム待機
        'sleep_interval_subtitles': 1,  # 字幕ダウンロード間の待機時間（秒）
        'retries': 3,  # リトライ回数
        'socket_timeout': 180,  # ソケットタイムアウト（秒）- 長い動画対応
        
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
    try:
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
                                    logging.info(f"Successfully loaded transcript from: {transcript_file}")
                                    return content
                        except UnicodeDecodeError:
                            # UTF-8で読めない場合は他のエンコーディングを試す
                            try:
                                with open(transcript_file, 'r', encoding='cp932') as f:
                                    content = f.read()
                                    if content.strip():
                                        logging.info(f"Successfully loaded transcript with cp932 encoding from: {transcript_file}")
                                        return content
                            except UnicodeDecodeError:
                                logging.warning(f"Failed to decode transcript file: {transcript_file}")
                                continue
                
                logging.warning("No transcript files found or all files were empty")
                return None
                
            except yt_dlp.utils.DownloadError as e:
                logging.error(f"yt-dlp Download Error: {e}")
                return None
            except yt_dlp.utils.ExtractorError as e:
                logging.error(f"yt-dlp Extractor Error: {e}")
                return None
            except Exception as e:
                logging.error(f"Unexpected error fetching transcript: {e}")
                return None
    
    finally:
        # 作業ディレクトリをクリーンアップ
        try:
            if os.path.exists(output_dir):
                shutil.rmtree(output_dir)
                logging.info(f"Cleaned up temporary directory: {output_dir}")
        except Exception as e:
            logging.warning(f"Failed to cleanup temporary directory {output_dir}: {e}")

