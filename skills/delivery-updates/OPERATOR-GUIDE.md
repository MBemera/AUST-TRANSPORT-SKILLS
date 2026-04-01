# Operator Guide

## Purpose

Use this skill to create customer-ready shipment updates and ETA messages.

## When to use it

- A customer asks where a load is
- A job is delayed
- Dispatch needs an internal follow-up note

## Before you start

- Set `redaction_mode`
- Gather the latest confirmed job event
- Check whether the ETA is actually known

## What you give the model

- Job ID
- Planned delivery window
- Latest event time and location
- Confirmed delay reason if there is one

## What the skill gives back

- Structured status update
- SMS draft
- Email draft
- Internal note

## Non-negotiable rules

- Never guess an ETA
- Keep outbound messages as drafts until reviewed
- Mask names and identifiers when they are not needed

## Related compliance

- [NHVR core compliance](/Users/brighthome/Desktop/AUST TRANSPORT SKILLS/references/compliance/nhvr-core-compliance.md)
- [Privacy and cross-border disclosure](/Users/brighthome/Desktop/AUST TRANSPORT SKILLS/references/compliance/privacy-cross-border.md)
