# Procedură internă — atelier/content-engineering

Referință migrată din content-engineering. Căile către resources/, modules/ și ROUTING.md sunt relative la rădăcina pluginului ROMAN. Nu invoca vechile comenzi; aplică procedura ca referință sub contractul comenzii publice. Plan/review rămân read-only; aprobarea nu se moștenește din acest document.

# content-engineering

**Obiectiv:** Structurează copy și date independent de UI.

## Input
[argumentul primit de comanda publică]

Brief, pagini, CTA, dovezi, conținut aprobat, limbi.

## Execuție
1. Mapează copy pe route/section/component; folosește ID-uri stabile.
2. Validează afirmații comerciale, cifre, testimonials, prețuri și date; marchează elementele neconfirmate.
3. Definește title, meta, heading hierarchy, texte erori, formulare și stări goale.
4. Testează texte lungi și traduceri; nu transforma conținutul în placeholders ascunse.

## Output
content/pages/, content/copy.md, content/seo.json. Căile sunt convenții; adaptează-le repository-ului aprobat.

## Quality gate
Nicio afirmație inventată; câmpuri obligatorii prezente; CTA și erori coerente.

## Stop / failure handling
Cere aprobarea copy-ului când necesar; nu publica sau trimite formulare reale.

## Protocol comun
- Citește `resources/design/rules/roman-design.md` și contractul relevant. Dacă nu există, cere informațiile esențiale.
- Implicit AUDIT/PLAN: fără modificări, execuții cu efecte sau instalări înainte de aprobare.
- Verifică disponibilitatea skills, MCP, browser și comenzi; nu presupune existența lor.
- Încarcă numai fișierele necesare; nu copia transcripturi sau secrete. Pentru sarcini importante aplică Architect → Builder → QA independent → Manager.
- Raportează: status PASS/FAIL/BLOCKED/NEEDS_REVIEW; surse, findings, dovezi, modificări propuse, următorul pas. PASS nu înseamnă proiect finalizat.

## Checklist rapid (modul WF istoric consolidat)
1. Verifică inputurile: Brief, pagini, CTA, dovezi, conținut aprobat, limbi.
4. Gate: Nicio afirmație inventată; câmpuri obligatorii prezente; CTA și erori coerente.
5. Output: content/pages/, content/copy.md, content/seo.json.
6. Stop: Cere aprobarea copy-ului când necesar; nu publica sau trimite formulare reale.
