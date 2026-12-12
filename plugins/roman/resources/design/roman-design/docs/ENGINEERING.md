# Contract de execuție, graph, loop și context

## Router
L0: modificare mică, direct după acord. L1: Builder + review focalizat. L2: manager + Architect + Builder + QA pentru feature/landing important. L3: aceeași echipă, graph explicit, testare independentă, risc și release gate. Nu activa toți agenții la fiecare pas.

## Discovery
Verifică `claude --version`, `claude --help`, în UI `/help`, `/agents`, `/permissions`, `/context`, `/usage` dacă disponibile; inventariază fișierele `.claude`, pluginurile și MCP-urile fără a afișa secrete. Folosește Figma MCP sau exporturi aprobate; Playwright sau browser disponibil. Nu instala automat. În `CAPABILITIES.md` notează tool exact, disponibilitate, permisiune, cost și fallback.

## Task graph
`GRAPH.json`: listă tasks cu id, requirements, dependencies, mandatory, status, files, acceptance, attempts. Status PENDING/READY/RUNNING/VERIFYING/DONE/BLOCKED/FAILED/SKIPPED. DONE cere dovezi valide și dependențe DONE. Nu marca READY când dependențele nu sunt DONE. Managerul este unicul scriitor de stare. Paralelizează doar ownership disjunct.

## Bucla
OBSERVE → SELECT READY → PLAN → EXECUTE (autorizat) → VERIFY → CRITIQUE → CROSS-LOOP AUDIT → PERSIST → DECIDE. Verifică după fiecare schimbare cerințele, dependențele și hash-urile; redeschide taskurile afectate și descendenții. Reexecută teste focalizate, suite globale la milestone și final. Nu modifica teste/baseline pentru a ascunde regresii. După 2 loopuri fără progres schimbă strategia; după 3 oprește. Max retries și deadline se aprobă înainte.

## Evidence și context
`EVIDENCE.jsonl` păstrează task_id, requirement_id, check_id, result, artifact, sha256, inputs (path → hash), timestamp, reviewer. Hash-urile sunt ale fișierelor reale; raportul trebuie să conțină comanda, exit code și observația. Hash-ul atestă prospețimea, nu adevărul raportului. Salvează contract, decizii, graph, state și handoff, nu chat-ul integral. Context packet: task ID, scope, contract relevant, interfețe, fișiere, test, limită. Citește incremental, nu reîncărca Figma/brief integral. Preferă modelul disponibil potrivit sarcinii; subagenții consumă quota comună. Praguri propuse context 60/70/75% doar dacă măsurate; la 75% salvează și reia controlat.

## Quality gates
1. Funcțional: teste/build/typecheck/lint aplicabile. 2. Adversarial: review independent, edge cases, regressions, UX/a11y/security. 3. Acceptanță: fiecare R-ID și dovada actuală, aprobări umane dacă necesare. `verify.py` validează structura, hash-urile și acoperirea check-urilor, nu poate confirma singur calitatea vizuală sau autenticitatea rezultatelor.

## Oprire
SUCCESS numai după criterii obligatorii satisfăcute și aprobări; altfel BLOCKED, PARTIAL, NEEDS_HUMAN_REVIEW, FAILED, BUDGET_EXHAUSTED sau DEADLINE_REACHED. Oprește la final, fără îmbunătățiri artificiale. Nu deploy automat.
