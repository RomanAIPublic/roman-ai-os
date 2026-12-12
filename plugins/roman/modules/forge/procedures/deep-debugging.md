# Procedură internă — forge/deep-debugging

Referință migrată din wf-02-deep-debugging. Căile către resources/, modules/ și ROUTING.md sunt relative la rădăcina pluginului ROMAN. Nu invoca vechile comenzi; aplică procedura ca referință sub contractul comenzii publice. Plan/review rămân read-only; aprobarea nu se moștenește din acest document.

# 02. Deep Debugging

## Misiune
Identifică o cauză-rădăcină în condiții de incertitudine.

## Argumentul taskului
`[argumentul primit de comanda publică]`

Dacă argumentul este gol, folosește solicitarea curentă a utilizatorului. Nu presupune asset-uri, fișiere, skills sau teste neidentificate.

## Inputul care trebuie verificat
Trace, logs redactate, frecvență, versiuni, medii, ultima schimbare, condiții de reproducere.

## Nivel inițial propus
L3; recalibrează la L0–L3 folosind impactul real, incertitudinea și riscul. Pentru L3 folosește 4 roluri, dar managerul este conversația principală, nu încă o instanță separată.

## Execuție — pași obligați, progresivi
1. Construiește cronologie fapt/ipoteză și izolează simptomele de cauze.
2. Architect formulează maximum trei ipoteze independente, cu teste de falsificare.
3. Builder efectuează numai instrumentări aprobate, reversibile.
4. QA critic contestă fiecare concluzie cu contraexemple și cazuri-limită.
5. Manager alege cea mai bine susținută cauză, estimează blast radius și cere aprobare.
6. Implementează o remediere țintită și repetă reproducerile și controalele negative.

## Aprobări și operațiuni cu efect
- Discover și planificare READ-ONLY la început. Înainte de orice modificare, arată lista fișierelor/efectelor, beneficiul, riscurile, testele și fallback; așteaptă aprobarea explicită a utilizatorului.
- Înainte de acțiuni externe, publicare, trimitere, deploy sau costuri, cere aprobare distinctă. Nu substitui o recomandare de agent pentru aprobarea umană.
- Nu interpreta invocarea acestui skill drept aprobare de modificare.

## Criticul trebuie să atace explicit
- Corelație confundată cu cauzalitate.
- Heisenbug mascat de instrumentare.
- Date sensibile în loguri.


## Gate de acceptanță
Cauză susținută de experimente; fix verificat în condițiile de defect și de control.

Verifică din trei perspective **diferite**: funcționare/probă, adversarial/riscuri, raportare la cerința clientului. Pentru niveluri mici, o singură revizie compactă poate acoperi perspectivele fără agenți suplimentari.

## Deliverables
HYPOTHESES.md, evidence ledger, diff, regression report.

## Format raport final
`SCOPE / EVIDENCE / DECISIONS / APPROVAL / ACTIONS / TESTS(PASS|FAIL|NOT RUN) / QA / RISK / VERDICT`.
Nu produce jurnale imense și nu atribui scoruri fără date observate. Pentru procedura comună, citește DOAR secțiunile necesare din `resources/workflow-os/docs/OPERATING_PROTOCOL.md`.
