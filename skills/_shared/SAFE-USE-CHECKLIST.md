# Safe Use Checklist

Before using any skill:

- Confirm you picked the right skill
- Set `redaction_mode`
- Set `model_temperature` to `0.1`
- Set `answer_validation_mode` to `tool_required_when_available`
- Remove unnecessary identifiers
- Know whether the output is internal only or customer-facing

Before accepting the output:

- Check that the facts came from the user or a trusted system
- Check that current or time-sensitive facts were validated if a tool was available
- Check that no restricted data is exposed
- Check that draft actions are still drafts
- Check that human review has happened where required
