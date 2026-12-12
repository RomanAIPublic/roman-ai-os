# NEXUS / debug

## Obiectiv
Debugging cu ipoteze independente

## Input
Contract, task curent, furnizori verificați, context minim și autorizare explicită.

## Execuție
Reproduce eroarea. Cere ipoteze distincte fără a transmite concluzia primului model. Selectează experimentul discriminatoriu; remediază cauza și testează regresia.

## Output și stop
Reproducer, ipoteze respinse, fix, test; max 3 încercări înainte de blocare.

## Restricții
Respectă PROTOCOL.md și limitele comenzii publice. Nu porni CLI-uri, MCP-uri, transferuri sau consum facturabil fără acord. Dacă instrumentul lipsește, raportează BLOCKED/DEGRADED. Nu simula răspunsul altui model. Consultă resources/NEXUS_INTEGRATION.md pentru handoff manual și condiții de automatizare.
