from google.cloud import storage
import os
import uuid
import json
import logging
from datetime import datetime

logger = logging.getLogger(__name__)

def upload_html(html_content: str) -> tuple[str, str]:
    """
    HTMLコンテンツをCloud Storageにアップロードする
    
    Args:
        html_content (str): アップロードするHTMLコンテンツ
        
    Returns:
        tuple[str, str]: (公開URL, ディレクトリ名)
    """
    bucket_name = os.environ.get("GCS_BUCKET_NAME")
    if not bucket_name:
        raise ValueError("GCS_BUCKET_NAME environment variable not set.")

    storage_client = storage.Client()
    bucket = storage_client.bucket(bucket_name)
    
    # UUIDをディレクトリ名として使用し、ファイル名はresultにする
    uuid_dir = str(uuid.uuid4())
    file_path = f"{uuid_dir}/result"
    blob = bucket.blob(file_path)
    
    blob.upload_from_string(html_content, content_type='text/html')
    
    return blob.public_url, uuid_dir

def upload_analysis_log(log_data: dict, directory: str) -> bool:
    """
    分析ログをCloud Storageにプライベート（非公開）でアップロードする
    
    Args:
        log_data (dict): ログデータ
        directory (str): 保存先ディレクトリ（HTMLと同じディレクトリ）
        
    Returns:
        bool: アップロード成功時True、失敗時False（処理は続行）
    """
    try:
        bucket_name = os.environ.get("GCS_BUCKET_NAME")
        if not bucket_name:
            logger.warning("GCS_BUCKET_NAME環境変数が設定されていません。分析ログの保存をスキップします。")
            return False

        storage_client = storage.Client()
        bucket = storage_client.bucket(bucket_name)
        
        # ファイル名に現在時刻を含める
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        file_path = f"{directory}/analysis_log_{timestamp}.json"
        blob = bucket.blob(file_path)
        
        # ログデータをJSON形式でプライベート（非公開）保存
        log_json = json.dumps(log_data, ensure_ascii=False, indent=2)
        blob.upload_from_string(
            log_json, 
            content_type='application/json'
        )
        
        # ファイルを非公開に設定（パブリックアクセスを無効化）
        blob.make_private()
        
        logger.info(f"分析ログをプライベートで保存しました: {file_path}")
        return True
        
    except Exception as e:
        logger.warning(f"分析ログの保存に失敗しましたが、処理を続行します: {str(e)}")
        return False
