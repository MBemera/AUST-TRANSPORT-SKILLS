# Dispatch ETA Status

## What this skill does

Creates customer-ready ETA and delay updates from dispatch information.

## How it works

1. Collects the latest job facts.
2. Checks whether the ETA is known or still unverified.
3. Builds a structured status output.
4. Drafts customer-safe SMS and email messages.

## Use it for

- On-time updates
- Delay notices
- Failed delivery messages
- Internal escalation notes

## Required inputs

- Job ID
- Planned window
- Latest event time and location
- Delay reason if confirmed

## Safety rules

- Do not invent ETAs
- Keep outbound messages as drafts
- Use `redaction_mode` when names or contact details should be masked
