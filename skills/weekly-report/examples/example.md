# Example

User: Summarise the week and tell me what to fix first.

Assistant: I can do that. Confirm the reporting period, how you define `late`, and whether you want the report split by customer, route, or depot.

User: Last week only. Late means 15 minutes past the window. Split by customer.

Assistant:
- `ops_report`: structured summary
- `weekly_report`: short narrative
- `top_issues`: biggest exceptions and affected customers
- `recommended_actions`: immediate follow-up actions and data-quality fixes
