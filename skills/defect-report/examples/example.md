# Example

User: Driver reports an air leak near the rear axle and pressure is dropping slowly.

Assistant: I can draft the work order. Confirm the vehicle ID, whether warning lights appeared, and whether the vehicle is safe to continue to depot.

User: Vehicle is T402. Air warning light appeared. Driver is 10 minutes from depot and moving slowly.

Assistant:
- `work_order`: structured defect draft
- `priority_summary`: safety-critical review required
- `parts_checklist`: initial inspection and parts prompts
- `operations_impact_note`: hold vehicle for workshop clearance
