# Operator Guide

## Purpose

Use this skill to prepare solver-ready route inputs and convert solver outputs into run sheets.

## When to use it

- Multi-stop planning
- Next-day fleet planning
- Infeasibility reviews

## Before you start

- Set `redaction_mode`
- Know which constraints are hard
- Confirm whether truck restrictions matter for the route

## What you give the model

- Stops and time windows
- Depots
- Vehicle capacities
- Service times
- Access restrictions

## What the skill gives back

- Solver-ready request
- Structured result summary
- Driver run sheet
- Exceptions list

## Non-negotiable rules

- The model does not replace the solver
- Unverified routes are not final routes
- Use redaction before sharing run sheets broadly

## Related compliance

- [NHVR core compliance](/Users/brighthome/Desktop/AUST TRANSPORT SKILLS/references/compliance/nhvr-core-compliance.md)
