import { useState } from 'react';
import { ai } from '@/services/api';
import { Bot, Send, User, Loader2 } from 'lucide-react';

interface Message {
  role: 'user' | 'assistant';
  content: string;
}

export default function AIAssistant() {
  const [messages, setMessages] = useState<Message[]>([
    { role: 'assistant', content: 'Hello! I\'m your Titan Trading Assistant. How can I help you today?' },
  ]);
  const [input, setInput] = useState('');
  const [loading, setLoading] = useState(false);
  const [convId, setConvId] = useState<string>();

  const sendMessage = async () => {
    if (!input.trim()) return;
    const userMsg = input.trim();
    setInput('');
    setMessages(prev => [...prev, { role: 'user', content: userMsg }]);
    setLoading(true);

    try {
      const { data } = await ai.chat(userMsg, convId);
      setConvId(data.conversation_id);
      setMessages(prev => [...prev, { role: 'assistant', content: data.message }]);
    } catch {
      setMessages(prev => [...prev, { role: 'assistant', content: 'Sorry, I encountered an error. Please try again.' }]);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="flex flex-col h-[calc(100vh-8rem)]">
      <div className="flex items-center gap-2 mb-4">
        <Bot size={24} className="text-primary-400" />
        <h1 className="text-2xl font-bold">AI Trading Assistant</h1>
      </div>

      <div className="flex-1 card overflow-y-auto mb-4 space-y-4">
        {messages.map((msg, i) => (
          <div key={i} className={`flex gap-3 ${msg.role === 'user' ? 'justify-end' : ''}`}>
            {msg.role === 'assistant' && (
              <div className="w-8 h-8 rounded-full bg-primary-600/20 flex items-center justify-center shrink-0">
                <Bot size={16} className="text-primary-400" />
              </div>
            )}
            <div className={`max-w-[70%] p-3 rounded-lg text-sm ${
              msg.role === 'user' ? 'bg-primary-600 text-white' : 'bg-market-surface text-market-text'
            }`}>
              {msg.content}
            </div>
            {msg.role === 'user' && (
              <div className="w-8 h-8 rounded-full bg-market-text-secondary/20 flex items-center justify-center shrink-0">
                <User size={16} className="text-market-text-secondary" />
              </div>
            )}
          </div>
        ))}
        {loading && (
          <div className="flex gap-3">
            <div className="w-8 h-8 rounded-full bg-primary-600/20 flex items-center justify-center">
              <Bot size={16} className="text-primary-400" />
            </div>
            <div className="bg-market-surface p-3 rounded-lg">
              <Loader2 size={16} className="animate-spin" />
            </div>
          </div>
        )}
      </div>

      <div className="flex gap-2">
        <input className="input flex-1" placeholder="Ask about markets, analysis, trade ideas..." value={input} onChange={(e) => setInput(e.target.value)} onKeyDown={(e) => e.key === 'Enter' && sendMessage()} />
        <button onClick={sendMessage} disabled={loading || !input.trim()} className="btn-primary">
          <Send size={18} />
        </button>
      </div>
    </div>
  );
}
