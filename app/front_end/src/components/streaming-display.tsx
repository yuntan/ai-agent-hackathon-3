import { Message } from 'ai';

interface StreamingDisplayProps {
  messages: Message[];
}

export function StreamingDisplay({ messages }: StreamingDisplayProps) {
  return (
    <div className="mt-8 w-full max-w-md">
      {messages.map(m => (
        <div key={m.id}>
          {m.role === 'assistant' && <p>{m.content}</p>}
        </div>
      ))}
    </div>
  );
}
