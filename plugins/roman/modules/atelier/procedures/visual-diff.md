# Procedură internă — atelier/visual-diff

Referință migrată din visual-diff. Căile către resources/, modules/ și ROUTING.md sunt relative la rădăcina pluginului ROMAN. Nu invoca vechile comenzi; aplică procedura ca referință sub contractul comenzii publice. Plan/review rămân read-only; aprobarea nu se moștenește din acest document.

# visual-diff

**Obiectiv:** Compară implementarea cu Figma și baseline-uri aprobate.

## Input
[argumentul primit de comanda publică]

Design references, build local, browser, viewport/stare deterministe.

## Execuție
1. Fixează browser/OS/font/DPR/viewport, teme, locale, date și reduced-motion; ascunde doar regiuni dinamice aprobate.
2. Capturează referință și implementare la aceeași dimensiune; compară pe secțiuni și în context.
3. Clasifică diferențele: defect, variație acceptabilă, mismatch de mediu, necunoscut; folosește pixel diff dacă disponibil.
4. Prioritizează și retestează numai zonele afectate; nu actualiza baseline fără aprobare independentă.

## Output
quality/screenshots/, quality/diffs/, quality/reports/VISUAL_QA.md. Căile sunt convenții; adaptează-le repository-ului aprobat.

## Quality gate
Fiecare diferență are dovadă, criteriu, severitate și verdict; baseline-urile au versiune și aprobare.

## Stop / failure handling
Dacă referința lipsește, raportează BLOCKED; screenshot din browser nu este automat design aprobat.

## Protocol comun
- Citește `resources/design/rules/roman-design.md` și contractul relevant. Dacă nu există, cere informațiile esențiale.
- Implicit AUDIT/PLAN: fără modificări, execuții cu efecte sau instalări înainte de aprobare.
- Verifică disponibilitatea skills, MCP, browser și comenzi; nu presupune existența lor.
- Încarcă numai fișierele necesare; nu copia transcripturi sau secrete. Pentru sarcini importante aplică Architect → Builder → QA independent → Manager.
- Raportează: status PASS/FAIL/BLOCKED/NEEDS_REVIEW; surse, findings, dovezi, modificări propuse, următorul pas. PASS nu înseamnă proiect finalizat.

## Checklist rapid (modul WF istoric consolidat)
1. Verifică inputurile: Design references, build local, browser, viewport/stare deterministe.
4. Gate: Fiecare diferență are dovadă, criteriu, severitate și verdict; baseline-urile au versiune și aprobare.
5. Output: quality/screenshots/, quality/diffs/, quality/reports/VISUAL_QA.md.
6. Stop: Dacă referința lipsește, raportează BLOCKED; screenshot din browser nu este automat design aprobat.
