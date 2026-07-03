# Project Conventions

This file defines conventions that all code in this repository must follow.
Claude Code's `/code-review` command checks changes against these rules.

## Naming
- All functions and variables use `snake_case`. No `camelCase`, ever.

## Error handling
- Any code that opens a file must handle the case where the file doesn't exist
  or contains invalid data. Never let a bare `open()` or `json.load()` crash
  the program uninformatively.

## Function defaults
- Never use a mutable object (list, dict, set) as a default argument value.

## General
- Every public function must have a docstring explaining what it does.
- Prefer explicit loops over indexing tricks when clarity is at stake.
