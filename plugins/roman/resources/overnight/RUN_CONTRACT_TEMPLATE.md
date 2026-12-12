# Contract overnight — completează înainte de lansare
- Run ID:
- Obiectiv și requirement IDs:
- Workspace/worktree autorizat:
- Fișiere și acțiuni autorizate:
- Operațiuni interzise:
- Criterii de acceptare și comenzi de test:
- Deadline absolut + timezone:
- Max loop-uri și timeout per operațiune:
- Buget/quota verificabilă, rezervă finală:
- Politică dacă telemetria lipsește:
- Concurență maximă:
- Permisiuni și sandbox testate:
- Politică de sleep (implicit numai SUCCESS verificat):
- Supervisor/verifier testat:
- Aprobare explicită a utilizatorului (data și scope):

Un câmp esențial necompletat blochează pornirea autonomă. Nu folosi contractul ca permisiune implicită pentru orice acțiune. Testează scenarii SUCCESS, BLOCKED, FAILED, TIMEOUT, CONTEXT_LIMIT, RATE_LIMIT și PROCESS_CRASH, fără sleep real până la aprobare.
