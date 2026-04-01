# Building a GitHub skills repository for Australian transport businesses using ChatGPT and Claude

## Executive summary

Australian freight and passenger transport operators sit at the intersection of a growing freight task, safety risk, complex compliance obligations, and tight operational margins. Australia’s freight volumes are forecast to grow materially between 2020 and 2050, and government freight strategy work explicitly flags complexity, resilience, mapping and data as priorities for the sector. citeturn23view1 Transport safety risk is non-trivial: national statistics show fatalities and serious harm associated with heavy vehicles remain significant, with heavy-truck-involved crashes representing a sizeable share of road deaths in recent reporting. citeturn24view2

A practical “downloadable skills” repository can convert recurring transport workflows into reusable assets that work across two main user modes:

1) No-code and low-code adoption using prompt templates and examples in ChatGPT and Claude (suitable for SMEs starting from spreadsheets and email). citeturn32view0turn15view1  
2) Connected adoption using tool integrations (MCP servers, webhooks, APIs) where the model can fetch authoritative data and take controlled actions. citeturn14view0turn17view0turn33search0

The core recommendation is to structure each “skill” as a folder with a `SKILL.md` manifest (YAML frontmatter plus instructions), optional `scripts/`, `references/`, and `assets/`, and platform adapters for ChatGPT and Claude. This follows the same progressive disclosure pattern described in OpenAI’s skills guidance and matches Claude’s documented Agent Skills structure (YAML frontmatter, `SKILL.md`, and load-on-trigger behaviour). citeturn13view0turn12view0

Across Australian transport, the highest-demand, highest-ROI first wave tends to cluster into:

- Dispatch and customer comms with ETA and exceptions (integrated to TMS or a “single source of truth” sheet).  
- Incident reporting, WHS classification, and evidence packs (aligned to regulator notification requirements). citeturn1search1  
- Compliance workflows that support Chain of Responsibility duties, fatigue management disciplines, and Safety Management System evidence expectations where applicable. citeturn22view0turn26view0  
- Tendering and regulatory submissions (drafting, compliance matrices, version control, evidence traceability). citeturn3search0  
- Route and roster optimisation, where the LLM acts as a “constraint and intent layer” feeding deterministic solvers (OR-Tools, Google Route Optimisation, truck-routing APIs). citeturn5search0turn5search1turn5search2

A scoring model (Impact, Ease, Data/Privacy Risk) supports sequencing. Most transport businesses can ship a credible P0 skill set within 6 to 10 weeks, then harden, integrate and expand into optimisation, richer toolchains and public transport GTFS operations through weeks 12 to 24. citeturn23view1turn3search2

---

## Sector context and design constraints

Australia’s domestic freight task is large and data-rich. National infrastructure statistics show the domestic freight task in the hundreds of billions of tonne-kilometres, with road and rail dominating. citeturn24view0 Government freight policy highlights growth, “complex challenges,” and the need for resilient, multimodal supply chains, supported by benchmarking, mapping, and data management. citeturn23view1 This combination is a strong fit for LLM automation because the industry produces high volumes of semi-structured text artifacts (run sheets, emails, PODs, incident notes, permits, compliance evidence) that can be standardised, summarised, and turned into structured outputs.

Regulatory and safety pressures are also persistent. Heavy vehicle national regulation commenced in participating jurisdictions in 2014 and includes fatigue management and accreditation elements among other operational requirements, while Western Australia and the Northern Territory are not participating in the national reform in the same way. citeturn23view0turn10search0 Chain of Responsibility requirements explicitly extend obligations beyond drivers across the supply chain, including work-hours laws and loading requirements. citeturn22view0

The repository should be designed for realistic constraints in Australian transport SMEs and mid-market operators:

- Heterogeneous systems: spreadsheets and email coexist with TMS, telematics, and ERPs.
- High consequence errors: incorrect advice or incorrect actions can create safety, compliance, financial, and reputational risk (especially around fatigue, permits, and safety incidents). citeturn23view0turn1search1  
- Privacy and cross-border exposure risk: Australian Privacy Principles include specific expectations for cross-border disclosure and accountability where personal information is disclosed to overseas recipients. citeturn1search0turn1search24
- Platform retention and third-party tool risk: OpenAI documents that API data is not used for training by default, but does retain abuse monitoring logs up to 30 days by default, and notes that data sent to MCP servers is subject to the MCP server’s retention policies. citeturn16view0turn33search10 Claude’s Agent Skills documentation also indicates retention and eligibility constraints (for example, Agent Skills is not eligible for Zero Data Retention under their documented rules). citeturn12view0

### Implication for the repo design

The repo should make “authoritative data first” the default: skills should call tools (or retrieve from the company’s curated knowledge base) before making claims about schedules, compliance status, ETAs, or regulatory requirements. Where connected tools are unavailable, the prompt templates must force explicit assumptions, require user confirmation, and generate drafts with checklists rather than final “answers.”

---

## In-demand LLM use cases and detailed skill specifications

### What “in-demand” means in Australian transport

Demand is shaped by where work concentrates: dispatch communications, schedules, compliance evidence, safety and incident handling, and customer interactions. Government sources reflect growth and complexity in freight task and supply chains, and national road safety reporting underscores the importance of heavy-vehicle safety outcomes. citeturn23view1turn24view2 These conditions create repeated, high-volume “knowledge work” inside transport operators that LLMs can accelerate when paired with structured templates and controlled tool access.

### Skill comparison table

Scoring uses 1 to 5 (higher is more). Privacy risk includes both personal information and commercially sensitive data exposure risk. Priorities reflect a typical “start with low integration, high value” path.

| Skill ID | Primary domains | Typical persona | Impact | Ease | Data/privacy risk | Recommended priority |
|---|---|---|---:|---:|---:|---|
| dispatch-eta-status | logistics, customer service, scheduling | dispatcher, customer service | 5 | 4 | 3 | P0 |
| incident-reporting-triage | safety, incident reporting | depot manager, WHS lead | 5 | 4 | 4 | P0 |
| cor-sms-risk-brief | compliance, safety, CoR | compliance manager, ops manager | 5 | 3 | 3 | P0 |
| permit-precheck-pack | regulatory submissions, access | compliance admin, allocator | 4 | 3 | 3 | P0 |
| tender-compliance-matrix | tendering, commercial | BDM, ops manager | 4 | 4 | 3 | P0 |
| route-optimisation-last-mile | last-mile, route optimisation | fleet planner | 4 | 2 | 3 | P1 |
| fatigue-roster-checker | fatigue, scheduling | allocator, compliance | 5 | 2 | 4 | P1 |
| maintenance-defect-triage | fleet management, safety | workshop manager | 4 | 3 | 3 | P1 |
| public-transport-disruption-comms | public transport, customer service | control room, comms | 3 | 3 | 2 | P2 |
| regulatory-evidence-pack | audits, accreditation | compliance, safety | 4 | 2 | 4 | P2 |
| ops-kpi-analyst | fleet management, performance | ops manager | 3 | 3 | 3 | P2 |

The tool and integration work for each skill can be staged so the same skill folder supports prompt-only usage first, then an MCP or Actions adapter later. citeturn14view0turn15view1turn33search4

### Integration matrix

This matrix highlights which common integration patterns each skill can use.

| Integration pattern | Notes | Skills (typical) |
|---|---|---|
| Spreadsheet as source of truth | Low barrier, fast to adopt. Append and read patterns are well supported by Sheets APIs. citeturn4search0turn4search8 | dispatch-eta-status, ops-kpi-analyst |
| Calendar scheduling | Good for rostering and appointment style scheduling. citeturn4search1turn4search14 | fatigue-roster-checker, dispatch-eta-status |
| SMS sending | Mature API patterns for outbound SMS. citeturn4search3 | dispatch-eta-status, public-transport-disruption-comms |
| Mapping and routing | Use deterministic APIs or solvers, let LLM structure constraints and interpret outputs. citeturn2search3turn5search0turn5search1turn5search2 | route-optimisation-last-mile, permit-precheck-pack |
| Email drafting and sending | Use existing mail systems. (Implementation detail varies by provider.) | dispatch-eta-status, tender-compliance-matrix |
| RPA or webhook automation | Bridge legacy portals and internal systems via human-in-loop. | permit-precheck-pack, regulatory-evidence-pack |
| Document pack generation | For evidence and tender packs. Claude Projects and Skills support document-oriented workflows, including RAG in Projects. citeturn32view0turn12view0 | regulatory-evidence-pack, tender-compliance-matrix |

### Detailed skill specifications

Each skill below is written as a “repo-ready contract”: what it does, what it consumes, what it produces, how it fails, and how you test it.

#### Skill: dispatch-eta-status (P0)

| Field | Specification |
|---|---|
| Purpose | Produce consistent, customer-ready shipment status updates, ETAs and exception communications, aligned to company tone and escalation rules. |
| User persona | Dispatcher, allocator, customer service rep, operations supervisor. |
| Inputs | Shipment identifiers; pickup/drop addresses; planned schedule; current GPS/scan events; customer contact; company comms policy. |
| Outputs | A structured “status update” object (ETA, confidence, exception reason, next action); plus message variants (SMS, email, portal note). |
| Required LLM capabilities | Extraction from messy notes; summarisation; conditional logic for exception workflows; tone control; structured outputs generation. citeturn7search1turn33search3 |
| Feasible tool integrations | Spreadsheet-backed jobs board; mapping ETA (route matrix); SMS API; calendar booking for redelivery. citeturn4search0turn2search3turn4search3turn4search1 |
| Prompt templates (repo artefacts) | `prompts/system.md` (role + guardrails), `prompts/message_sms.md`, `prompts/message_email.md`, `prompts/escalation.md`, `schemas/status_update.schema.json`. |
| Example conversation | User: “Customer says load 78421 is late, what’s the latest and what do I tell them?” Assistant: “I can draft the customer message. First, confirm: last scan time/location, planned delivery window, and any known delay reason.” User: “Last scan 09:12 at Derrimut, tyre issue, expecting 2 hours delay.” Assistant: “Draft: SMS and email, includes revised ETA, apology, and escalation option. Also logs internal note with next check time in 45 mins.” |
| Success metrics | Reduction in average handling time per enquiry; fewer message rewrites; higher CSAT; fewer missed escalations; improved on-time communication rate. |
| Failure modes | Hallucinated ETAs; overconfident tone; missing escalation triggers; sending sensitive info to wrong recipient. |
| Testing criteria | Golden-set scenarios: on-time, minor delay, major delay, failed delivery, return-to-depot. Verify: outputs match schema; ETA confidence reflects input completeness; escalation rules trigger when thresholds met; no customer PII leaked into internal notes or vice versa. |

Implementation note: for routing/ETA, keep the LLM as a controller and format layer while the ETA itself comes from routing tools (Compute Route Matrix) or fleet systems, to keep ETAs deterministic. citeturn2search3turn2search19

#### Skill: incident-reporting-triage (P0)

| Field | Specification |
|---|---|
| Purpose | Convert raw incident narratives (vehicle damage, near miss, injury, fatigue related concerns) into consistent incident reports and triage severity, including notifiable incident screening and evidence checklists. |
| User persona | Depot manager, safety officer, dispatcher, supervisor on shift. |
| Inputs | Narrative description; who/what/when/where; photos; witness notes; vehicle details; immediate actions taken; local WHS regulator context. |
| Outputs | Incident report (structured); “is this potentially notifiable” assessment with reasoning and required next steps; evidence checklist; stakeholder notification draft. |
| Required LLM capabilities | Information extraction; classification; producing structured forms; “ask missing questions” behaviour. |
| Feasible tool integrations | Form submission to internal WHS platform; email/SMS escalation; file uploads to evidence store; task creation in tracker. |
| Prompt templates (repo artefacts) | `prompts/intake_questions.md`, `prompts/notifiable_screen.md`, `schemas/incident_report.schema.json`, `examples/incident_chat.md`. |
| Example conversation | User: “Driver slipped stepping down and hurt shoulder, no ambulance. What do I need to do?” Assistant: “I’ll capture details and screen for notifiable criteria. What’s the date/time, location, injury diagnosis (if known), and whether hospital admission occurred?” User: “GP visit only, no admission.” Assistant: “Draft incident report, recommend checking jurisdiction regulator notification thresholds, produce actions: preserve site, record statements, schedule follow-up, update hazard register.” |
| Success metrics | Faster incident documentation; more complete reports; fewer missing critical fields during audits; reduced rework by safety team. |
| Failure modes | Incorrect legal classification; missing critical risk controls; inconsistent terminology; privacy leakage of medical details. |
| Testing criteria | Scenario tests aligned to regulator guidance categories and edge cases. Confirm the skill always: (a) asks clarifying questions before declaring notifiable status; (b) labels outputs as a screening aid; (c) provides jurisdiction check prompts. |

Safe Work Australia explicitly emphasises incident notification obligations and notes changes to model WHS incident notification requirements that apply once adopted in local laws, so the repository should include per-jurisdiction “check the regulator” workflows rather than hardcoding a single standard. citeturn1search1turn1search5

#### Skill: cor-sms-risk-brief (P0)

| Field | Specification |
|---|---|
| Purpose | Produce Chain of Responsibility aligned risk briefs, toolbox talk agendas, and Safety Management System evidence artefacts (hazard register entries, corrective action logs) in a consistent format. |
| User persona | Compliance manager, ops manager, scheduler, site supervisor. |
| Inputs | Transport task details; parties and roles; loading plan; schedule pressures; subcontractor scope; existing risk controls; recent incidents and near misses. |
| Outputs | Risk brief for the task; “reasonable steps” checklist; corrective actions; artefact pack for internal SMS evidence. |
| Required LLM capabilities | Structured reasoning; mapping roles to controls; generating checklists; summarisation into auditable records. |
| Feasible tool integrations | Risk register in spreadsheet; document generation; onboarding pack generation; policy retrieval from internal knowledge base. |
| Prompt templates (repo artefacts) | `prompts/cor_reasonable_steps.md`, `prompts/toolbox_talk.md`, `schemas/risk_brief.schema.json`. |
| Example conversation | User: “We’re onboarding a new subcontractor for metro pallet work. I need a CoR briefing and checks.” Assistant: “I’ll generate a subcontractor CoR briefing and the evidence checklist. Confirm: vehicle types, shift windows, who controls loading/unloading, and what data you receive from the subcontractor.” |
| Success metrics | Fewer audit non-conformances; better visibility of risk controls; shorter time to produce onboarding documentation. |
| Failure modes | Generic checklists with no linkage to actual controls; missing subcontractor coordination; ambiguous ownership of controls. |
| Testing criteria | Test cases for consignor/packer/loader/receiver scenarios; verify outputs include role mapping, control ownership, and evidence expectations. |

A state government summary of Chain of Responsibility makes clear it sits under HVNL and extends duties across the supply chain, including work-hours and loading related elements, which justifies prioritising a CoR and SMS documentation skill early. citeturn22view0 The NTC draft SMS Standard (public consultation) describes evidence oriented assessment and specific expectations like incident management documentation, risk controls, fitness to drive considerations, and competency evidence, which can be turned into structured output schemas and checklists. citeturn26view0turn26view1

#### Skill: permit-precheck-pack (P0)

| Field | Specification |
|---|---|
| Purpose | Prepare an “access and permit application pack” by collecting required vehicle, route, and road manager consent information, and generating a consistent submission-ready draft. |
| User persona | Allocator, compliance admin, operations manager. |
| Inputs | Vehicle configuration; mass/dimensions; proposed route; time windows; supporting documents; known constraints (bridges, curfews). |
| Outputs | Permit application data pack; route summary; checklist of third-party approvals needed (rail crossings, overhead). |
| Required LLM capabilities | Extraction and normalisation; generating form-ready structured fields; asking for missing values. |
| Feasible tool integrations | Mapping APIs; route planner export; document store; email templates to road managers. citeturn2search3turn5search2 |
| Prompt templates (repo artefacts) | `prompts/permit_intake.md`, `schemas/permit_pack.schema.json`, `examples/permit_case.md`. |
| Example conversation | User: “Need an OSOM move in Vic next week, can you prep what we need?” Assistant: “I’ll generate a Vic permit pack. I need start and finish addresses, dimensions, axle spacings, and any preferred route. I’ll also list likely third party approvals to chase.” |
| Success metrics | Faster permit prep; fewer incomplete applications; fewer back-and-forth clarifications; reduced missed approvals. |
| Failure modes | Wrong route constraints; missing dimensions; inconsistent values across forms; overreliance on LLM for road access decisions. |
| Testing criteria | Regression suite with common vehicle classes and OSOM edge cases; schema validation; manual reviewer checklist completion rate. |

A Victorian government bulletin on heavy vehicle access permits documents the importance of including precise pickup and delivery addresses, the need for road manager consents in some contexts, and the role of checklists and complete submissions for turnaround times. citeturn31view1turn31view2

#### Skill: tender-compliance-matrix (P0)

| Field | Specification |
|---|---|
| Purpose | Turn tender documents (RFT/RFQ) into a compliance matrix, draft response outlines, and evidence request lists, with strict traceability from each requirement to the response and supporting artefact. |
| User persona | Business development manager, ops manager, compliance lead. |
| Inputs | Tender PDF/Word; supplier capability statements; insurance certificates; policies; fleet and coverage info; past performance references. |
| Outputs | Compliance matrix; response outline; “evidence gaps” checklist; draft response language per section. |
| Required LLM capabilities | Document parsing; requirements extraction; structured outputs; long-context summarisation. |
| Feasible tool integrations | Document store retrieval; spreadsheet for matrix; version control and change tracking; optional redaction tool. |
| Prompt templates (repo artefacts) | `prompts/requirements_extraction.md`, `prompts/compliance_matrix.md`, `schemas/tender_matrix.schema.json`. |
| Example conversation | User: “Can you produce a compliance matrix for this RFT and tell me what evidence we’re missing?” Assistant: “Yes. Upload the RFT and any existing capability pack. I’ll produce a matrix with requirement IDs, response status, owner, and required evidence.” |
| Success metrics | Faster tender turnaround; higher completeness; fewer missed mandatory requirements; clearer ownership of evidence tasks. |
| Failure modes | Missing subtle mandatory requirements; hallucinating compliance; losing traceability to tender clauses. |
| Testing criteria | Clause coverage tests: ensure every “must/shall/mandatory” requirement appears; spot checks for clause referencing; require tool-based citation links to tender sections. |

Commonwealth procurement policy emphasises value for money and transparent procurement, and a compliance-matrix approach supports alignment with formal procurement expectations even when the tender issuer is not a Commonwealth entity. citeturn3search0

#### Skill: route-optimisation-last-mile (P1)

| Field | Specification |
|---|---|
| Purpose | Produce optimised multi-stop run plans (sequence + ETAs) and driver-friendly manifests, using deterministic solvers and routing APIs, with the LLM focused on constraint extraction and explanation. |
| User persona | Fleet planner, last-mile coordinator, dispatcher. |
| Inputs | Stops + time windows; vehicle capacities; driver start/end depots; service times; constraints (curfews, restricted access); live orders. |
| Outputs | Optimised run plan; stop sequence; driver run sheet; exceptions list (infeasible shipments, risk flags). |
| Required LLM capabilities | Constraint extraction; translating user constraints into solver inputs; summarising solver outputs into operational language. |
| Feasible tool integrations | OR-Tools VRP; Google Route Optimisation; mapping for travel times; truck routing provider where vehicle parameters matter. citeturn5search1turn5search0turn5search2 |
| Prompt templates (repo artefacts) | `prompts/constraint_intake.md`, `schemas/vrp_request.schema.json`, `schemas/vrp_result.schema.json`. |
| Example conversation | User: “Optimise tomorrow’s 38 drops, 2 trucks, both have capacity 12 pallets, deliveries 9-5 with two 10am strict time windows.” Assistant: “I’ll format this into a VRP. Confirm depots, average service time per stop, and whether time windows are hard constraints.” |
| Success metrics | Reduced kilometres and drive time; improved on-time delivery within time windows; fewer planner hours spent on manual sequencing. |
| Failure modes | LLM mis-encodes constraints; solver infeasibility not surfaced; route ignores truck restrictions if using a non-truck router. |
| Testing criteria | Solver validation tests; infeasibility cases; compare baseline vs optimised KPIs; ensure all hard time windows respected. |

This skill should explicitly separate roles: the LLM extracts and validates constraints, while route plans come from solvers like OR-Tools VRP or Google Route Optimisation. citeturn5search1turn5search0 If trucking restrictions (dimensions, hazmat, weight) materially affect feasibility, use a truck routing mode from a provider that accounts for truck parameters, and surface coverage limitations clearly. citeturn5search2turn5search14

#### Skill: fatigue-roster-checker (P1)

| Field | Specification |
|---|---|
| Purpose | Screen rosters and proposed changes for fatigue management risk, identify likely breach risk points, and produce a “queries and mitigations” checklist for a human compliance reviewer. |
| User persona | Allocator, scheduler, compliance/safety manager. |
| Inputs | Proposed roster; shift start/end; breaks; task types; fatigue-critical notes (night work, long-distance). |
| Outputs | Risks list; clarification questions; mitigation proposals; audit log of roster change rationale. |
| Required LLM capabilities | Pattern detection; structured reporting; explaining risk tradeoffs; refusing to “guarantee compliance” without data. |
| Feasible tool integrations | Calendar APIs for rostering; spreadsheet schedules; HR system; alerting via chat/SMS when thresholds hit. citeturn4search1turn4search0turn4search3 |
| Prompt templates (repo artefacts) | `prompts/fatigue_screen.md`, `schemas/fatigue_risk.schema.json`. |
| Example conversation | User: “Can I move driver A to start at 01:00 tomorrow after finishing at 18:30 today?” Assistant: “I can screen the schedule but need the full break pattern and any additional work time. I’ll produce a risk summary and questions for compliance signoff.” |
| Success metrics | Fewer fatigue-related scheduling errors; improved documentation of decisions; faster compliance review throughput. |
| Failure modes | False assurance; missing cumulative fatigue factors; ignoring non-driving work time; privacy issues with health data. |
| Testing criteria | Test with synthetic rosters covering night shifts, split breaks, change requests, and edge cases; verify the skill always requests missing required context before concluding. |

This skill should be packaged as decision support, not legal advice. Its strongest form is “identify risk and generate the evidence trail,” consistent with SMS evidence expectations and auditable decision making described in SMS standards. citeturn26view0turn26view1

#### Skill: maintenance-defect-triage (P1)

| Field | Specification |
|---|---|
| Purpose | Convert driver defect reports and workshop notes into standardised maintenance triage tickets, prioritise safety-critical defects, and generate parts and labour estimates prompts for the workshop team. |
| User persona | Workshop manager, fleet manager, operations supervisor. |
| Inputs | Defect descriptions; photos; vehicle ID; odometer; prior defects; service schedule. |
| Outputs | Structured work order draft; priority category; “do not dispatch” flags; parts checklist; customer impact note. |
| Required LLM capabilities | Classification; summarisation; extraction; structured output; image interpretation where photos exist. |
| Feasible tool integrations | CMMS or maintenance system API; spreadsheet log; email notifications; inventory system. |
| Prompt templates (repo artefacts) | `prompts/defect_intake.md`, `schemas/work_order.schema.json`. |
| Example conversation | User: “Driver reports ‘air leak near rear axle, losing pressure slowly’.” Assistant: “I’ll draft a work order. Confirm vehicle ID, whether warning lights occurred, and whether it’s safe to continue to depot.” |
| Success metrics | Faster defect processing; better standardisation; fewer missed safety-critical defects; better audit trail. |
| Failure modes | Misclassification of severity; over-reliance on LLM for mechanical diagnostics; incomplete work orders. |
| Testing criteria | Defect scenario suite with known severity labels; check correct “stop” flagging; ensure the skill never gives unsafe mechanical advice beyond escalation. |

#### Skill: public-transport-disruption-comms (P2)

| Field | Specification |
|---|---|
| Purpose | For bus and on-demand transit operators, draft disruption messages and internal run adjustments based on schedule data, respecting passenger comms standards. |
| User persona | Control room operator, network operations, customer comms. |
| Inputs | Service IDs; affected stops; timeframe; cause; alternate services; GTFS schedule and (optionally) GTFS Realtime feed. |
| Outputs | Passenger facing alerts; driver instructions; internal log; update payloads for customer channels. |
| Required LLM capabilities | Summarisation; templated messaging; multilingual support where needed; structured outputs for channel systems. |
| Feasible tool integrations | GTFS feed parsing; SMS/email; website status page via webhook. citeturn3search2turn4search3 |
| Prompt templates (repo artefacts) | `prompts/disruption_alert.md`, `schemas/service_alert.schema.json`. |
| Example conversation | User: “Route 246 delayed 25 mins due congestion. I need a passenger message.” Assistant: “Confirm start time, affected stops, and expected duration. I’ll draft alert for SMS and web, plus internal driver instruction.” |
| Success metrics | Faster, consistent disruptions messaging; fewer passenger complaints; improved accuracy of information published. |
| Failure modes | Overstating certainty; mismatched service IDs; confusing instructions to drivers or passengers. |
| Testing criteria | Ensure alert templates meet length constraints; validate output maps to GTFS route/stop identifiers. |

GTFS is a widely used standard for representing schedules (and GTFS Realtime for updates), which supports an open, portable approach for public transport skills. citeturn3search2turn3search14

#### Skill: regulatory-evidence-pack (P2)

| Field | Specification |
|---|---|
| Purpose | Build an evidence pack for audits, accreditation renewals, customer compliance reviews, or internal governance by assembling artefacts, cross-referencing requirements, and generating a pack index. |
| User persona | Compliance manager, quality manager, safety manager. |
| Inputs | Requirement list; policies and SOPs; training records; incident logs; corrective actions; subcontractor records. |
| Outputs | Pack index; gap list; document naming conventions; draft cover letter; redaction checklist. |
| Required LLM capabilities | Information retrieval from a curated knowledge base; summarisation; producing traceability links; redaction guidance. |
| Feasible tool integrations | File search over internal document store; PDF generation; checklist tasks creation. |
| Prompt templates (repo artefacts) | `prompts/evidence_pack.md`, `schemas/evidence_pack.schema.json`. |
| Example conversation | User: “We’ve got a customer audit next month. Build the evidence pack checklist and index.” Assistant: “I’ll generate the required artefacts list, then map each to the documents you already have and identify gaps. Upload or connect your policy folder and training register.” |
| Success metrics | Reduced audit prep time; fewer missing documents; clearer mapping of evidence to requirements. |
| Failure modes | Missing artefacts; including outdated policies; accidental inclusion of sensitive personal info. |
| Testing criteria | “Document freshness” checks; enforce explicit confirmation before including any sensitive categories; verify every evidence item has an owner and a source document. |

#### Skill: ops-kpi-analyst (P2)

| Field | Specification |
|---|---|
| Purpose | Turn weekly operational data into a consistent narrative performance report and highlight exceptions (late deliveries, dwell time, empty kilometres, returns), with recommended actions. |
| User persona | Operations manager, GM, fleet manager. |
| Inputs | Weekly KPIs; run counts; delays; incident counts; customer complaints; fuel usage; utilisation metrics. |
| Outputs | Weekly ops report; top drivers and root causes; recommended actions; data-quality issues list. |
| Required LLM capabilities | Trend summarisation; root cause prompts; structured outputs; clear attribution of assumptions. |
| Feasible tool integrations | Spreadsheet ingest; dashboard generation; task creation for action owners. citeturn4search0 |
| Prompt templates (repo artefacts) | `prompts/ops_weekly_report.md`, `schemas/ops_report.schema.json`. |
| Example conversation | User: “Summarise the week and tell me what to fix first.” Assistant: “I’ll produce a weekly report. Confirm whether we treat ‘late’ as 15+ mins past window, and whether we want split by customer or route.” |
| Success metrics | Reduced manual reporting time; better visibility of actionable issues; improved KPI movement over time. |
| Failure modes | Misinterpreting KPI definitions; causality claims unsupported by data; hiding data quality issues. |
| Testing criteria | KPI definition unit tests; scenario tests where data is missing or inconsistent; enforce “data issues” section is always present. |

---

## Prioritisation, data/privacy risk, and testing strategy

### Prioritisation method

A transport-oriented skill roadmap should treat safety and compliance as “high impact” even when they do not directly reduce kilometres. National road trauma summaries show heavy vehicle crashes have material human cost, supporting a priority order that includes safety and incident workflows early. citeturn24view2 Government freight policy emphasises resilience, data, and operational complexity, which supports prioritising operational communication, evidence quality, and automation that reduces organisational friction. citeturn23view1

The recommended scoring aligns to:

- Impact: safety risk reduction, compliance risk reduction, cost/time reduction, customer experience.  
- Ease: ability to deploy with “spreadsheet-first” integrations and prompt-only mode before deeper APIs.  
- Data/privacy risk: likelihood of personal information, health info, or commercially sensitive data being exposed to a model or to third-party tools, including cross-border disclosures. citeturn1search0

### Data and privacy posture by default

The repo should ship with controls aligned to Australian privacy expectations and platform realities:

- Data minimisation templates: prompts that explicitly ask users to remove unnecessary identifiers (names, phone numbers) unless required for operational action.  
- Cross-border caution: OAIC guidance on APP 8 explains accountability expectations for overseas disclosures, which is relevant when using offshore hosted AI services or third-party MCP servers. citeturn1search0turn1search20  
- Training and retention awareness: OpenAI’s API data controls clarify API data is not used for training by default (unless opted in) and describes retention of abuse monitoring logs. citeturn16view0  
- Third-party tool risk: OpenAI notes MCP servers are third-party services and data sent to them is subject to their retention policies. citeturn16view0turn33search10  
- Claude Skills retention constraint: Claude Agent Skills documentation flags eligibility and retention constraints for Skills. citeturn12view0

### Failure modes and how the repository mitigates them

The repo should standardise mitigation patterns:

- Hallucination of operational facts: mitigated by tool-first patterns and “unknown if not in data” requirements, plus structured outputs. citeturn7search1turn33search3  
- Prompt injection via retrieved documents or external tools: mitigated by “separation of instructions and data,” explicit tool whitelisting, and requiring confirmation for write actions in ChatGPT Apps. citeturn14view0turn14view2  
- Overconfident compliance answers: mitigated by forcing the skill to ask clarifying questions and produce checklists rather than definitive legal conclusions, backed by jurisdiction-specific “check regulator” steps. citeturn1search1turn22view0  
- Unsafe write actions: mitigated by human-in-loop confirmation, idempotency, and strict tool schemas. OpenAI developer mode guidance explicitly flags elevated risk for full MCP tool access, including write actions. citeturn14view0

### Testing criteria and CI philosophy

Testing should be part of the repo’s contract, not an afterthought:

- Schema validation: every skill output must validate against JSON Schema or YAML constraints. citeturn7search1turn33search3  
- Scenario regression suite: synthetic but realistic fixtures for each skill, including “bad data” cases.  
- Tool contract tests: stub MCP server endpoints and verify tool calls are safe, idempotent, and produce expected structured results, because ChatGPT apps may retry tool calls. citeturn17view0  
- Evaluation harness: adopt an LLM evaluation framework so prompts do not drift. OpenAI’s Evals framework is explicitly designed for evaluating LLM systems and custom evals. citeturn7search0  
- Policy gates: for high-risk skills (fatigue, incidents, permits), require “human signoff required” outputs and include explicit checklists.

---

## Recommended GitHub repository structure and file templates

### Repo structure goals

The repository should:

- Be usable by transport businesses with minimal engineering, via prompt templates and examples.
- Enable a clean upgrade path to connected tools (MCP server and optional Actions).
- Support both OpenAI-style “repo-local skills” and Claude-style skill packaging using `SKILL.md` and YAML frontmatter, with progressive disclosure. citeturn13view0turn12view0  
- Treat platform adapters as build artefacts generated from a canonical skill definition.

### Proposed structure

```mermaid
flowchart TB
  A[repo root] --> B[README.md]
  A --> C[LICENSE]
  A --> D[CONTRIBUTING.md]
  A --> E[SECURITY.md]
  A --> F[skills/]
  A --> G[mcp-server/]
  A --> H[tests/]
  A --> I[.github/workflows/]

  F --> F1[dispatch-eta-status/]
  F --> F2[incident-reporting-triage/]
  F --> F3[cor-sms-risk-brief/]
  F --> F4[permit-precheck-pack/]
  F --> F5[tender-compliance-matrix/]

  F1 --> S1[SKILL.md]
  F1 --> P1[prompts/]
  F1 --> X1[examples/]
  F1 --> M1[manifests/]
  F1 --> R1[references/]
  F1 --> SC1[scripts/]

  G --> G1[src/]
  G --> G2[pyproject.toml]
  G --> G3[deploy/]
  H --> H1[fixtures/]
  H --> H2[evals/]
```

### Skill folder template

Claude’s Agent Skills documentation requires every skill to include a `SKILL.md` with YAML frontmatter containing at least `name` and `description`, and places constraints on those fields (for example, lowercase, hyphens, length limits, and reserved word restrictions). citeturn12view0

Recommended minimal `SKILL.md` template:

```md
---
name: dispatch-eta-status
description: Draft customer-ready ETA and shipment status updates, and produce structured status objects. Use when a user asks for ETAs, late delivery updates, POD status, or exception communications.
---

# Dispatch ETA and Status Updates

## Instructions
You are an operations assistant for an Australian transport business.
Your job is to convert internal job data into:
1) a structured status object, and
2) customer-ready messages with the approved tone.

Rules:
- Do not invent ETAs. If ETA is not provided by tools or inputs, ask for missing data or return "unknown".
- If a write action is requested (SMS, email), produce a draft and request confirmation.

## Inputs expected
- job_id
- last_known_event (time, location, note)
- planned_delivery_window
- customer_contact_pref (sms/email)

## Outputs required
- status_update JSON matching schemas/status_update.schema.json
- message variants: SMS and email
```

### Cross-platform “skill manifest” approach

Even though both ecosystems can operate from `SKILL.md`, the repo becomes easier to maintain if you include a canonical `skill.yaml` that can generate platform-specific manifests and schemas.

Example `skills/dispatch-eta-status/manifests/skill.yaml`:

```yaml
id: dispatch-eta-status
version: 0.1.0
owner: ops
domains:
  - logistics
  - customer-service
personas:
  - dispatcher
  - customer-service
data_sensitivity: medium
requires_tools:
  - job_store.read
  - routing.eta
  - notify.sms_draft
outputs:
  - status_update_json
  - sms_draft
  - email_draft
success_metrics:
  - first_response_time_seconds
  - eta_accuracy_minutes
  - escalation_miss_rate
tests:
  - fixtures/status_on_time.json
  - fixtures/status_late_with_reason.json
  - fixtures/status_unknown_eta.json
```

### CI and testing approach

GitHub’s documentation specifies workflow files live in `.github/workflows` and use `.yml` or `.yaml`. citeturn11search2 A CI pipeline for this repo should include:

- Lint and validate: Markdown lint, YAML lint, JSON Schema validation.
- Prompt regression: run a deterministic evaluation harness (like OpenAI Evals) against fixtures. citeturn7search0  
- Tool contract tests: mock MCP tools and validate idempotency and safe defaults.

Skeleton workflow file (conceptual):

```yaml
name: ci
on:
  pull_request:
  push:
    branches: [ main ]
jobs:
  validate:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - name: Lint YAML and validate schemas
        run: |
          python -m pip install -r requirements-dev.txt
          python scripts/validate_skill_manifests.py
          python scripts/validate_json_schemas.py
  evals:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - name: Run prompt evals
        env:
          OPENAI_API_KEY: ${{ secrets.OPENAI_API_KEY }}
        run: |
          python -m pip install -r requirements-evals.txt
          python tests/evals/run_evals.py
```

---

## Deployment instructions for ChatGPT and Claude

### ChatGPT deployment options

ChatGPT supports two main integration surfaces relevant here: Actions (OpenAPI described API calls inside a custom GPT) and Apps (MCP-based connectors). The OpenAI help documentation states a GPT can use either Apps or Actions, but not both at the same time, so each skill should document which mode it assumes. citeturn15view1

#### Prompt-only (no-code) usage

- Create a custom GPT with the skill’s `prompts/system.md` pasted into the GPT instructions.
- Upload the skill’s schemas and examples as reference files if needed.
- Use the example conversations in `skills/<id>/examples/` as your first runs to train operators on the pattern.

This mode is fastest and avoids tool access risk, but ETAs, compliance checks, and status data will be limited to what the user supplies explicitly.

#### Connected usage via ChatGPT Apps (MCP)

OpenAI documents developer mode as providing full MCP client support, including write actions, and explicitly calls out elevated risk and the need to watch for prompt injection and model mistakes on write actions. citeturn14view0 OpenAI’s “Apps in ChatGPT” documentation also describes apps as a way to connect services, including write actions with confirmation requirements. citeturn14view2

Operational steps:

1) Deploy an MCP server (hosted HTTPS) with the tools required by the chosen skills. OpenAI’s Apps SDK documentation describes MCP servers defining tools and enforcing auth, with a model calling tools and a UI bundle optionally rendering inside ChatGPT. citeturn17view0turn33search19  
2) Enable developer mode (workspace permissions vary by plan). OpenAI help documentation describes admin controls for developer mode and app publishing. citeturn14view1turn14view2  
3) In ChatGPT settings, create an app pointing at your MCP server, configure OAuth or key auth if required, and selectively enable tools. citeturn14view0turn14view1  
4) Run the skill in chat by explicitly telling the model which app tool to use, then confirm actions before sending messages or writing records.

For transport businesses, a conservative first MCP toolset is “read-only” (jobs, stops, events), then later add “draft-only” actions (generate SMS/email draft), and only last add “send” or “write” actions with mandatory confirmation.

#### Connected usage via ChatGPT Actions (OpenAPI)

Actions are configured using an OpenAPI schema plus authentication settings. citeturn15view1turn15view0 Authentication options include None, API key, and OAuth, with OAuth best for user-specific access. citeturn15view0

The repo should include an `openai_action.openapi.yaml` per skill or per integration pack. Treat Actions as best suited for narrow calls into a stable internal API gateway rather than directly to third-party services.

### Claude deployment options

Claude supports “Projects” for no-code knowledge bases and instructions, and “Agent Skills” for modular, filesystem-based skills with YAML frontmatter. Projects can have knowledge bases and, on paid plans, scale via RAG when content grows. citeturn32view0turn32view1

#### Prompt-only and Project-based usage

- Create a Claude Project for the transport business (for example, “Dispatch” or “Compliance”).
- Upload the skill’s prompt templates, examples, policies, and schemas into project knowledge.
- Set project instructions to enforce the skill’s output contracts.

This leverages Claude Projects’ knowledge base behaviour, including RAG expansion on paid plans. citeturn32view0

#### Skill-based usage

Claude’s Agent Skills docs specify each skill is a directory containing `SKILL.md` with YAML frontmatter, and describe how skills load progressively. citeturn12view0 This means your repo’s `skills/<id>/` folders can be used directly as Claude skills, provided they follow naming and structure rules.

For distribution:

- Provide a `zip` export per skill folder for users to upload in Claude settings where supported. citeturn12view0  
- Provide instructions for developers using Claude Agent SDK or Claude Code to place skills in the relevant directory, noting the documented filesystem-based configuration patterns. citeturn12view0turn33search2

#### Claude tool use integrations

Claude’s tool use documentation describes that Claude can decide when to call tools based on tool descriptions and returns structured tool calls that your application executes. citeturn33search0 This matches the same “LLM as controller, tools as source of truth” pattern used in the repo.

---

## Sample code snippets and manifests for interoperability

### Portable approach: MCP server as the shared tool layer

Because both ecosystems support MCP in different ways, MCP is the most portable “tool integration” layer for a shared skills repository. OpenAI documents MCP servers as a way to give models new capabilities and describes remote MCP servers as any public internet server implementing MCP. citeturn33search1turn33search4 Anthropic’s MCP resources describe MCP enabling tool connections across systems. citeturn11search16

Minimal Python MCP server skeleton (conceptual):

```python
# mcp-server/src/server.py
from mcp.server.fastmcp import FastMCP

mcp = FastMCP(name="transport-skills-tools", version="0.1.0")

@mcp.tool(
    name="job_store_read",
    description="Read shipment/job details by job_id from the operator's job store (sheet, TMS, or database).",
    input_schema={
        "type": "object",
        "properties": {"job_id": {"type": "string"}},
        "required": ["job_id"],
    },
)
async def job_store_read(args: dict) -> dict:
    job_id = args["job_id"]
    # TODO: connect to Sheets/TMS; return only fields needed for status update
    return {"job_id": job_id, "status": "in_transit", "last_event": None}

@mcp.tool(
    name="notify_sms_draft",
    description="Create an SMS draft message only. Does not send.",
    input_schema={
        "type": "object",
        "properties": {
            "to": {"type": "string"},
            "message": {"type": "string"},
        },
        "required": ["to", "message"],
    },
)
async def notify_sms_draft(args: dict) -> dict:
    return {"draft": True, "to": args["to"], "message": args["message"]}

if __name__ == "__main__":
    # Expose as HTTP/SSE depending on host requirements
    mcp.run(transport="http", host="0.0.0.0", port=8080)
```

This pattern aligns with OpenAI’s Apps SDK guidance that MCP servers define tools, and models call them based on metadata, while you enforce auth and safe semantics. citeturn17view0turn14view0

### OpenAI Actions OpenAPI skeleton

When using Actions instead of MCP, the repo can ship OpenAPI specs per integration.

```yaml
openapi: 3.0.3
info:
  title: Transport Skills Gateway
  version: 0.1.0
servers:
  - url: https://api.example.com
paths:
  /jobs/{job_id}:
    get:
      operationId: getJob
      summary: Get job details
      parameters:
        - name: job_id
          in: path
          required: true
          schema:
            type: string
      responses:
        "200":
          description: Job
          content:
            application/json:
              schema:
                type: object
                properties:
                  job_id: { type: string }
                  status: { type: string }
                  last_event:
                    type: object
                    nullable: true
```

Actions require an OpenAPI schema and explicit authentication configuration. citeturn15view1turn15view0

### Claude tool definition (API)

If implementing Claude tool use at the API level (outside MCP), tool definitions are structured and include an input schema, and Claude returns a structured tool call for the application to execute. citeturn33search0turn33search15

Conceptual tool declaration:

```json
[
  {
    "name": "job_store_read",
    "description": "Read shipment/job details by job_id from job store.",
    "input_schema": {
      "type": "object",
      "properties": { "job_id": { "type": "string" } },
      "required": ["job_id"]
    }
  }
]
```

---

## Rollout roadmap and maintenance plan

### Rollout roadmap (12 to 24 weeks)

This roadmap assumes no pre-existing tooling and prioritises “prompt-first, then tool integrations.”

```mermaid
gantt
  title Transport skills repo rollout
  dateFormat  YYYY-MM-DD
  axisFormat  %d %b

  section Foundation
  Repo scaffolding, governance, templates     :a1, 2026-04-01, 14d
  Define skill scoring + data classification :a2, 2026-04-08, 14d

  section P0 skills (prompt-first)
  dispatch-eta-status                        :b1, 2026-04-15, 21d
  incident-reporting-triage                  :b2, 2026-04-15, 21d
  cor-sms-risk-brief                         :b3, 2026-04-22, 21d
  permit-precheck-pack                       :b4, 2026-04-29, 21d
  tender-compliance-matrix                   :b5, 2026-05-06, 21d

  section MCP baseline (read only then draft actions)
  MCP server skeleton + auth                 :c1, 2026-05-06, 21d
  Sheets + routing adapters                  :c2, 2026-05-20, 28d
  Messaging draft-only adapters              :c3, 2026-06-10, 21d

  section P1 skills (optimisation + systems)
  route-optimisation-last-mile               :d1, 2026-06-10, 28d
  fatigue-roster-checker                     :d2, 2026-06-24, 28d
  maintenance-defect-triage                  :d3, 2026-07-08, 21d

  section P2 skills + hardening
  regulatory-evidence-pack                   :e1, 2026-07-22, 28d
  public-transport-disruption-comms          :e2, 2026-08-05, 21d
  Ops evals, red-team, docs polish           :e3, 2026-08-05, 42d
```

### Maintenance plan

Operationally, transport workflows change slowly, but platform integrations change. The repo should therefore include:

- Versioning and changelog per skill (semver), plus a “compatibility matrix” for ChatGPT Apps vs Actions vs Claude Projects vs Claude Skills.  
- Monthly eval refresh: rerun fixtures and prompt evals in CI. OpenAI’s Evals framework supports custom evals for workflows you care about. citeturn7search0  
- Quarterly safety review: update templates in response to WHS incident notification changes and other regulatory revisions, because national model WHS guidance changes are explicitly noted as requiring jurisdiction adoption. citeturn1search1turn1search33  
- Platform lifecycle tracking: OpenAI has documented API deprecations and migration timelines (for example, Assistants API shutdown timing), so prefer stable surfaces (Responses API, MCP) and document dependencies. citeturn8search5turn8search16  
- Security posture: treat MCP write tools as privileged, use least privilege, and require confirmation for external actions consistent with ChatGPT app behaviour. citeturn14view2turn14view0

---

## Recommended sources for ongoing research and references

The repository should include a `references/` library pointing to authoritative Australian sources and official platform docs. A practical “minimum set” is:

- Freight task, supply chains, and policy: Australian Government freight policy pages and strategy material; national transport statistics. citeturn23view1turn24view0  
- Heavy vehicle regulation and reform context: Australian Government heavy vehicle regulation overview, plus National Transport Commission HVNL coverage and reform material. citeturn23view0turn10search0  
- Road safety and heavy vehicle trauma: national road trauma publications for heavy vehicles. citeturn24view2  
- Safety Management System evidence expectations: NTC SMS Standard consultation documents and audit evidence expectations material. citeturn26view0turn26view1  
- Chain of Responsibility summaries and scope: state government summaries that describe supply chain obligations and “reasonable steps” expectations. citeturn22view0  
- Incident notification obligations: Safe Work Australia incident notification guidance and updates, plus jurisdiction regulator links. citeturn1search1turn1search21  
- Load restraint references: NTC load restraint guidance and pointers to heavy vehicle load restraint ownership and performance standards references. citeturn29view0  
- Public transport scheduling standards: GTFS Schedule and GTFS Realtime documentation. citeturn3search2turn3search14  
- Australian privacy and cross-border disclosures: OAIC APP guidelines for APP 8 and “sending personal information overseas.” citeturn1search0turn1search20  
- AI governance guidance: Australian Government voluntary AI safety guardrails and AI ethics principles. citeturn6search1turn6search0  
- Tooling and platform docs: GPT Actions setup and authentication, ChatGPT Apps and developer mode guidance, MCP server build docs, Claude tool use, Claude Projects, and Claude Agent Skills authoring constraints. citeturn15view1turn14view0turn17view0turn33search0turn32view0turn12view0  

Key ecosystem API documents to cite inside skill folders include:

- Routing: Routes API, Route Optimisation API, and deterministic solvers. citeturn2search3turn5search0turn5search1  
- Scheduling and spreadsheets: Sheets append and Calendar event creation API references. citeturn4search0turn4search1  
- Messaging: outbound messaging API docs. citeturn4search3  
- CI: GitHub Actions workflow syntax. citeturn11search2  

For named sources referenced above and suitable as pinned references in the repo, see: entity["country","Australia","country"], entity["organization","Department of Infrastructure, Transport, Regional Development, Communications, Sport and the Arts","australian govt department"], entity["organization","Bureau of Infrastructure and Transport Research Economics","australian govt statistics unit"], entity["organization","National Transport Commission","australian transport regulator"], entity["organization","Service NSW","nsw govt services"], entity["organization","Safe Work Australia","national whs body"], entity["organization","Office of the Australian Information Commissioner","privacy regulator"], entity["company","OpenAI","ai company"], entity["company","Anthropic","ai company"], entity["company","GitHub","software hosting platform"], entity["company","Google","technology company"], entity["company","Microsoft","technology company"], entity["company","Twilio","communications api provider"], entity["company","HERE Technologies","mapping provider"], entity["company","TomTom","mapping provider"].