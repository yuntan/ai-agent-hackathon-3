// API設定ファイル
export const API_CONFIG = {
  // Google Cloud Functionsのエンドポイント
  // 実際のAPIエンドポイントに置き換えてください
  ANALYZE_ENDPOINT: process.env.REACT_APP_API_ENDPOINT || '/api/analyze',
  
  // タイムアウト設定（ミリ秒）
  REQUEST_TIMEOUT: 300000, // 5分
  
  // 許可されるファイルサイズ（バイト）
  MAX_FILE_SIZE: 50 * 1024 * 1024, // 50MB
  
  // 許可されるファイルタイプ
  ALLOWED_FILE_TYPES: ['text/csv'],
};

// エラーメッセージ
export const ERROR_MESSAGES = {
  FILE_TOO_LARGE: `ファイルサイズは${API_CONFIG.MAX_FILE_SIZE / (1024 * 1024)}MB以下にしてください。`,
  INVALID_FILE_TYPE: 'CSVファイルを選択してください。',
  NETWORK_ERROR: 'ネットワークエラーが発生しました。インターネット接続を確認してください。',
  TIMEOUT_ERROR: '分析に時間がかかりすぎています。もう一度お試しください。',
  GENERIC_ERROR: '予期しないエラーが発生しました。',
};
