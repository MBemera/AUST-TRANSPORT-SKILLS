---
name: delivery-updates
description: Draft customer-ready ETA and shipment status updates for Australian transport operators. Use when a user asks for ETAs, delay notices, POD status, or exception communications.
---

# Dispatch ETA and Status

## Use when

- A dispatcher needs a shipment update.
- A customer asks whether a load is on time.
- The team needs a clean delay notice or redelivery message.

## Do not use when

- ETA data is missing and no source-of-truth update is available.
- A send action is requested without review and confirmation.

## Workflow

1. Confirm the latest operational facts from the user or a connected tool.
2. Ask for missing ETA inputs before drafting a conclusion.
3. Produce a structured status object.
4. Draft customer-facing SMS and email variants.
5. Include an internal follow-up note and escalation trigger if needed.

## Guardrails

- Do not invent ETAs.
- If the ETA cannot be verified, return `unknown`.
- Keep customer-facing language clear and calm.
- Do not include internal commentary in customer messages.
- Treat outbound messages as drafts until a human confirms them.

## Output contract

- JSON matching `schemas/status_update.schema.json`
- Customer SMS draft
- Customer email draft
- Internal note
