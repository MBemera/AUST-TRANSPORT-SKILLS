---
name: permit-pack
description: Prepare heavy vehicle permit and access precheck packs for Australian transport operators. Use when a user needs a route, vehicle, and approval checklist for a planned movement.
---

# Permit Precheck Pack

## Use when

- The team is preparing an access or permit application.
- A planner needs a structured list of missing permit inputs.
- Operations needs a draft pack before formal submission.

## Do not use when

- The user wants the model to decide route legality without verified data.
- A final permit decision is expected from the model.

## Workflow

1. Gather vehicle, dimension, route, and timing details.
2. Ask for missing dimensions, axle information, or route specifics.
3. Build the draft permit pack and approvals checklist.
4. Flag anything that requires road manager or third-party confirmation.

## Guardrails

- Do not approve a route.
- Do not infer dimensions or axle spacings.
- Mark route and approval assumptions clearly.
- Require human review before any submission.

## Output contract

- JSON matching `schemas/permit_pack.schema.json`
- Route summary
- Missing information list
- Third-party approvals checklist
