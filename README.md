# Productivity AI Agent

A full-stack AI agent that manages tasks and schedules through natural language.

## Features
- Add, view, delete tasks
- Auto-generate daily schedule sorted by priority
- Get AI-powered productivity suggestions
- Real-time web dashboard

## Tech Stack
- Python + FastAPI (backend)
- React + Vite (frontend)
- Groq LLM API (AI brain)

## How to run

### Backend
pip install -r requirements.txt
uvicorn backend.server:app --reload --port 8000

### Frontend
cd frontend
npm install
npm run dev
