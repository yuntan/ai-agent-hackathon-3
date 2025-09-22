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

import { isValidUrl, extractVideoId } from '@/lib/youtube';

type Status = "" | "fetching-info" | "info-fetched" | "loading" | "generating" | "done" | "error";

type VideoInfo = {
  id: string;
  title: string;
  channelTitle: string;
  thumbnailUrl: string;
};

export default function Home() {
  const [status, setStatus] = useState<Status>("");
  const [error, setError] = useState('');
  const [youtubeUrl, setYoutubeUrl] = useState('');
  // const [style, setStyle] = useState('default');
  const [message, setMessage] = useState<string>("");
  // const [isStreaming, setIsStreaming] = useState(false);
  const [videoInfo, setVideoInfo] = useState<VideoInfo | null>(null);
  const [resultUrl, setResultUrl] = useState('');

  const handlePasteFromClipboard = async () => {
    setStatus("");
    setError("");

    if (!navigator.clipboard) {
      console.error("Clipboard API is not supported.")

      setStatus("error");
      setError("クリップボードを取得できません");

      return;
    }

    let text = "";
    try {
      text = await navigator.clipboard.readText();
    } catch (error) {
      console.error("Failed to read clipboard:", error);

      setStatus("error");
      setError("クリップボードを取得できません");

      return;
    }

    if (!text) {
      console.error("Clipboard is empty.");

      setStatus("error");
      setError("クリップボードからテキストを取得できませんでした");

      return;
    }

    text = text.trim();
    console.debug(`Clipboard text = ${text}`);

    if (!isValidUrl(text)) {
      console.error("Invalid URL:", text);

      setStatus("error");
      setError("無効なURLです");

      return;
    }

    setYoutubeUrl(text);

    let videoId: string | undefined;
    try {
      videoId = extractVideoId(text);
    } catch (error) {
      console.error("Failed to extract video ID:", error);

      setStatus("error");
      setError("無効なURLです");

      return;
    }

    setStatus("fetching-info");
    setVideoInfo(null);

    const res = await fetch(`/api/yt-metadata?videoId=${encodeURIComponent(videoId)}`);
    if (!res.ok) {
      console.error("Failed to fetch video info:", res.statusText, await res.text());

      setStatus("error");
      setError("動画情報の取得に失敗しました");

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

    setStatus("info-fetched");
    setVideoInfo({
      id: data.id ?? "",
      title: data.title ?? '',
      channelTitle: data.channelTitle ?? '',
      thumbnailUrl: thumbUrl ?? '',
    });
  };

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();

    setStatus("loading");

    const response = await fetch(`${process.env.NEXT_PUBLIC_API_BASE_URL}/analyze`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({ youtube_url: youtubeUrl, style: "default" }),
    });

    setStatus("generating");
    setMessage("");


    if (response.body) {
      const reader = response.body.getReader();
      const decoder = new TextDecoder();
      while (true) {
        const { done, value } = await reader.read();
        if (done) {
          setStatus("done");
          break;
        }
        const chunk = decoder.decode(value);
        const lines = chunk.split('\n\n');
        for (const line of lines) {
          if (line.startsWith('event: message')) {
            const data = JSON.parse(line.substring('event: message\ndata: '.length));
            setMessage(data.status);
          } else if (line.startsWith('event: done')) {
            const data = JSON.parse(line.substring('event: done\ndata: '.length));
            if (data.url) {
              window.location.href = data.url;
              setResultUrl(data.url);
            }
          } else if (line.startsWith('event: error')) {
            const data = JSON.parse(line.substring('event: error\ndata: '.length));
            setStatus("error");
            setError(data.error);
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
            disabled={!(status === "" || status === "error" || status === "info-fetched")}
            className="bg-white border border-gray-300 text-gray-900 hover:bg-gray-50 flex-[2]"
          >
            <span className="inline-flex items-center gap-2">
              <Clipboard className="w-4 h-4" />
              貼り付け
            </span>
          </Button>
          {/*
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
          */}
        </div>

        {error && (
          <p className="text-sm text-red-500">{error}</p>
        )}

        {youtubeUrl && (
          <p className="text-sm text-gray-500 break-all">{youtubeUrl}</p>
        )}

        {(status === "fetching-info") && (
          <p className="text-sm text-gray-500">動画情報を取得中...</p>
        )}

        {videoInfo && (
          <div className="w-full border border-gray-200 rounded-md p-3 flex gap-3 items-start">
            {/* eslint-disable-next-line @next/next/no-img-element */}
            <img
              src={videoInfo.thumbnailUrl}
              alt={videoInfo.title}
              width={96}
              height={54}
              className="w-24 h-[54px] object-cover rounded"
            />
            <div className="min-w-0">
              <p className="text-sm font-medium text-gray-900 text-wrap">{videoInfo.title}</p>
              <p className="text-xs text-gray-500 truncate">{videoInfo.channelTitle}</p>
            </div>
          </div>
        )}

        <Button type="submit" disabled={!(status === "info-fetched" && videoInfo)}>
          {message || (status === "generating" ? '生成中...' : '生成する')}
        </Button>

        <p className="text-sm text-center text-gray-500">生成に5分程度要します</p>
      </form>
    </main>
  );
}
