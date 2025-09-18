"use client";

import { useState } from 'react';
import {
  Select,
  SelectContent,
  SelectItem,
  SelectTrigger,
  SelectValue,
} from "@/components/ui/select";
import { Button } from "@/components/ui/button";
import { Clipboard } from 'lucide-react';

export default function Home() {
  const [youtubeUrl, setYoutubeUrl] = useState('');
  const [style, setStyle] = useState('default');
  // const [messages, setMessages] = useState<any[]>([]);
  const [isStreaming, setIsStreaming] = useState(false);

  const handlePasteFromClipboard = async () => {
    try {
      const text = await navigator.clipboard.readText();
      if (text) {
        setYoutubeUrl(text.trim());
      }
    } catch (error) {
      console.error('Failed to read clipboard:', error);
    }
  };

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setIsStreaming(true);
    // setMessages([]);

    const response = await fetch(`${process.env.NEXT_PUBLIC_API_BASE_URL || 'http://localhost:8080'}/analyze`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({ youtube_url: youtubeUrl, style }),
    });

    if (response.body) {
      const reader = response.body.getReader();
      const decoder = new TextDecoder();
      while (true) {
        const { done, value } = await reader.read();
        if (done) {
          setIsStreaming(false);
          break;
        }
        const chunk = decoder.decode(value);
        const lines = chunk.split('\n\n');
        for (const line of lines) {
          if (line.startsWith('event: message')) {
            // const data = JSON.parse(line.substring('event: message\ndata: '.length));
            // setMessages(prev => [...prev, { role: 'assistant', content: data.status }]);
          } else if (line.startsWith('event: done')) {
            const data = JSON.parse(line.substring('event: done\ndata: '.length));
            if (data.url) {
              window.location.href = data.url;
            }
          }
        }
      }
    }
  };

  return (
    <main className="flex min-h-screen flex-col items-center justify-center p-24">
      <h1 className="text-4xl font-bold mb-8">YouTubeLM</h1>
      <form onSubmit={handleSubmit} className="w-full max-w-md flex flex-col gap-4">
        <div className="flex items-center gap-3">
          <Button
            type="button"
            onClick={handlePasteFromClipboard}
            disabled={isStreaming}
            className="bg-white border border-gray-300 text-gray-900 hover:bg-gray-50 flex-[2]"
          >
            <span className="inline-flex items-center gap-2">
              <Clipboard className="w-4 h-4" />
              Paste
            </span>
          </Button>
          <div className="flex-[1]">
            <Select name="style" value={style} onValueChange={setStyle} disabled={isStreaming}>
              <SelectTrigger className="w-full border border-gray-300">
                <SelectValue placeholder="Select a style" />
              </SelectTrigger>
              <SelectContent>
                <SelectItem value="default">Default</SelectItem>
                <SelectItem value="stylish">Stylish</SelectItem>
                <SelectItem value="minimal">Minimal</SelectItem>
              </SelectContent>
            </Select>
          </div>
        </div>
        {youtubeUrl && (
          <p className="text-sm text-gray-500 break-all">{youtubeUrl}</p>
        )}
        <Button type="submit" disabled={isStreaming}>
          {isStreaming ? 'Generating...' : 'Generate'}
        </Button>
      </form>
    </main>
  );
}
