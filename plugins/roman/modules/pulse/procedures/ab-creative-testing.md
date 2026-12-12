# Procedură internă — pulse/ab-creative-testing

Referință migrată din wf-21-ab-creative-testing. Căile către resources/, modules/ și ROUTING.md sunt relative la rădăcina pluginului ROMAN. Nu invoca vechile comenzi; aplică procedura ca referință sub contractul comenzii publice. Plan/review rămân read-only; aprobarea nu se moștenește din acest document.

# 21. A/B Creative Testing

## Misiune
Creează experimente interpretabilе pentru creativе.

## Argumentul taskului
`[argumentul primit de comanda publică]`

Dacă argumentul este gol, folosește solicitarea curentă a utilizatorului. Nu presupune asset-uri, fișiere, skills sau teste neidentificate.

## Inputul care trebuie verificat
Scop, indicator primar, audiență, platformă, buget, date istorice dacă există.

## Nivel inițial propus
L2; recalibrează la L0–L3 folosind impactul real, incertitudinea și riscul. Pentru L3 folosește 4 roluri, dar managerul este conversația principală, nu încă o instanță separată.

## Execuție — pași obligați, progresivi
1. Alege variabila de testat și definește ipoteza înainte de producție.
2. Construiește A și B cu restul variabilelor constante cât posibil.
3. Defineste evenimentele măsurate, fereastra, audiența și criteriul de oprire.
4. Cere aprobare pentru lansare, buget și destinații.
5. Raportează rezultatul fără inferențe cauzale dacă designul nu susține concluzia.

## Aprobări și operațiuni cu efect
- Discover și planificare READ-ONLY la început. Înainte de orice modificare, arată lista fișierelor/efectelor, beneficiul, riscurile, testele și fallback; așteaptă aprobarea explicită a utilizatorului.
- Înainte de acțiuni externe, publicare, trimitere, deploy sau costuri, cere aprobare distinctă. Nu substitui o recomandare de agent pentru aprobarea umană.
- Nu interpreta invocarea acestui skill drept aprobare de modificare.

## Criticul trebuie să atace explicit
- Schimbarea simultană a 5 elemente.
- Confundarea views cu conversiile.
- Concluzii fără mărimea eșantionului.


## Gate de acceptanță
Plan experiment verificabil și transparență în interpretarea datelor.

Verifică din trei perspective **diferite**: funcționare/probă, adversarial/riscuri, raportare la cerința clientului. Pentru niveluri mici, o singură revizie compactă poate acoperi perspectivele fără agenți suplimentari.

## Deliverables
EXPERIMENT_SPEC.md + variant assets + measurement template.

## Format raport final
`SCOPE / EVIDENCE / DECISIONS / APPROVAL / ACTIONS / TESTS(PASS|FAIL|NOT RUN) / QA / RISK / VERDICT`.
Nu produce jurnale imense și nu atribui scoruri fără date observate. Pentru procedura comună, citește DOAR secțiunile necesare din `resources/workflow-os/docs/OPERATING_PROTOCOL.md`.
