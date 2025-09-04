"""
CSVファイル分析ドメインロジック
"""
import logging
from typing import Dict, Any
from werkzeug.datastructures import FileStorage
from ..csv_processor.csv_file_processor import CSVFileProcessor
from ..ai_service.vertex_ai_service import VertexAIService

logger = logging.getLogger(__name__)


class CSVAnalyzer:
    """CSVファイルの分析を行うクラス"""
    
    def __init__(self):
        """CSVAnalyzerの初期化"""
        self.csv_processor = CSVFileProcessor()
        self.ai_service = VertexAIService()
    
    def analyze_csv(self, csv_file: FileStorage, prompt: str) -> Dict[str, Any]:
        """
        CSVファイルとプロンプトを元にデータ分析を実行
        
        Args:
            csv_file: アップロードされたCSVファイル
            prompt: 分析内容のプロンプト
            
        Returns:
            Dict[str, Any]: 分析結果
        """
        logger.info("--- CSV分析を開始します ---")
        
        try:
            # サブステップ3.1: CSVファイルを処理・文字列化
            logger.info("サブステップ3.1: CSVファイル処理を開始")
            try:
                csv_data = self.csv_processor.process_csv_file(csv_file)
                logger.info(f"サブステップ3.1: CSV処理完了 ✓ ({csv_data['sample_rows']}行 x {csv_data['total_cols']}列)")
            except Exception as e:
                logger.error(f"CSVファイル処理エラー: {str(e)}")
                raise Exception(f"CSVファイルの処理に失敗しました: {str(e)}")
            
            # サブステップ3.2: 分析用プロンプトの構築
            logger.info("サブステップ3.2: 分析プロンプト構築を開始")
            try:
                analysis_prompt = self._build_analysis_prompt(csv_data['csv_string'], prompt)
                logger.info(f"サブステップ3.2: プロンプト構築完了 ✓ (長さ: {len(analysis_prompt)} 文字)")
            except Exception as e:
                logger.error(f"プロンプト構築エラー: {str(e)}")
                raise Exception(f"分析プロンプトの構築に失敗しました: {str(e)}")
            
            # サブステップ3.3: AI分析の実行
            logger.info("サブステップ3.3: AI分析実行を開始")
            try:
                ai_response = self._call_ai_analysis(analysis_prompt)
                logger.info(f"サブステップ3.3: AI分析完了 ✓ (レスポンス長: {len(ai_response)} 文字)")
            except Exception as e:
                logger.error(f"AI分析実行エラー: {str(e)}")
                raise Exception(f"AI分析の実行に失敗しました: {str(e)}")
            
            # サブステップ3.4: 分析結果の構築
            logger.info("サブステップ3.4: 分析結果構築を開始")
            try:
                analysis_result = {
                    "status": "success",
                    "file_info": {
                        "filename": csv_data['original_filename'],
                        "total_rows": csv_data['total_rows'],
                        "total_cols": csv_data['total_cols'],
                        "columns": csv_data['columns']
                    },
                    "analysis_data": ai_response,
                    "insights": ai_response  # TODO: 構造化された洞察に変更
                }
                logger.info("サブステップ3.4: 分析結果構築完了 ✓")
            except Exception as e:
                logger.error(f"分析結果構築エラー: {str(e)}")
                raise Exception(f"分析結果の構築に失敗しました: {str(e)}")
            
            logger.info("--- CSV分析が完了しました ---")
            return analysis_result
            
        except Exception as e:
            logger.error(f"CSV分析中にエラー: {str(e)}")
            raise Exception(f"CSV分析に失敗しました: {str(e)}")
    
    def _build_analysis_prompt(self, csv_string: str, user_prompt: str) -> str:
        """
        分析用のプロンプトを構築
        
        Args:
            csv_string: 処理されたCSVデータの文字列
            user_prompt: ユーザーからの分析要求
            
        Returns:
            str: AI分析用の完全なプロンプト
        """
        base_prompt = f"""
あなたはデータ分析の専門家です。以下のCSVデータを分析して、ユーザーの要求に答えてください。

【データ】
{csv_string}

【ユーザーの分析要求】
{user_prompt}

【重要】この分析結果は、HTMLページとして美しく表示されます。以下の点を考慮してください：
- 見出しは階層構造で整理する（##、###を使用）
- 数値やデータは表形式で整理する
- 重要なポイントは箇条書きで明確にする
- グラフや図表の説明も含める（実際のグラフは別途生成されます）
- 読みやすく、視覚的に分かりやすい構成にする

【回答の構成】
## データ概要
（データの基本情報、行数、列数、期間など）

## 分析結果
（具体的な分析内容、数値、傾向など）

## 重要な洞察
（データから読み取れる重要なポイント）

## 推奨事項
（実用的なアクションアイテム）

分析結果は具体的で実用的な内容にし、HTMLとして表示する際に見やすくなるよう構成してください。
"""
        return base_prompt
    
    def _call_ai_analysis(self, prompt: str) -> str:
        """
        AI分析を実行
        
        Args:
            prompt: 分析用プロンプト
            
        Returns:
            str: AI分析結果
        """
        logger.info("Vertex AI Geminiによる分析を実行します")
        
        try:
            # Vertex AI Gemini APIを呼び出し
            ai_result = self.ai_service.analyze_data(prompt)
            
            analysis_text = ai_result["analysis_text"]
            
            if ai_result["status"] == "success":
                logger.info(f"AI分析成功 - モデル: {ai_result.get('model_used', 'unknown')}")
            else:  # "partial" の場合
                logger.warning(f"AI分析部分的成功: {ai_result.get('error', 'unknown error')}")
            
            # 分析結果をログに出力（最初の500文字と最後の200文字）
            if len(analysis_text) > 700:
                preview = analysis_text[:500] + "\n...(中略)...\n" + analysis_text[-200:]
            else:
                preview = analysis_text
            
            logger.info(f"AI分析結果 (長さ: {len(analysis_text)} 文字)")
            logger.info("=== AI分析結果内容 ===")
            logger.info(preview)
            logger.info("=== AI分析結果終了 ===")
            
            return analysis_text
                
        except Exception as e:
            logger.error(f"AI分析呼び出し中にエラー: {str(e)}")
            # エラー時は例外を再発生させて、上位でエラーレスポンスを返すようにする
            raise Exception(f"AI分析サービスでエラーが発生しました: {str(e)}")
    

