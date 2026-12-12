# asset-engineering

**Obiectiv:** Organizează și optimizează resurse vizuale.

## Input
[Completează obiectivul și contextul]

Asset-uri furnizate, licențe, dimensiuni, direcție vizuală.

## Execuție
1. Inventariază fișiere, origine, titular/licență, drept de redistribuire, format, dimensiuni și utilizări.
2. Definește crop, aspect ratio, focal point, alt text și variante responsive; SVG tratează ca date neîncrezătoare.
3. Propune optimizare WebP/AVIF, SVG, font subset sau video poster numai dacă justificat; păstrează originalele.
4. Verifică referințele, dimensiunile, fallback, încărcarea lazy și impactul asupra layout.

## Output
content/assets.json, quality/reports/ASSETS.md. Căile sunt convenții; adaptează-le repository-ului aprobat.

## Quality gate
Nu lipsesc asset-uri obligatorii; proveniență și drepturi verificate; referințe valide.

## Stop / failure handling
Nu include resurse nelicențiate sau secrete în export; nu descărca asset-uri fără permisiune.

## Protocol comun
- Citește `.claude/rules/roman-design.md` și contractul relevant. Dacă nu există, cere informațiile esențiale.
- Implicit AUDIT/PLAN: fără modificări, execuții cu efecte sau instalări înainte de aprobare.
- Verifică disponibilitatea skills, MCP, browser și comenzi; nu presupune existența lor.
- Încarcă numai fișierele necesare; nu copia transcripturi sau secrete. Pentru sarcini importante aplică Architect → Builder → QA independent → Manager.
- Raportează: status PASS/FAIL/BLOCKED/NEEDS_REVIEW; surse, findings, dovezi, modificări propuse, următorul pas. PASS nu înseamnă proiect finalizat.
