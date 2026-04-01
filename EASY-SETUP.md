# Easy Setup

This repo is designed to be used in the simplest possible way.

## What the user does

1. Download one skill folder.
2. Open `PASTE-THIS.md`.
3. Copy the big block.
4. Paste it into ChatGPT or Claude.
5. Answer the follow-up questions.

That is it.

## What the assistant does

After the paste, the assistant should:

- adopt the skill role
- use low-hallucination defaults
- ask only the minimum setup questions
- keep actions draft-only
- require validation for current or authoritative facts when a tool exists

## Default settings already built in

- `model_temperature: 0.1`
- `redaction_mode: names_only`
- `answer_validation_mode: tool_required_when_available`
- `external_action_mode: draft_only`

## Rule for users

If the assistant says a fact is unverified, give it the confirmed data or stop there. Do not let it guess.
