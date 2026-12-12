# Procedură internă — atelier/asset-engineering

Referință migrată din asset-engineering. Căile către resources/, modules/ și ROUTING.md sunt relative la rădăcina pluginului ROMAN. Nu invoca vechile comenzi; aplică procedura ca referință sub contractul comenzii publice. Plan/review rămân read-only; aprobarea nu se moștenește din acest document.

# asset-engineering

**Obiectiv:** Organizează și optimizează resurse vizuale.

## Input
[argumentul primit de comanda publică]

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
- Citește `resources/design/rules/roman-design.md` și contractul relevant. Dacă nu există, cere informațiile esențiale.
- Implicit AUDIT/PLAN: fără modificări, execuții cu efecte sau instalări înainte de aprobare.
- Verifică disponibilitatea skills, MCP, browser și comenzi; nu presupune existența lor.
- Încarcă numai fișierele necesare; nu copia transcripturi sau secrete. Pentru sarcini importante aplică Architect → Builder → QA independent → Manager.
- Raportează: status PASS/FAIL/BLOCKED/NEEDS_REVIEW; surse, findings, dovezi, modificări propuse, următorul pas. PASS nu înseamnă proiect finalizat.

## Checklist rapid (modul WF istoric consolidat)
1. Verifică inputurile: Asset-uri furnizate, licențe, dimensiuni, direcție vizuală.
4. Gate: Nu lipsesc asset-uri obligatorii; proveniență și drepturi verificate; referințe valide.
5. Output: content/assets.json, quality/reports/ASSETS.md.
6. Stop: Nu include resurse nelicențiate sau secrete în export; nu descărca asset-uri fără permisiune.
