# NEXUS / memory

## Obiectiv
Stare persistentă cross-provider

## Input
Contract, task curent, furnizori verificați, context minim și autorizare explicită.

## Execuție
Un singur writer pentru state și graph; agenții trimit rezultate structurate. Verifică hash-ul și schema la resume; invalidează dovezile când sursele se schimbă.

## Output și stop
Checkpoint minim, decizii, blockers, next action; fără transcript integral.

## Restricții
Respectă PROTOCOL.md și limitele comenzii publice. Nu porni CLI-uri, MCP-uri, transferuri sau consum facturabil fără acord. Dacă instrumentul lipsește, raportează BLOCKED/DEGRADED. Nu simula răspunsul altui model. Consultă resources/NEXUS_INTEGRATION.md pentru handoff manual și condiții de automatizare.
