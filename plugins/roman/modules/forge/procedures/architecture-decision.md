# Procedură internă — forge/architecture-decision

Referință migrată din wf-05-architecture-decision. Căile către resources/, modules/ și ROUTING.md sunt relative la rădăcina pluginului ROMAN. Nu invoca vechile comenzi; aplică procedura ca referință sub contractul comenzii publice. Plan/review rămân read-only; aprobarea nu se moștenește din acest document.

# 05. Architecture Decision Record

## Misiune
Ia decizii de arhitectură cu compromisuri explicit evaluate.

## Argumentul taskului
`[argumentul primit de comanda publică]`

Dacă argumentul este gol, folosește solicitarea curentă a utilizatorului. Nu presupune asset-uri, fișiere, skills sau teste neidentificate.

## Inputul care trebuie verificat
Cerințe de scalare, disponibilitate, constrângeri, cost, mentenanță, contextul existent.

## Nivel inițial propus
L3; recalibrează la L0–L3 folosind impactul real, incertitudinea și riscul. Pentru L3 folosește 4 roluri, dar managerul este conversația principală, nu încă o instanță separată.

## Execuție — pași obligați, progresivi
1. Formulează problema și parametrii decizionali verificabili.
2. Extrage infrastructura și convențiile reale înainte de a propune înlocuiri.
3. Compară 2–4 opțiuni inclusiv păstrarea designului actual.
4. Evaluează complexitate operațională, reversibilitate, cost și riscuri.
5. Criticul caută scenarii de eșec; manager cere decizie umană.
6. Documentează ADR și planul de migrare; nu implementa înainte de accept.

## Aprobări și operațiuni cu efect
- Discover și planificare READ-ONLY la început. Înainte de orice modificare, arată lista fișierelor/efectelor, beneficiul, riscurile, testele și fallback; așteaptă aprobarea explicită a utilizatorului.
- Înainte de acțiuni externe, publicare, trimitere, deploy sau costuri, cere aprobare distinctă. Nu substitui o recomandare de agent pentru aprobarea umană.
- Nu interpreta invocarea acestui skill drept aprobare de modificare.

## Criticul trebuie să atace explicit
- Supraproiectare.
- Vendor lock-in nedeclarat.
- Afirmații de performanță fără benchmark.


## Gate de acceptanță
ADR cu alternative, dovezi și compromisuri; decizie aprobată și criterii de revizuire.

Verifică din trei perspective **diferite**: funcționare/probă, adversarial/riscuri, raportare la cerința clientului. Pentru niveluri mici, o singură revizie compactă poate acoperi perspectivele fără agenți suplimentari.

## Deliverables
ADR-XXX.md + risks + migration strategy.

## Format raport final
`SCOPE / EVIDENCE / DECISIONS / APPROVAL / ACTIONS / TESTS(PASS|FAIL|NOT RUN) / QA / RISK / VERDICT`.
Nu produce jurnale imense și nu atribui scoruri fără date observate. Pentru procedura comună, citește DOAR secțiunile necesare din `resources/workflow-os/docs/OPERATING_PROTOCOL.md`.
