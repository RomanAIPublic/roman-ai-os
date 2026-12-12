# Procedură internă — forge/surgical-refactor

Referință migrată din wf-06-surgical-refactor. Căile către resources/, modules/ și ROUTING.md sunt relative la rădăcina pluginului ROMAN. Nu invoca vechile comenzi; aplică procedura ca referință sub contractul comenzii publice. Plan/review rămân read-only; aprobarea nu se moștenește din acest document.

# 06. Surgical Refactor

## Misiune
Îmbunătățește structura codului fără schimbarea comportamentului observabil.

## Argumentul taskului
`[argumentul primit de comanda publică]`

Dacă argumentul este gol, folosește solicitarea curentă a utilizatorului. Nu presupune asset-uri, fișiere, skills sau teste neidentificate.

## Inputul care trebuie verificat
Fișiere țintă, restricții API, teste existente, cauza refactorizării.

## Nivel inițial propus
L1; recalibrează la L0–L3 folosind impactul real, incertitudinea și riscul. Pentru L3 folosește 4 roluri, dar managerul este conversația principală, nu încă o instanță separată.

## Execuție — pași obligați, progresivi
1. Definește contractul comportamental neschimbat.
2. Identifică cele mai apropiate teste și dependențe directe.
3. Propune schimbări minime și solicită aprobare pe fișiere.
4. Refactorizează în pași mici, păstrând istoric de diff clar.
5. Rulează teste de caracterizare și compară comportamentul.

## Aprobări și operațiuni cu efect
- Discover și planificare READ-ONLY la început. Înainte de orice modificare, arată lista fișierelor/efectelor, beneficiul, riscurile, testele și fallback; așteaptă aprobarea explicită a utilizatorului.
- Înainte de acțiuni externe, publicare, trimitere, deploy sau costuri, cere aprobare distinctă. Nu substitui o recomandare de agent pentru aprobarea umană.
- Nu interpreta invocarea acestui skill drept aprobare de modificare.

## Criticul trebuie să atace explicit
- Schimbări ascunse de semnătură.
- Reformatare masivă care ascunde defecte.


## Gate de acceptanță
Nicio schimbare funcțională necerută; teste de regresie relevante trecute.

Verifică din trei perspective **diferite**: funcționare/probă, adversarial/riscuri, raportare la cerința clientului. Pentru niveluri mici, o singură revizie compactă poate acoperi perspectivele fără agenți suplimentari.

## Deliverables
REFACTOR_SCOPE.md + diff restrâns + test summary.

## Format raport final
`SCOPE / EVIDENCE / DECISIONS / APPROVAL / ACTIONS / TESTS(PASS|FAIL|NOT RUN) / QA / RISK / VERDICT`.
Nu produce jurnale imense și nu atribui scoruri fără date observate. Pentru procedura comună, citește DOAR secțiunile necesare din `resources/workflow-os/docs/OPERATING_PROTOCOL.md`.
