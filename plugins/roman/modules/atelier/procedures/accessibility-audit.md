# Procedură internă — atelier/accessibility-audit

Referință migrată din accessibility-audit. Căile către resources/, modules/ și ROUTING.md sunt relative la rădăcina pluginului ROMAN. Nu invoca vechile comenzi; aplică procedura ca referință sub contractul comenzii publice. Plan/review rămân read-only; aprobarea nu se moștenește din acest document.

# accessibility-audit

**Obiectiv:** Testează accesibilitatea tehnic și manual.

## Input
[argumentul primit de comanda publică]

Pagini, stări, cerință WCAG (implicit țintă propusă 2.2 AA), browser.

## Execuție
1. Rulează axe/echivalent dacă disponibil; păstrează IDs și elementele afectate.
2. Testează tastatură, focus vizibil, dialog focus management, headings, landmarks, labels, erori și contrast.
3. Testează zoom/reflow, reduced-motion și screen reader acolo unde disponibil; verifică alternative text.
4. Remediază după aprobare, retestează și documentează criteriile nevalidate.

## Output
quality/reports/ACCESSIBILITY.md. Căile sunt convenții; adaptează-le repository-ului aprobat.

## Quality gate
Fără încălcări obligatorii neadresate; probe manuale și automate separate; limitări explicite.

## Stop / failure handling
Un scan automat nu dovedește conformitate WCAG; nu ascunde încălcări prin excluderi arbitrare.

## Protocol comun
- Citește `resources/design/rules/roman-design.md` și contractul relevant. Dacă nu există, cere informațiile esențiale.
- Implicit AUDIT/PLAN: fără modificări, execuții cu efecte sau instalări înainte de aprobare.
- Verifică disponibilitatea skills, MCP, browser și comenzi; nu presupune existența lor.
- Încarcă numai fișierele necesare; nu copia transcripturi sau secrete. Pentru sarcini importante aplică Architect → Builder → QA independent → Manager.
- Raportează: status PASS/FAIL/BLOCKED/NEEDS_REVIEW; surse, findings, dovezi, modificări propuse, următorul pas. PASS nu înseamnă proiect finalizat.

## Checklist rapid (modul WF istoric consolidat)
1. Verifică inputurile: Pagini, stări, cerință WCAG (implicit țintă propusă 2.2 AA), browser.
4. Gate: Fără încălcări obligatorii neadresate; probe manuale și automate separate; limitări explicite.
5. Output: quality/reports/ACCESSIBILITY.md.
6. Stop: Un scan automat nu dovedește conformitate WCAG; nu ascunde încălcări prin excluderi arbitrare.
