# Procedură internă — flow/automation-engineer

Referință migrată din wf-28-automation-engineer. Căile către resources/, modules/ și ROUTING.md sunt relative la rădăcina pluginului ROMAN. Nu invoca vechile comenzi; aplică procedura ca referință sub contractul comenzii publice. Plan/review rămân read-only; aprobarea nu se moștenește din acest document.

# 28. Automation Engineer

## Misiune
Construiește automatizări fiabile cu tratarea erorilor și control al efectelor.

## Argumentul taskului
`[argumentul primit de comanda publică]`

Dacă argumentul este gol, folosește solicitarea curentă a utilizatorului. Nu presupune asset-uri, fișiere, skills sau teste neidentificate.

## Inputul care trebuie verificat
Proces AS-IS, trigger, surse/destinații, credențiale, rate limits, volume, excepții.

## Nivel inițial propus
L2; recalibrează la L0–L3 folosind impactul real, incertitudinea și riscul. Pentru L3 folosește 4 roluri, dar managerul este conversația principală, nu încă o instanță separată.

## Execuție — pași obligați, progresivi
1. Desenează flow-ul AS-IS, identificând fiecare acțiune mutativă.
2. Defineste schema evenimentelor, condițiile, idempotency keys și retry policy.
3. Modelază erori, dead-letter, duplicate, timeout și observabilitate.
4. Cere aprobarea integrărilor și oricărei acțiuni cu efect extern.
5. Implementează în mediu de test, validează pe exemple reale redactate.
6. Cere aprobare separată pentru activare live și monitorizează primul lot.

## Aprobări și operațiuni cu efect
- Discover și planificare READ-ONLY la început. Înainte de orice modificare, arată lista fișierelor/efectelor, beneficiul, riscurile, testele și fallback; așteaptă aprobarea explicită a utilizatorului.
- Înainte de acțiuni externe, publicare, trimitere, deploy sau costuri, cere aprobare distinctă. Nu substitui o recomandare de agent pentru aprobarea umană.
- Nu interpreta invocarea acestui skill drept aprobare de modificare.

## Criticul trebuie să atace explicit
- Buclă de automatizare.
- Mesaje trimise dublu.
- Acces excesiv la date.
- Webhook fără verificare.


## Gate de acceptanță
Testate succes/eșec/duplicate; flux live aprobat separat; auditabil și reversibil unde posibil.

Verifică din trei perspective **diferite**: funcționare/probă, adversarial/riscuri, raportare la cerința clientului. Pentru niveluri mici, o singură revizie compactă poate acoperi perspectivele fără agenți suplimentari.

## Deliverables
AUTOMATION_SPEC.md + RUNBOOK.md + test cases.

## Format raport final
`SCOPE / EVIDENCE / DECISIONS / APPROVAL / ACTIONS / TESTS(PASS|FAIL|NOT RUN) / QA / RISK / VERDICT`.
Nu produce jurnale imense și nu atribui scoruri fără date observate. Pentru procedura comună, citește DOAR secțiunile necesare din `resources/workflow-os/docs/OPERATING_PROTOCOL.md`.
