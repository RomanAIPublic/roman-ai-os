# NEXUS / orchestrate

## Obiectiv
Orchestrare Claude + Codex + Gemini

## Input
Contract, task curent, furnizori verificați, context minim și autorizare explicită.

## Execuție
Verifică disponibilitatea și autorizația per furnizor. Alege SOLO/DUO/TRINITY. Gemini propune planul; Claude implementează; Codex verifică independent. Managerul compară dovezile și rezolvă contradicțiile.

## Output și stop
Plan, manifest de routing, rezultate test și verdict; oprește la acceptanță sau blocaj.

## Restricții
Respectă PROTOCOL.md și limitele comenzii publice. Nu porni CLI-uri, MCP-uri, transferuri sau consum facturabil fără acord. Dacă instrumentul lipsește, raportează BLOCKED/DEGRADED. Nu simula răspunsul altui model. Consultă resources/NEXUS_INTEGRATION.md pentru handoff manual și condiții de automatizare.
