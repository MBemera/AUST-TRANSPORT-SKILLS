# Route Optimisation Last Mile

## What this skill does

Turns route constraints into solver-ready input and then explains the result in operator-friendly language.

## How it works

1. Collects stops, windows, capacities, and depots.
2. Confirms hard constraints.
3. Produces a structured optimisation request.
4. Converts solver results into a run sheet and exceptions list.

## Use it for

- Multi-stop planning
- Delivery sequencing
- Driver run sheets
- Infeasibility summaries

## Required inputs

- Stops
- Time windows
- Vehicle capacities
- Depots
- Service times

## Safety rules

- The model does not replace the solver
- Truck restrictions must be confirmed if they matter
- Use redaction if run sheets are shared outside planning
