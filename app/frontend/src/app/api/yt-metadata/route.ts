import { NextResponse } from "next/server";

type YTVideoApiResponse = {
  items: Array<{
    id: string;
    snippet?: {
      title?: string;
      description?: string;
      thumbnails?: Record<string, { url: string; width?: number; height?: number }>;
      channelTitle?: string;
      publishedAt?: string;
    };
    contentDetails?: {
      duration?: string; // ISO 8601
    };
    statistics?: {
      viewCount?: string;
      likeCount?: string;
      commentCount?: string;
    };
  }>;
};

function buildYouTubeApiUrl(videoId: string, apiKey: string): string {
  const params = new URLSearchParams({
    part: "snippet,contentDetails,statistics",
    id: videoId,
    key: apiKey,
  });
  return `https://www.googleapis.com/youtube/v3/videos?${params.toString()}`;
}

export async function GET(request: Request) {
  const { searchParams } = new URL(request.url);
  const videoId = searchParams.get("videoId");

  if (!videoId) {
    return NextResponse.json(
      { error: "Missing required query parameter: videoId" },
      { status: 400 }
    );
  }

  const apiKey = process.env.YOUTUBE_API_KEY;
  if (!apiKey) {
    return NextResponse.json(
      { error: "Server misconfiguration: YOUTUBE_API_KEY is not set" },
      { status: 500 }
    );
  }

  try {
    const ytUrl = buildYouTubeApiUrl(videoId, apiKey);
    const res = await fetch(ytUrl, { cache: "no-store" });
    if (!res.ok) {
      const text = await res.text();
      return NextResponse.json(
        { error: "Failed to fetch from YouTube API", details: text },
        { status: 502 }
      );
    }
    const data: YTVideoApiResponse = await res.json();
    const item = data.items?.[0];
    if (!item) {
      return NextResponse.json(
        { error: "Video not found for provided videoId" },
        { status: 404 }
      );
    }

    const normalized = {
      id: item.id,
      title: item.snippet?.title ?? null,
      description: item.snippet?.description ?? null,
      channelTitle: item.snippet?.channelTitle ?? null,
      publishedAt: item.snippet?.publishedAt ?? null,
      thumbnails: item.snippet?.thumbnails ?? null,
      duration: item.contentDetails?.duration ?? null,
      statistics: {
        viewCount: item.statistics?.viewCount ? Number(item.statistics.viewCount) : null,
        likeCount: item.statistics?.likeCount ? Number(item.statistics.likeCount) : null,
        commentCount: item.statistics?.commentCount ? Number(item.statistics.commentCount) : null,
      },
    };

    return NextResponse.json(normalized, {
      headers: {
        // Allow simple caching by proxies/clients for 5 minutes
        "Cache-Control": "public, max-age=300",
      },
    });
  } catch (error) {
    return NextResponse.json(
      { error: "Unexpected server error", details: (error as Error).message },
      { status: 500 }
    );
  }
}

export const dynamic = "force-dynamic"; // Ensure no static caching of query-based API


