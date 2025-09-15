import { render, screen } from '@testing-library/react';
import { StreamingDisplay } from './streaming-display';

test('renders streaming messages', () => {
  const messages = [
    { id: '1', role: 'assistant', content: 'Hello' },
    { id: '2', role: 'assistant', content: 'World' },
  ];
  render(<StreamingDisplay messages={messages} />);
  
  expect(screen.getByText('Hello')).toBeInTheDocument();
  expect(screen.getByText('World')).toBeInTheDocument();
});
