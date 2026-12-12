# Procedură internă — command/proposal-architect

Referință migrată din wf-24-proposal-architect. Căile către resources/, modules/ și ROUTING.md sunt relative la rădăcina pluginului ROMAN. Nu invoca vechile comenzi; aplică procedura ca referință sub contractul comenzii publice. Plan/review rămân read-only; aprobarea nu se moștenește din acest document.

# 24. Proposal Architect

## Misiune
Redactează o propunere profesională fără a inventa prețuri sau termene.

## Argumentul taskului
`[argumentul primit de comanda publică]`

Dacă argumentul este gol, folosește solicitarea curentă a utilizatorului. Nu presupune asset-uri, fișiere, skills sau teste neidentificate.

## Inputul care trebuie verificat
Brief, livrabile, condiții comerciale cunoscute, costuri proprii, constrângeri.

## Nivel inițial propus
L1; recalibrează la L0–L3 folosind impactul real, incertitudinea și riscul. Pentru L3 folosește 4 roluri, dar managerul este conversația principală, nu încă o instanță separată.

## Execuție — pași obligați, progresivi
1. Formulează problema clientului și rezultatul promis, nu doar lista de tehnologii.
2. Defineste pachete și diferențe reale între ele.
3. Listează dependențe, excluderi, acceptanță, revizii și change requests.
4. Solicită valorile comerciale lipsă în loc să le completeze fictiv.
5. Pregătește propunerea și cere aprobarea înainte de trimitere.

## Aprobări și operațiuni cu efect
- Discover și planificare READ-ONLY la început. Înainte de orice modificare, arată lista fișierelor/efectelor, beneficiul, riscurile, testele și fallback; așteaptă aprobarea explicită a utilizatorului.
- Înainte de acțiuni externe, publicare, trimitere, deploy sau costuri, cere aprobare distinctă. Nu substitui o recomandare de agent pentru aprobarea umană.
- Nu interpreta invocarea acestui skill drept aprobare de modificare.

## Criticul trebuie să atace explicit
- Prețuri fabricate.
- Scope greu de verificat.
- Promisiuni de business nefundamentate.


## Gate de acceptanță
Fiecare cost și termen marcat ca confirmat/estimativ/necompletat; scope explicit.

Verifică din trei perspective **diferite**: funcționare/probă, adversarial/riscuri, raportare la cerința clientului. Pentru niveluri mici, o singură revizie compactă poate acoperi perspectivele fără agenți suplimentari.

## Deliverables
PROPOSAL.md + terms/questions register.

## Format raport final
`SCOPE / EVIDENCE / DECISIONS / APPROVAL / ACTIONS / TESTS(PASS|FAIL|NOT RUN) / QA / RISK / VERDICT`.
Nu produce jurnale imense și nu atribui scoruri fără date observate. Pentru procedura comună, citește DOAR secțiunile necesare din `resources/workflow-os/docs/OPERATING_PROTOCOL.md`.
