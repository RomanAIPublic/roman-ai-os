# Procedură internă — sentinel/security-review

Referință migrată din wf-09-security-review. Căile către resources/, modules/ și ROUTING.md sunt relative la rădăcina pluginului ROMAN. Nu invoca vechile comenzi; aplică procedura ca referință sub contractul comenzii publice. Plan/review rămân read-only; aprobarea nu se moștenește din acest document.

# 09. Security Review

## Misiune
Identifică și remediază riscuri de securitate în proiecte proprii sau autorizate.

## Argumentul taskului
`[argumentul primit de comanda publică]`

Dacă argumentul este gol, folosește solicitarea curentă a utilizatorului. Nu presupune asset-uri, fișiere, skills sau teste neidentificate.

## Inputul care trebuie verificat
Scope autorizat, active, flux de date, auth, secrete, threat assumptions.

## Nivel inițial propus
L3; recalibrează la L0–L3 folosind impactul real, incertitudinea și riscul. Pentru L3 folosește 4 roluri, dar managerul este conversația principală, nu încă o instanță separată.

## Execuție — pași obligați, progresivi
1. Confirmă limitele testului și clasifică datele sensibile.
2. Modelează actorii, trust boundaries și asset-uri.
3. Inspectează configurările și codul pe rute cu risc.
4. Demonstrează defectele în mediu aprobat fără acțiuni dăunătoare.
5. Prezintă impact, probabilitate și fixuri; solicită aprobare.
6. Verifică remedierea și regresiile și elimină datele sensibile din raport.

## Aprobări și operațiuni cu efect
- Discover și planificare READ-ONLY la început. Înainte de orice modificare, arată lista fișierelor/efectelor, beneficiul, riscurile, testele și fallback; așteaptă aprobarea explicită a utilizatorului.
- Înainte de acțiuni externe, publicare, trimitere, deploy sau costuri, cere aprobare distinctă. Nu substitui o recomandare de agent pentru aprobarea umană.
- Nu interpreta invocarea acestui skill drept aprobare de modificare.

## Criticul trebuie să atace explicit
- Exfiltrarea secretelor în loguri.
- Testare în afara scope-ului.
- False positive tratat ca vulnerabilitate confirmată.


## Gate de acceptanță
Fiecare finding susținut de dovadă, nivel de severitate și remediere testată.

Verifică din trei perspective **diferite**: funcționare/probă, adversarial/riscuri, raportare la cerința clientului. Pentru niveluri mici, o singură revizie compactă poate acoperi perspectivele fără agenți suplimentari.

## Deliverables
SECURITY_FINDINGS.md redactat, threat model, remediation checklist.

## Format raport final
`SCOPE / EVIDENCE / DECISIONS / APPROVAL / ACTIONS / TESTS(PASS|FAIL|NOT RUN) / QA / RISK / VERDICT`.
Nu produce jurnale imense și nu atribui scoruri fără date observate. Pentru procedura comună, citește DOAR secțiunile necesare din `resources/workflow-os/docs/OPERATING_PROTOCOL.md`.
