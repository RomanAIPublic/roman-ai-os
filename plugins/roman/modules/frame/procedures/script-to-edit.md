# Procedură internă — frame/script-to-edit

Referință migrată din wf-17-script-to-edit. Căile către resources/, modules/ și ROUTING.md sunt relative la rădăcina pluginului ROMAN. Nu invoca vechile comenzi; aplică procedura ca referință sub contractul comenzii publice. Plan/review rămân read-only; aprobarea nu se moștenește din acest document.

# 17. Script-to-Edit

## Misiune
Transformă scriptul și materialul brut într-o fișă executabilă de montaj.

## Argumentul taskului
`[argumentul primit de comanda publică]`

Dacă argumentul este gol, folosește solicitarea curentă a utilizatorului. Nu presupune asset-uri, fișiere, skills sau teste neidentificate.

## Inputul care trebuie verificat
Script/transcript cu timecodes, footage, asset inventory, brand, format, deadline.

## Nivel inițial propus
L2; recalibrează la L0–L3 folosind impactul real, incertitudinea și riscul. Pentru L3 folosește 4 roluri, dar managerul este conversația principală, nu încă o instanță separată.

## Execuție — pași obligați, progresivi
1. Segmentează mesajul în secvențe și obiective de comunicare.
2. Sincronizează voiceover-ul, scenariul și spațiul disponibil pe ecran.
3. Pentru fiecare segment definește shot, overlay, animație, durată, sunet și motiv.
4. Separă ce poate fi implementat automat în Remotion de ce cere asset real sau decizie artistică.
5. Cere aprobarea edit list-ului; implementează doar după accept.
6. Testează exportul final și validează timing, subtitrări, rezoluție și drepturi.

## Aprobări și operațiuni cu efect
- Discover și planificare READ-ONLY la început. Înainte de orice modificare, arată lista fișierelor/efectelor, beneficiul, riscurile, testele și fallback; așteaptă aprobarea explicită a utilizatorului.
- Înainte de acțiuni externe, publicare, trimitere, deploy sau costuri, cere aprobare distinctă. Nu substitui o recomandare de agent pentru aprobarea umană.
- Nu interpreta invocarea acestui skill drept aprobare de modificare.

## Criticul trebuie să atace explicit
- Timecodes inventate din script fără audio.
- Overlays imposibil de citit.
- Cadre neacoperite de footage.


## Gate de acceptanță
Timeline executabil fără asset-uri presupuse; text lizibil; sync și export validate.

Verifică din trei perspective **diferite**: funcționare/probă, adversarial/riscuri, raportare la cerința clientului. Pentru niveluri mici, o singură revizie compactă poate acoperi perspectivele fără agenți suplimentari.

## Deliverables
EDIT_SHEET.csv + asset list + QC render report.

## Format raport final
`SCOPE / EVIDENCE / DECISIONS / APPROVAL / ACTIONS / TESTS(PASS|FAIL|NOT RUN) / QA / RISK / VERDICT`.
Nu produce jurnale imense și nu atribui scoruri fără date observate. Pentru procedura comună, citește DOAR secțiunile necesare din `resources/workflow-os/docs/OPERATING_PROTOCOL.md`.
