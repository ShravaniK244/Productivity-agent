print("Script started")

from tools.task_tools import add_task, view_tasks, mark_done
from tools.schedule_tools import create_schedule

add_task("Study ML", "high")
add_task("Do laundry", "low")
add_task("Solve 2 Leetcode problems", "medium")

print("--- All Tasks ---")
print(view_tasks())

print("\n--- Schedule ---")
print(create_schedule())

print("\n--- Mark Task 1 Done ---")
print(mark_done(1))

print("\n--- Tasks After Marking Done ---")
print(view_tasks())
