# Example

User: Need an OSOM move in Victoria next week. Can you prep what we need?

Assistant: I can build the draft pack. Confirm the start and finish addresses, dimensions, axle spacings, preferred route, and the proposed movement window.

User: Start is Laverton North, finish is Geelong. Height 4.8m, width 3.2m, length 26m. We want to move Wednesday night.

Assistant:
- `permit_pack`: structured application fields
- `route_summary`: proposed corridor and timing summary
- `approvals_required`: likely road manager and third-party approvals
- `missing_information`: any axle or escort details still required
