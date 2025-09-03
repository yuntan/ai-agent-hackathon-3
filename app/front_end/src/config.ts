// API設定ファイル

// 環境の自動判定
const getApiEndpoint = () => {
  // 環境変数が設定されている場合はそれを優先
  if (process.env.REACT_APP_API_ENDPOINT) {
    return process.env.REACT_APP_API_ENDPOINT;
  }
  
  // 開発環境の判定
  if (process.env.NODE_ENV === 'development') {
    return 'http://localhost:8080';
  }
  
  // 本番環境（実際のCloud Functions URLに置き換えてください）
  return 'https://asia-northeast1-your-project.cloudfunctions.net/analyze_csv';
};

export const API_CONFIG = {
  // 環境に応じたエンドポイント
  ANALYZE_ENDPOINT: getApiEndpoint(),
  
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
