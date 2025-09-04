"""
Google Cloud Storage アップロードドメインロジック
"""
import logging
from typing import Optional
import uuid
import os
from google.cloud import storage
from google.cloud.exceptions import GoogleCloudError

logger = logging.getLogger(__name__)


class StorageUploader:
    """Google Cloud StorageにHTMLをアップロードするクラス"""
    
    def __init__(self, bucket_name: Optional[str] = None):
        """
        StorageUploaderの初期化
        
        Args:
            bucket_name: 使用するバケット名（Noneの場合は環境変数から取得）
        """
        self.project_id = os.environ.get("GOOGLE_CLOUD_PROJECT")
        self.bucket_name = bucket_name or os.environ.get("GCS_BUCKET_NAME") or f"{self.project_id}-analysis-results"
        
        if not self.project_id:
            raise ValueError("Google CloudプロジェクトIDが設定されていません。")
        
        # Google Cloud Storageクライアントの初期化
        try:
            logger.info(f"Storage client初期化開始 - プロジェクト: {self.project_id}")
            self.client = storage.Client(project=self.project_id)
            logger.info(f"Storage client初期化完了 - プロジェクト: {self.project_id}, バケット: {self.bucket_name}")
        except Exception as e:
            logger.error(f"Storage client初期化エラー: {str(e)}")
            logger.error(f"エラーの種類: {type(e).__name__}")
            
            # 認証関連のエラーかチェック
            if "authentication" in str(e).lower() or "credentials" in str(e).lower():
                logger.error("認証エラーの可能性があります。以下を確認してください:")
                logger.error("1. gcloud auth application-default login を実行")
                logger.error("2. GOOGLE_APPLICATION_CREDENTIALS環境変数の設定")
                logger.error("3. Google Cloud Storage APIが有効化されているか")
            
            raise
    
    def upload_html(self, html_content: str) -> Optional[str]:
        """
        HTMLをGoogle Cloud Storageにアップロードして公開URLを返す
        
        Args:
            html_content: アップロードするHTMLの内容
            
        Returns:
            Optional[str]: 公開されたサイトのURL、失敗時はNone
        """
        logger.info("HTML のアップロードを開始します")
        
        try:
            # サブステップ5.1: ユニークなファイル名を生成
            logger.info("サブステップ5.1: ファイル名生成を開始")
            try:
                analysis_id = str(uuid.uuid4())
                file_name = f"analysis-results/{analysis_id}/index.html"
                logger.info(f"サブステップ5.1: ファイル名生成完了 ✓ (ID: {analysis_id})")
            except Exception as e:
                logger.error(f"ファイル名生成エラー: {str(e)}")
                raise Exception(f"ファイル名の生成に失敗しました: {str(e)}")
            
            # サブステップ5.2: バケットの取得または作成
            logger.info("サブステップ5.2: バケット取得/作成を開始")
            try:
                bucket = self._get_or_create_bucket()
                if not bucket:
                    raise Exception("バケットオブジェクトが取得できませんでした")
                logger.info(f"サブステップ5.2: バケット準備完了 ✓ (バケット名: {self.bucket_name})")
            except Exception as e:
                logger.error(f"バケット取得/作成エラー: {str(e)}")
                raise Exception(f"バケットの準備に失敗しました: {str(e)}")
            
            # サブステップ5.3: HTMLファイルをアップロード
            logger.info("サブステップ5.3: HTMLファイルアップロードを開始")
            try:
                blob = bucket.blob(file_name)
                blob.upload_from_string(
                    html_content,
                    content_type='text/html; charset=utf-8'
                )
                logger.info(f"サブステップ5.3: ファイルアップロード完了 ✓ (サイズ: {len(html_content)} 文字)")
            except Exception as e:
                logger.error(f"ファイルアップロードエラー: {str(e)}")
                raise Exception(f"ファイルのアップロードに失敗しました: {str(e)}")
            
            # サブステップ5.4: ファイルを公開設定
            logger.info("サブステップ5.4: ファイル公開設定を開始")
            try:
                blob.make_public()
                public_url = blob.public_url
                logger.info(f"サブステップ5.4: 公開設定完了 ✓ (URL: {public_url})")
            except Exception as e:
                logger.error(f"公開設定エラー: {str(e)}")
                raise Exception(f"ファイルの公開設定に失敗しました: {str(e)}")
            
            logger.info("--- HTMLアップロードが正常に完了しました ---")
            return public_url
            
        except GoogleCloudError as e:
            logger.error(f"Google Cloud Storage エラー: {str(e)}")
            return None
        except Exception as e:
            logger.error(f"HTMLアップロード中にエラー: {str(e)}")
            return None
    
    def _get_or_create_bucket(self) -> Optional[storage.Bucket]:
        """
        バケットを取得、存在しない場合は作成
        
        Returns:
            Optional[storage.Bucket]: バケットオブジェクト、失敗時はNone
        """
        try:
            # バケットが存在するかチェック
            bucket = self.client.bucket(self.bucket_name)
            
            if bucket.exists():
                logger.info(f"既存のバケットを使用: {self.bucket_name}")
                return bucket
            
            # バケットが存在しない場合は作成
            logger.info(f"バケットを作成中: {self.bucket_name}")
            bucket = self.client.create_bucket(
                self.bucket_name,
                location="asia-northeast1"  # 東京リージョン
            )
            
            # バケットを公開読み取り可能に設定
            self._setup_bucket_permissions(bucket)
            
            logger.info(f"バケットを作成しました: {self.bucket_name}")
            return bucket
            
        except GoogleCloudError as e:
            logger.error(f"バケット操作エラー: {str(e)}")
            return None
        except Exception as e:
            logger.error(f"バケット取得/作成中にエラー: {str(e)}")
            return None
    
    def _setup_bucket_permissions(self, bucket: storage.Bucket) -> bool:
        """
        バケットの権限設定（公開読み取り可能）
        
        Args:
            bucket: 設定対象のバケット
            
        Returns:
            bool: 設定成功時True
        """
        try:
            # 公開読み取り権限を追加
            policy = bucket.get_iam_policy(requested_policy_version=3)
            policy.bindings.append({
                "role": "roles/storage.objectViewer",
                "members": {"allUsers"}
            })
            bucket.set_iam_policy(policy)
            
            logger.info("バケット権限設定完了")
            return True
            
        except Exception as e:
            logger.warning(f"バケット権限設定エラー (続行します): {str(e)}")
            return False

