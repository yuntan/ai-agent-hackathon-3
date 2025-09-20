import { Clipboard, AlertCircle } from 'lucide-react';
import { useState } from 'react';

import { Button } from "@/components/ui/button";

interface PasteButtonProps {
  setContent: (content: string) => void;
  disabled: boolean;
}

export default function PasteButton({ setContent, disabled }: PasteButtonProps) {
  const [error, setError] = useState<string | null>(null);

  const onClick = async () => {
    try {
      // クリップボードAPIが利用可能かチェック
      if (!navigator.clipboard) {
        throw new Error('クリップボードAPIが利用できません。HTTPS環境でご利用ください。');
      }

      setError(null); // エラー状態をリセット
      const text = await navigator.clipboard.readText();

      if (text && text.trim()) {
        setContent(text.trim());
      } else {
        setError('クリップボードが空です');
      }
    } catch (err) {
      // エラーメッセージを適切に処理
      const errorMessage = err instanceof Error ? err.message : 'クリップボードからの読み取りに失敗しました';
      setError(errorMessage);
      console.error('Clipboard read error:', err);
    }
  };

  return (
    <div className="flex flex-col gap-1">
      <Button
        type="button"
        onClick={onClick}
        disabled={disabled}
        className="bg-white border border-gray-300 text-gray-900 hover:bg-gray-50 flex-[2]"
        aria-label="クリップボードからテキストを貼り付け"
      >
        <span className="inline-flex items-center gap-2">
          <Clipboard className="w-4 h-4" />
          Paste
        </span>
      </Button>

      {/* エラーメッセージの表示 */}
      {error && (
        <div className="flex items-center gap-1 text-sm text-red-600">
          <AlertCircle className="w-3 h-3" />
          <span>{error}</span>
        </div>
      )}
    </div>
  );
}
