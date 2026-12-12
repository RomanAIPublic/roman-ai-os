# Procedură internă — core/checkpoint

Referință migrată din wf-checkpoint. Căile către resources/, modules/ și ROUTING.md sunt relative la rădăcina pluginului ROMAN. Nu invoca vechile comenzi; aplică procedura ca referință sub contractul comenzii publice. Plan/review rămân read-only; aprobarea nu se moștenește din acest document.

1. Check context usage with `/context` if available; if not observable, do not estimate percentage.
2. Read current task state and `resources/workflow-os/docs/CONTEXT_AND_HANDOFF.md`; synthesize evidence in chat first.
3. Present the exact Markdown files to update, including contents outline, ask for user approval.
4. After approval, update only approved checkpoints and report their paths.
5. Recommend `/compact` near measured ~75% use (not automatic); on resume re-verify git and permission state.
