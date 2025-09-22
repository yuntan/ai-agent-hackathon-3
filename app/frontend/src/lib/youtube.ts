export const isValidUrl = (input: string): boolean => {
  const youtubeRegex = new RegExp(
    /^(https?:\/\/)?(www\.)?(youtube\.com\/(watch\?v=|embed\/)|youtu\.be\/).+/,
  );
  return youtubeRegex.test(input);
};

export const extractVideoId = (input: string): string => {
  if (!isValidUrl(input)) {
    throw new Error('Invalid input');
  }

  const trimmed = input.trim();

  // Direct video ID (11 chars typically)
  if (/^[a-zA-Z0-9_-]{11}$/.test(trimmed)) return trimmed;

  let url: URL;
  try {
    url = new URL(trimmed);
  } catch {
    throw new Error('Invalid input');
  }

  // youtu.be/<id>
  if (url.hostname.includes('youtu.be')) {
    const arr = url.pathname.split('/').filter(Boolean);
    if (arr.length === 0) throw new Error('Invalid input');
    return arr[0];
  }

  // youtube.com/watch?v=<id>
  const v = url.searchParams.get('v');
  if (v) return v;

  // youtube.com/embed/<id>
  if (url.pathname.includes('/embed/')) {
    const parts = url.pathname.split('/');
    const idx = parts.indexOf('embed');
    if (idx !== -1 && parts.length > idx + 1 && parts[idx + 1]) return parts[idx + 1];
  }

  throw new Error('Invalid input');
};
