import { render, screen, fireEvent } from '@testing-library/react';
import Home from './page';

global.fetch = jest.fn(() =>
  Promise.resolve({
    body: {
      getReader: () => ({
        read: () => Promise.resolve({ done: true, value: undefined }),
      }),
    },
  })
) as jest.Mock;

test('renders the form and handles submission', () => {
  render(<Home />);
  
  const urlInput = screen.getByPlaceholderText('Enter YouTube URL');
  const styleSelect = screen.getByRole('combobox');
  const generateButton = screen.getByRole('button', { name: 'Generate' });

  fireEvent.change(urlInput, { target: { value: 'http://example.com' } });
  fireEvent.change(styleSelect, { target: { value: 'stylish' } });
  fireEvent.click(generateButton);

  expect(global.fetch).toHaveBeenCalledWith(
    'http://localhost:8080/analyze',
    expect.objectContaining({
      method: 'POST',
      body: JSON.stringify({
        youtube_url: 'http://example.com',
        style: 'stylish',
      }),
    })
  );
});
