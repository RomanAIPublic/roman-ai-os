# responsive-engineering

**Obiectiv:** Verifică designul pe dimensiuni și inputuri diferite.

## Input
[Completează obiectivul și contextul]

Viewporturi aprobate, componente implementate, browser disponibil.

## Execuție
1. Testează widths de referință plus valori dintre breakpoints (de ex. 320/390/768/1024/1440 dacă aprobate).
2. Inspectează overflow orizontal, reflow, wrap, navigație, touch, focus, zoom, orientare și conținut lung.
3. Capturează dovada la fiecare defect și identifică regula CSS cauzală.
4. Remediază doar după aprobare; retestează dimensiunea afectată și vecinii.

## Output
quality/screenshots/, quality/reports/RESPONSIVE.md. Căile sunt convenții; adaptează-le repository-ului aprobat.

## Quality gate
Viewport, route, stare și rezultat documentate; fără overflow neintenționat; text utilizabil.

## Stop / failure handling
Nu declara device coverage fără test; nu confunda viewport emulat cu dispozitiv real.

## Protocol comun
- Citește `.claude/rules/roman-design.md` și contractul relevant. Dacă nu există, cere informațiile esențiale.
- Implicit AUDIT/PLAN: fără modificări, execuții cu efecte sau instalări înainte de aprobare.
- Verifică disponibilitatea skills, MCP, browser și comenzi; nu presupune existența lor.
- Încarcă numai fișierele necesare; nu copia transcripturi sau secrete. Pentru sarcini importante aplică Architect → Builder → QA independent → Manager.
- Raportează: status PASS/FAIL/BLOCKED/NEEDS_REVIEW; surse, findings, dovezi, modificări propuse, următorul pas. PASS nu înseamnă proiect finalizat.
