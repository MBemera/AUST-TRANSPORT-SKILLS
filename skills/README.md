# Skills Catalog

Each folder in this directory is a standalone transport skill that can be used in ChatGPT or Claude.

## Before you start

Read:

- [../USER-GUIDE.md](/Users/brighthome/Desktop/AUST TRANSPORT SKILLS/USER-GUIDE.md)
- [../SECURITY.md](/Users/brighthome/Desktop/AUST TRANSPORT SKILLS/SECURITY.md)
- [./_shared/REDACTION-STANDARD.md](/Users/brighthome/Desktop/AUST TRANSPORT SKILLS/skills/_shared/REDACTION-STANDARD.md)

## How to use any skill

1. Open `PASTE-THIS.md`.
2. Paste the full block into ChatGPT or Claude.
3. Answer the assistant's setup questions.
4. Review the draft output.
5. Confirm any outbound or write action before using it.

Technical files remain available for teams that want them:

- `README.md`
- `OPERATOR-GUIDE.md`
- `prompts/system.md`
- `prompts/intake.md`
- `schemas/`

## Skills

| Skill | What it does | Priority |
|---|---|---|
| `delivery-updates` | Customer-ready shipment updates and ETA drafts | P0 |
| `incident-help` | Incident intake, first-pass severity screening, evidence checklists | P0 |
| `safety-risk-brief` | CoR risk briefs, toolbox talks, control ownership lists | P0 |
| `permit-pack` | Permit prep packs, route summaries, approvals checklists | P0 |
| `tender-helper` | Tender matrices, evidence gaps, response outlines | P0 |
| `route-planner` | Solver-ready route requests and run plans | P1 |
| `fatigue-check` | Fatigue risk screening and mitigation checklists | P1 |
| `defect-report` | Defect triage, work order drafts, do-not-dispatch flags | P1 |
| `service-alerts` | Passenger alerts and internal service disruption notes | P2 |
| `audit-pack` | Audit evidence indexes, gap lists, redaction checks | P2 |
| `weekly-report` | Weekly KPI summaries and action lists | P2 |

## Platform notes

- ChatGPT: paste `prompts/system.md` into a custom GPT or app instruction set.
- Claude: use the skill folder directly, or copy `SKILL.md` into a Claude-compatible skills directory.
- Connected tools: start read-only, then draft-only, then confirmed writes only.
