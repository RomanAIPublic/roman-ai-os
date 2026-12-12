# Integrare overnight (opțională)
Acest pachet nu instalează un watchdog, nu activează autonomie și nu pune Mac-ul pe sleep. Workflow-ul `/wf-design-overnight` este un protocol pentru integrarea cu un supervisor deja verificat.
1. Aprobă brief, design contract, baseline-uri, task graph, scope, deadline, limită de iterații, cost și permisiuni.
2. Într-un worktree izolat, verifică baseline, lock unic de run, backup, recuperare și mecanism de oprire. Nu folosi bypassPermissions.
3. Supervisorul extern trebuie să lanseze Claude cu opțiunile suportate local, să monitorizeze heartbeat/deadline/quota (dacă disponibilă), să ruleze verificări deterministe, să oprească procesele proprii și să gestioneze crash/timeout/rate-limit.
4. Folosește o singură buclă de orchestrare. Nu porni `/loop` sau `/goal` în paralel pentru același task. Confirmă disponibilitatea prin `/help`.
5. În mod unattended, o aprobare temporară pe contract poate acoperi numai operațiunile reversibile autorizate; orice altă operațiune devine BLOCKED. Nu publica, nu trimite date, nu activează cost suplimentar.
6. Sleep: doar supervisor/launcher separat, după terminarea procesului și validarea reală a SUCCESS, cu acordul utilizatorului și fără alte activități care ar fi întrerupte. `caffeinate` și `pmset sleepnow` sunt instrumente macOS, nu instrucțiuni executate de acest pack. Testează mai întâi cu sleep simulat.
7. Integrează `verify.py` în gate, dar rulează și comenzile reale de test aprobate; un JSON PASS nu este dovadă suficientă.
