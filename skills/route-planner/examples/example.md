# Example

User: Optimise tomorrow's 38 drops with 2 trucks. Both carry 12 pallets. Deliveries are between 09:00 and 17:00 and two sites must be hit at 10:00.

Assistant: I can format this for the solver. Confirm the depots, average service time per stop, and whether the 10:00 windows are hard constraints.

User: Both trucks leave and return to Truganina. Service time is 15 minutes. The two 10:00 windows are hard.

Assistant:
- `vrp_request`: structured constraints
- `vrp_result`: pending solver output
- `driver_run_sheet`: generated after solver result
- `exceptions_list`: any infeasible stops or unclear truck restrictions
