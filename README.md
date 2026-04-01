# Australian Transport Skills

Simple prompt packs for Australian transport businesses to use in ChatGPT and Claude.

## How to use

1. Download one skill folder from `skills/`.
2. Open `PASTE-THIS.md`.
3. Copy the block.
4. Paste it into ChatGPT or Claude.
5. Answer the questions.
6. Review the draft before you use it.

## Start with these folders

- `delivery-updates`
- `incident-help`
- `safety-risk-brief`
- `permit-pack`
- `tender-helper`
- `route-planner`
- `fatigue-check`
- `defect-report`
- `service-alerts`
- `audit-pack`
- `weekly-report`

## Safety defaults

- `model_temperature: 0.1`
- `redaction_mode: names_only`
- `answer_validation_mode: tool_required_when_available`
- `external_action_mode: draft_only`

## Important rules

- Do not guess facts.
- If a current fact cannot be verified, treat it as unverified.
- Keep actions as drafts until a person approves them.
- Redact names and sensitive details when they are not needed.

## Guides

- [EASY-SETUP.md](EASY-SETUP.md)
- [USER-GUIDE.md](USER-GUIDE.md)
- [skills/README.md](skills/README.md)
- [SECURITY.md](SECURITY.md)
