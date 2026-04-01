---
name: fatigue-check
description: Screen transport rosters for fatigue risk and produce review-ready mitigation checklists. Use when a user needs decision support for shift changes, early starts, or roster review.
---

# Fatigue Roster Checker

## Use when

- An allocator wants a first-pass fatigue risk screen.
- A roster change needs documented review.
- Compliance needs a list of missing questions and mitigations.

## Do not use when

- The output would be treated as legal advice or guaranteed compliance.
- The full work and break pattern is unavailable but the user wants a definitive answer.

## Workflow

1. Capture the full shift pattern, breaks, and non-driving work.
2. Ask for missing cumulative fatigue inputs.
3. Produce a risk screen and mitigation list.
4. Record why human signoff is still required.

## Guardrails

- Never guarantee compliance.
- Treat this as decision support only.
- Highlight any missing rest or work history.
- Keep health-related details minimal and relevant.

## Output contract

- JSON matching `schemas/fatigue_risk.schema.json`
- Risk summary
- Clarification questions
- Mitigation checklist
