# Procedură internă — atelier/client-discovery

Referință migrată din client-discovery. Căile către resources/, modules/ și ROUTING.md sunt relative la rădăcina pluginului ROMAN. Nu invoca vechile comenzi; aplică procedura ca referință sub contractul comenzii publice. Plan/review rămân read-only; aprobarea nu se moștenește din acest document.

# client-discovery

**Obiectiv:** Transformă brief-ul într-un contract de business.

## Input
[argumentul primit de comanda publică]

Brief, brand, ofertă, public, constrângeri și materiale existente.

## Execuție
1. Identifică obiectivul comercial, conversia primară, segmentele și journey-ul.
2. Inventariază paginile, funcționalitățile, conținutul, accesibilitatea, limbile și aprobatorii.
3. Separă faptele confirmate de ipoteze; formulează numai întrebări cu impact asupra scope-ului.
4. Definește cerințe R-001 etc., criterii măsurabile, excluderi, riscuri și dependențe.

## Output
context/CLIENT_BRIEF.md, context/BUSINESS_OBJECTIVES.md, context/AUDIENCE.md, quality/ACCEPTANCE.md. Căile sunt convenții; adaptează-le repository-ului aprobat.

## Quality gate
Fiecare cerință are sursă, prioritate, criteriu și proprietar; conversia primară este explicită.

## Stop / failure handling
Cere aprobarea brief-ului; nu inventa date, bugete sau aprobări.

## Protocol comun
- Citește `resources/design/rules/roman-design.md` și contractul relevant. Dacă nu există, cere informațiile esențiale.
- Implicit AUDIT/PLAN: fără modificări, execuții cu efecte sau instalări înainte de aprobare.
- Verifică disponibilitatea skills, MCP, browser și comenzi; nu presupune existența lor.
- Încarcă numai fișierele necesare; nu copia transcripturi sau secrete. Pentru sarcini importante aplică Architect → Builder → QA independent → Manager.
- Raportează: status PASS/FAIL/BLOCKED/NEEDS_REVIEW; surse, findings, dovezi, modificări propuse, următorul pas. PASS nu înseamnă proiect finalizat.

## Checklist rapid (modul WF istoric consolidat)
1. Verifică inputurile: Brief, brand, ofertă, public, constrângeri și materiale existente.
4. Gate: Fiecare cerință are sursă, prioritate, criteriu și proprietar; conversia primară este explicită.
5. Output: context/CLIENT_BRIEF.md, context/BUSINESS_OBJECTIVES.md, context/AUDIENCE.md, quality/ACCEPTANCE.md.
6. Stop: Cere aprobarea brief-ului; nu inventa date, bugete sau aprobări.
