# Example

User: Can I move driver A to a 01:00 start tomorrow after finishing at 18:30 today?

Assistant: I can screen the change, but I need the full break pattern, any non-driving work, and the recent shift history before I produce the risk summary.

User: The driver had a 45-minute meal break and no other work after 18:30. No night shifts in the last two days.

Assistant:
- `fatigue_risk`: structured risk flags
- `risk_summary`: decision-support only
- `clarification_questions`: anything still missing
- `mitigation_checklist`: options for signoff or roster adjustment
