# Procedură internă — command/business-bottleneck-analysis

Referință migrată din wf-29-business-bottleneck-analysis. Căile către resources/, modules/ și ROUTING.md sunt relative la rădăcina pluginului ROMAN. Nu invoca vechile comenzi; aplică procedura ca referință sub contractul comenzii publice. Plan/review rămân read-only; aprobarea nu se moștenește din acest document.

# 29. Business Bottleneck Analysis

## Misiune
Detectează blocajele care limitează throughput-ul și calitatea livrării.

## Argumentul taskului
`[argumentul primit de comanda publică]`

Dacă argumentul este gol, folosește solicitarea curentă a utilizatorului. Nu presupune asset-uri, fișiere, skills sau teste neidentificate.

## Inputul care trebuie verificat
Lead time, revizii, WIP, tipuri de proiecte, costuri, capacitate și efort măsurat.

## Nivel inițial propus
L2; recalibrează la L0–L3 folosind impactul real, incertitudinea și riscul. Pentru L3 folosește 4 roluri, dar managerul este conversația principală, nu încă o instanță separată.

## Execuție — pași obligați, progresivi
1. Mapează procesul de la brief la predare.
2. Cere sau extrage date reale; marchează lipsurile de instrumentare.
3. Compară blocajele prin impact și posibilitate de testare.
4. Propune un experiment limitat cu owner și criteriu de succes.
5. Nu recomanda scalare până nu există semnale de eficiență măsurate.

## Aprobări și operațiuni cu efect
- Discover și planificare READ-ONLY la început. Înainte de orice modificare, arată lista fișierelor/efectelor, beneficiul, riscurile, testele și fallback; așteaptă aprobarea explicită a utilizatorului.
- Înainte de acțiuni externe, publicare, trimitere, deploy sau costuri, cere aprobare distinctă. Nu substitui o recomandare de agent pentru aprobarea umană.
- Nu interpreta invocarea acestui skill drept aprobare de modificare.

## Criticul trebuie să atace explicit
- Confundarea timpului ocupat cu progresul.
- ROI inventat.
- Automatizare a procesului greșit.


## Gate de acceptanță
Blocaj prioritar bazat pe dovezi; experiment cu baseline și măsurare.

Verifică din trei perspective **diferite**: funcționare/probă, adversarial/riscuri, raportare la cerința clientului. Pentru niveluri mici, o singură revizie compactă poate acoperi perspectivele fără agenți suplimentari.

## Deliverables
BOTTLENECK_MAP.md + experiment plan + KPI definitions.

## Format raport final
`SCOPE / EVIDENCE / DECISIONS / APPROVAL / ACTIONS / TESTS(PASS|FAIL|NOT RUN) / QA / RISK / VERDICT`.
Nu produce jurnale imense și nu atribui scoruri fără date observate. Pentru procedura comună, citește DOAR secțiunile necesare din `resources/workflow-os/docs/OPERATING_PROTOCOL.md`.
