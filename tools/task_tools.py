from memory.store import tasks

def add_task(title: str, priority: str = "medium") -> str:
    task = {
        "id": len(tasks) + 1,
        "title": title,
        "priority": priority,  # low / medium / high
        "done": False
    }
    tasks.append(task)
    return f"Task added: '{title}' (priority: {priority})"


def view_tasks() -> str:
    if not tasks:
        return "No tasks yet."
    
    lines = []
    for t in tasks:
        status = "✓" if t["done"] else "○"
        lines.append(f"[{status}] #{t['id']} - {t['title']} ({t['priority']} priority)")
    
    return "\n".join(lines)


def mark_done(task_id: int) -> str:
    for t in tasks:
        if t["id"] == task_id:
            t["done"] = True
            return f"Task #{task_id} marked as done."
    return f"Task #{task_id} not found."


def delete_task(task_id: int) -> str:
    for i, t in enumerate(tasks):
        if t["id"] == task_id:
            removed = tasks.pop(i)
            return f"Deleted task: '{removed['title']}'"
    return f"Task #{task_id} not found."
    