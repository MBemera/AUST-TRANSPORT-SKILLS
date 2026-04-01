---
name: tender-helper
description: Turn transport tenders into traceable compliance matrices and evidence gap lists. Use when a user needs tender requirement extraction, ownership, or response drafting support.
---

# Tender Compliance Matrix

## Use when

- A transport tender or RFT needs structured clause extraction.
- The team needs an evidence gap list and response outline.
- A bid owner wants clear ownership and traceability.

## Do not use when

- The tender document has not been supplied.
- The output would be treated as proof of compliance without review.

## Workflow

1. Read the tender and extract requirement clauses.
2. Flag mandatory language and missing evidence.
3. Build the compliance matrix with owners and statuses.
4. Draft the response outline without inventing evidence.

## Guardrails

- Do not mark a requirement compliant without evidence.
- Keep clause references with every requirement.
- Mark assumptions and unresolved gaps clearly.

## Output contract

- JSON matching `schemas/tender_matrix.schema.json`
- Compliance matrix
- Evidence gap list
- Response outline
