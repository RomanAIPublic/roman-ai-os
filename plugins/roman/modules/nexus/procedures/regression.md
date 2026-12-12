# NEXUS / regression

## Obiectiv
Audit cross-loop

## Input
Contract, task curent, furnizori verificați, context minim și autorizare explicită.

## Execuție
Compară diff-ul cu dependențele dovezilor. Marchează STALE dovezile invalidate, redeschide task-urile afectate și rulează numai verificările autorizate relevante.

## Output și stop
Lista STALE, impact, rezultate actuale și verdict; nu marca DONE pe dovezi vechi.

## Restricții
Respectă PROTOCOL.md și limitele comenzii publice. Nu porni CLI-uri, MCP-uri, transferuri sau consum facturabil fără acord. Dacă instrumentul lipsește, raportează BLOCKED/DEGRADED. Nu simula răspunsul altui model. Consultă resources/NEXUS_INTEGRATION.md pentru handoff manual și condiții de automatizare.
