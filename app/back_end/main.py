"""
Google Cloud Functions メインファイル
CSVファイル分析API
"""
import functions_framework
from flask import Request, jsonify
import logging
import os
from datetime import datetime
import uuid

# ログ設定
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


@functions_framework.http
def analyze_csv(request: Request):
    """
    CSVファイル分析API エントリーポイント
    
    Args:
        request (flask.Request): HTTPリクエストオブジェクト
        
    Returns:
        Response: JSON形式のレスポンス
    """
    # CORS対応
    if request.method == 'OPTIONS':
        headers = {
            'Access-Control-Allow-Origin': '*',
            'Access-Control-Allow-Methods': 'POST, OPTIONS',
            'Access-Control-Allow-Headers': 'Content-Type, Authorization',
            'Access-Control-Max-Age': '3600'
        }
        return ('', 204, headers)
    
    headers = {
        'Access-Control-Allow-Origin': '*',
        'Content-Type': 'application/json'
    }
    
    # postのみ受付
    try:
        if request.method == 'POST':
            # 実際の処理
            return handle_csv_analysis(request, headers)
        else:
            return jsonify({
                'error': f'Method {request.method} not allowed'
            }), 405, headers
            
    except Exception as e:
        logger.error(f"エラーが発生しました: {str(e)}")
        return jsonify({
            'error': 'Internal server error',
            'message': str(e)
        }), 500, headers


def handle_csv_analysis(request: Request, headers: dict):
    """CSV分析リクエストの処理"""
    logger.info("CSV分析リクエストを受信しました")
    
    try:
        # ファイルとプロンプトの取得
        csv_file = request.files.get('csvFile')
        prompt = request.form.get('prompt')
        
        # バリデーション
        if not csv_file:
            return jsonify({
                'error': 'CSVファイルが提供されていません'
            }), 400, headers
            
        if not prompt:
            return jsonify({
                'error': 'プロンプトが提供されていません'
            }), 400, headers
            
        # ファイル情報のログ出力
        logger.info(f"受信ファイル: {csv_file.filename}, サイズ: {len(csv_file.read())} bytes")
        csv_file.seek(0)  # ファイルポインタをリセット
        
        logger.info(f"分析プロンプト: {prompt}")
        
        # 仮の分析処理（実際にはここでCSV分析を行う）
        analysis_id = str(uuid.uuid4())
        mock_result_url = f"https://example.com/analysis-results/{analysis_id}"
        
        # 仮のレスポンス
        response_data = {
            'status': 'success',
            'message': '分析が完了しました',
            'url': mock_result_url,
            'timestamp': datetime.now().isoformat()
        }
        
        logger.info(f"分析完了: {analysis_id}")
        return jsonify(response_data), 200, headers
        
    except Exception as e:
        logger.error(f"CSV分析処理中にエラー: {str(e)}")
        return jsonify({
            'error': 'Failed to process CSV analysis',
            'message': str(e)
        }), 400, headers


if __name__ == "__main__":
    # ローカル開発用
    os.environ["FUNCTION_TARGET"] = "analyze_csv"
    
    app = functions_framework.create_app("analyze_csv")
    app.run(debug=True, port=8080, host='0.0.0.0')
