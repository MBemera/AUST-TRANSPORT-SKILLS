---
name: incident-help
description: Convert raw transport incident narratives into structured reports, triage summaries, and regulator-check workflows. Use when a user needs incident documentation or notifiable incident screening support.
---

# Incident Reporting Triage

## Use when

- A depot or shift supervisor needs to capture an incident.
- The safety team needs a first-pass report.
- The operator needs a checklist of next steps and evidence.

## Do not use when

- The workflow is being treated as legal advice.
- The team wants a final notifiable determination without jurisdiction review.

## Workflow

1. Collect what happened, where, when, who was involved, and what actions were taken.
2. Ask for missing critical facts before screening severity.
3. Produce a structured incident report.
4. Provide a possible-notifiable screening note with reasons.
5. Generate next steps, evidence checklist, and stakeholder draft.

## Guardrails

- Label every notifiable assessment as screening support only.
- Require a jurisdiction check before any legal conclusion.
- Minimise medical detail unless required for the workflow.
- Preserve evidence and escalation steps in the output.

## Output contract

- JSON matching `schemas/incident_report.schema.json`
- Notifiable screening summary
- Evidence checklist
- Stakeholder notification draft
