# Procedură internă — forge/precision-bug-fix

Referință migrată din wf-01-precision-bug-fix. Căile către resources/, modules/ și ROUTING.md sunt relative la rădăcina pluginului ROMAN. Nu invoca vechile comenzi; aplică procedura ca referință sub contractul comenzii publice. Plan/review rămân read-only; aprobarea nu se moștenește din acest document.

# 01. Precision Bug Fix

## Misiune
Remediază un bug demonstrat fără schimbări colaterale.

## Argumentul taskului
`[argumentul primit de comanda publică]`

Dacă argumentul este gol, folosește solicitarea curentă a utilizatorului. Nu presupune asset-uri, fișiere, skills sau teste neidentificate.

## Inputul care trebuie verificat
Semnalul erorii, comportamentul așteptat, pașii de reproducere, mediul, testele existente.

## Nivel inițial propus
L1; recalibrează la L0–L3 folosind impactul real, incertitudinea și riscul. Pentru L3 folosește 4 roluri, dar managerul este conversația principală, nu încă o instanță separată.

## Execuție — pași obligați, progresivi
1. Localizează responsabilitatea prin căutare țintită; nu citi tot repository-ul.
2. Reproduce defecțiunea sau declară explicit ce lipsește pentru reproducere.
3. Compară maximum trei ipoteze și elimină-le prin dovezi.
4. Propune cel mai mic patch, riscurile și testul care eșuează înainte de fix.
5. Solicită aprobare pentru modificarea enumerată; abia apoi implementează.
6. Rulează testul de regresie și verifică efectele pe traseele înrudite.

## Aprobări și operațiuni cu efect
- Discover și planificare READ-ONLY la început. Înainte de orice modificare, arată lista fișierelor/efectelor, beneficiul, riscurile, testele și fallback; așteaptă aprobarea explicită a utilizatorului.
- Înainte de acțiuni externe, publicare, trimitere, deploy sau costuri, cere aprobare distinctă. Nu substitui o recomandare de agent pentru aprobarea umană.
- Nu interpreta invocarea acestui skill drept aprobare de modificare.

## Criticul trebuie să atace explicit
- Patch care maschează simptomul fără a elimina cauza.
- Ruperea contractelor publice ori a comportamentului învecinat.


## Gate de acceptanță
Reproducere inițială confirmată sau limitare explicită; test dedicat după fix; diff minimal; fără regresii cunoscute.

Verifică din trei perspective **diferite**: funcționare/probă, adversarial/riscuri, raportare la cerința clientului. Pentru niveluri mici, o singură revizie compactă poate acoperi perspectivele fără agenți suplimentari.

## Deliverables
BUG_REPORT.md + plan/patch propus + rezultate de teste + reziduuri.

## Format raport final
`SCOPE / EVIDENCE / DECISIONS / APPROVAL / ACTIONS / TESTS(PASS|FAIL|NOT RUN) / QA / RISK / VERDICT`.
Nu produce jurnale imense și nu atribui scoruri fără date observate. Pentru procedura comună, citește DOAR secțiunile necesare din `resources/workflow-os/docs/OPERATING_PROTOCOL.md`.
