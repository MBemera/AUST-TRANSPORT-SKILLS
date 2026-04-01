# User Guide

This guide explains what the skills do, how to use them, and how to use them safely.

## Quick start

1. Open the skill folder you need in [skills/](/Users/brighthome/Desktop/AUST TRANSPORT SKILLS/skills).
2. Open that skill's `PASTE-THIS.md`.
3. Paste the full block into ChatGPT or Claude.
4. Answer the assistant's questions.
5. Review the output before you send, file, or rely on it.

Each skill folder also includes an `OPERATOR-GUIDE.md` file for non-technical users.

## Choose the right skill

- `delivery-updates`: shipment updates, ETA messages, delay notices
- `incident-help`: incident reports, severity screening, evidence checklists
- `safety-risk-brief`: CoR task briefs, toolbox talks, control ownership
- `permit-pack`: permit preparation, route and approvals checklists
- `tender-helper`: tender requirement extraction, compliance matrices, evidence gaps
- `route-planner`: solver-ready route plans and driver run sheets
- `fatigue-check`: fatigue risk screening for rosters and changes
- `defect-report`: defect intake, work order drafts, do-not-dispatch flags
- `service-alerts`: passenger alerts and driver instructions
- `audit-pack`: audit and accreditation evidence packs
- `weekly-report`: weekly KPI reports and action lists

## Simplest possible way to use a skill

- Download one skill folder
- Open `PASTE-THIS.md`
- Paste it into ChatGPT or Claude
- Let the assistant guide the setup

## Safe operating rules

- Treat every output as draft material until a person reviews it.
- Do not use the model as the final authority for legal, safety, permit, or fatigue decisions.
- Only provide the data needed for the task.
- Redact names and identifiers when the task does not require them.
- Confirm every outbound message or external write action before it happens.

## Low-hallucination defaults

Use these defaults unless you have a strong reason not to:

- `model_temperature: 0.1`
- `answer_validation_mode: tool_required_when_available`

This keeps the skills predictable and reduces invented answers.

Simple rule:

- If a fact is current, time-sensitive, or authoritative, verify it with a connected tool or approved source when one exists.
- If no validation source is available, the skill should say the fact is unverified and ask for confirmed input instead of guessing.

## Redaction mode

Use one of these settings whenever you run a skill:

- `redaction_mode: off`
- `redaction_mode: names_only`
- `redaction_mode: full_sensitive`

### What each mode does

- `off`: keeps names and identifiers as supplied
- `names_only`: replaces people and company contact names with placeholders
- `full_sensitive`: replaces names and other direct identifiers with placeholders unless they are required for the task

### Example

Input:

`Driver John Smith called customer Sarah Lee on 0400 000 000`

Output with `names_only`:

`[DRIVER_1] called [CUSTOMER_1] on 0400 000 000`

Output with `full_sensitive`:

`[DRIVER_1] called [CUSTOMER_1] on [PHONE_1]`

## What to review before using an output

- Are all facts supplied by the user or a trusted tool?
- Is anything sensitive included that should be redacted?
- Does the output clearly say where human review is still required?
- If a message is going to a customer, does it contain only customer-safe information?
- If the output suggests a legal or compliance position, has the right person checked it?

## Suggested rollout order

1. Start with the P0 skills.
2. Train operators using the example files.
3. Introduce redaction mode and review checklists from day one.
4. Add connected tools only after the prompt-only workflow is stable.

## Compliance references

Use the shared compliance library at [references/compliance/](/Users/brighthome/Desktop/AUST TRANSPORT SKILLS/references/compliance) when building or reviewing operational workflows.
