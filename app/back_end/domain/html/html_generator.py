"""
HTML生成ドメインロジック
"""
import logging
from typing import Dict, Any
import uuid
from datetime import datetime
from ..ai_service.vertex_ai_service import VertexAIService

logger = logging.getLogger(__name__)


class HTMLGenerator:
    """分析結果を元にHTMLを生成するクラス"""
    
    def __init__(self):
        """HTMLGeneratorの初期化"""
        self.ai_service = VertexAIService()
    
    def generate_html(self, analysis_result: Dict[str, Any]) -> str:
        """
        分析結果を元にHTMLを生成
        
        Args:
            analysis_result: CSV分析の結果
            
        Returns:
            str: 生成されたHTMLの内容
        """
        logger.info("AI HTML生成を開始します")
        
        try:
            # 分析結果からHTMLコンテンツを抽出
            analysis_text = analysis_result.get('analysis_data', '')
            file_info = analysis_result.get('file_info', {})
            
            # HTML生成用プロンプトの構築
            html_prompt = self._build_html_generation_prompt(analysis_text, file_info)
            
            # AIでHTML生成
            html_content = self._generate_html_with_ai(html_prompt)
            
            logger.info("AI HTML生成が完了しました")
            return html_content
            
        except Exception as e:
            logger.error(f"HTML生成中にエラー: {str(e)}")
            # エラー時は例外を再発生させて、上位でエラーレスポンスを返すようにする
            raise Exception(f"HTML生成サービスでエラーが発生しました: {str(e)}")
    
    def _build_html_generation_prompt(self, analysis_text: str, file_info: Dict[str, Any]) -> str:
        """
        HTML生成用のプロンプトを構築
        
        Args:
            analysis_text: AI分析結果のテキスト
            file_info: ファイル情報
            
        Returns:
            str: HTML生成用プロンプト
        """
        current_time = datetime.now().strftime("%Y年%m月%d日 %H:%M")
        filename = file_info.get('filename', 'データファイル')
        
        prompt = f"""
あなたは優秀なWebデザイナー兼フロントエンドエンジニアです。
以下のデータ分析結果を、美しく読みやすいHTMLページに変換してください。

【分析結果】
{analysis_text}

【ファイル情報】
- ファイル名: {filename}
- 分析日時: {current_time}

【要件】
1. **完全なHTMLドキュメント**を作成（<!DOCTYPE html>から</html>まで）
2. **レスポンシブデザイン**対応
3. **美しいCSS**を<style>タグ内に含める
4. **モダンなデザイン**（カード型レイアウト、適切な余白、美しいフォント）
5. **データの視覚化**（表、グラフの説明、統計情報を分かりやすく）
6. **カラーパレット**は青系をベースにプロフェッショナルに
7. **印刷対応**も考慮

【CSSの要件】
- フォント: 'Noto Sans JP', 'Helvetica Neue', sans-serif
- カラー: プライマリ #2563eb、セカンダリ #64748b、アクセント #059669
- カード型レイアウトでセクションを分割
- ホバーエフェクトやアニメーションを適度に使用
- 表は見やすくストライプ表示
- レスポンシブ対応（モバイル、タブレット、デスクトップ）

【構成】
1. ヘッダー（タイトル、分析日時、ファイル名）
2. サマリーカード
3. 分析結果の詳細（見出しごとにカード分割）
4. 統計データ（表形式）
5. 洞察・推奨事項
6. フッター

完全なHTMLコードのみを出力してください。説明文は不要です。
"""
        return prompt
    
    def _generate_html_with_ai(self, prompt: str) -> str:
        """
        AIを使用してHTMLを生成
        
        Args:
            prompt: HTML生成用プロンプト
            
        Returns:
            str: 生成されたHTML
        """
        logger.info("AIによるHTML生成を実行します")
        
        try:
            ai_result = self.ai_service.analyze_data(prompt)
            
            if ai_result["status"] in ["success", "partial"]:
                html_content = ai_result["analysis_text"]
                
                # HTMLの内容をログに出力（最初の500文字と最後の200文字）
                if len(html_content) > 700:
                    preview = html_content[:500] + "\n...(中略)...\n" + html_content[-200:]
                else:
                    preview = html_content
                
                logger.info(f"AI HTML生成成功 (長さ: {len(html_content)} 文字)")
                logger.info("=== 生成されたHTML内容 ===")
                logger.info(preview)
                logger.info("=== HTML内容終了 ===")
                
                return html_content
            else:
                raise Exception("AI HTML生成が失敗しました")
                
        except Exception as e:
            logger.error(f"AI HTML生成中にエラー: {str(e)}")
            raise e
    

