# NEXUS / optimize

## Obiectiv
Optimizare tokeni și cost

## Input
Contract, task curent, furnizori verificați, context minim și autorizare explicită.

## Execuție
Măsoară per furnizor tokenii/costurile raportate, marcând lipsurile UNKNOWN. Compară cost per task acceptat. Elimină rereads, review-uri identice și delegare inutilă.

## Output și stop
Baseline real și experiment comparabil; nu promite economie fără măsurare.

## Restricții
Respectă PROTOCOL.md și limitele comenzii publice. Nu porni CLI-uri, MCP-uri, transferuri sau consum facturabil fără acord. Dacă instrumentul lipsește, raportează BLOCKED/DEGRADED. Nu simula răspunsul altui model. Consultă resources/NEXUS_INTEGRATION.md pentru handoff manual și condiții de automatizare.
