import { test, expect } from '@playwright/test';

test('should submit the form and call the analyze endpoint', async ({ page }) => {
  await page.goto('/');

  await page.fill('input[name="youtube_url"]', 'https://www.youtube.com/watch?v=dQw4w9WgXcQ');
  await page.selectOption('select[name="style"]', 'default');

  const responsePromise = page.waitForResponse(response =>
    response.url().includes('/analyze') && response.status() === 200
  );

  await page.click('button[type="submit"]');

  const response = await responsePromise;
  expect(response).toBeTruthy();
});
