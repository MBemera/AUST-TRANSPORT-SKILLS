# NHVR Core Compliance

Last reviewed: 2026-04-01

This file summarises the main NHVR compliance areas that map directly to the transport skills in this repo.

## Scope and jurisdiction

- The Heavy Vehicle National Law currently applies in Queensland, New South Wales, the Australian Capital Territory, Victoria, Tasmania, and South Australia.
- Western Australia and the Northern Territory are outside the HVNL national scheme and require separate checking.
- The NHVR says all states and territories except WA and NT have adopted the HVNL as the single rule book for heavy vehicles.

## Chain of Responsibility

- CoR extends heavy vehicle safety responsibility beyond the driver.
- The NHVR states that everyone who works with heavy vehicles can be accountable for the safety of the vehicle, driver, and load throughout the journey.
- The primary duty is to ensure, so far as is reasonably practicable, the safety of transport activities.
- Parties must manage the risks and hazards arising from their transport activities.
- Businesses must not directly or indirectly cause or encourage drivers or other parties to speed or breach the HVNL.
- The scope of the duty only extends to what the party can influence or control, but shared responsibility still applies.

## Practical controls to build into prompts and workflows

- Identify the relevant CoR parties for every task.
- Require named control owners, not vague role descriptions.
- Record how fatigue, speed, mass, dimensions, load restraint, and vehicle safety risks are being managed.
- Ask what the business can control directly and what depends on another party.
- Require evidence or confirmation before claiming a control exists.

## Fatigue management

- NHVR work and rest requirements apply in addition to the general duty not to drive a fatigue-regulated heavy vehicle while fatigued.
- Drivers and other parties in the supply chain must do what is reasonably practicable to prevent breaches of work and rest limits.
- Standard Hours, Basic Fatigue Management, and Advanced Fatigue Management are separate operating modes with different requirements.
- The NHVR notes that BFM is part of NHVAS and allows more flexible work and rest hours if fatigue risk is properly managed.
- Work diary records are evidence of a driver's work and rest hours and must be completed correctly.

## Practical controls to build into prompts and workflows

- Never promise fatigue compliance from partial roster data.
- Always ask for the full shift pattern, breaks, non-driving work, and recent work history.
- Treat fatigue screening as decision support for a human reviewer.
- Record what is unknown before giving a risk summary.
- Keep work diary and rostering outputs draft-only unless checked against current rules.

## Mass, dimension, access, and permits

- NHVR general mass and dimension requirements are set out under the HVNL and MDL Regulation.
- General Mass Limits are the base limits for heavy vehicles and apply across the network subject to local restrictions.
- Manufacturer ratings such as GVM, GCM, ATM, tyres, wheels, couplings, and axles must not be exceeded.
- Before applying for a permit, NHVR says operators should check notices, permit-based schemes, route conditions, and third-party approvals.
- For OSOM movements, operators should check whether the trip is covered by a notice before applying for a permit.
- NHVR says permit applications for all jurisdictions except WA and NT are processed through NHVR Go.

## Practical controls to build into prompts and workflows

- Ask for exact dimensions, axle spacing, route details, and movement windows.
- Ask whether the trip is already covered by a notice.
- List third-party approvals separately from NHVR permit requirements.
- Never state that a route is approved unless the approval is verified.
- For WA and NT, direct the user to the relevant state or territory authority rather than assuming NHVR coverage.

## Loading and load restraint

- NHVR says loads must be placed and restrained so the vehicle is not unsafe or unstable and the load is not likely to fall or be dislodged.
- The Load Restraint Guide 2025 is best-practice guidance, not a legal document, but it remains a key operational reference.
- NHVR loading guides emphasise using an effective restraint system, understanding blocking, friction, and direct restraint, and verifying that vehicle structures are rated for the load.

## Practical controls to build into prompts and workflows

- Ask what restraint method is being used, not just whether the load is strapped.
- Do not assume a headboard, gate, curtain, or body structure is load-rated.
- When load restraint is unclear, default to escalation and human review.
- Separate confirmed loading facts from assumptions in every output.

## NHVAS and accreditation

- NHVAS is the NHVR accreditation scheme for Mass Management, Maintenance Management, and Fatigue Management.
- NHVR says accreditation recognises operators with appropriate and effective safety management systems.
- NHVR also indicates NHVAS is being progressively replaced by a Heavy Vehicle Accreditation scheme from mid-2026 after HVNL reform implementation.

## Practical controls to build into prompts and workflows

- Treat NHVAS or future accreditation as evidence-supported system status, not a vague safety claim.
- Ask which module applies before using accreditation as part of a response.
- Keep accreditation claims linked to current operator records.
