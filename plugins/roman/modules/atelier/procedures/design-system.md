# Procedură internă — atelier/design-system

Referință migrată din design-system. Căile către resources/, modules/ și ROUTING.md sunt relative la rădăcina pluginului ROMAN. Nu invoca vechile comenzi; aplică procedura ca referință sub contractul comenzii publice. Plan/review rămân read-only; aprobarea nu se moștenește din acest document.

# design-system

**Obiectiv:** Construiește tokens semantici și componente consistente.

## Input
[argumentul primit de comanda publică]

Direcție aprobată, brand, tipografie licențiată, layout și stări.

## Execuție
1. Definește primitive și roluri semantice, light/dark numai dacă necesar; verifică contrastul.
2. Definește scale de tipografie, spacing, radius, grid, breakpoints, motion și reduced-motion.
3. Mapează variabile Figma la CSS/TS; include focus, disabled, hover, error, loading.
4. Definește excepții documentate cu motiv și scope; nu forța fiecare proiect într-o singură scală.

## Output
design/tokens.json, design/DESIGN_SPEC.md, design/components/. Căile sunt convenții; adaptează-le repository-ului aprobat.

## Quality gate
Referințe tokens valide, fără cicluri; roluri cu contrast verificat; stări și responsive definite.

## Stop / failure handling
Aprobă sistemul înainte de implementare; nu presupune dark mode.

## Protocol comun
- Citește `resources/design/rules/roman-design.md` și contractul relevant. Dacă nu există, cere informațiile esențiale.
- Implicit AUDIT/PLAN: fără modificări, execuții cu efecte sau instalări înainte de aprobare.
- Verifică disponibilitatea skills, MCP, browser și comenzi; nu presupune existența lor.
- Încarcă numai fișierele necesare; nu copia transcripturi sau secrete. Pentru sarcini importante aplică Architect → Builder → QA independent → Manager.
- Raportează: status PASS/FAIL/BLOCKED/NEEDS_REVIEW; surse, findings, dovezi, modificări propuse, următorul pas. PASS nu înseamnă proiect finalizat.

## Checklist rapid (modul WF istoric consolidat)
1. Verifică inputurile: Direcție aprobată, brand, tipografie licențiată, layout și stări.
4. Gate: Referințe tokens valide, fără cicluri; roluri cu contrast verificat; stări și responsive definite.
5. Output: design/tokens.json, design/DESIGN_SPEC.md, design/components/.
6. Stop: Aprobă sistemul înainte de implementare; nu presupune dark mode.
