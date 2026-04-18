// src/components/TaskList.jsx
// Responsible for displaying the current task list.
// Receives tasks array from App.jsx as a prop.
// Pure display component — no API calls, no state.

export default function TaskList({ tasks }) {
  return (
    <div className="panel-section">
      <h2>Tasks</h2>

      {tasks.length === 0 ? (
        // Show hint when no tasks exist yet
        <p className="empty">No tasks yet. Try "Add study ML as high priority"</p>
      ) : (
        <div className="task-list">
          {tasks.map(task => (
            <div
              key={task.id}
              className={`task-item ${task.done ? "done" : ""}`}
            >
              {/* Checkmark for done tasks, circle for pending */}
              <span>{task.done ? "✓" : "○"}</span>

              {/* Task title */}
              <span className="title">{task.title}</span>

              {/* Priority badge — CSS handles the color based on class */}
              <span className={`priority ${task.priority}`}>
                {task.priority}
              </span>
            </div>
          ))}
        </div>
      )}
    </div>
  )
}
