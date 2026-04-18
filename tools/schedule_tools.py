from memory.store import tasks, schedule

def create_schedule() -> str:
    pending = [t for t in tasks if not t["done"]]
    
    if not pending:
        return "No pending tasks to schedule."
    
    # Sort by priority: high → medium → low
    priority_order = {"high": 0, "medium": 1, "low": 2}
    sorted_tasks = sorted(pending, key=lambda t: priority_order.get(t["priority"], 1))
    
    schedule.clear()
    
    # Assign time blocks starting at 9 AM, 1 hour each
    start_hour = 9
    for i, task in enumerate(sorted_tasks):
        hour = start_hour + i
        block = {
            "time": f"{hour:02d}:00 - {hour + 1:02d}:00",
            "task": task["title"],
            "priority": task["priority"]
        }
        schedule.append(block)
    
    lines = ["Your schedule for today:"]
    for block in schedule:
        lines.append(f"  {block['time']}  →  {block['task']} ({block['priority']})")
    
    return "\n".join(lines)


def view_schedule() -> str:
    if not schedule:
        return "No schedule created yet. Try 'create schedule' first."
    
    lines = ["Current schedule:"]
    for block in schedule:
        lines.append(f"  {block['time']}  →  {block['task']} ({block['priority']})")
    
    return "\n".join(lines)
    