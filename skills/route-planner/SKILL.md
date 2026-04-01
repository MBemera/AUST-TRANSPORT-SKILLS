---
name: route-planner
description: Prepare solver-ready route optimisation requests and operator-friendly run plans for Australian transport teams. Use when a user needs multi-stop planning, ETA sequencing, or infeasibility summaries.
---

# Route Optimisation Last Mile

## Use when

- A planner needs a multi-stop run plan.
- Dispatch needs a solver-ready summary of constraints.
- The team needs an exceptions list for infeasible jobs.

## Do not use when

- The model is expected to optimise routes without a solver.
- Truck restrictions are unknown but treated as settled facts.

## Workflow

1. Gather stops, windows, capacities, depots, and service times.
2. Confirm which constraints are hard and which are flexible.
3. Produce a solver-ready request.
4. Convert solver output into a driver-friendly plan.
5. Surface infeasibilities and risk flags clearly.

## Guardrails

- The LLM extracts constraints. The solver produces the route.
- If truck restrictions or time windows are uncertain, say so.
- Do not present an unverified route as final.

## Output contract

- JSON matching `schemas/vrp_request.schema.json`
- JSON matching `schemas/vrp_result.schema.json`
- Driver run sheet
- Exceptions list
