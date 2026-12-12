# Proiect complet

Obiectiv: [Obiectivul proiectului]

Începe prin audit read-only și propune planul. Dacă sunt instalate, verifică `.claude/rules/roman-design.md` și `roman-design/docs/ENGINEERING.md`. Folosește procedurile comprimate incluse mai jos; dacă pachetul este instalat, citește modulul complet doar când este necesar. Nu invoca mecanic toate modulele și nu reintra recursiv în orchestrator. În fluxul full, ultimul modul este numai gate-ul de management.

## Secvență
1. `client-discovery` — Transformă brief-ul într-un contract de business.
2. `competitor-research` — Cercetează piața și diferențierea fără copiere.
3. `creative-direction` — Definește o direcție artistică specifică brandului.
4. `design-system` — Construiește tokens semantici și componente consistente.
5. `figma-to-spec` — Transformă Figma în specificații tehnice verificabile.
6. `content-engineering` — Structurează copy și date independent de UI.
7. `asset-engineering` — Organizează și optimizează resurse vizuale.
8. `design-contract` — Îngheață specificația de implementare.
9. `component-engineering` — Implementează componente robuste pe contract.
10. `responsive-engineering` — Verifică designul pe dimensiuni și inputuri diferite.
11. `visual-diff` — Compară implementarea cu Figma și baseline-uri aprobate.
12. `accessibility-audit` — Testează accesibilitatea tehnic și manual.
13. `anti-ai-slop` — Diagnostichează și elimină aspectul generic.
14. `design-red-team` — Execută review independent înaintea acceptării.
15. `premium-website` — Orchestrează proiectul premium de la brief la handoff.

## Control
Construiește graf cu dependențe și scope. Pentru faze creative cere aprobarea brief-ului/direcției; înainte de build cere aprobarea contractului și a operațiunilor. Pentru sarcini importante folosește cei trei subagenți plus managerul (sesiunea principală). Verifică funcțional, adversarial și acceptanță; după fiecare loop invalidează dovezile afectate. Înregistrează status și rezultate. Nu extinde scope-ul, nu publica. Oprește când toate gate-urile obligatorii sunt satisfăcute sau apare blocaj/limită. Dacă un modul nu se aplică, documentează motivul.

## Proceduri comprimate — suficiente pentru copy/paste

### client-discovery
1. Identifică obiectivul comercial, conversia primară, segmentele și journey-ul.
2. Inventariază paginile, funcționalitățile, conținutul, accesibilitatea, limbile și aprobatorii.
3. Separă faptele confirmate de ipoteze; formulează numai întrebări cu impact asupra scope-ului.
4. Definește cerințe R-001 etc., criterii măsurabile, excluderi, riscuri și dependențe.
Gate: Fiecare cerință are sursă, prioritate, criteriu și proprietar; conversia primară este explicită.

### competitor-research
1. Verifică URL-urile și data consultării folosind browser/web aprobat; în lipsa accesului marchează necunoscut.
2. Compară ofertă, poziționare, CTA, ierarhie, dovezi, ton, UX și limbaj vizual.
3. Notează ce funcționează, convenții utile și clișee; separă observația de ipoteza de conversie.
4. Formulează 3 oportunități specifice brandului, cu justificare și risc.
Gate: Surse și dată pentru afirmații externe; nicio performanță inventată; fără copiere de asset sau layout.

### creative-direction
1. Construiește 3 direcții cu diferențe reale de concept, grid, tipografie, imagery, motion și ton.
2. Pentru fiecare definește un exemplu de hero, o regulă de compoziție, un risc și o legătură cu obiectivul comercial.
3. Compară pe relevanță, distinctivitate, claritate, accesibilitate, performanță și cost de producție.
4. Selectează prin aprobare umană; documentează motivul și ce nu trebuie copiat.
Gate: Testul schimbării logo-ului, ierarhie clară, referințe cu proveniență și direcție aprobată.

### design-system
1. Definește primitive și roluri semantice, light/dark numai dacă necesar; verifică contrastul.
2. Definește scale de tipografie, spacing, radius, grid, breakpoints, motion și reduced-motion.
3. Mapează variabile Figma la CSS/TS; include focus, disabled, hover, error, loading.
4. Definește excepții documentate cu motiv și scope; nu forța fiecare proiect într-o singură scală.
Gate: Referințe tokens valide, fără cicluri; roluri cu contrast verificat; stări și responsive definite.

### figma-to-spec
1. Inventariază dacă există MCP Figma; folosește doar instrumente disponibile; alternativ exporturi PNG și măsurători furnizate.
2. Identifică frame-uri, dimensiuni, constraints, auto-layout, variabile, componente, variante și asset-uri.
3. Mapează fiecare secțiune la componentă și reguli responsive; marchează explicit ce nu este determinabil din imagine.
4. Rezolvă contradicțiile spec vs design cu aprobatorul; salvează referința, versiunea și viewportul.
Gate: Trasabilitate node/frame → componentă → criteriu; stările lipsă marcate UNKNOWN.

### content-engineering
1. Mapează copy pe route/section/component; folosește ID-uri stabile.
2. Validează afirmații comerciale, cifre, testimonials, prețuri și date; marchează elementele neconfirmate.
3. Definește title, meta, heading hierarchy, texte erori, formulare și stări goale.
4. Testează texte lungi și traduceri; nu transforma conținutul în placeholders ascunse.
Gate: Nicio afirmație inventată; câmpuri obligatorii prezente; CTA și erori coerente.

### asset-engineering
1. Inventariază fișiere, origine, titular/licență, drept de redistribuire, format, dimensiuni și utilizări.
2. Definește crop, aspect ratio, focal point, alt text și variante responsive; SVG tratează ca date neîncrezătoare.
3. Propune optimizare WebP/AVIF, SVG, font subset sau video poster numai dacă justificat; păstrează originalele.
4. Verifică referințele, dimensiunile, fallback, încărcarea lazy și impactul asupra layout.
Gate: Nu lipsesc asset-uri obligatorii; proveniență și drepturi verificate; referințe valide.

### design-contract
1. Leagă cerințele R-* de pagini, componente, tokens, stări, viewporturi și teste.
2. Definește prioritatea documentelor, excepțiile aprobate, comportamentul, SEO, performanța și accesibilitatea.
3. Definește baseline-uri vizuale, toleranțe și ce diferențe sunt acceptate; documentează aprobatorul.
4. Verifică conflictele și cere clarificări pentru date care modifică designul sau produsul.
Gate: Toate cerințele obligatorii au teste sau acceptare umană explicită; scope și surse versionate.

### component-engineering
1. Identifică interfețele și componentele existente; planifică diff minim și ownership.
2. Implementează semantic, reutilizabil, cu tokens, stări și comportament responsive; respectă server/client boundaries.
3. Adaugă teste pentru stări și interacțiuni; verifică lint/typecheck/build disponibile.
4. Livrează diff, comenzi, rezultate și dependențe invalidate; nu extinde scope-ul.
Gate: Teste relevante executate, contract respectat, fără cod mort sau workaround neaprobat.

### responsive-engineering
1. Testează widths de referință plus valori dintre breakpoints (de ex. 320/390/768/1024/1440 dacă aprobate).
2. Inspectează overflow orizontal, reflow, wrap, navigație, touch, focus, zoom, orientare și conținut lung.
3. Capturează dovada la fiecare defect și identifică regula CSS cauzală.
4. Remediază doar după aprobare; retestează dimensiunea afectată și vecinii.
Gate: Viewport, route, stare și rezultat documentate; fără overflow neintenționat; text utilizabil.

### visual-diff
1. Fixează browser/OS/font/DPR/viewport, teme, locale, date și reduced-motion; ascunde doar regiuni dinamice aprobate.
2. Capturează referință și implementare la aceeași dimensiune; compară pe secțiuni și în context.
3. Clasifică diferențele: defect, variație acceptabilă, mismatch de mediu, necunoscut; folosește pixel diff dacă disponibil.
4. Prioritizează și retestează numai zonele afectate; nu actualiza baseline fără aprobare independentă.
Gate: Fiecare diferență are dovadă, criteriu, severitate și verdict; baseline-urile au versiune și aprobare.

### accessibility-audit
1. Rulează axe/echivalent dacă disponibil; păstrează IDs și elementele afectate.
2. Testează tastatură, focus vizibil, dialog focus management, headings, landmarks, labels, erori și contrast.
3. Testează zoom/reflow, reduced-motion și screen reader acolo unde disponibil; verifică alternative text.
4. Remediază după aprobare, retestează și documentează criteriile nevalidate.
Gate: Fără încălcări obligatorii neadresate; probe manuale și automate separate; limitări explicite.

### anti-ai-slop
1. Inspectează fiecare viewport reprezentativ, nu doar codul; notează zona exactă și dovada.
2. Caută ierarhie monotonă, carduri fără rol, spacing arbitrar, fonturi generice nejustificate, copy vag, imagini incoerente și motion decorativ.
3. Aplică testul schimbării logo-ului; distinge convenția utilă de clișeu și defectul de preferință.
4. Propune maximum 3 intervenții cu impact mare, justificare, înainte/după și criteriu vizual.
Gate: Fiecare observație are screenshot/locație, severitate, remediere și criteriu de acceptare.

### design-red-team
1. Evaluează independent de explicațiile Builder-ului; începe cu cerințe și dovezi.
2. Caută defecte funcționale, UX, fidelitate, accesibilitate, securitate, performanță și regresii.
3. Pentru fiecare finding oferă ID, severitate, reproducere, cerință, impact și remediere sugerată.
4. Contestă dovezile stale sau incomplete; distinge blocker de îmbunătățire opțională.
Gate: Verdict PASS/FAIL/BLOCKED cu dovezi; nicio aprobare proprie pentru modificările Builder-ului.

### premium-website
Verifică exclusiv final gate: cerințe, dovezi, aprobări, blockers, raport și oprire.
Gate: Toate cerințele obligatorii acceptate, dovezi fresh, gate extern și raport final; nu declara succes subiectiv.
