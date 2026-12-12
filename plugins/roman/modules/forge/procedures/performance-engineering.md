# Procedură internă — forge/performance-engineering

Referință migrată din wf-08-performance-engineering. Căile către resources/, modules/ și ROUTING.md sunt relative la rădăcina pluginului ROMAN. Nu invoca vechile comenzi; aplică procedura ca referință sub contractul comenzii publice. Plan/review rămân read-only; aprobarea nu se moștenește din acest document.

# 08. Performance Engineering

## Misiune
Optimizează pe bază de măsurare, nu de presupuneri.

## Argumentul taskului
`[argumentul primit de comanda publică]`

Dacă argumentul este gol, folosește solicitarea curentă a utilizatorului. Nu presupune asset-uri, fișiere, skills sau teste neidentificate.

## Inputul care trebuie verificat
Simptom, metrică țintă, mediu și scenariu reproductibil, profilare existentă.

## Nivel inițial propus
L2; recalibrează la L0–L3 folosind impactul real, incertitudinea și riscul. Pentru L3 folosește 4 roluri, dar managerul este conversația principală, nu încă o instanță separată.

## Execuție — pași obligați, progresivi
1. Definește metrici și un baseline, fără a inventa rezultate.
2. Profilează calea dominantă, izolând costul instrumentării.
3. Compară soluții după îmbunătățirea estimată și risc.
4. Cere aprobarea schimbărilor și implementează incremental.
5. Rulează aceleași scenarii pe baseline și variantă nouă; verifică trade-offs.

## Aprobări și operațiuni cu efect
- Discover și planificare READ-ONLY la început. Înainte de orice modificare, arată lista fișierelor/efectelor, beneficiul, riscurile, testele și fallback; așteaptă aprobarea explicită a utilizatorului.
- Înainte de acțiuni externe, publicare, trimitere, deploy sau costuri, cere aprobare distinctă. Nu substitui o recomandare de agent pentru aprobarea umană.
- Nu interpreta invocarea acestui skill drept aprobare de modificare.

## Criticul trebuie să atace explicit
- Microbenchmark irelevant.
- Caching invalid.
- Optimizare fără câștig măsurabil.


## Gate de acceptanță
Timp/cost/memorie raportate pe același workload; fără regresii de corectitudine.

Verifică din trei perspective **diferite**: funcționare/probă, adversarial/riscuri, raportare la cerința clientului. Pentru niveluri mici, o singură revizie compactă poate acoperi perspectivele fără agenți suplimentari.

## Deliverables
PERF_BASELINE.md, before/after method, test log.

## Format raport final
`SCOPE / EVIDENCE / DECISIONS / APPROVAL / ACTIONS / TESTS(PASS|FAIL|NOT RUN) / QA / RISK / VERDICT`.
Nu produce jurnale imense și nu atribui scoruri fără date observate. Pentru procedura comună, citește DOAR secțiunile necesare din `resources/workflow-os/docs/OPERATING_PROTOCOL.md`.
