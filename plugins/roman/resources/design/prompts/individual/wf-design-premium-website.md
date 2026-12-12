# premium-website

**Obiectiv:** Orchestrează proiectul premium de la brief la handoff.

## Input
[Completează obiectivul și contextul]

Obiectiv, proiect, materiale, permisiuni, buget și termen.

## Execuție
1. Inventariază harness-ul și repository-ul; clasifică taskul L0–L3 și propune contractul.
2. Execută fazele discovery → creative → design → contract → build → visual/functional QA → release.
3. Construiește DAG, delegă rolurile și citește modulele doar la faza relevantă; folosește loop și evidence ledger.
4. Cere aprobări la brief, direcție, contract, modificări și release; verifică finalul independent.

## Output
context/, design/, content/, quality/, .design-harness/ și implementarea autorizată. Căile sunt convenții; adaptează-le repository-ului aprobat.

## Quality gate
Toate cerințele obligatorii acceptate, dovezi fresh, gate extern și raport final; nu declara succes subiectiv.

## Stop / failure handling
Oprește la completare, blocaj sau buget; nu publica automat.

## Protocol comun
- Citește `.claude/rules/roman-design.md` și contractul relevant. Dacă nu există, cere informațiile esențiale.
- Implicit AUDIT/PLAN: fără modificări, execuții cu efecte sau instalări înainte de aprobare.
- Verifică disponibilitatea skills, MCP, browser și comenzi; nu presupune existența lor.
- Încarcă numai fișierele necesare; nu copia transcripturi sau secrete. Pentru sarcini importante aplică Architect → Builder → QA independent → Manager.
- Raportează: status PASS/FAIL/BLOCKED/NEEDS_REVIEW; surse, findings, dovezi, modificări propuse, următorul pas. PASS nu înseamnă proiect finalizat.
