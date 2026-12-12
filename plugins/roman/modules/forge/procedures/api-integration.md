# Procedură internă — forge/api-integration

Referință migrată din wf-10-api-integration. Căile către resources/, modules/ și ROUTING.md sunt relative la rădăcina pluginului ROMAN. Nu invoca vechile comenzi; aplică procedura ca referință sub contractul comenzii publice. Plan/review rămân read-only; aprobarea nu se moștenește din acest document.

# 10. API Integration

## Misiune
Integrează API-uri externe robust și predictibil.

## Argumentul taskului
`[argumentul primit de comanda publică]`

Dacă argumentul este gol, folosește solicitarea curentă a utilizatorului. Nu presupune asset-uri, fișiere, skills sau teste neidentificate.

## Inputul care trebuie verificat
Documentație API, auth, limite, SLA, versiuni, example payloads redactate.

## Nivel inițial propus
L2; recalibrează la L0–L3 folosind impactul real, incertitudinea și riscul. Pentru L3 folosește 4 roluri, dar managerul este conversația principală, nu încă o instanță separată.

## Execuție — pași obligați, progresivi
1. Consultă sursa oficială pentru parametri sensibili la versiune.
2. Defineste contract, tipuri, retries și idempotency.
3. Proiectează credential flow fără expunere în prompt sau repo.
4. Cere aprobare pentru cod și eventuale requesturi care modifică sisteme.
5. Implementează adapter, timeouts, rate limits și handling de erori.
6. Validează pe mock, sandbox și cu teste negative înainte de live.

## Aprobări și operațiuni cu efect
- Discover și planificare READ-ONLY la început. Înainte de orice modificare, arată lista fișierelor/efectelor, beneficiul, riscurile, testele și fallback; așteaptă aprobarea explicită a utilizatorului.
- Înainte de acțiuni externe, publicare, trimitere, deploy sau costuri, cere aprobare distinctă. Nu substitui o recomandare de agent pentru aprobarea umană.
- Nu interpreta invocarea acestui skill drept aprobare de modificare.

## Criticul trebuie să atace explicit
- Rate limits ignorate.
- Retry cu duplicate side effects.
- Secret hardcodat.
- API contract presupus.


## Gate de acceptanță
Scenarii happy, invalid, timeout, 429 și retry verificate; modificări live aprobate explicit.

Verifică din trei perspective **diferite**: funcționare/probă, adversarial/riscuri, raportare la cerința clientului. Pentru niveluri mici, o singură revizie compactă poate acoperi perspectivele fără agenți suplimentari.

## Deliverables
INTEGRATION_CONTRACT.md + adapter + test evidence.

## Format raport final
`SCOPE / EVIDENCE / DECISIONS / APPROVAL / ACTIONS / TESTS(PASS|FAIL|NOT RUN) / QA / RISK / VERDICT`.
Nu produce jurnale imense și nu atribui scoruri fără date observate. Pentru procedura comună, citește DOAR secțiunile necesare din `resources/workflow-os/docs/OPERATING_PROTOCOL.md`.
