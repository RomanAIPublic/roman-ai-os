# Procedură internă — nocturne/design-overnight

Referință migrată din wf-design-overnight. Căile către resources/, modules/ și ROUTING.md sunt relative la rădăcina pluginului ROMAN. Nu invoca vechile comenzi; aplică procedura ca referință sub contractul comenzii publice. Plan/review rămân read-only; aprobarea nu se moștenește din acest document.

# Build autonom numai după contract aprobat

Obiectiv: [argumentul primit de comanda publică]

Începe prin audit read-only și propune planul. Verifică `resources/design/rules/roman-design.md` și `resources/design/roman-design/docs/ENGINEERING.md`. Citește numai modulele necesare, individual, din `modules/atelier/procedures/<modul>.md`; nu invoca mecanic toate modulele și nu reintra recursiv în orchestrator. În fluxul full, ultimul modul este numai gate-ul de management.

## Secvență
1. `design-contract` — Îngheață specificația de implementare.
2. `component-engineering` — Implementează componente robuste pe contract.
3. `responsive-engineering` — Verifică designul pe dimensiuni și inputuri diferite.
4. `visual-diff` — Compară implementarea cu Figma și baseline-uri aprobate.
5. `accessibility-audit` — Testează accesibilitatea tehnic și manual.
6. `design-red-team` — Execută review independent înaintea acceptării.

## Control
Construiește graf cu dependențe și scope. Pentru faze creative cere aprobarea brief-ului/direcției; înainte de build cere aprobarea contractului și a operațiunilor. Pentru sarcini importante folosește cei trei subagenți plus managerul (sesiunea principală). Verifică funcțional, adversarial și acceptanță; după fiecare loop invalidează dovezile afectate. Înregistrează status și rezultate. Nu extinde scope-ul, nu publica. Oprește când toate gate-urile obligatorii sunt satisfăcute sau apare blocaj/limită. Dacă un modul nu se aplică, documentează motivul.
Pentru overnight, citește `resources/design/roman-design/docs/OVERNIGHT.md`. Dacă nu există supervisor testat, nu porni nesupravegheat.
