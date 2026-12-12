# Procedură internă — atelier/figma-to-spec

Referință migrată din figma-to-spec. Căile către resources/, modules/ și ROUTING.md sunt relative la rădăcina pluginului ROMAN. Nu invoca vechile comenzi; aplică procedura ca referință sub contractul comenzii publice. Plan/review rămân read-only; aprobarea nu se moștenește din acest document.

# figma-to-spec

**Obiectiv:** Transformă Figma în specificații tehnice verificabile.

## Input
[argumentul primit de comanda publică]

Link + node ID sau exporturi aprobate; acces Figma autorizat.

## Execuție
1. Inventariază dacă există MCP Figma; folosește doar instrumente disponibile; alternativ exporturi PNG și măsurători furnizate.
2. Identifică frame-uri, dimensiuni, constraints, auto-layout, variabile, componente, variante și asset-uri.
3. Mapează fiecare secțiune la componentă și reguli responsive; marchează explicit ce nu este determinabil din imagine.
4. Rezolvă contradicțiile spec vs design cu aprobatorul; salvează referința, versiunea și viewportul.

## Output
design/FIGMA_MAP.md, design/components/*.md, design/references/. Căile sunt convenții; adaptează-le repository-ului aprobat.

## Quality gate
Trasabilitate node/frame → componentă → criteriu; stările lipsă marcate UNKNOWN.

## Stop / failure handling
Nu promite fidelitate pixel-perfect dacă lipsesc sursele; nu edita Figma fără acord.

## Protocol comun
- Citește `resources/design/rules/roman-design.md` și contractul relevant. Dacă nu există, cere informațiile esențiale.
- Implicit AUDIT/PLAN: fără modificări, execuții cu efecte sau instalări înainte de aprobare.
- Verifică disponibilitatea skills, MCP, browser și comenzi; nu presupune existența lor.
- Încarcă numai fișierele necesare; nu copia transcripturi sau secrete. Pentru sarcini importante aplică Architect → Builder → QA independent → Manager.
- Raportează: status PASS/FAIL/BLOCKED/NEEDS_REVIEW; surse, findings, dovezi, modificări propuse, următorul pas. PASS nu înseamnă proiect finalizat.

## Checklist rapid (modul WF istoric consolidat)
1. Verifică inputurile: Link + node ID sau exporturi aprobate; acces Figma autorizat.
4. Gate: Trasabilitate node/frame → componentă → criteriu; stările lipsă marcate UNKNOWN.
5. Output: design/FIGMA_MAP.md, design/components/*.md, design/references/.
6. Stop: Nu promite fidelitate pixel-perfect dacă lipsesc sursele; nu edita Figma fără acord.
