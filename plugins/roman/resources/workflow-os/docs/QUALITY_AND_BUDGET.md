# Quality, cost and execution measurement

## Composite score — proposal, not a measured fact
Score each subcriterion 0–5, with 0 = no evidence/not satisfied, 3 = acceptable with evidence, 5 = excellent with evidence; use N/A only when rubric truly does not apply and renormalize weights.

Software/automation (weight percentages): correctness 30, requirements 20, regression/security 20, maintainability 15, efficiency 15.
Creative/marketing: audience and offer relevance 25, originality specific to brief 25, narrative clarity 20, execution quality 20, measurement design 10.
Client delivery: scope compliance 30, evidence/QA 25, timeliness against agreed deadline 15, change control 15, handoff clarity 15.

Weighted score = SUM(weight * criterion_score/5), out of 100. An untested critical item is marked BLOCKED regardless of score. Do not award a numeric score if required evidence is absent. No baseline or realized ROI has been provided yet.

## Execution metrics to capture (real values only)
- Task class, L-level, version of workflow, model, task start/end (local log), input/output token usage if surfaced, number of subagent calls, number of human approval prompts.
- Defects discovered before/after handoff, first-pass acceptance, client revisions, verified tests, creative performance when measured.
- Cost per accepted task = observed usage/cost divided by accepted tasks; not generic per-token claims for subscription use.
- Compute medians per comparable task class before comparing workflow variants; separate complexity and platform.

## Anti-bloat constraints — defaults to calibrate
- At most 3 independent hypotheses for a normal bug; escalate only with evidence.
- At most one adversarial debate cycle and one correction/re-review unless user authorizes more.
- No subagent for requests fully answerable from a single relevant file.
- Minimize repetition in subagent handoffs: result, evidence, failure cases, relevant file pointers, next action.
- No fixed token figure can be guaranteed for all plans/models. Check actual usage via available Claude Code UI.

## Experiment plan
1. Collect baseline on 5–10 comparable real tasks before changing configuration.
2. Record workflow version and accepted quality per task.
3. Change one policy at a time (agent count, model, checkpoint timing, review approach).
4. Compare first-pass acceptance, regressions, lead time and token usage without asserting a causal improvement prematurely.
5. Keep changes only when quality gates remain satisfied and performance improves on comparable tasks.
