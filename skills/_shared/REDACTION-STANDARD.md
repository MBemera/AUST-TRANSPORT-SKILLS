# Redaction Standard

All skills support a runtime setting called `redaction_mode`.

## Allowed values

- `off`
- `names_only`
- `full_sensitive`

## Placeholder style

Use neutral placeholders that keep the workflow readable:

- `[DRIVER_1]`
- `[CUSTOMER_1]`
- `[EMPLOYEE_1]`
- `[PHONE_1]`
- `[EMAIL_1]`
- `[ADDRESS_1]`
- `[VEHICLE_1]`

## Rules

- Keep placeholders stable within a single output.
- Do not partially expose the original value.
- If a field is operationally required, include only the minimum needed.
- When in doubt, prefer masking and ask the user whether the real identifier is required.
