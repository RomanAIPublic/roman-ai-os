# Audit pentru Claude Code: descoperire fără presupuneri

1. Identify machine/config (read-only): `claude --version`, inspect repository root, package manager, `.claude/`, `CLAUDE.md`, global `~/.claude/` and `.mcp.json` if present. Do not print secrets or token values.
2. In an interactive Claude Code session: `/doctor`, `/status`, `/mcp`, `/context`, `/permissions`, `/agents` (UI/availability may vary with installed version).
3. For installed skills, inspect existing `.claude/skills/`, `~/.claude/skills/`, plugin declarations and `/` command menu; test exact skill invocation only when verified.
4. For Matt Pocock, only propose `/mattpocock-skills:grill-me` if command is present. Do not auto-install third-party skills without approval.
5. Inspect current settings: user vs project vs local vs managed. Existing rules and managed precedence may supersede pack settings. Never overwrite another settings file automatically.
6. Review MCP tools by server and operation; read-only vs writes need precise policy. Strict default pack asks before every MCP tool call because write capability may be unclear.
7. Record report: version, available commands, permissions, skills, MCP servers (names only), hook matchers, conflicts, missing dependencies, recommended optional modules.

### Human-approved inventory prompt
`Auditează doar în mod READ-ONLY configurația Claude Code și proiectul curent. Inventariază fișierele CLAUDE.md, rules, agents, skills, hooks, MCP și permisiunile efective. Nu instala, nu modifica, nu apela integrări cu efect extern. Returnează tabel INSTALLED / AVAILABLE / UNVERIFIED / CONFLICT cu căi și dovezi. Verifică exact dacă /mattpocock-skills:grill-me este disponibil.`
