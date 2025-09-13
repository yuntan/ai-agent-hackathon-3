import React, { useState } from 'react';
import './App.css';
import { API_CONFIG, ERROR_MESSAGES } from './config';

interface AnalysisState {
  csvFile: File | null;
  prompt: string;
  isLoading: boolean;
  resultUrl: string | null;
  error: string | null;
}

function App() {
  const [state, setState] = useState<AnalysisState>({
    csvFile: null,
    prompt: '',
    isLoading: false,
    resultUrl: null,
    error: null
  });

  const handleFileChange = (event: React.ChangeEvent<HTMLInputElement>) => {
    const file = event.target.files?.[0];
    
    if (!file) {
      setState(prev => ({ ...prev, csvFile: null, error: null }));
      return;
    }

    // ファイルタイプの検証
    if (!API_CONFIG.ALLOWED_FILE_TYPES.includes(file.type)) {
      setState(prev => ({ ...prev, error: ERROR_MESSAGES.INVALID_FILE_TYPE }));
      return;
    }

    // ファイルサイズの検証
    if (file.size > API_CONFIG.MAX_FILE_SIZE) {
      setState(prev => ({ ...prev, error: ERROR_MESSAGES.FILE_TOO_LARGE }));
      return;
    }

    setState(prev => ({ ...prev, csvFile: file, error: null }));
  };

  const handlePromptChange = (event: React.ChangeEvent<HTMLTextAreaElement>) => {
    setState(prev => ({ ...prev, prompt: event.target.value }));
  };

  const handleSubmit = async (event: React.FormEvent) => {
    event.preventDefault();
    
    if (!state.csvFile || !state.prompt.trim()) {
      setState(prev => ({ ...prev, error: 'CSVファイルと分析内容の両方を入力してください。' }));
      return;
    }

    setState(prev => ({ ...prev, isLoading: true, error: null, resultUrl: null }));

    try {
      const formData = new FormData();
      formData.append('csvFile', state.csvFile);
      formData.append('prompt', state.prompt);

      // タイムアウト付きのfetch
      const controller = new AbortController();
      const timeoutId = setTimeout(() => controller.abort(), API_CONFIG.REQUEST_TIMEOUT);

      const response = await fetch(API_CONFIG.ANALYZE_ENDPOINT, {
        method: 'POST',
        body: formData,
        signal: controller.signal,
      });

      clearTimeout(timeoutId);

      if (!response.ok) {
        throw new Error(`分析の実行に失敗しました。(${response.status})`);
      }

      const data = await response.json();
      setState(prev => ({ ...prev, resultUrl: data.url, isLoading: false }));
    } catch (error) {
      let errorMessage = ERROR_MESSAGES.GENERIC_ERROR;
      
      if (error instanceof Error) {
        if (error.name === 'AbortError') {
          errorMessage = ERROR_MESSAGES.TIMEOUT_ERROR;
        } else if (error.message.includes('fetch')) {
          errorMessage = ERROR_MESSAGES.NETWORK_ERROR;
        } else {
          errorMessage = error.message;
        }
      }
      
      setState(prev => ({ 
        ...prev, 
        error: errorMessage,
        isLoading: false 
      }));
    }
  };

  const resetForm = () => {
    setState({
      csvFile: null,
      prompt: '',
      isLoading: false,
      resultUrl: null,
      error: null
    });
  };

  return (
    <div className="App">
      <div className="container">
        <header className="header">
          <h1>データ分析アプリ</h1>
          <p>CSVファイルをアップロードして、AIによるデータ分析を実行します</p>
        </header>

        <main className="main-content">
          {!state.resultUrl ? (
            <form onSubmit={handleSubmit} className="analysis-form">
              <div className="form-group">
                <label htmlFor="csvFile" className="form-label">
                  CSVファイル
                </label>
                <input
                  id="csvFile"
                  type="file"
                  accept=".csv"
                  onChange={handleFileChange}
                  disabled={state.isLoading}
                  className="file-input"
                />
                {state.csvFile && (
                  <div className="file-info">
                    選択されたファイル: {state.csvFile.name}
                  </div>
                )}
              </div>

              <div className="form-group">
                <label htmlFor="prompt" className="form-label">
                  分析内容
                </label>
                <textarea
                  id="prompt"
                  value={state.prompt}
                  onChange={handlePromptChange}
                  placeholder="どのような分析を行いたいか詳しく記述してください..."
                  disabled={state.isLoading}
                  className="prompt-textarea"
                  rows={6}
                />
                <div className="privacy-notice">
                  ⚠️ 入力されたプロンプトのテキストは分析処理のために保存されます。CSVデータは保存されません。
                </div>
              </div>

              {state.error && (
                <div className="error-message">
                  {state.error}
                </div>
              )}

              <button 
                type="submit" 
                disabled={state.isLoading || !state.csvFile || !state.prompt.trim()}
                className="submit-button"
              >
                {state.isLoading ? (
                  <>
                    <span className="spinner"></span>
                    分析中...
                  </>
                ) : (
                  '分析実行'
                )}
              </button>
            </form>
          ) : (
            <div className="result-section">
              <div className="success-message">
                <h2>分析が完了しました！</h2>
                <p>以下のURLから分析結果をご確認ください：</p>
                <div className="url-display">
                  <a 
                    href={state.resultUrl} 
                    target="_blank" 
                    rel="noopener noreferrer"
                    className="result-url"
                  >
                    {state.resultUrl}
                  </a>
                </div>
                <button onClick={resetForm} className="reset-button">
                  新しい分析を開始
                </button>
              </div>
            </div>
          )}
        </main>
      </div>
    </div>
  );
}

export default App;
