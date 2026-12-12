# Procedură internă — atelier/component-engineering

Referință migrată din component-engineering. Căile către resources/, modules/ și ROUTING.md sunt relative la rădăcina pluginului ROMAN. Nu invoca vechile comenzi; aplică procedura ca referință sub contractul comenzii publice. Plan/review rămân read-only; aprobarea nu se moștenește din acest document.

# component-engineering

**Obiectiv:** Implementează componente robuste pe contract.

## Input
[argumentul primit de comanda publică]

Task READY, design contract, tokens, stack, baseline tests.

## Execuție
1. Identifică interfețele și componentele existente; planifică diff minim și ownership.
2. Implementează semantic, reutilizabil, cu tokens, stări și comportament responsive; respectă server/client boundaries.
3. Adaugă teste pentru stări și interacțiuni; verifică lint/typecheck/build disponibile.
4. Livrează diff, comenzi, rezultate și dependențe invalidate; nu extinde scope-ul.

## Output
Codul proiectului, teste, quality/reports/<task-id>.md. Căile sunt convenții; adaptează-le repository-ului aprobat.

## Quality gate
Teste relevante executate, contract respectat, fără cod mort sau workaround neaprobat.

## Stop / failure handling
Cere permisiune înainte de scriere; oprește dacă contractul sau dependențele lipsesc.

## Protocol comun
- Citește `resources/design/rules/roman-design.md` și contractul relevant. Dacă nu există, cere informațiile esențiale.
- Implicit AUDIT/PLAN: fără modificări, execuții cu efecte sau instalări înainte de aprobare.
- Verifică disponibilitatea skills, MCP, browser și comenzi; nu presupune existența lor.
- Încarcă numai fișierele necesare; nu copia transcripturi sau secrete. Pentru sarcini importante aplică Architect → Builder → QA independent → Manager.
- Raportează: status PASS/FAIL/BLOCKED/NEEDS_REVIEW; surse, findings, dovezi, modificări propuse, următorul pas. PASS nu înseamnă proiect finalizat.

## Checklist rapid (modul WF istoric consolidat)
1. Verifică inputurile: Task READY, design contract, tokens, stack, baseline tests.
4. Gate: Teste relevante executate, contract respectat, fără cod mort sau workaround neaprobat.
5. Output: Codul proiectului, teste, quality/reports/<task-id>.md.
6. Stop: Cere permisiune înainte de scriere; oprește dacă contractul sau dependențele lipsesc.
