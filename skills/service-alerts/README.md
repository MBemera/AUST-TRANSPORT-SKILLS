# Public Transport Disruption Comms

## What this skill does

Drafts passenger alerts, driver instructions, and internal disruption notes for passenger transport operators.

## How it works

1. Captures the affected service and stops.
2. Confirms the cause and expected duration.
3. Produces short channel-ready messages and a structured alert record.

## Use it for

- Delay notices
- Cancellations
- Detours
- Service recovery updates

## Required inputs

- Service ID
- Affected stops
- Start time
- Cause
- Expected duration

## Safety rules

- Do not overstate certainty
- Confirm service IDs before publishing
- Use `names_only` or `full_sensitive` if internal staff names appear in drafts
