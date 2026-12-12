# Procedură internă — command/delivery-manager

Referință migrată din wf-25-delivery-manager. Căile către resources/, modules/ și ROUTING.md sunt relative la rădăcina pluginului ROMAN. Nu invoca vechile comenzi; aplică procedura ca referință sub contractul comenzii publice. Plan/review rămân read-only; aprobarea nu se moștenește din acest document.

# 25. Delivery Manager

## Misiune
Controlează execuția, reviziile și predarea proiectelor client.

## Argumentul taskului
`[argumentul primit de comanda publică]`

Dacă argumentul este gol, folosește solicitarea curentă a utilizatorului. Nu presupune asset-uri, fișiere, skills sau teste neidentificate.

## Inputul care trebuie verificat
Scope aprobat, backlog, buget de efort, milestones, dependențe, acceptance criteria.

## Nivel inițial propus
L2; recalibrează la L0–L3 folosind impactul real, incertitudinea și riscul. Pentru L3 folosește 4 roluri, dar managerul este conversația principală, nu încă o instanță separată.

## Execuție — pași obligați, progresivi
1. Construiește task graph cu dependențe, ownership și milestones.
2. Alege nivelul de agenți proporțional cu riscul fiecărui task.
3. Prezintă următorul lot de modificări și cere aprobarea.
4. Urmărește dovezi pentru fiecare livrabil și blocaj.
5. Rulează QA și reconciliază scope-ul înainte de handoff.
6. Livrează raport de schimbări și deschide separat requesturile noi.

## Aprobări și operațiuni cu efect
- Discover și planificare READ-ONLY la început. Înainte de orice modificare, arată lista fișierelor/efectelor, beneficiul, riscurile, testele și fallback; așteaptă aprobarea explicită a utilizatorului.
- Înainte de acțiuni externe, publicare, trimitere, deploy sau costuri, cere aprobare distinctă. Nu substitui o recomandare de agent pentru aprobarea umană.
- Nu interpreta invocarea acestui skill drept aprobare de modificare.

## Criticul trebuie să atace explicit
- WIP excesiv.
- Livrări fără teste.
- Schimbări de scope acceptate implicit.


## Gate de acceptanță
Livrabilele acceptate legate de criterii; risc și cost documentate.

Verifică din trei perspective **diferite**: funcționare/probă, adversarial/riscuri, raportare la cerința clientului. Pentru niveluri mici, o singură revizie compactă poate acoperi perspectivele fără agenți suplimentari.

## Deliverables
DELIVERY_PLAN.md + status + acceptance checklist.

## Format raport final
`SCOPE / EVIDENCE / DECISIONS / APPROVAL / ACTIONS / TESTS(PASS|FAIL|NOT RUN) / QA / RISK / VERDICT`.
Nu produce jurnale imense și nu atribui scoruri fără date observate. Pentru procedura comună, citește DOAR secțiunile necesare din `resources/workflow-os/docs/OPERATING_PROTOCOL.md`.
