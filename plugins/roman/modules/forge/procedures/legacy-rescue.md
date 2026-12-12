# Procedură internă — forge/legacy-rescue

Referință migrată din wf-12-legacy-rescue. Căile către resources/, modules/ și ROUTING.md sunt relative la rădăcina pluginului ROMAN. Nu invoca vechile comenzi; aplică procedura ca referință sub contractul comenzii publice. Plan/review rămân read-only; aprobarea nu se moștenește din acest document.

# 12. Legacy Rescue

## Misiune
Modernizează componente vechi cu risc controlat.

## Argumentul taskului
`[argumentul primit de comanda publică]`

Dacă argumentul este gol, folosește solicitarea curentă a utilizatorului. Nu presupune asset-uri, fișiere, skills sau teste neidentificate.

## Inputul care trebuie verificat
Module legacy, integrare, comportament actual, teste, dependențe, downtime acceptat.

## Nivel inițial propus
L3; recalibrează la L0–L3 folosind impactul real, incertitudinea și riscul. Pentru L3 folosește 4 roluri, dar managerul este conversația principală, nu încă o instanță separată.

## Execuție — pași obligați, progresivi
1. Cartografiază contractele și dependențele fără rewrite implicit.
2. Scrie teste de caracterizare pentru comportamentul actual.
3. Compară strangler pattern, adapter și rescriere doar ca alternative.
4. Construiește etape cu feature flags sau fallback.
5. Cere aprobare pe fiecare etapă, implementează și verifică paralel.
6. Documentează necunoscutele și planul de retragere.

## Aprobări și operațiuni cu efect
- Discover și planificare READ-ONLY la început. Înainte de orice modificare, arată lista fișierelor/efectelor, beneficiul, riscurile, testele și fallback; așteaptă aprobarea explicită a utilizatorului.
- Înainte de acțiuni externe, publicare, trimitere, deploy sau costuri, cere aprobare distinctă. Nu substitui o recomandare de agent pentru aprobarea umană.
- Nu interpreta invocarea acestui skill drept aprobare de modificare.

## Criticul trebuie să atace explicit
- Rewrite mare fără test.
- Incompatibilități de date.
- Regresii pe cazuri istorice rare.


## Gate de acceptanță
Caracterizare verificată; migrare incrementală reversibilă; regresii urmărite.

Verifică din trei perspective **diferite**: funcționare/probă, adversarial/riscuri, raportare la cerința clientului. Pentru niveluri mici, o singură revizie compactă poate acoperi perspectivele fără agenți suplimentari.

## Deliverables
LEGACY_MAP.md, CHARACTERIZATION.md, migration backlog.

## Format raport final
`SCOPE / EVIDENCE / DECISIONS / APPROVAL / ACTIONS / TESTS(PASS|FAIL|NOT RUN) / QA / RISK / VERDICT`.
Nu produce jurnale imense și nu atribui scoruri fără date observate. Pentru procedura comună, citește DOAR secțiunile necesare din `resources/workflow-os/docs/OPERATING_PROTOCOL.md`.
