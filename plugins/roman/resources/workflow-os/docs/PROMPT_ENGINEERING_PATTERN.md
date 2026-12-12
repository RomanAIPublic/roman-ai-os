# Prompt engineering pattern, reusable for any Claude Code request

A robust task prompt includes:
1. ROLE & AUTHORITY: main orchestration or exact specialist; permission boundary and user-controlled decisions.
2. CONTEXT: verified files, inputs and definitions, not imagined repository state.
3. OBJECTIVE: deliverables and non-goals, audience, urgency, success metrics.
4. EVIDENCE RULE: source-backed claims, distinguish known/unknown, inspect before proposing.
5. PROCESS: read-only discovery → alternatives if necessary → approved plan → implementation → objective QA → acceptance.
6. COST ROUTING: L0–L3, maximum 4 roles only for L3, no repeated debate for its own sake.
7. STOP CONDITIONS: insufficient data, scope change, missing consent, failed critical test, risk of irreversible modification.
8. OUTPUT CONTRACT: concise plan, filenames, evidence, test matrix, unresolved risks; don't output raw logs.

Do not request hidden chain-of-thought. Request decisions, evidence, concise trade-offs, measurable tests and uncertainties instead.
