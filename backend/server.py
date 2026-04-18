# backend/server.py

import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from agent.agent_loop import run_agent
from memory.store import tasks, schedule

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

conversation_history = []

class ChatRequest(BaseModel):
    message: str

class ChatResponse(BaseModel):
    response: str
    tasks: list
    schedule: list

@app.get("/")
def root():
    return {"status": "Productivity Agent API is running"}

@app.post("/chat")
async def chat(request: ChatRequest):
    global conversation_history
    response, conversation_history = run_agent(
        user_input=request.message,
        conversation_history=conversation_history,
    )
    return ChatResponse(
        response=response,
        tasks=list(tasks),
        schedule=list(schedule)
    )

@app.get("/tasks")
def get_tasks():
    return {"tasks": list(tasks)}

@app.get("/schedule")
def get_schedule():
    return {"schedule": list(schedule)}
    