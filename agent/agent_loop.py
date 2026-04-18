# agent/agent_loop.py
# Uses Groq API — free, fast, no daily limits

import json
from groq import Groq

from agent.prompts import build_messages
from tools.task_tools import add_task, view_tasks, mark_done, delete_task
from tools.schedule_tools import create_schedule, view_schedule
from config import GROQ_API_KEY, MODEL

# Initialize Groq client
# Groq uses the exact same interface as OpenAI — very easy to work with
client = Groq(api_key=GROQ_API_KEY)


# ─────────────────────────────────────────────
# TOOL REGISTRY
# ─────────────────────────────────────────────

TOOL_REGISTRY = {
    "add_task": add_task,
    "view_tasks": view_tasks,
    "mark_done": mark_done,
    "delete_task": delete_task,
    "create_schedule": create_schedule,
    "view_schedule": view_schedule,
}


# ─────────────────────────────────────────────
# SUGGEST IMPROVEMENTS
# ─────────────────────────────────────────────

def suggest_improvements() -> str:
    from memory.store import tasks

    if not tasks:
        return "No tasks found. Add some tasks first so I can give you useful suggestions."

    task_summary = "\n".join(
        f"- {t['title']} (priority: {t['priority']}, done: {t['done']})"
        for t in tasks
    )

    response = client.chat.completions.create(
        model=MODEL,
        max_tokens=500,
        messages=[
            {
                "role": "system",
                "content": "You are a productivity coach. Give short, practical advice."
            },
            {
                "role": "user",
                "content": f"Here are my current tasks:\n{task_summary}\n\nGive me 3 specific productivity tips based on these tasks."
            }
        ]
    )

    return response.choices[0].message.content


# ─────────────────────────────────────────────
# PARSE LLM RESPONSE
# ─────────────────────────────────────────────

def parse_llm_response(raw_response: str) -> dict:
    cleaned = raw_response.strip()

    # Remove markdown code fences if present
    if cleaned.startswith("```"):
        cleaned = cleaned.split("\n", 1)[-1]
        if cleaned.endswith("```"):
            cleaned = cleaned[:-3].strip()

    try:
        return json.loads(cleaned)
    except json.JSONDecodeError:
        print(f"Warning: Could not parse LLM response as JSON.")
        print(f"Raw response was: {raw_response}")
        return {
            "action": "none",
            "parameters": {},
            "message": "I had trouble understanding that. Could you rephrase?"
        }


# ─────────────────────────────────────────────
# CALL THE RIGHT TOOL
# ─────────────────────────────────────────────

def call_tool(action: str, parameters: dict) -> str:
    if action == "suggest_improvements":
        return suggest_improvements()

    if action == "none":
        return ""

    tool_function = TOOL_REGISTRY.get(action)

    if not tool_function:
        return f"Unknown action: '{action}'. I don't have that tool."

    try:
        return tool_function(**parameters)
    except TypeError as e:
        return f"Tool call failed: {e}"


# ─────────────────────────────────────────────
# MAIN AGENT FUNCTION
# ─────────────────────────────────────────────

def run_agent(
    user_input: str,
    conversation_history: list,
) -> tuple[str, list]:

    # Build full message list
    messages = build_messages(conversation_history, user_input)

    # Groq uses exact same format as OpenAI
    # system prompt is just the first message with role "system"
    # no conversion needed — build_messages already formats it correctly

    # Call Groq
    response = client.chat.completions.create(
        model=MODEL,
        max_tokens=1000,
        temperature=0.3,    # low temperature = consistent JSON output
        messages=messages   # includes system prompt + history + user message
    )

    raw_response = response.choices[0].message.content

    # Parse JSON
    parsed = parse_llm_response(raw_response)

    # Extract fields
    action = parsed.get("action", "none")
    parameters = parsed.get("parameters", {})
    llm_message = parsed.get("message", "")

    # Call tool
    tool_result = call_tool(action, parameters)

    # Build final response
    if tool_result:
        final_response = f"{llm_message}\n{tool_result}"
    else:
        final_response = llm_message

    # Update history
    conversation_history.append({"role": "user", "content": user_input})
    conversation_history.append({"role": "assistant", "content": raw_response})

    return final_response, conversation_history
    