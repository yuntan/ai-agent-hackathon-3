
export const extractVideoId = (input: string): string | null => {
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