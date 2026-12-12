# Procedură internă — pulse/retention-engineering

Referință migrată din wf-15-retention-engineering. Căile către resources/, modules/ și ROUTING.md sunt relative la rădăcina pluginului ROMAN. Nu invoca vechile comenzi; aplică procedura ca referință sub contractul comenzii publice. Plan/review rămân read-only; aprobarea nu se moștenește din acest document.

# 15. Retention Engineering

## Misiune
Îmbunătățește parcursul atenției fără artificii repetitive.

## Argumentul taskului
`[argumentul primit de comanda publică]`

Dacă argumentul este gol, folosește solicitarea curentă a utilizatorului. Nu presupune asset-uri, fișiere, skills sau teste neidentificate.

## Inputul care trebuie verificat
Video, transcript, structură temporală, analytics existente, obiectiv de vizionare.

## Nivel inițial propus
L2; recalibrează la L0–L3 folosind impactul real, incertitudinea și riscul. Pentru L3 folosește 4 roluri, dar managerul este conversația principală, nu încă o instanță separată.

## Execuție — pași obligați, progresivi
1. Mapează beat-urile informative și cele fără funcție.
2. Identifică secunde cu explicații dense, repetiții sau lipsă de progres.
3. Propune intervenții cu scop: proof, contrast, dezvăluire, micro-tensiune, clarificare.
4. Prioritizează prin impact ipotetic vs efort, nu declara efecte garantate.
5. Cere aprobare pentru schimbările de ritm și implementare.
6. Dacă există analytics, compară retenția față de un baseline relevant.

## Aprobări și operațiuni cu efect
- Discover și planificare READ-ONLY la început. Înainte de orice modificare, arată lista fișierelor/efectelor, beneficiul, riscurile, testele și fallback; așteaptă aprobarea explicită a utilizatorului.
- Înainte de acțiuni externe, publicare, trimitere, deploy sau costuri, cere aprobare distinctă. Nu substitui o recomandare de agent pentru aprobarea umană.
- Nu interpreta invocarea acestui skill drept aprobare de modificare.

## Criticul trebuie să atace explicit
- Pattern interrupt la fiecare 2 secunde.
- Montaj agitat fără înțelegere.
- Metrici inventate.


## Gate de acceptanță
Fiecare intervenție justificată narativ; versiuni și măsurători marcate distinct.

Verifică din trei perspective **diferite**: funcționare/probă, adversarial/riscuri, raportare la cerința clientului. Pentru niveluri mici, o singură revizie compactă poate acoperi perspectivele fără agenți suplimentari.

## Deliverables
RETENTION_MAP.md + edit change list + test hypothesis.

## Format raport final
`SCOPE / EVIDENCE / DECISIONS / APPROVAL / ACTIONS / TESTS(PASS|FAIL|NOT RUN) / QA / RISK / VERDICT`.
Nu produce jurnale imense și nu atribui scoruri fără date observate. Pentru procedura comună, citește DOAR secțiunile necesare din `resources/workflow-os/docs/OPERATING_PROTOCOL.md`.
