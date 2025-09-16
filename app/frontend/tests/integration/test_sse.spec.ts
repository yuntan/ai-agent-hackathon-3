import { test, expect } from '@playwright/test';

test('should display progress messages from SSE', async ({ page }) => {
  await page.route('**/analyze', async route => {
    const stream = new ReadableStream({
      start(controller) {
        controller.enqueue('event: message\ndata: {"status": "Fetching metadata..."}\n\n');
        controller.enqueue('event: message\ndata: {"status": "Fetching transcript..."}\n\n');
        controller.enqueue('event: done\ndata: {"url": "http://example.com"}\n\n');
        controller.close();
      },
    });
    await route.fulfill({
      status: 200,
      contentType: 'text/event-stream',
      body: stream,
    });
  });

  await page.goto('/');

  await page.fill('input[name="youtube_url"]', 'https://www.youtube.com/watch?v=dQw4w9WgXcQ');
  await page.click('button[type="submit"]');

  await expect(page.locator('text=Fetching metadata...')).toBeVisible();
  await expect(page.locator('text=Fetching transcript...')).toBeVisible();
});
