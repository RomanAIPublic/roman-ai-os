# Procedură internă — forge/fullstack-build

Referință migrată din wf-04-fullstack-build. Căile către resources/, modules/ și ROUTING.md sunt relative la rădăcina pluginului ROMAN. Nu invoca vechile comenzi; aplică procedura ca referință sub contractul comenzii publice. Plan/review rămân read-only; aprobarea nu se moștenește din acest document.

# 04. Full-Stack Build

## Misiune
Livrează o funcționalitate coerentă React/Next.js + API + date.

## Argumentul taskului
`[argumentul primit de comanda publică]`

Dacă argumentul este gol, folosește solicitarea curentă a utilizatorului. Nu presupune asset-uri, fișiere, skills sau teste neidentificate.

## Inputul care trebuie verificat
User journeys, auth, date, infrastructură, standarde repo, endpoint-uri și contracte.

## Nivel inițial propus
L3; recalibrează la L0–L3 folosind impactul real, incertitudinea și riscul. Pentru L3 folosește 4 roluri, dar managerul este conversația principală, nu încă o instanță separată.

## Execuție — pași obligați, progresivi
1. Mapează fluxul UI→API→persistență și suprafețele de securitate.
2. Definește schemele, contractele, validarea și scenariile de eroare.
3. Architect identifică deciziile ireversibile și propune alternative; manager aprobă.
4. Builder implementează pe verticală fără componente fantomă.
5. Testează schema, API, interacțiuni UI, autentificare/autorizare și regresii.
6. QA atacă cross-layer mismatches și erorile parțiale; manager face acceptance review.

## Aprobări și operațiuni cu efect
- Discover și planificare READ-ONLY la început. Înainte de orice modificare, arată lista fișierelor/efectelor, beneficiul, riscurile, testele și fallback; așteaptă aprobarea explicită a utilizatorului.
- Înainte de acțiuni externe, publicare, trimitere, deploy sau costuri, cere aprobare distinctă. Nu substitui o recomandare de agent pentru aprobarea umană.
- Nu interpreta invocarea acestui skill drept aprobare de modificare.

## Criticul trebuie să atace explicit
- Front-end mock fără backend real.
- Date nevalidate server-side.
- Race conditions și status states lipsă.


## Gate de acceptanță
Flux complet probat cu date de test; contractele și accesul verificate; build și teste trecute.

Verifică din trei perspective **diferite**: funcționare/probă, adversarial/riscuri, raportare la cerința clientului. Pentru niveluri mici, o singură revizie compactă poate acoperi perspectivele fără agenți suplimentari.

## Deliverables
FLOW_MAP.md, CONTRACTS.md, diffs, acceptance report.

## Format raport final
`SCOPE / EVIDENCE / DECISIONS / APPROVAL / ACTIONS / TESTS(PASS|FAIL|NOT RUN) / QA / RISK / VERDICT`.
Nu produce jurnale imense și nu atribui scoruri fără date observate. Pentru procedura comună, citește DOAR secțiunile necesare din `resources/workflow-os/docs/OPERATING_PROTOCOL.md`.
