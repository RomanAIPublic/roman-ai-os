# anti-ai-slop

**Obiectiv:** Diagnostichează și elimină aspectul generic.

## Input
[Completează obiectivul și contextul]

Direcție aprobată, screenshoturi sau mockupuri, pagini și obiective.

## Execuție
1. Inspectează fiecare viewport reprezentativ, nu doar codul; notează zona exactă și dovada.
2. Caută ierarhie monotonă, carduri fără rol, spacing arbitrar, fonturi generice nejustificate, copy vag, imagini incoerente și motion decorativ.
3. Aplică testul schimbării logo-ului; distinge convenția utilă de clișeu și defectul de preferință.
4. Propune maximum 3 intervenții cu impact mare, justificare, înainte/după și criteriu vizual.

## Output
quality/reports/ANTI_SLOP.md. Căile sunt convenții; adaptează-le repository-ului aprobat.

## Quality gate
Fiecare observație are screenshot/locație, severitate, remediere și criteriu de acceptare.

## Stop / failure handling
Nu interzice automat gradients/cards; nu modifica direcția fără aprobare.

## Protocol comun
- Citește `.claude/rules/roman-design.md` și contractul relevant. Dacă nu există, cere informațiile esențiale.
- Implicit AUDIT/PLAN: fără modificări, execuții cu efecte sau instalări înainte de aprobare.
- Verifică disponibilitatea skills, MCP, browser și comenzi; nu presupune existența lor.
- Încarcă numai fișierele necesare; nu copia transcripturi sau secrete. Pentru sarcini importante aplică Architect → Builder → QA independent → Manager.
- Raportează: status PASS/FAIL/BLOCKED/NEEDS_REVIEW; surse, findings, dovezi, modificări propuse, următorul pas. PASS nu înseamnă proiect finalizat.
