# Procedură internă — frame/repurposing-engine

Referință migrată din wf-20-repurposing-engine. Căile către resources/, modules/ și ROUTING.md sunt relative la rădăcina pluginului ROMAN. Nu invoca vechile comenzi; aplică procedura ca referință sub contractul comenzii publice. Plan/review rămân read-only; aprobarea nu se moștenește din acest document.

# 20. Repurposing Engine

## Misiune
Adaptează materialul master la platforme fără simple cropuri.

## Argumentul taskului
`[argumentul primit de comanda publică]`

Dacă argumentul este gol, folosește solicitarea curentă a utilizatorului. Nu presupune asset-uri, fișiere, skills sau teste neidentificate.

## Inputul care trebuie verificat
Master video, rights, platforme, dimensiuni, limitări, audiențe, CTA.

## Nivel inițial propus
L1–L2; recalibrează la L0–L3 folosind impactul real, incertitudinea și riscul. Pentru L3 folosește 4 roluri, dar managerul este conversația principală, nu încă o instanță separată.

## Execuție — pași obligați, progresivi
1. Extrage nucleul de valoare și măsurile safe-area per platformă din surse actuale când contează.
2. Reconcepe primele secunde și CTA pentru fiecare platformă.
3. Reîncadrează cadre, subtitrări și layout pentru raportul de aspect.
4. Cere aprobare pe planul de adaptare și realizează versiunile.
5. QC separat pe fiecare versiune cu verificare la rezoluția finală.

## Aprobări și operațiuni cu efect
- Discover și planificare READ-ONLY la început. Înainte de orice modificare, arată lista fișierelor/efectelor, beneficiul, riscurile, testele și fallback; așteaptă aprobarea explicită a utilizatorului.
- Înainte de acțiuni externe, publicare, trimitere, deploy sau costuri, cere aprobare distinctă. Nu substitui o recomandare de agent pentru aprobarea umană.
- Nu interpreta invocarea acestui skill drept aprobare de modificare.

## Criticul trebuie să atace explicit
- Crop ce taie textul.
- Același hook peste tot.
- CTA nepotrivit platformei.


## Gate de acceptanță
Fiecare export validat în dimensiunile cerute; informația critică rămâne lizibilă.

Verifică din trei perspective **diferite**: funcționare/probă, adversarial/riscuri, raportare la cerința clientului. Pentru niveluri mici, o singură revizie compactă poate acoperi perspectivele fără agenți suplimentari.

## Deliverables
PLATFORM_MATRIX.md + per-platform export checklist.

## Format raport final
`SCOPE / EVIDENCE / DECISIONS / APPROVAL / ACTIONS / TESTS(PASS|FAIL|NOT RUN) / QA / RISK / VERDICT`.
Nu produce jurnale imense și nu atribui scoruri fără date observate. Pentru procedura comună, citește DOAR secțiunile necesare din `resources/workflow-os/docs/OPERATING_PROTOCOL.md`.
