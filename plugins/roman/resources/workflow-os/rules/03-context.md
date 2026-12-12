# Context + agent budget
- L0: main alone. L1: main + targeted read-only review if needed. L2: main + builder + QA. L3: main manager + architect + builder + QA.
- Route on complexity, uncertainty, blast radius and need for independent evidence; no four-agent default for trivial work.
- Keep constant instructions short; inspect small file ranges. Do not load all skills or all source files into context.
- At ~60–70% measured context, request permission for a checkpoint; at ~75% measured context stop new work, checkpoint and propose compact/resume.
- If context percentage is unavailable, use task milestones and ` /context ` manually; do not invent percentages.
- Checkpoint content must include sources, accepted decisions, current state, pending changes, test evidence and next actions.
