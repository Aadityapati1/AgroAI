
import { useState } from "react";

function Chatbot() {
  const [message, setMessage] = useState("");
  const [messages, setMessages] = useState([]);
  const [loading, setLoading] = useState(false);

  async function sendMessage() {
    if (!message.trim() || loading) return;

    const userMessage = message.trim();

    setMessages((prev) => [
      ...prev,
      { role: "user", text: userMessage }
    ]);

    setMessage("");
    setLoading(true);

    try {
      const response = await fetch("http://127.0.0.1:8000/chat", {
        method: "POST",
        headers: {
          "Content-Type": "application/json"
        },
        body: JSON.stringify({ message: userMessage })
      });

      if (!response.ok) {
        throw new Error("Failed to get response from AgroAI");
      }

      const data = await response.json();

      setMessages((prev) => [
        ...prev,
        { role: "bot", text: data.answer }
      ]);

    } catch (error) {
      setMessages((prev) => [
        ...prev,
        { role: "bot", text: "Unable to connect to AgroAI. Please try again." }
      ]);
    } finally {
      setLoading(false);
    }
  }

  return (
    <div className="chatbot">
      <h2>AgroAI Assistant</h2>
      <p>Ask questions about agriculture and farming.</p>

      <div className="chat-messages">
        {messages.length === 0 && (
          <p className="chat-welcome">
            Hello! I'm AgroAI. How can I help you?
          </p>
        )}

        {messages.map((item, index) => (
          <div key={index} className={`message ${item.role}`}>
            {item.text}
          </div>
        ))}

        {loading && (
          <div className="message bot">AgroAI is thinking...</div>
        )}
      </div>

      <div className="chat-input">
        <input
          type="text"
          placeholder="Ask an agricultural question..."
          value={message}
          onChange={(e) => setMessage(e.target.value)}
          onKeyDown={(e) => {
            if (e.key === "Enter") sendMessage();
          }}
        />

        <button onClick={sendMessage} disabled={loading || !message.trim()}>
          Send
        </button>
      </div>
    </div>
  );
}

export default Chatbot;
