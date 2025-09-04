"""
Vertex AI Gemini API サービス
"""
import logging
import os
from typing import Dict, Any, Optional
import vertexai
from vertexai.generative_models import GenerativeModel, Part, FinishReason
import vertexai.preview.generative_models as generative_models

logger = logging.getLogger(__name__)


class VertexAIService:
    """Vertex AI Gemini APIを使用したAI分析サービス"""
    
    def __init__(self, project_id: Optional[str] = None, location: str = "asia-northeast1"):
        """
        VertexAIServiceの初期化
        
        Args:
            project_id: Google CloudプロジェクトID（Noneの場合は環境変数から取得）
            location: リージョン（デフォルト: asia-northeast1）
        """
        self.project_id = project_id or os.environ.get("GOOGLE_CLOUD_PROJECT")
        self.location = location
        self.model_name = "gemini-1.5-pro-002"  # 最新のGeminiモデル
        
        if not self.project_id:
            raise ValueError("Google CloudプロジェクトIDが設定されていません。環境変数GOOGLE_CLOUD_PROJECTを設定してください。")
        
        # Vertex AIの初期化
        vertexai.init(project=self.project_id, location=self.location)
        self.model = GenerativeModel(self.model_name)
        
        # 生成設定
        self.generation_config = {
            "max_output_tokens": 8192,
            "temperature": 0.1,  # 分析結果の一貫性を保つため低めに設定
            "top_p": 0.95,
        }
        
        # 安全設定
        self.safety_settings = {
            generative_models.HarmCategory.HARM_CATEGORY_HATE_SPEECH: generative_models.HarmBlockThreshold.BLOCK_MEDIUM_AND_ABOVE,
            generative_models.HarmCategory.HARM_CATEGORY_DANGEROUS_CONTENT: generative_models.HarmBlockThreshold.BLOCK_MEDIUM_AND_ABOVE,
            generative_models.HarmCategory.HARM_CATEGORY_SEXUALLY_EXPLICIT: generative_models.HarmBlockThreshold.BLOCK_MEDIUM_AND_ABOVE,
            generative_models.HarmCategory.HARM_CATEGORY_HARASSMENT: generative_models.HarmBlockThreshold.BLOCK_MEDIUM_AND_ABOVE,
        }
        
        logger.info(f"VertexAI初期化完了 - プロジェクト: {self.project_id}, リージョン: {self.location}")
    
    def analyze_data(self, prompt: str) -> Dict[str, Any]:
        """
        データ分析をAIに依頼
        
        Args:
            prompt: 分析用プロンプト
            
        Returns:
            Dict[str, Any]: AI分析結果
            
        Raises:
            Exception: AI分析中にエラーが発生した場合
        """
        logger.info("--- Vertex AI Geminiによるデータ分析を開始します ---")
        logger.info(f"使用モデル: {self.model_name}, プロジェクト: {self.project_id}, リージョン: {self.location}")
        
        try:
            # AI APIを呼び出し
            logger.info("Gemini APIを呼び出し中...")
            try:
                response = self.model.generate_content(
                    [prompt],
                    generation_config=self.generation_config,
                    safety_settings=self.safety_settings,
                    stream=False
                )
                logger.info("Gemini API呼び出し完了 ✓")
            except Exception as e:
                logger.error(f"Gemini API呼び出しエラー: {str(e)}")
                raise Exception(f"AI APIの呼び出しに失敗しました: {str(e)}")
            
            # レスポンスの処理
            logger.info("AIレスポンスを処理中...")
            if response.candidates:
                candidate = response.candidates[0]
                logger.info(f"候補レスポンス取得: 完了理由={candidate.finish_reason.name}")
                
                # 完了理由をチェック
                if candidate.finish_reason == FinishReason.STOP:
                    try:
                        analysis_text = candidate.content.parts[0].text
                        token_count = self._estimate_token_count(analysis_text)
                        
                        result = {
                            "status": "success",
                            "analysis_text": analysis_text,
                            "model_used": self.model_name,
                            "finish_reason": candidate.finish_reason.name,
                            "token_count": token_count
                        }
                        
                        logger.info(f"AI分析完了 ✓ - トークン数概算: {token_count}, レスポンス長: {len(analysis_text)} 文字")
                        return result
                    except Exception as e:
                        logger.error(f"レスポンス処理エラー: {str(e)}")
                        raise Exception(f"AIレスポンスの処理に失敗しました: {str(e)}")
                    
                else:
                    # 安全フィルターやその他の理由で停止した場合
                    error_msg = f"AI生成が完了しませんでした。理由: {candidate.finish_reason.name}"
                    logger.warning(error_msg)
                    
                    return {
                        "status": "partial",
                        "analysis_text": "分析を完了できませんでした。データの内容を確認してください。",
                        "error": error_msg,
                        "finish_reason": candidate.finish_reason.name
                    }
            else:
                error_msg = "AIからのレスポンスが取得できませんでした"
                logger.error(error_msg)
                raise Exception(error_msg)
                
        except Exception as e:
            logger.error(f"Vertex AI分析中にエラー: {str(e)}")
            raise Exception(f"AI分析に失敗しました: {str(e)}")
    
    def _estimate_token_count(self, text: str) -> int:
        """
        テキストのトークン数を概算
        
        Args:
            text: 対象テキスト
            
        Returns:
            int: 概算トークン数
        """
        # 簡易的な計算（実際のトークン数とは異なる場合があります）
        return len(text.split()) * 1.3  # 英語の場合の概算
    
    def test_connection(self) -> bool:
        """
        Vertex AIへの接続テスト
        
        Returns:
            bool: 接続成功の場合True
        """
        try:
            test_prompt = "こんにちは、接続テストです。簡単に応答してください。"
            response = self.model.generate_content(
                [test_prompt],
                generation_config={"max_output_tokens": 100, "temperature": 0.1},
                safety_settings=self.safety_settings
            )
            
            if response.candidates and response.candidates[0].finish_reason == FinishReason.STOP:
                logger.info("Vertex AI接続テスト成功")
                return True
            else:
                logger.warning("Vertex AI接続テスト失敗")
                return False
                
        except Exception as e:
            logger.error(f"Vertex AI接続テスト中にエラー: {str(e)}")
            return False
    
    def get_model_info(self) -> Dict[str, Any]:
        """
        使用中のモデル情報を取得
        
        Returns:
            Dict[str, Any]: モデル情報
        """
        return {
            "model_name": self.model_name,
            "project_id": self.project_id,
            "location": self.location,
            "max_output_tokens": self.generation_config["max_output_tokens"],
            "temperature": self.generation_config["temperature"]
        }
