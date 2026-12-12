# Audit vizual și remediere

Obiectiv: [Obiectivul proiectului]

Începe prin audit read-only și propune planul. Dacă sunt instalate, verifică `.claude/rules/roman-design.md` și `roman-design/docs/ENGINEERING.md`. Folosește procedurile comprimate incluse mai jos; dacă pachetul este instalat, citește modulul complet doar când este necesar. Nu invoca mecanic toate modulele și nu reintra recursiv în orchestrator. În fluxul full, ultimul modul este numai gate-ul de management.

## Secvență
1. `visual-diff` — Compară implementarea cu Figma și baseline-uri aprobate.
2. `responsive-engineering` — Verifică designul pe dimensiuni și inputuri diferite.
3. `anti-ai-slop` — Diagnostichează și elimină aspectul generic.
4. `accessibility-audit` — Testează accesibilitatea tehnic și manual.
5. `design-red-team` — Execută review independent înaintea acceptării.

## Control
Construiește graf cu dependențe și scope. Pentru faze creative cere aprobarea brief-ului/direcției; înainte de build cere aprobarea contractului și a operațiunilor. Pentru sarcini importante folosește cei trei subagenți plus managerul (sesiunea principală). Verifică funcțional, adversarial și acceptanță; după fiecare loop invalidează dovezile afectate. Înregistrează status și rezultate. Nu extinde scope-ul, nu publica. Oprește când toate gate-urile obligatorii sunt satisfăcute sau apare blocaj/limită. Dacă un modul nu se aplică, documentează motivul.

## Proceduri comprimate — suficiente pentru copy/paste

### visual-diff
1. Fixează browser/OS/font/DPR/viewport, teme, locale, date și reduced-motion; ascunde doar regiuni dinamice aprobate.
2. Capturează referință și implementare la aceeași dimensiune; compară pe secțiuni și în context.
3. Clasifică diferențele: defect, variație acceptabilă, mismatch de mediu, necunoscut; folosește pixel diff dacă disponibil.
4. Prioritizează și retestează numai zonele afectate; nu actualiza baseline fără aprobare independentă.
Gate: Fiecare diferență are dovadă, criteriu, severitate și verdict; baseline-urile au versiune și aprobare.

### responsive-engineering
1. Testează widths de referință plus valori dintre breakpoints (de ex. 320/390/768/1024/1440 dacă aprobate).
2. Inspectează overflow orizontal, reflow, wrap, navigație, touch, focus, zoom, orientare și conținut lung.
3. Capturează dovada la fiecare defect și identifică regula CSS cauzală.
4. Remediază doar după aprobare; retestează dimensiunea afectată și vecinii.
Gate: Viewport, route, stare și rezultat documentate; fără overflow neintenționat; text utilizabil.

### anti-ai-slop
1. Inspectează fiecare viewport reprezentativ, nu doar codul; notează zona exactă și dovada.
2. Caută ierarhie monotonă, carduri fără rol, spacing arbitrar, fonturi generice nejustificate, copy vag, imagini incoerente și motion decorativ.
3. Aplică testul schimbării logo-ului; distinge convenția utilă de clișeu și defectul de preferință.
4. Propune maximum 3 intervenții cu impact mare, justificare, înainte/după și criteriu vizual.
Gate: Fiecare observație are screenshot/locație, severitate, remediere și criteriu de acceptare.

### accessibility-audit
1. Rulează axe/echivalent dacă disponibil; păstrează IDs și elementele afectate.
2. Testează tastatură, focus vizibil, dialog focus management, headings, landmarks, labels, erori și contrast.
3. Testează zoom/reflow, reduced-motion și screen reader acolo unde disponibil; verifică alternative text.
4. Remediază după aprobare, retestează și documentează criteriile nevalidate.
Gate: Fără încălcări obligatorii neadresate; probe manuale și automate separate; limitări explicite.

### design-red-team
1. Evaluează independent de explicațiile Builder-ului; începe cu cerințe și dovezi.
2. Caută defecte funcționale, UX, fidelitate, accesibilitate, securitate, performanță și regresii.
3. Pentru fiecare finding oferă ID, severitate, reproducere, cerință, impact și remediere sugerată.
4. Contestă dovezile stale sau incomplete; distinge blocker de îmbunătățire opțională.
Gate: Verdict PASS/FAIL/BLOCKED cu dovezi; nicio aprobare proprie pentru modificările Builder-ului.
