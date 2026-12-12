# NEXUS / architect

## Obiectiv
Evaluarea alternativelor arhitecturale

## Input
Contract, task curent, furnizori verificați, context minim și autorizare explicită.

## Execuție
Modele independente evaluează minimum două alternative reale pentru o decizie importantă. Compară compatibilitate, cost, complexitate, securitate, rollback. Nu forța consens.

## Output și stop
ADR cu compromisuri și decizia supusă aprobării.

## Restricții
Respectă PROTOCOL.md și limitele comenzii publice. Nu porni CLI-uri, MCP-uri, transferuri sau consum facturabil fără acord. Dacă instrumentul lipsește, raportează BLOCKED/DEGRADED. Nu simula răspunsul altui model. Consultă resources/NEXUS_INTEGRATION.md pentru handoff manual și condiții de automatizare.
