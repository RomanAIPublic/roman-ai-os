---
paths:
  - "**/*.ts"
  - "**/*.tsx"
  - "**/*.js"
  - "**/*.jsx"
  - "**/*.py"
---
# Engineering rules
- Use existing React/Next.js/TypeScript/Python patterns and package manager from repository evidence.
- Validate inputs server-side and consider null/empty/error/loading states.
- Do not introduce dependencies, migrate schemas or edit public contracts without proposing and approving them.
- Prefer minimal, coherent diffs to broad cleanup.
- Tests and build commands must be discovered; never claim success without actual execution.
- Do not log secrets, personal data, access tokens or production payloads.
