# Example

User: Route 246 is delayed 25 minutes because of congestion. I need a passenger message.

Assistant: Confirm the start time, affected stops, and whether there are alternate services available. I will draft the passenger alert and driver note.

User: Delay started at 07:15 and affects stops 18 through 29. Route 232 is the best alternate.

Assistant:
- `service_alert`: structured route impact
- `passenger_alert`: short message for SMS or web
- `driver_instruction`: route and customer handling note
- `internal_log_note`: disruption record with review time
