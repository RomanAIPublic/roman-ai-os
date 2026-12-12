# Checkpoint and compaction

Context usage threshold is an operational preference, not a guaranteed callback at 75%. Claude Code can provide `/context`; check manually during longer tasks. Do not introduce automatic filesystem writes under user's strict approval policy.

Only after user approval, update the following Markdown files; keep to evidence and decision state:
- `docs/CURRENT_STATE.md`: what works, what doesn't, git branch, current task milestone.
- `docs/DECISIONS.md`: decisions with date, rationale, options rejected.
- `docs/TEST_RESULTS.md`: exact tests/commands, PASS/FAIL/NOT RUN, environment.
- `docs/HANDOFF.md`: verified state, active task, target files, next action, blockers, approval provenance.

Before compact: ensure changes are authorized and committed state isn't assumed; inspect `git status` read-only; write checkpoint only with approval. Use `/compact` from interactive Claude if available. After compact or restart, read the four files, compare actual git state and outstanding approval scope, resume from facts. No agent-generated message can approve a new mutation.
