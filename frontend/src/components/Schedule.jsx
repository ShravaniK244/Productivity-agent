// src/components/Schedule.jsx
// Responsible for displaying the daily schedule.
// Receives schedule array from App.jsx as a prop.
// Pure display component — no API calls, no state.

export default function Schedule({ schedule }) {
  return (
    <div className="panel-section">
      <h2>Today's Schedule</h2>

      {schedule.length === 0 ? (
        // Show hint when no schedule exists yet
        <p className="empty">No schedule yet. Try "Create my schedule"</p>
      ) : (
        <div className="schedule-list">
          {schedule.map((block, i) => (
            <div key={i} className="schedule-item">
              {/* Time slot */}
              <span className="time">{block.time}</span>

              {/* Task name */}
              <span className="task">{block.task}</span>
            </div>
          ))}
        </div>
      )}
    </div>
  )
}
