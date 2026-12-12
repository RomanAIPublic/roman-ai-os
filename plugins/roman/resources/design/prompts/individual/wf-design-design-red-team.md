# design-red-team

**Obiectiv:** Execută review independent înaintea acceptării.

## Input
[Completează obiectivul și contextul]

Contract, diff, screenshots, teste, evidence ledger.

## Execuție
1. Evaluează independent de explicațiile Builder-ului; începe cu cerințe și dovezi.
2. Caută defecte funcționale, UX, fidelitate, accesibilitate, securitate, performanță și regresii.
3. Pentru fiecare finding oferă ID, severitate, reproducere, cerință, impact și remediere sugerată.
4. Contestă dovezile stale sau incomplete; distinge blocker de îmbunătățire opțională.

## Output
quality/reports/RED_TEAM.md. Căile sunt convenții; adaptează-le repository-ului aprobat.

## Quality gate
Verdict PASS/FAIL/BLOCKED cu dovezi; nicio aprobare proprie pentru modificările Builder-ului.

## Stop / failure handling
Criticul nu modifică implementarea; cere remedieri și reverificare.

## Protocol comun
- Citește `.claude/rules/roman-design.md` și contractul relevant. Dacă nu există, cere informațiile esențiale.
- Implicit AUDIT/PLAN: fără modificări, execuții cu efecte sau instalări înainte de aprobare.
- Verifică disponibilitatea skills, MCP, browser și comenzi; nu presupune existența lor.
- Încarcă numai fișierele necesare; nu copia transcripturi sau secrete. Pentru sarcini importante aplică Architect → Builder → QA independent → Manager.
- Raportează: status PASS/FAIL/BLOCKED/NEEDS_REVIEW; surse, findings, dovezi, modificări propuse, următorul pas. PASS nu înseamnă proiect finalizat.
