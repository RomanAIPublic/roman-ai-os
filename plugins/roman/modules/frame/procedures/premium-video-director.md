# Procedură internă — frame/premium-video-director

Referință migrată din wf-13-premium-video-director. Căile către resources/, modules/ și ROUTING.md sunt relative la rădăcina pluginului ROMAN. Nu invoca vechile comenzi; aplică procedura ca referință sub contractul comenzii publice. Plan/review rămân read-only; aprobarea nu se moștenește din acest document.

# 13. Premium Video Director

## Misiune
Concepe o direcție de editare personalizată, realizabilă în Remotion/FFmpeg.

## Argumentul taskului
`[argumentul primit de comanda publică]`

Dacă argumentul este gol, folosește solicitarea curentă a utilizatorului. Nu presupune asset-uri, fișiere, skills sau teste neidentificate.

## Inputul care trebuie verificat
Brief, audiență, obiectiv, video sursă, brand, asset-uri, durată, platformă, timp/buget.

## Nivel inițial propus
L2; recalibrează la L0–L3 folosind impactul real, incertitudinea și riscul. Pentru L3 folosește 4 roluri, dar managerul este conversația principală, nu încă o instanță separată.

## Execuție — pași obligați, progresivi
1. Cercetează mesajul și publicul; distinge ce este probat de ipoteze.
2. Propune 2–3 concepte distincte cu promisiune, ritm și limbaj vizual.
3. Compară conceptele pe relevanță, retenție ipotetică, timp de implementare și distinctivitate.
4. Prezintă storyboard pe secunde și cere aprobarea direcției.
5. Elaborează fisa shot-by-shot: imagini, motion, sunet, capturi, copy, asset sources.
6. QC: sound sync, text safe area, contrast, tempo, brand, export, frame errors.

## Aprobări și operațiuni cu efect
- Discover și planificare READ-ONLY la început. Înainte de orice modificare, arată lista fișierelor/efectelor, beneficiul, riscurile, testele și fallback; așteaptă aprobarea explicită a utilizatorului.
- Înainte de acțiuni externe, publicare, trimitere, deploy sau costuri, cere aprobare distinctă. Nu substitui o recomandare de agent pentru aprobarea umană.
- Nu interpreta invocarea acestui skill drept aprobare de modificare.

## Criticul trebuie să atace explicit
- Efecte decorative fără sens.
- B-roll generic.
- Timecodes fără material sursă.
- Drepturi pentru asset-uri.


## Gate de acceptanță
Direcție distinctă aprobată; edit blueprint executabil; export verificat la rezoluția platformei.

Verifică din trei perspective **diferite**: funcționare/probă, adversarial/riscuri, raportare la cerința clientului. Pentru niveluri mici, o singură revizie compactă poate acoperi perspectivele fără agenți suplimentari.

## Deliverables
VIDEO_STRATEGY.md, EDIT_DECISIONS.md, TIMELINE.csv, QA_EXPORT.md.

## Format raport final
`SCOPE / EVIDENCE / DECISIONS / APPROVAL / ACTIONS / TESTS(PASS|FAIL|NOT RUN) / QA / RISK / VERDICT`.
Nu produce jurnale imense și nu atribui scoruri fără date observate. Pentru procedura comună, citește DOAR secțiunile necesare din `resources/workflow-os/docs/OPERATING_PROTOCOL.md`.
