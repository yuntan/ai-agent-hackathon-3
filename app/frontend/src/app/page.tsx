"use client";

import { useState } from 'react';
import { Clipboard } from 'lucide-react';

import {
  Select,
  SelectContent,
  SelectItem,
  SelectTrigger,
  SelectValue,
} from "@/components/ui/select";
import { Button } from "@/components/ui/button";

export default function Home() {
  const [youtubeUrl, setYoutubeUrl] = useState('');
  const [style, setStyle] = useState('default');
  // const [messages, setMessages] = useState<any[]>([]);
  const [isStreaming, setIsStreaming] = useState(false);
  const [isFetchingInfo, setIsFetchingInfo] = useState(false);
  const [videoInfo, setVideoInfo] = useState<{ id: string; title: string; channelTitle: string; thumbnail_url: string } | null>(null);

  const extractVideoId = (input: string): string | null => {
    const trimmed = input.trim();
    // Direct video ID (11 chars typically)
    if (/^[a-zA-Z0-9_-]{11}$/.test(trimmed)) return trimmed;
    try {
      const url = new URL(trimmed);
      // youtu.be/<id>
      if (url.hostname.includes('youtu.be')) {
        const id = url.pathname.split('/').filter(Boolean)[0];
        return id || null;
      }
      // youtube.com/watch?v=<id>
      if (url.searchParams.get('v')) return url.searchParams.get('v');
      // youtube.com/embed/<id>
      if (url.pathname.includes('/embed/')) {
        const parts = url.pathname.split('/');
        const idx = parts.indexOf('embed');
        if (idx !== -1 && parts[idx + 1]) return parts[idx + 1];
      }
      return null;
    } catch {
      return null;
    }
  };

  const handlePasteFromClipboard = async () => {
    try {
      const text = await navigator.clipboard.readText();
      if (text) {
        setYoutubeUrl(text.trim());
        const id = extractVideoId(text);
        setIsFetchingInfo(true);
        setVideoInfo(null);
        if (!id) {
          setIsFetchingInfo(false);
          return;
        }
        const res = await fetch(`/api/yt-metadata?videoId=${encodeURIComponent(id)}`);
        if (!res.ok) {
          setIsFetchingInfo(false);
          return;
        }
        const data = await res.json();
        const thumbs = data.thumbnails || {};
        const order = ['maxres', 'standard', 'high', 'medium', 'default'];
        let thumbUrl: string | null = null;
        for (const key of order) {
          if (thumbs[key]?.url) { thumbUrl = thumbs[key].url; break; }
        }
        if (!thumbUrl) {
          const thumbsTyped: Record<string, { url: string; width?: number; height?: number }> = thumbs;
          const firstKey = Object.keys(thumbsTyped)[0];
          const first = firstKey ? thumbsTyped[firstKey] : undefined;
          if (first?.url) thumbUrl = first.url;
        }
        setVideoInfo({
          id: data.id,
          title: data.title ?? '',
          channelTitle: data.channelTitle ?? '',
          thumbnail_url: thumbUrl ?? '',
        });
        setIsFetchingInfo(false);
      }
    } catch (error) {
      console.error('Failed to read clipboard:', error);
      setIsFetchingInfo(false);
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

        {(isFetchingInfo || videoInfo) && (
          <div className="w-full border border-gray-200 rounded-md p-3 flex gap-3 items-start">
            {videoInfo ? (
              <>
                {/* eslint-disable-next-line @next/next/no-img-element */}
                <img
                  src={videoInfo.thumbnail_url}
                  alt={videoInfo.title}
                  width={96}
                  height={64}
                  className="w-24 h-16 object-cover rounded"
                />
                <div className="min-w-0">
                  <p className="text-sm font-medium text-gray-900 truncate">{videoInfo.title}</p>
                  <p className="text-xs text-gray-500 truncate">{videoInfo.channelTitle}</p>
                </div>
              </>
            ) : (
              <p className="text-sm text-gray-500">Loading video info...</p>
            )}
          </div>
        )}
        <Button type="submit" disabled={isStreaming || isFetchingInfo || !videoInfo}>
          {isStreaming ? 'Generating...' : 'Generate'}
        </Button>
      </form>
    </main>
  );
}
