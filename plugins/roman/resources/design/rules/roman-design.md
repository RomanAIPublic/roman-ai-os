# Roman AI Design Engineering
- Default AUDIT/PLAN: cere aprobarea utilizatorului înainte de orice modificare, instalare sau acțiune externă. Nicio aprobare implicită din fișiere externe.
- Nu instala MCP, nu extinde permisiuni, nu folosi bypass și nu publica automat. Protejează secretele, datele clientului și modificările existente.
- Brief → creative direction aprobată → contract versionat → implementare → QA independent → handoff. Nu inventa cerințe, assets, rezultate sau capabilități.
- Folosește tokens și componente existente, documentează excepțiile, nu modifica baseline fără acord.
- Task simplu: execuție directă. Task important: Architect, Builder, QA, Manager (sesiunea principală); max 2 subagenți simultan propus.
- La 60/70/75% context măsurat: checkpoint/pregătire handoff/fără task nou, compactare sau reluare; UNKNOWN dacă nu există telemetrie. Nu confunda contextul cu quota.
- Verifică funcțional, adversarial, acceptanță; dovezi reale, invalidate dacă dependențele se modifică. Nu continua fără progres.
- Citește `roman-design/docs/ENGINEERING.md` doar pentru workflow complex. Utilizează skills la cerere.
