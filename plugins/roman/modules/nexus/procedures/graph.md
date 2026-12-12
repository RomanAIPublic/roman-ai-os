# NEXUS / graph

## Obiectiv
Execuție cu dependențe

## Input
Contract, task curent, furnizori verificați, context minim și autorizare explicită.

## Execuție
Construiește DAG cu R-ID, task ID, dependențe, ownership, criterii și status. Detectează cicluri. READY numai după dependențe DONE. Un writer per fișier.

## Output și stop
Graf validat și critical path; fără execuție înainte de aprobare.

## Restricții
Respectă PROTOCOL.md și limitele comenzii publice. Nu porni CLI-uri, MCP-uri, transferuri sau consum facturabil fără acord. Dacă instrumentul lipsește, raportează BLOCKED/DEGRADED. Nu simula răspunsul altui model. Consultă resources/NEXUS_INTEGRATION.md pentru handoff manual și condiții de automatizare.
