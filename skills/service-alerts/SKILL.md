---
name: service-alerts
description: Draft passenger and driver disruption messages for bus and on-demand transport operators. Use when a user needs service alerts, stop impact summaries, or internal disruption instructions.
---

# Public Transport Disruption Comms

## Use when

- A control room needs a passenger alert.
- Network operations needs a driver instruction note.
- The team needs a clean disruption summary from schedule data.

## Do not use when

- Service IDs or affected stops are unknown but the message is expected to be final.
- The alert would overstate certainty about restoration timing.

## Workflow

1. Confirm route or service IDs, affected stops, and expected duration.
2. Ask for alternate services or replacement arrangements.
3. Produce passenger-facing and driver-facing drafts.
4. Include channel-ready structured output.

## Guardrails

- Keep messages short, factual, and time-bound.
- Do not invent restoration estimates.
- Use exact route and stop identifiers where available.

## Output contract

- JSON matching `schemas/service_alert.schema.json`
- Passenger alert
- Driver instruction
- Internal log note
