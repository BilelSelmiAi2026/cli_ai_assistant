import { FormEvent, useEffect, useRef, useState } from "react";

interface ChatMessage {
  role: "user" | "assistant";
  content: string;
}

interface ApiResult {
  message: string;
  model: string;
  prompt_tokens: number;
  completion_tokens: number;
  total_tokens: number;
}

const API_BASE = import.meta.env.VITE_API_BASE || "http://127.0.0.1:8000";

function App() {
  const [messages, setMessages] = useState<ChatMessage[]>([]);
  const [input, setInput] = useState("");
  const [model, setModel] = useState("gpt-4o-mini");
  const [status, setStatus] = useState("Ready");
  const [error, setError] = useState<string | null>(null);
  const [loading, setLoading] = useState(false);
  const scrollRef = useRef<HTMLDivElement | null>(null);

  useEffect(() => {
    scrollRef.current?.scrollIntoView({ behavior: "smooth" });
  }, [messages]);

  async function sendMessage(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    if (!input.trim()) return;

    const userMessage: ChatMessage = { role: "user", content: input.trim() };
    setMessages((current) => [...current, userMessage]);
    setInput("");
    setError(null);
    setLoading(true);
    setStatus("Sending message...");

    try {
      const response = await fetch(`${API_BASE}/api/chat`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ message: userMessage.content, model }),
      });

      if (!response.ok) {
        const body = await response.json().catch(() => null);
        throw new Error(body?.detail || "Server error");
      }

      const data = (await response.json()) as ApiResult;
      setMessages((current) => [...current, { role: "assistant", content: data.message }]);
      setStatus(`Model: ${data.model} · Tokens: ${data.total_tokens}`);
    } catch (exc) {
      setError(exc instanceof Error ? exc.message : "Unexpected error");
      setStatus("Error");
    } finally {
      setLoading(false);
    }
  }

  async function resetConversation() {
    setError(null);
    setLoading(true);
    setStatus("Resetting conversation...");

    const response = await fetch(`${API_BASE}/api/reset`, { method: "POST" });
    if (!response.ok) {
      setError("Unable to reset conversation.");
    } else {
      setMessages([]);
      setStatus("Conversation reset.");
    }
    setLoading(false);
  }

  return (
    <div className="app-shell">
      <header className="app-header">
        <div>
          <h1>CLI AI Assistant</h1>
          <p>React UI replacing the terminal client.</p>
        </div>
        <button onClick={resetConversation} disabled={loading}>
          Reset
        </button>
      </header>

      <main className="chat-panel">
        <div className="chat-messages">
          {messages.map((message, index) => (
            <div key={index} className={`chat-bubble ${message.role}`}>
              <span className="message-role">{message.role.toUpperCase()}</span>
              <p>{message.content}</p>
            </div>
          ))}
          <div ref={scrollRef} />
        </div>
      </main>

      <footer className="chat-controls">
        <form className="input-form" onSubmit={sendMessage}>
          <input
            value={input}
            onChange={(event) => setInput(event.target.value)}
            placeholder="Type your message..."
            disabled={loading}
          />
          <button type="submit" disabled={loading || !input.trim()}>
            Send
          </button>
        </form>

        <div className="status-bar">
          <label>
            Model:
            <input
              value={model}
              onChange={(event) => setModel(event.target.value)}
              disabled={loading}
            />
          </label>
          <span>{status}</span>
          {error && <span className="error-text">{error}</span>}
        </div>
      </footer>
    </div>
  );
}

export default App;
