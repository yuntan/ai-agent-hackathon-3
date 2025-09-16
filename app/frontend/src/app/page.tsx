"use client";

import { useState, useEffect } from 'react';
import { Input } from "@/components/ui/input";
import {
  Select,
  SelectContent,
  SelectItem,
  SelectTrigger,
  SelectValue,
} from "@/components/ui/select";
import { Button } from "@/components/ui/button";
import { StreamingDisplay } from '@/components/streaming-display';

export default function Home() {
  const [youtubeUrl, setYoutubeUrl] = useState('');
  const [style, setStyle] = useState('default');
  const [messages, setMessages] = useState<any[]>([]);
  const [isStreaming, setIsStreaming] = useState(false);

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setIsStreaming(true);
    setMessages([]);

    const response = await fetch('http://localhost:8080/analyze', {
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
            const data = JSON.parse(line.substring('event: message\ndata: '.length));
            setMessages(prev => [...prev, { role: 'assistant', content: data.status }]);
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
        <Input
          name="youtube_url"
          placeholder="Enter YouTube URL"
          value={youtubeUrl}
          onChange={(e) => setYoutubeUrl(e.target.value)}
          disabled={isStreaming}
        />
        <Select name="style" value={style} onValueChange={setStyle} disabled={isStreaming}>
          <SelectTrigger>
            <SelectValue placeholder="Select a style" />
          </SelectTrigger>
          <SelectContent>
            <SelectItem value="default">Default</SelectItem>
            <SelectItem value="stylish">Stylish</SelectItem>
            <SelectItem value="minimal">Minimal</SelectItem>
          </SelectContent>
        </Select>
        <Button type="submit" disabled={isStreaming}>
          {isStreaming ? 'Generating...' : 'Generate'}
        </Button>
      </form>
      <StreamingDisplay messages={messages.map((m, i) => ({ id: String(i), ...m }))} />
    </main>
  );
}
