# Procedură internă — atelier/creative-direction

Referință migrată din creative-direction. Căile către resources/, modules/ și ROUTING.md sunt relative la rădăcina pluginului ROMAN. Nu invoca vechile comenzi; aplică procedura ca referință sub contractul comenzii publice. Plan/review rămân read-only; aprobarea nu se moștenește din acest document.

# creative-direction

**Obiectiv:** Definește o direcție artistică specifică brandului.

## Input
[argumentul primit de comanda publică]

Brief, research, brand assets, referințe și limite tehnice.

## Execuție
1. Construiește 3 direcții cu diferențe reale de concept, grid, tipografie, imagery, motion și ton.
2. Pentru fiecare definește un exemplu de hero, o regulă de compoziție, un risc și o legătură cu obiectivul comercial.
3. Compară pe relevanță, distinctivitate, claritate, accesibilitate, performanță și cost de producție.
4. Selectează prin aprobare umană; documentează motivul și ce nu trebuie copiat.

## Output
context/CREATIVE_DIRECTION.md, context/DESIGN_PRINCIPLES.md, context/ANTI_PATTERNS.md. Căile sunt convenții; adaptează-le repository-ului aprobat.

## Quality gate
Testul schimbării logo-ului, ierarhie clară, referințe cu proveniență și direcție aprobată.

## Stop / failure handling
Nu transforma preferințele într-un șablon universal; fără design final neaprobat.

## Protocol comun
- Citește `resources/design/rules/roman-design.md` și contractul relevant. Dacă nu există, cere informațiile esențiale.
- Implicit AUDIT/PLAN: fără modificări, execuții cu efecte sau instalări înainte de aprobare.
- Verifică disponibilitatea skills, MCP, browser și comenzi; nu presupune existența lor.
- Încarcă numai fișierele necesare; nu copia transcripturi sau secrete. Pentru sarcini importante aplică Architect → Builder → QA independent → Manager.
- Raportează: status PASS/FAIL/BLOCKED/NEEDS_REVIEW; surse, findings, dovezi, modificări propuse, următorul pas. PASS nu înseamnă proiect finalizat.

## Checklist rapid (modul WF istoric consolidat)
1. Verifică inputurile: Brief, research, brand assets, referințe și limite tehnice.
4. Gate: Testul schimbării logo-ului, ierarhie clară, referințe cu proveniență și direcție aprobată.
5. Output: context/CREATIVE_DIRECTION.md, context/DESIGN_PRINCIPLES.md, context/ANTI_PATTERNS.md.
6. Stop: Nu transforma preferințele într-un șablon universal; fără design final neaprobat.
