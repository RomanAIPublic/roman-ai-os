# NEXUS / dual-review

## Obiectiv
Implementare și review între două modele

## Input
Contract, task curent, furnizori verificați, context minim și autorizare explicită.

## Execuție
Builder Claude produce diff și teste. După acordul pentru transmitere, Codex primește packet minim, în read-only. Validează fiecare finding înainte de remediere; repetă numai pentru diff modificat.

## Output și stop
Raport cu severitate, fișier, linie, reproducere și verdict; review fără furnizor secundar = DEGRADED.

## Restricții
Respectă PROTOCOL.md și limitele comenzii publice. Nu porni CLI-uri, MCP-uri, transferuri sau consum facturabil fără acord. Dacă instrumentul lipsește, raportează BLOCKED/DEGRADED. Nu simula răspunsul altui model. Consultă resources/NEXUS_INTEGRATION.md pentru handoff manual și condiții de automatizare.
