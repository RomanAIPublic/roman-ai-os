# Procedură internă — atelier/design-contract

Referință migrată din design-contract. Căile către resources/, modules/ și ROUTING.md sunt relative la rădăcina pluginului ROMAN. Nu invoca vechile comenzi; aplică procedura ca referință sub contractul comenzii publice. Plan/review rămân read-only; aprobarea nu se moștenește din acest document.

# design-contract

**Obiectiv:** Îngheață specificația de implementare.

## Input
[argumentul primit de comanda publică]

Brief, tokens, Figma/spec, content map, cerințe.

## Execuție
1. Leagă cerințele R-* de pagini, componente, tokens, stări, viewporturi și teste.
2. Definește prioritatea documentelor, excepțiile aprobate, comportamentul, SEO, performanța și accesibilitatea.
3. Definește baseline-uri vizuale, toleranțe și ce diferențe sunt acceptate; documentează aprobatorul.
4. Verifică conflictele și cere clarificări pentru date care modifică designul sau produsul.

## Output
design/DESIGN_CONTRACT.md, quality/ACCEPTANCE.md, quality/acceptance.json. Căile sunt convenții; adaptează-le repository-ului aprobat.

## Quality gate
Toate cerințele obligatorii au teste sau acceptare umană explicită; scope și surse versionate.

## Stop / failure handling
Nu rescrie contractul ca să treacă testele; aprobarea blochează direcția.

## Protocol comun
- Citește `resources/design/rules/roman-design.md` și contractul relevant. Dacă nu există, cere informațiile esențiale.
- Implicit AUDIT/PLAN: fără modificări, execuții cu efecte sau instalări înainte de aprobare.
- Verifică disponibilitatea skills, MCP, browser și comenzi; nu presupune existența lor.
- Încarcă numai fișierele necesare; nu copia transcripturi sau secrete. Pentru sarcini importante aplică Architect → Builder → QA independent → Manager.
- Raportează: status PASS/FAIL/BLOCKED/NEEDS_REVIEW; surse, findings, dovezi, modificări propuse, următorul pas. PASS nu înseamnă proiect finalizat.

## Checklist rapid (modul WF istoric consolidat)
1. Verifică inputurile: Brief, tokens, Figma/spec, content map, cerințe.
4. Gate: Toate cerințele obligatorii au teste sau acceptare umană explicită; scope și surse versionate.
5. Output: design/DESIGN_CONTRACT.md, quality/ACCEPTANCE.md, quality/acceptance.json.
6. Stop: Nu rescrie contractul ca să treacă testele; aprobarea blochează direcția.
