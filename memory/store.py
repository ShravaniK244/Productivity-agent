# In-memory storage — just a dict and a list, nothing fancy

tasks = []       # list of task dicts
schedule = []    # list of scheduled time blocks

def clear_all():
    tasks.clear()
    schedule.clear()
