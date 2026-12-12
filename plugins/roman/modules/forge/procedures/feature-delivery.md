# Procedură internă — forge/feature-delivery

Referință migrată din wf-03-feature-delivery. Căile către resources/, modules/ și ROUTING.md sunt relative la rădăcina pluginului ROMAN. Nu invoca vechile comenzi; aplică procedura ca referință sub contractul comenzii publice. Plan/review rămân read-only; aprobarea nu se moștenește din acest document.

# 03. Feature Delivery

## Misiune
Livrează o funcționalitate pe baza unor criterii de acceptare explicite.

## Argumentul taskului
`[argumentul primit de comanda publică]`

Dacă argumentul este gol, folosește solicitarea curentă a utilizatorului. Nu presupune asset-uri, fișiere, skills sau teste neidentificate.

## Inputul care trebuie verificat
User story, personas, contracte, cerințe, fluxuri de eroare, definiția Done.

## Nivel inițial propus
L2; recalibrează la L0–L3 folosind impactul real, incertitudinea și riscul. Pentru L3 folosește 4 roluri, dar managerul este conversația principală, nu încă o instanță separată.

## Execuție — pași obligați, progresivi
1. Extrage obiectiv, non-obiective și dependențe; întreabă doar ce schimbă decizia.
2. Scrie acceptance criteria observabile și definește cazuri negative.
3. Descompune în tranche-uri verticale mici, cu o cale de revenire.
4. Prezintă planul și cere accept înaintea modificărilor.
5. Implementează fiecare tranche cu verificări locale și integrare.
6. QA verifică criteriile cap-coadă, manager aprobă predarea doar cu dovezi.

## Aprobări și operațiuni cu efect
- Discover și planificare READ-ONLY la început. Înainte de orice modificare, arată lista fișierelor/efectelor, beneficiul, riscurile, testele și fallback; așteaptă aprobarea explicită a utilizatorului.
- Înainte de acțiuni externe, publicare, trimitere, deploy sau costuri, cere aprobare distinctă. Nu substitui o recomandare de agent pentru aprobarea umană.
- Nu interpreta invocarea acestui skill drept aprobare de modificare.

## Criticul trebuie să atace explicit
- Feature creep.
- Contract API incompatibil.
- Comportament incomplet pe empty/error/loading states.


## Gate de acceptanță
Toate criteriile acceptate verificate; testele aplicabile trec; limitări explicit documentate.

Verifică din trei perspective **diferite**: funcționare/probă, adversarial/riscuri, raportare la cerința clientului. Pentru niveluri mici, o singură revizie compactă poate acoperi perspectivele fără agenți suplimentari.

## Deliverables
FEATURE_SPEC.md, implementation report, evidence, handoff.

## Format raport final
`SCOPE / EVIDENCE / DECISIONS / APPROVAL / ACTIONS / TESTS(PASS|FAIL|NOT RUN) / QA / RISK / VERDICT`.
Nu produce jurnale imense și nu atribui scoruri fără date observate. Pentru procedura comună, citește DOAR secțiunile necesare din `resources/workflow-os/docs/OPERATING_PROTOCOL.md`.
