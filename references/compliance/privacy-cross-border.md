# Privacy and Cross-Border Disclosure

Last reviewed: 2026-04-01

This file supports safe use of ChatGPT, Claude, MCP tools, cloud systems, and external vendors.

## Core OAIC position

- OAIC APP 8 guidance says that before an APP entity discloses personal information to an overseas recipient, it must take reasonable steps to ensure the recipient does not breach the APPs in relation to that information.
- OAIC also says the Australian entity can remain accountable for acts or practices of the overseas recipient under section 16C.
- Sending information to overseas contractors or platforms can be a disclosure, not just a use, depending on control and access.

## Practical controls to build into prompts and workflows

- Default to minimum necessary data.
- Use `redaction_mode: names_only` for normal internal prompt work unless full names are operationally required.
- Use `redaction_mode: full_sensitive` for demos, testing, training, external sharing, or third-party tools whenever possible.
- Do not send health information, employee IDs, licence numbers, registration details, customer contact data, or incident evidence to external tools unless the workflow requires it and the recipient has been assessed.
- Keep a vendor register for AI tools, MCP servers, storage, and automation platforms that receive personal information.
- If data is being disclosed overseas, document the reasonable steps taken and the contractual or technical controls in place.

## Minimum privacy checklist

1. Is personal information actually required for the task?
2. Can the task be completed with redacted placeholders?
3. Is the receiving platform or vendor approved?
4. Does the workflow involve overseas disclosure?
5. Has the business documented its reasonable steps and accountability position?
