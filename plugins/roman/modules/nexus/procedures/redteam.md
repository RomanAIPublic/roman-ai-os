# NEXUS / redteam

## Obiectiv
Audit independent de securitate

## Input
Contract, task curent, furnizori verificați, context minim și autorizare explicită.

## Execuție
Definește threat model și limite autorizate. Review static, teste locale aprobate, verifică auth, date și efecte externe. Nu trimite secrete și nu testa infrastructură terță fără acord.

## Output și stop
Findings cu severitate, dovadă, impact și remediere; nu exploata sisteme reale.

## Restricții
Respectă PROTOCOL.md și limitele comenzii publice. Nu porni CLI-uri, MCP-uri, transferuri sau consum facturabil fără acord. Dacă instrumentul lipsește, raportează BLOCKED/DEGRADED. Nu simula răspunsul altui model. Consultă resources/NEXUS_INTEGRATION.md pentru handoff manual și condiții de automatizare.
