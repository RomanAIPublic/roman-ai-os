# Procedură internă — atelier/competitor-research

Referință migrată din competitor-research. Căile către resources/, modules/ și ROUTING.md sunt relative la rădăcina pluginului ROMAN. Nu invoca vechile comenzi; aplică procedura ca referință sub contractul comenzii publice. Plan/review rămân read-only; aprobarea nu se moștenește din acest document.

# competitor-research

**Obiectiv:** Cercetează piața și diferențierea fără copiere.

## Input
[argumentul primit de comanda publică]

Brief aprobat, piață, segment, 3–5 competitori reali sau surse furnizate.

## Execuție
1. Verifică URL-urile și data consultării folosind browser/web aprobat; în lipsa accesului marchează necunoscut.
2. Compară ofertă, poziționare, CTA, ierarhie, dovezi, ton, UX și limbaj vizual.
3. Notează ce funcționează, convenții utile și clișee; separă observația de ipoteza de conversie.
4. Formulează 3 oportunități specifice brandului, cu justificare și risc.

## Output
context/COMPETITOR_RESEARCH.md. Căile sunt convenții; adaptează-le repository-ului aprobat.

## Quality gate
Surse și dată pentru afirmații externe; nicio performanță inventată; fără copiere de asset sau layout.

## Stop / failure handling
Oprește cercetarea când există suficiente dovezi pentru direcții distincte; nu face scraping masiv.

## Protocol comun
- Citește `resources/design/rules/roman-design.md` și contractul relevant. Dacă nu există, cere informațiile esențiale.
- Implicit AUDIT/PLAN: fără modificări, execuții cu efecte sau instalări înainte de aprobare.
- Verifică disponibilitatea skills, MCP, browser și comenzi; nu presupune existența lor.
- Încarcă numai fișierele necesare; nu copia transcripturi sau secrete. Pentru sarcini importante aplică Architect → Builder → QA independent → Manager.
- Raportează: status PASS/FAIL/BLOCKED/NEEDS_REVIEW; surse, findings, dovezi, modificări propuse, următorul pas. PASS nu înseamnă proiect finalizat.

## Checklist rapid (modul WF istoric consolidat)
1. Verifică inputurile: Brief aprobat, piață, segment, 3–5 competitori reali sau surse furnizate.
4. Gate: Surse și dată pentru afirmații externe; nicio performanță inventată; fără copiere de asset sau layout.
5. Output: context/COMPETITOR_RESEARCH.md.
6. Stop: Oprește cercetarea când există suficiente dovezi pentru direcții distincte; nu face scraping masiv.
