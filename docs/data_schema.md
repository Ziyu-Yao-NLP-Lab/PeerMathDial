# Data Schema

## `data/conversations.jsonl`

One JSON object per dialogue session.

- `session_id`: anonymized session identifier, e.g. `conv_001`
- `task_id`: normalized task identifier
- `task_name`: human-readable task name
- `day`: camp day number inferred from the source transcript
- `grade_band`: `5-6`, `7-8`, or `unknown`
- `turn_count`: number of turns in the session
- `word_count`: whitespace-split word count for the session
- `speaker_count`: number of anonymous speakers in the session
- `speakers`: list of `{speaker_id, role}`
- `turns`: list of turn objects

Each turn contains:

- `turn_id`: 1-indexed turn position within the session
- `speaker_id`: anonymous speaker ID
- `role`: `student`, `teacher`, or `unknown`
- `text`: anonymized utterance text
- `word_count`: whitespace-split word count
- `action`: action annotation object

The `action` object contains:

- `name`: action category ID/name
- `confidence`: annotation confidence score
- `explanation`: anonymized explanation for the annotation

## `data/turns.jsonl`

Flattened turn-level view of the same sessions. Each row contains session
metadata, speaker metadata, turn text, and action fields.

## `data/students.jsonl`

One JSON object per anonymous focal student with both survey responses and
matched dialogue history.

- `student_id`: anonymous student ID
- `num_participated_sessions`: number of matched sessions
- `participated_sessions`: list of session IDs
- `survey`: nested survey responses grouped by survey sheet

## `data/tasks.json`

Task-level metadata and session counts.

## `data/action_taxonomy.json`

Action taxonomy organized by stage, with public definitions.

