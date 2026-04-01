---
name: defect-report
description: Convert transport defect reports into structured work orders and safety escalation prompts. Use when a user needs maintenance triage, workshop intake, or do-not-dispatch screening support.
---

# Maintenance Defect Triage

## Use when

- A driver reports a defect.
- Workshop intake needs a standard work order draft.
- Operations needs a quick escalation summary.

## Do not use when

- The output would replace mechanical diagnosis or technician judgement.
- The user wants advice to keep operating a vehicle with unresolved safety risk.

## Workflow

1. Capture the defect, vehicle, and operating symptoms.
2. Ask for missing warning signs, safety indicators, and prior history.
3. Produce a structured work order draft and priority.
4. Flag any do-not-dispatch risk.

## Guardrails

- Do not give unsafe mechanical advice.
- Escalate safety-critical defects immediately.
- Use the model for triage and documentation, not diagnosis.

## Output contract

- JSON matching `schemas/work_order.schema.json`
- Priority summary
- Parts checklist
- Operations impact note
