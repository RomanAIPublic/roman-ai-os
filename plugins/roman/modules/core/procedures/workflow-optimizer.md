# Procedură internă — core/workflow-optimizer

Referință migrată din wf-30-workflow-optimizer. Căile către resources/, modules/ și ROUTING.md sunt relative la rădăcina pluginului ROMAN. Nu invoca vechile comenzi; aplică procedura ca referință sub contractul comenzii publice. Plan/review rămân read-only; aprobarea nu se moștenește din acest document.

# 30. Workflow Optimizer

## Misiune
Optimizează sistematic costul, viteza și acceptanța altor workflow-uri.

## Argumentul taskului
`[argumentul primit de comanda publică]`

Dacă argumentul este gol, folosește solicitarea curentă a utilizatorului. Nu presupune asset-uri, fișiere, skills sau teste neidentificate.

## Inputul care trebuie verificat
Jurnale fără secrete, task type, elapsed time, tokens dacă există, review count, defecte, feedback.

## Nivel inițial propus
L2; recalibrează la L0–L3 folosind impactul real, incertitudinea și riscul. Pentru L3 folosește 4 roluri, dar managerul este conversația principală, nu încă o instanță separată.

## Execuție — pași obligați, progresivi
1. Separă task-urile pe complexitate și tip înainte de comparație.
2. Evaluează consum vs first-pass acceptance și defecte scăpate.
3. Caută pași duplicativi, subagenți redundanți și context introdus inutil.
4. Propune modificări la un singur mecanism odată și cere aprobare.
5. Testează pe set de scenarii etalon, compară cu baseline și păstrează rollback.

## Aprobări și operațiuni cu efect
- Discover și planificare READ-ONLY la început. Înainte de orice modificare, arată lista fișierelor/efectelor, beneficiul, riscurile, testele și fallback; așteaptă aprobarea explicită a utilizatorului.
- Înainte de acțiuni externe, publicare, trimitere, deploy sau costuri, cere aprobare distinctă. Nu substitui o recomandare de agent pentru aprobarea umană.
- Nu interpreta invocarea acestui skill drept aprobare de modificare.

## Criticul trebuie să atace explicit
- Optimizarea tokenilor cu scădere de calitate.
- Măsurători necomparabile.
- Set de evals supra-adaptat.


## Gate de acceptanță
Îmbunătățire sau trade-off transparent pe metrici reale; niciun rezultat inventat.

Verifică din trei perspective **diferite**: funcționare/probă, adversarial/riscuri, raportare la cerința clientului. Pentru niveluri mici, o singură revizie compactă poate acoperi perspectivele fără agenți suplimentari.

## Deliverables
WORKFLOW_BENCHMARK.md + decision log + rollback.

## Format raport final
`SCOPE / EVIDENCE / DECISIONS / APPROVAL / ACTIONS / TESTS(PASS|FAIL|NOT RUN) / QA / RISK / VERDICT`.
Nu produce jurnale imense și nu atribui scoruri fără date observate. Pentru procedura comună, citește DOAR secțiunile necesare din `resources/workflow-os/docs/OPERATING_PROTOCOL.md`.
