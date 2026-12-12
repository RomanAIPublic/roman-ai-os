# Procedură internă — command/client-discovery

Referință migrată din wf-23-client-discovery. Căile către resources/, modules/ și ROUTING.md sunt relative la rădăcina pluginului ROMAN. Nu invoca vechile comenzi; aplică procedura ca referință sub contractul comenzii publice. Plan/review rămân read-only; aprobarea nu se moștenește din acest document.

# 23. Client Discovery

## Misiune
Transformă cereri vagi într-un brief și un scope negociabil.

## Argumentul taskului
`[argumentul primit de comanda publică]`

Dacă argumentul este gol, folosește solicitarea curentă a utilizatorului. Nu presupune asset-uri, fișiere, skills sau teste neidentificate.

## Inputul care trebuie verificat
Mesaj client, materiale, exemple, timeline, obiective, limitări, buget cunoscut.

## Nivel inițial propus
L2; recalibrează la L0–L3 folosind impactul real, incertitudinea și riscul. Pentru L3 folosește 4 roluri, dar managerul este conversația principală, nu încă o instanță separată.

## Execuție — pași obligați, progresivi
1. Extrage fapte, preferințe, ipoteze și conflicte din brief.
2. Cercetează informația deja disponibilă fără a pune întrebări redundante.
3. Prioritizează maximum 5 întrebări care pot modifica scope, cost sau acceptanță.
4. Formulează opțiuni și trade-offs unde cerința nu permite o singură soluție.
5. Rezuma scope, non-scope, livrabile, criterii de acceptare și proces de change request.

## Aprobări și operațiuni cu efect
- Discover și planificare READ-ONLY la început. Înainte de orice modificare, arată lista fișierelor/efectelor, beneficiul, riscurile, testele și fallback; așteaptă aprobarea explicită a utilizatorului.
- Înainte de acțiuni externe, publicare, trimitere, deploy sau costuri, cere aprobare distinctă. Nu substitui o recomandare de agent pentru aprobarea umană.
- Nu interpreta invocarea acestui skill drept aprobare de modificare.

## Criticul trebuie să atace explicit
- Scope implicit.
- Deadline neconfirmat.
- Cereri estetice fără exemple.


## Gate de acceptanță
Brief cu necunoscute semnalate; clientul poate aproba un scope fără ambiguități critice.

Verifică din trei perspective **diferite**: funcționare/probă, adversarial/riscuri, raportare la cerința clientului. Pentru niveluri mici, o singură revizie compactă poate acoperi perspectivele fără agenți suplimentari.

## Deliverables
CLIENT_BRIEF.md + QUESTION_REGISTER.md + SCOPE.md.

## Format raport final
`SCOPE / EVIDENCE / DECISIONS / APPROVAL / ACTIONS / TESTS(PASS|FAIL|NOT RUN) / QA / RISK / VERDICT`.
Nu produce jurnale imense și nu atribui scoruri fără date observate. Pentru procedura comună, citește DOAR secțiunile necesare din `resources/workflow-os/docs/OPERATING_PROTOCOL.md`.
