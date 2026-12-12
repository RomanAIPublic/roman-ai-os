# Procedură internă — pulse/campaign-strategy

Referință migrată din wf-22-campaign-strategy. Căile către resources/, modules/ și ROUTING.md sunt relative la rădăcina pluginului ROMAN. Nu invoca vechile comenzi; aplică procedura ca referință sub contractul comenzii publice. Plan/review rămân read-only; aprobarea nu se moștenește din acest document.

# 22. Campaign Strategy

## Misiune
Concepe o campanie coerentă din ofertă până la evaluarea conversiei.

## Argumentul taskului
`[argumentul primit de comanda publică]`

Dacă argumentul este gol, folosește solicitarea curentă a utilizatorului. Nu presupune asset-uri, fișiere, skills sau teste neidentificate.

## Inputul care trebuie verificat
Client, ofertă, business economics, ICP, piață, canal, buget, metrici.

## Nivel inițial propus
L3; recalibrează la L0–L3 folosind impactul real, incertitudinea și riscul. Pentru L3 folosește 4 roluri, dar managerul este conversația principală, nu încă o instanță separată.

## Execuție — pași obligați, progresivi
1. Verifică oferta, beneficiul, obiecțiile și dovezile disponibile.
2. Construiește segmentarea și customer journey cu ipoteze marcate.
3. Propune trei teritorii creative și estimează efortul/riscul fără cifre fabricate.
4. Defineste funnel, CTA, landing message, assets, measurement și experiment.
5. Solicită aprobări distincte pentru strategia creativă, buget și publicare.
6. Revizuiește rezultatele observate și actualizează ipotezele.

## Aprobări și operațiuni cu efect
- Discover și planificare READ-ONLY la început. Înainte de orice modificare, arată lista fișierelor/efectelor, beneficiul, riscurile, testele și fallback; așteaptă aprobarea explicită a utilizatorului.
- Înainte de acțiuni externe, publicare, trimitere, deploy sau costuri, cere aprobare distinctă. Nu substitui o recomandare de agent pentru aprobarea umană.
- Nu interpreta invocarea acestui skill drept aprobare de modificare.

## Criticul trebuie să atace explicit
- Promisiuni imposibil de verificat.
- Buget și ROI inventate.
- Targeting fără consimțământ/legalitate.


## Gate de acceptanță
Strategie legată de ofertă, plan de testare și criterii de decizie trasabile.

Verifică din trei perspective **diferite**: funcționare/probă, adversarial/riscuri, raportare la cerința clientului. Pentru niveluri mici, o singură revizie compactă poate acoperi perspectivele fără agenți suplimentari.

## Deliverables
CAMPAIGN_BRIEF.md + ASSET_PLAN.md + MEASUREMENT.md.

## Format raport final
`SCOPE / EVIDENCE / DECISIONS / APPROVAL / ACTIONS / TESTS(PASS|FAIL|NOT RUN) / QA / RISK / VERDICT`.
Nu produce jurnale imense și nu atribui scoruri fără date observate. Pentru procedura comună, citește DOAR secțiunile necesare din `resources/workflow-os/docs/OPERATING_PROTOCOL.md`.
