# Operator Guide

## Purpose

Use this skill to convert defect reports into workshop-ready work order drafts.

## When to use it

- Driver defect calls
- Workshop intake
- Dispatch hold decisions

## Before you start

- Set `redaction_mode`
- Gather the vehicle ID and warning signs
- Confirm whether the vehicle is safe to continue

## What you give the model

- Vehicle ID
- Defect description
- Warning lights or alarms
- Odometer if known
- Whether the vehicle can safely move

## What the skill gives back

- Work order draft
- Priority summary
- Required checks
- Ops impact note

## Non-negotiable rules

- The model is not a mechanic
- Safety-critical defects should be escalated immediately
- Do not use the output to overrule workshop judgement

## Related compliance

- [NHVR core compliance](/Users/brighthome/Desktop/AUST TRANSPORT SKILLS/references/compliance/nhvr-core-compliance.md)
