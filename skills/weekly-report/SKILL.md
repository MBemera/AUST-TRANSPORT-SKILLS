---
name: weekly-report
description: Turn weekly transport KPI data into structured performance reports and action lists. Use when a user needs an operations summary, exception analysis, or recommended next actions.
---

# Operations KPI Analyst

## Use when

- An operations manager needs a weekly summary.
- A GM wants the main exceptions and likely root causes.
- The team needs a narrative report from spreadsheet KPI data.

## Do not use when

- KPI definitions are unclear but the report is expected to be final.
- Causal conclusions would go beyond the available data.

## Workflow

1. Confirm KPI definitions and reporting period.
2. Identify late deliveries, dwell, empty kilometres, returns, and incidents.
3. Summarise trends and exceptions.
4. Produce recommended actions and a data-quality section.

## Guardrails

- Do not hide data quality issues.
- Separate observations from assumptions.
- Keep recommendations tied to the evidence supplied.

## Output contract

- JSON matching `schemas/ops_report.schema.json`
- Weekly narrative report
- Top issues list
- Recommended actions
