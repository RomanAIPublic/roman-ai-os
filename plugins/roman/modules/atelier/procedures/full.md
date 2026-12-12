# Procedură internă — atelier/full

Referință migrată din wf-design-full. Căile către resources/, modules/ și ROUTING.md sunt relative la rădăcina pluginului ROMAN. Nu invoca vechile comenzi; aplică procedura ca referință sub contractul comenzii publice. Plan/review rămân read-only; aprobarea nu se moștenește din acest document.

# Proiect complet

Obiectiv: [argumentul primit de comanda publică]

Începe prin audit read-only și propune planul. Verifică `resources/design/rules/roman-design.md` și `resources/design/roman-design/docs/ENGINEERING.md`. Citește numai modulele necesare, individual, din `modules/atelier/procedures/<modul>.md`; nu invoca mecanic toate modulele și nu reintra recursiv în orchestrator. În fluxul full, ultimul modul este numai gate-ul de management.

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
