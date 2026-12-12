# component-engineering

**Obiectiv:** Implementează componente robuste pe contract.

## Input
[Completează obiectivul și contextul]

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
- Citește `.claude/rules/roman-design.md` și contractul relevant. Dacă nu există, cere informațiile esențiale.
- Implicit AUDIT/PLAN: fără modificări, execuții cu efecte sau instalări înainte de aprobare.
- Verifică disponibilitatea skills, MCP, browser și comenzi; nu presupune existența lor.
- Încarcă numai fișierele necesare; nu copia transcripturi sau secrete. Pentru sarcini importante aplică Architect → Builder → QA independent → Manager.
- Raportează: status PASS/FAIL/BLOCKED/NEEDS_REVIEW; surse, findings, dovezi, modificări propuse, următorul pas. PASS nu înseamnă proiect finalizat.
