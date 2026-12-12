# NEXUS / overnight

## Obiectiv
Orchestrare autonomă multi-model

## Input
Contract, task curent, furnizori verificați, context minim și autorizare explicită.

## Execuție
Citește resources/overnight/OVERNIGHT_MASTER.md și contractul. Verifică supervisor extern, timeout, limite, sandbox, izolare și control de sleep. Dacă lipsește orice condiție critică, BOOTSTRAP/ BLOCKED; nu porni autonom.

## Output și stop
Raport preflight sau raport terminal verificat; fără sleep direct din model.

## Restricții
Respectă PROTOCOL.md și limitele comenzii publice. Nu porni CLI-uri, MCP-uri, transferuri sau consum facturabil fără acord. Dacă instrumentul lipsește, raportează BLOCKED/DEGRADED. Nu simula răspunsul altui model. Consultă resources/NEXUS_INTEGRATION.md pentru handoff manual și condiții de automatizare.
