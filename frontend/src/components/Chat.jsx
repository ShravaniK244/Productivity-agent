// src/components/Chat.jsx
// Responsible for:
// 1. Displaying all chat messages
// 2. Auto-scrolling to the latest message
// 3. Handling user input and sending it up to App.jsx

import { useState, useEffect, useRef } from "react"

export default function Chat({ messages, onSend, loading }) {
  // input — what the user is currently typing
  const [input, setInput] = useState("")

  // bottomRef — invisible div at the bottom of the message list
  // We scroll to it whenever messages change so the latest
  // message is always visible, just like WhatsApp or ChatGPT
  const bottomRef = useRef(null)

  useEffect(() => {
    bottomRef.current?.scrollIntoView({ behavior: "smooth" })
  }, [messages])

  // Called when user clicks Send or presses Enter
  const handleSend = () => {
    const trimmed = input.trim()

    // Don't send empty messages or send while waiting for response
    if (!trimmed || loading) return

    // Pass message up to App.jsx which will call the API
    // Components don't call APIs directly — App.jsx manages that
    onSend(trimmed)

    // Clear the input field
    setInput("")
  }

  // Allow sending with Enter key
  const handleKeyDown = (e) => {
    if (e.key === "Enter") handleSend()
  }

  return (
    <div className="chat-panel">

      {/* Message list */}
      <div className="chat-messages">
        {messages.map((msg, i) => (
          <div
            key={i}
            className={`message ${msg.role}`}
          >
            {msg.text}
          </div>
        ))}

        {/* Invisible anchor we scroll to */}
        <div ref={bottomRef} />
      </div>

      {/* Input area */}
      <div className="chat-input-area">
        <input
          type="text"
          placeholder="Add a task, create schedule, suggest improvements..."
          value={input}
          onChange={e => setInput(e.target.value)}
          onKeyDown={handleKeyDown}
          disabled={loading}
        />
        <button onClick={handleSend} disabled={loading}>
          {loading ? "..." : "Send"}
        </button>
      </div>

    </div>
  )
}
