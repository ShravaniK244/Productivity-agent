// src/App.jsx
// This is the root component — it holds the full layout
// and manages the shared state (tasks, schedule, messages)
// that gets passed down to child components.

import { useState, useEffect } from "react"
import axios from "axios"
import Chat from "./components/Chat"
import TaskList from "./components/TaskList"
import Schedule from "./components/Schedule"

const API = "http://localhost:8000"

export default function App() {
  // messages — the chat history shown in the chat panel
  const [messages, setMessages] = useState([
    {
      role: "agent",
      text: "Hi! I'm your productivity assistant. Try adding a task or creating a schedule!"
    }
  ])

  // tasks and schedule — shown in the right panel
  // These get updated every time you send a message
  const [tasks, setTasks] = useState([])
  const [schedule, setSchedule] = useState([])

  // loading — disables the input while waiting for agent response
  const [loading, setLoading] = useState(false)

  // When the page first loads, fetch existing tasks and schedule
  // in case the server already has data from a previous session
  useEffect(() => {
    axios.get(`${API}/tasks`)
      .then(res => setTasks(res.data.tasks))
      .catch(() => { })

    axios.get(`${API}/schedule`)
      .then(res => setSchedule(res.data.schedule))
      .catch(() => { })
  }, [])

  // This function is called when the user sends a message
  // It sends the message to FastAPI, gets the response,
  // and updates messages + tasks + schedule all at once
  const sendMessage = async (userText) => {
    // Add user message to chat immediately
    setMessages(prev => [...prev, { role: "user", text: userText }])

    // Show thinking indicator
    setLoading(true)
    setMessages(prev => [...prev, { role: "thinking", text: "Thinking..." }])

    try {
      // POST to /chat endpoint
      const res = await axios.post(`${API}/chat`, { message: userText })

      // Remove thinking indicator and add real response
      setMessages(prev => {
        const without = prev.filter(m => m.role !== "thinking")
        return [...without, { role: "agent", text: res.data.response }]
      })

      // Update tasks and schedule from the response
      // No extra API calls needed — backend sends them with every /chat response
      setTasks(res.data.tasks)
      setSchedule(res.data.schedule)

    } catch (err) {
      setMessages(prev => {
        const without = prev.filter(m => m.role !== "thinking")
        return [...without, {
          role: "agent",
          text: "Something went wrong. Is the backend running?"
        }]
      })
    }

    setLoading(false)
  }

  return (
    <div className="app">
      <header className="header">
        <div className="dot" />
        <h1>Productivity AI Agent</h1>
      </header>

      <main className="main">
        {/* Left side — chat */}
        <Chat
          messages={messages}
          onSend={sendMessage}
          loading={loading}
        />

        {/* Right side — tasks and schedule */}
        <div className="right-panel">
          <TaskList tasks={tasks} />
          <Schedule schedule={schedule} />
        </div>
      </main>
    </div>
  )
}
