"""
CSVファイル処理ドメインロジック
"""
import logging
import pandas as pd
import io
from typing import Dict, Any, Optional
from werkzeug.datastructures import FileStorage

logger = logging.getLogger(__name__)


class CSVFileProcessor:
    """CSVファイルの読み込み・変換・前処理を行うクラス"""
    
    def __init__(self):
        """CSVFileProcessorの初期化"""
        self.max_rows_for_analysis = 1000  # 分析用の最大行数
        self.max_file_size = 50 * 1024 * 1024  # 50MB
    
    def process_csv_file(self, csv_file: FileStorage) -> Dict[str, Any]:
        """
        CSVファイルを読み込み、分析用のデータ形式に変換
        
        Args:
            csv_file: アップロードされたCSVファイル
            
        Returns:
            Dict[str, Any]: 処理されたCSVデータの情報
            
        Raises:
            ValueError: ファイル形式やサイズが不正な場合
            Exception: ファイル処理中にエラーが発生した場合
        """
        logger.info("CSVファイル処理を開始します")
        
        try:
            # ファイルサイズチェック
            csv_file.seek(0, 2)  # ファイル末尾に移動
            file_size = csv_file.tell()
            csv_file.seek(0)  # ファイル先頭に戻す
            
            if file_size > self.max_file_size:
                raise ValueError(f"ファイルサイズが大きすぎます。{self.max_file_size / (1024*1024)}MB以下にしてください。")
            
            # CSVファイルを読み込み
            df = pd.read_csv(csv_file)
            
            # データの基本情報を取得
            total_rows, total_cols = df.shape
            logger.info(f"CSVファイル読み込み完了: {total_rows}行 x {total_cols}列")
            
            # 分析用にデータを制限（必要に応じて）
            if total_rows > self.max_rows_for_analysis:
                df_sample = df.head(self.max_rows_for_analysis)
                logger.info(f"データを{self.max_rows_for_analysis}行にサンプリングしました")
            else:
                df_sample = df
            
            # データを文字列化（AI分析用）
            csv_string = self._dataframe_to_analysis_string(df_sample)
            
            # 処理結果
            result = {
                "status": "success",
                "original_filename": csv_file.filename,
                "total_rows": total_rows,
                "total_cols": total_cols,
                "sample_rows": len(df_sample),
                "columns": list(df.columns),
                "data_types": df.dtypes.to_dict(),
                "csv_string": csv_string,
                "has_null_values": df.isnull().any().any(),
                "memory_usage": df.memory_usage(deep=True).sum()
            }
            
            logger.info("CSVファイル処理が完了しました")
            return result
            
        except pd.errors.EmptyDataError:
            raise ValueError("CSVファイルが空です")
        except pd.errors.ParserError as e:
            raise ValueError(f"CSVファイルの形式が不正です: {str(e)}")
        except Exception as e:
            logger.error(f"CSVファイル処理中にエラー: {str(e)}")
            raise Exception(f"CSVファイルの処理に失敗しました: {str(e)}")
    
    def _dataframe_to_analysis_string(self, df: pd.DataFrame) -> str:
        """
        DataFrameを分析用の文字列に変換
        
        Args:
            df: 変換対象のDataFrame
            
        Returns:
            str: 分析用の文字列
        """
        logger.info("DataFrameを分析用文字列に変換します")
        
        # ヘッダー情報
        header_info = f"データ概要:\n- 行数: {len(df)}\n- 列数: {len(df.columns)}\n- 列名: {', '.join(df.columns)}\n\n"
        
        # データの先頭部分（最大20行）
        sample_data = "データサンプル（先頭20行）:\n"
        sample_df = df.head(20)
        sample_data += sample_df.to_string(index=True, max_cols=None)
        
        # データの統計情報（数値列のみ）
        numeric_cols = df.select_dtypes(include=['number']).columns
        if len(numeric_cols) > 0:
            stats_info = "\n\n数値列の統計情報:\n"
            stats_info += df[numeric_cols].describe().to_string()
        else:
            stats_info = "\n\n数値列はありません。"
        
        # 欠損値情報
        null_info = "\n\n欠損値情報:\n"
        null_counts = df.isnull().sum()
        null_info += null_counts.to_string()
        
        # 組み合わせて返す
        analysis_string = header_info + sample_data + stats_info + null_info
        
        logger.info(f"分析用文字列生成完了（長さ: {len(analysis_string)}文字）")
        return analysis_string
    
    def get_data_summary(self, df: pd.DataFrame) -> Dict[str, Any]:
        """
        データの要約情報を取得
        
        Args:
            df: 要約対象のDataFrame
            
        Returns:
            Dict[str, Any]: データの要約情報
        """
        return {
            "shape": df.shape,
            "columns": list(df.columns),
            "dtypes": df.dtypes.to_dict(),
            "null_counts": df.isnull().sum().to_dict(),
            "memory_usage_mb": df.memory_usage(deep=True).sum() / (1024 * 1024)
        }
