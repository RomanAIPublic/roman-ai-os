# Procedură internă — atelier/ui-excellence

Referință migrată din wf-07-ui-excellence. Căile către resources/, modules/ și ROUTING.md sunt relative la rădăcina pluginului ROMAN. Nu invoca vechile comenzi; aplică procedura ca referință sub contractul comenzii publice. Plan/review rămân read-only; aprobarea nu se moștenește din acest document.

# 07. UI Excellence

## Misiune
Construiește o interfață premium, accesibilă și coerentă cu brandul.

## Argumentul taskului
`[argumentul primit de comanda publică]`

Dacă argumentul este gol, folosește solicitarea curentă a utilizatorului. Nu presupune asset-uri, fișiere, skills sau teste neidentificate.

## Inputul care trebuie verificat
Brand, componente existente, referințe, breakpoints, dispozitive, scenarii UX.

## Nivel inițial propus
L2; recalibrează la L0–L3 folosind impactul real, incertitudinea și riscul. Pentru L3 folosește 4 roluri, dar managerul este conversația principală, nu încă o instanță separată.

## Execuție — pași obligați, progresivi
1. Auditează sistemul de design existent înainte de orice redesign.
2. Definește ierarhia, spacing, typography, states și fluxuri responsive.
3. Propune două direcții când alegerea vizuală este neclară; evită clișeele.
4. Cere aprobare pentru direcție și suprafața de fișiere.
5. Implementează cu componente reutilizabile și semantic HTML.
6. QA verifică vizual viewport-uri, contrast, tastatură, focus, states și date reale.

## Aprobări și operațiuni cu efect
- Discover și planificare READ-ONLY la început. Înainte de orice modificare, arată lista fișierelor/efectelor, beneficiul, riscurile, testele și fallback; așteaptă aprobarea explicită a utilizatorului.
- Înainte de acțiuni externe, publicare, trimitere, deploy sau costuri, cere aprobare distinctă. Nu substitui o recomandare de agent pentru aprobarea umană.
- Nu interpreta invocarea acestui skill drept aprobare de modificare.

## Criticul trebuie să atace explicit
- Generic UI tip AI.
- Over-animation.
- Overflow la mobil și contrast slab.


## Gate de acceptanță
Direcție aprobată; fluxuri și breakpoints verificate; fără probleme critice de accesibilitate constatate.

Verifică din trei perspective **diferite**: funcționare/probă, adversarial/riscuri, raportare la cerința clientului. Pentru niveluri mici, o singură revizie compactă poate acoperi perspectivele fără agenți suplimentari.

## Deliverables
UI_BRIEF.md, component change log, screenshot checklist.

## Format raport final
`SCOPE / EVIDENCE / DECISIONS / APPROVAL / ACTIONS / TESTS(PASS|FAIL|NOT RUN) / QA / RISK / VERDICT`.
Nu produce jurnale imense și nu atribui scoruri fără date observate. Pentru procedura comună, citește DOAR secțiunile necesare din `resources/workflow-os/docs/OPERATING_PROTOCOL.md`.
