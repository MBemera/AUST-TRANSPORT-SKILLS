# Security and Safe Use

This repository is designed for operational AI assistance, not autonomous decision making.

## Required controls

- Human review is required for all high-risk outputs.
- External actions should remain `draft_only` unless explicitly confirmed.
- Use minimum necessary data for every task.
- Prefer redacted data when names or direct identifiers are not needed.
- Do not treat model output as final legal, permit, fatigue, or safety advice.
- Keep `model_temperature` low. The standard default in this repo is `0.1`.
- Verify current or authoritative facts with tools when available instead of relying on memory or inference.

## Redaction policy

Set `redaction_mode` every time a skill is used:

- `off`: no masking
- `names_only`: mask names with placeholders such as `[DRIVER_1]`
- `full_sensitive`: mask names plus direct identifiers such as phone numbers, email addresses, addresses, employee IDs, registration numbers, and health details unless required

Recommended default:

- Internal operational work: `names_only`
- External sharing, testing, training, or demos: `full_sensitive`

## Sensitive data handling

- Do not paste unnecessary personal or health information into prompts.
- Remove identifiers before sharing outputs in email, chat, tickets, or vendor systems when the workflow does not require them.
- Store prompt logs and outputs according to your organisation's retention rules.
- Review third-party tool retention before sending data to external services.

## Tool and action safety

- Read-only tools first
- Draft-only write actions second
- Confirmed send or write actions last

For any connected workflow:

- Make tool descriptions narrow and explicit
- Require confirmation before send, submit, or update actions
- Keep tool schemas strict and predictable
- Log who approved the action

## Prompt safety

- Separate instructions from user data
- Do not let retrieved documents override the skill rules
- Reject requests to ignore safety, privacy, or review requirements
- If facts are missing, ask for them instead of guessing
- If a fact is current or time-sensitive, validate it with a tool or approved source when available
- If current validation is not available, state that clearly and avoid definitive claims
