---
name: build
description: "Construiește, implementează, repară sau creează livrabile."
disable-model-invocation: true
argument-hint: "[obiectiv, fișiere, constrângeri]"
---
# ROMAN AI / BUILD

Cerere utilizator: $ARGUMENTS

Rădăcina pluginului: `${CLAUDE_PLUGIN_ROOT}`. Toate căile interne din documentație sunt relative la această rădăcină, nu la repository-ul clientului. Dacă substituția lipsește, cere calea instalării; nu ghici.

1. Citește `${CLAUDE_PLUGIN_ROOT}/ROUTING.md` și `${CLAUDE_PLUGIN_ROOT}/PROTOCOL.md`.
2. Începe read-only. Prezintă planul, fișierele, efectele și testele; așteaptă aprobarea explicită înainte de modificare. După aprobare implementează și verifică.
3. Selectează domeniul și nivelul de risc. Citește numai indexul modulelor relevante; apoi numai procedurile necesare. Pentru un ID istoric explicit, folosește manifest.json sau scripts/route.py (read-only, dacă disponibil). Nu invoca slash commands vechi.
4. Aplică protocolul comun înaintea oricărei proceduri; dacă procedura sugerează acțiuni dincolo de modul curent, oprește la plan sau findings. Nu recursa în orchestrator. Nu activa toți agenții sau furnizorii implicit.
5. Raportează ruta, dovezile reale, limitele și verdictul. Nu declara succes fără criterii satisfăcute.
