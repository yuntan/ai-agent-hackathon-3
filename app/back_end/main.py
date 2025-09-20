"""
Google Cloud Functions メインファイル
CSVファイル分析API
"""
import functions_framework
from flask import Request, jsonify
import logging
import os
import traceback
from datetime import datetime
import json

# 環境変数の読み込み（ローカル開発用のみ）
# Cloud Functions実行環境では FUNCTION_TARGET 環境変数が自動設定される
if not os.environ.get("FUNCTION_TARGET"):
    # ローカル開発環境でのみ.envファイルを読み込み
    try:
        from dotenv import load_dotenv
        load_dotenv()  # .envファイルから環境変数を読み込み
    except ImportError:
        # python-dotenvがインストールされていない場合はスキップ
        pass

# ローカル開発用のデフォルト設定
if not os.environ.get("FUNCTION_TARGET") and not os.environ.get("GOOGLE_CLOUD_PROJECT"):
    # ローカル開発環境でのみ警告を表示
    print("警告: GOOGLE_CLOUD_PROJECT環境変数が設定されていません。")
    print(".envファイルを作成してGoogle CloudプロジェクトIDを設定してください。")

# ドメインロジック
from domain.youtube import get_youtube_metadata
from domain.transcript import get_transcript
from domain.ai_service import generate_markdown, generate_html
from domain.storage import upload_html, upload_analysis_log
import json
from flask import Response


# ログ設定
logging.basicConfig(level=logging.DEBUG)
logger = logging.getLogger(__name__)

# 環境変数の確認
project_id = os.environ.get("GOOGLE_CLOUD_PROJECT")
if project_id:
    logger.info(f"Google Cloud プロジェクトID: {project_id}")
else:
    logger.warning("GOOGLE_CLOUD_PROJECT環境変数が設定されていません")


@functions_framework.http
def analyze(request: Request):

        # CORS対応（プリフライトリクエスト処理）
    if request.method == 'OPTIONS':
        headers = {
            'Access-Control-Allow-Origin': '*',
            'Access-Control-Allow-Methods': 'POST, OPTIONS',
            'Access-Control-Allow-Headers': 'Content-Type, Authorization',
            'Access-Control-Max-Age': '3600'
        }
        return ('', 204, headers)
        
    data = request.get_json()
    youtube_url = data.get('youtube_url')
    style = data.get('style')

    logger.info(f"BEGIN /analyze")
    logger.info(f"youtube_url = '{youtube_url}'")
    logger.info(f"style = {style}")

    def generate():
        # =================================================
        # 分析ログ初期化
        # =================================================
        # 分析ログ用のデータを収集
        analysis_log = {
            "request": {
                "youtube_url": youtube_url,
                "style": style,
                "timestamp": datetime.now().isoformat()
            },
            "processing_steps": [],
            "results": {}
        }
        
        try:
            # =================================================
            # ステップ1: YouTube メタデータ取得
            # =================================================
            yield "event: message\ndata: " + json.dumps({"status": "Fetching metadata..."}) + "\n\n"
            metadata = get_youtube_metadata(youtube_url)
            if not metadata:
                # 分析ログ: メタデータ取得失敗を記録
                analysis_log["processing_steps"].append({
                    "step": "metadata_fetch",
                    "status": "failed",
                    "error": "Failed to fetch metadata",
                    "timestamp": datetime.now().isoformat()
                })
                yield "event: error\ndata: " + json.dumps({"error": "Failed to fetch metadata."}) + "\n\n"
                return

            # logger.info(f"metadata = {json.dumps(metadata, ensure_ascii=False)}")
            # with open("metadata.json", "w") as f:
            #     json.dump(metadata, f)
            
            # 分析ログ: メタデータ取得成功を記録
            analysis_log["processing_steps"].append({
                "step": "metadata_fetch",
                "status": "success",
                "timestamp": datetime.now().isoformat()
            })
            analysis_log["results"]["metadata"] = metadata

            # =================================================
            # ステップ2: トランスクリプト取得
            # =================================================
            yield "event: message\ndata: " + json.dumps({"status": "Fetching transcript..."}) + "\n\n"
            transcript = get_transcript(youtube_url, "ja")
            if not transcript:
                # 分析ログ: トランスクリプト取得失敗を記録
                analysis_log["processing_steps"].append({
                    "step": "transcript_fetch",
                    "status": "failed",
                    "error": "Failed to fetch transcript",
                    "timestamp": datetime.now().isoformat()
                })
                yield "event: error\ndata: " + json.dumps({"error": "Failed to fetch transcript."}) + "\n\n"
                return
            
            # 分析ログ: トランスクリプト取得成功を記録
            analysis_log["processing_steps"].append({
                "step": "transcript_fetch",
                "status": "success",
                "timestamp": datetime.now().isoformat()
            })
            analysis_log["results"]["transcript"] = {
                "length": len(transcript),
                "content": transcript
            }

            # =================================================
            # ステップ3: Markdown生成（AI要約）
            # =================================================
            yield "event: message\ndata: " + json.dumps({"status": "Generating summary..."}) + "\n\n"
            markdown = generate_markdown(metadata, transcript)
            
            # 分析ログ: Markdown生成結果を記録
            analysis_log["processing_steps"].append({
                "step": "markdown_generation",
                "status": "success",
                "timestamp": datetime.now().isoformat()
            })
            analysis_log["results"]["markdown"] = {
                "length": len(markdown),
                "content": markdown
            }

            # =================================================
            # ステップ4: HTML生成
            # =================================================
            yield "event: message\ndata: " + json.dumps({"status": "Generating web page..."}) + "\n\n"
            html_content = generate_html(markdown, style)
            
            # 分析ログ: HTML生成結果を記録
            analysis_log["processing_steps"].append({
                "step": "html_generation",
                "status": "success",
                "timestamp": datetime.now().isoformat()
            })
            analysis_log["results"]["html"] = {
                "length": len(html_content)
            }

            # =================================================
            # ステップ5: Cloud Storage アップロード
            # =================================================
            yield "event: message\ndata: " + json.dumps({"status": "Uploading to cloud..."}) + "\n\n"
            gcs_url, directory = upload_html(html_content)
            
            # 分析ログ: アップロード結果を記録
            analysis_log["processing_steps"].append({
                "step": "html_upload",
                "status": "success",
                "timestamp": datetime.now().isoformat()
            })
            analysis_log["results"]["upload"] = {
                "url": gcs_url,
                "directory": directory
            }

            # =================================================
            # 分析ログ保存処理（エラーが発生しても処理は続行）
            # =================================================
            try:
                upload_analysis_log(analysis_log, directory)
                logger.info("分析ログの保存が完了しました")
            except Exception as e:
                logger.warning(f"分析ログの保存に失敗しましたが、処理を続行します: {str(e)}")

            yield "event: done\ndata: " + json.dumps({"url": gcs_url}) + "\n\n"

        except Exception as e:
            # =================================================
            # エラー時の詳細分析ログ出力処理
            # =================================================
            
            # エラー情報を詳細に記録
            error_details = {
                "error_message": str(e),
                "error_type": type(e).__name__,
                "stack_trace": traceback.format_exc(),
                "current_step": len(analysis_log["processing_steps"]) + 1
            }
            
            # 分析ログ: エラー情報を記録
            analysis_log["processing_steps"].append({
                "step": "error_occurred",
                "status": "failed",
                "error": error_details,
                "timestamp": datetime.now().isoformat()
            })
            
            # エラー発生時の詳細ログ出力
            logger.error("=== ❌ エラー発生 ===")
            logger.error(f"エラータイプ: {error_details['error_type']}")
            logger.error(f"エラーメッセージ: {error_details['error_message']}")
            logger.error(f"推定発生ステップ: {error_details['current_step']}")
            logger.error("=== 📋 処理状況 ===")
            logger.error(f"完了済みステップ: {len(analysis_log['processing_steps'])}個")
            logger.error(f"収集済みデータ: {list(analysis_log['results'].keys())}")
            logger.error("=== 🔍 スタックトレース ===")
            logger.error(f"{error_details['stack_trace']}")
            logger.error("=== エラーログ終了 ===")
            
            # 分析ログも出力（デバッグ用）
            try:
                logger.info("=== 📊 分析ログ（デバッグ用） ===")
                logger.info(f"リクエスト情報: {json.dumps(analysis_log['request'], ensure_ascii=False, indent=2)}")
                logger.info(f"処理ステップ: {json.dumps(analysis_log['processing_steps'], ensure_ascii=False, indent=2)}")
                logger.info(f"収集結果: {json.dumps(analysis_log['results'], ensure_ascii=False, indent=2)}")
                logger.info("=== 分析ログ終了 ===")
            except Exception as log_error:
                logger.warning(f"分析ログの出力中にエラーが発生: {str(log_error)}")
            
            yield "event: error\ndata: " + json.dumps({"error": str(e)}) + "\n\n"

    # SSEレスポンスにCORSヘッダーを追加
    response = Response(generate(), mimetype='text/event-stream')
    response.headers['Access-Control-Allow-Origin'] = '*'
    response.headers['Cache-Control'] = 'no-cache'
    return response


if __name__ == "__main__":
    # ローカル開発用
    os.environ["FUNCTION_TARGET"] = "analyze"
    
    app = functions_framework.create_app("analyze")
    app.run(debug=True, port=8080, host='0.0.0.0')
