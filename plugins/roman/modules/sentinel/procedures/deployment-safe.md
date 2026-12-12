# Procedură internă — sentinel/deployment-safe

Referință migrată din wf-11-deployment-safe. Căile către resources/, modules/ și ROUTING.md sunt relative la rădăcina pluginului ROMAN. Nu invoca vechile comenzi; aplică procedura ca referință sub contractul comenzii publice. Plan/review rămân read-only; aprobarea nu se moștenește din acest document.

# 11. Deployment Safe

## Misiune
Pregătește un deployment controlat, fără publicare neaprobată.

## Argumentul taskului
`[argumentul primit de comanda publică]`

Dacă argumentul este gol, folosește solicitarea curentă a utilizatorului. Nu presupune asset-uri, fișiere, skills sau teste neidentificate.

## Inputul care trebuie verificat
Mediu țintă, strategie release, CI, rollback, migrare DB, owner, ferestre.

## Nivel inițial propus
L3; recalibrează la L0–L3 folosind impactul real, incertitudinea și riscul. Pentru L3 folosește 4 roluri, dar managerul este conversația principală, nu încă o instanță separată.

## Execuție — pași obligați, progresivi
1. Inventariază infrastructura și mediile fără a expune secrete.
2. Construiește un preflight cu verificări de build/test/securitate.
3. Analizează migrarea, compatibilitatea, feature flags și rollback.
4. Solicită aprobare explicită separată pentru fiecare operațiune de deployment.
5. Efectuează pașii acceptați, probează health/smoke checks.
6. Monitorizează rezultatul și pregătește rollback aprobat dacă e necesar.

## Aprobări și operațiuni cu efect
- Discover și planificare READ-ONLY la început. Înainte de orice modificare, arată lista fișierelor/efectelor, beneficiul, riscurile, testele și fallback; așteaptă aprobarea explicită a utilizatorului.
- Înainte de acțiuni externe, publicare, trimitere, deploy sau costuri, cere aprobare distinctă. Nu substitui o recomandare de agent pentru aprobarea umană.
- Nu interpreta invocarea acestui skill drept aprobare de modificare.

## Criticul trebuie să atace explicit
- Migrare ireversibilă.
- Rollback netestat.
- Push către production fără aprobare distinctă.


## Gate de acceptanță
Release autorizat, verificări trecute, istoric și instrucțiuni rollback documentate.

Verifică din trei perspective **diferite**: funcționare/probă, adversarial/riscuri, raportare la cerința clientului. Pentru niveluri mici, o singură revizie compactă poate acoperi perspectivele fără agenți suplimentari.

## Deliverables
RELEASE_PLAN.md, approval log, smoke test and rollback plan.

## Format raport final
`SCOPE / EVIDENCE / DECISIONS / APPROVAL / ACTIONS / TESTS(PASS|FAIL|NOT RUN) / QA / RISK / VERDICT`.
Nu produce jurnale imense și nu atribui scoruri fără date observate. Pentru procedura comună, citește DOAR secțiunile necesare din `resources/workflow-os/docs/OPERATING_PROTOCOL.md`.
