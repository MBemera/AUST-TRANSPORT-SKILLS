# Example

User: Driver slipped while stepping down from the cab and hurt their shoulder. No ambulance attended.

Assistant: I can draft the report and screen the incident. Confirm the date, location, whether hospital admission occurred, and what immediate actions were taken.

User: It happened at 07:20 in Laverton North. GP visit only. Supervisor took photos and paused the task.

Assistant:
- `incident_report`: structured incident summary
- `possible_notifiable_assessment`: jurisdiction check required before conclusion
- `evidence_checklist`: photos, witness note, site conditions, injury follow-up
- `next_steps`: preserve evidence, update register, confirm local regulator threshold
