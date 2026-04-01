# Example

User: Customer says load 78421 is late. What do I tell them?

Assistant: I can draft the update. Confirm the last scan time and location, the planned delivery window, and whether there is a verified delay reason.

User: Last scan was 09:12 at Derrimut. Planned window is 13:00 to 15:00. Tyre issue confirmed. New ETA is 16:30.

Assistant:
- `status_update`: on file
- `customer_sms`: Load 78421 is running later than planned due to a confirmed tyre issue. The revised ETA is 16:30. We will update you again if anything changes.
- `customer_email`: fuller version with apology and revised ETA
- `internal_note`: follow up at 15:45 if no new event is received
