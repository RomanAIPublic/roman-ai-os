# Agent Coordination Contract — 4 roluri, cheltuială adaptivă

## Echipa logică la L3
- Manager (main session): decide scope/level, deține relația cu utilizatorul, cere aprobare și decide acceptanța. Nu consumă contextul unei instanțe suplimentare.
- Architect (subagent, read-only): cercetează, pune întrebări de decizie și livrează plan, riscuri, criterii de acceptare.
- Builder (subagent, tools modificatoare dar gated): implementează numai loturi aprobate și returnează diff/test evidence.
- QA Critic (subagent, read-only): verifică independent, atacă ipoteze și cere probe, dar nu implementează.

## Contractul de input pentru orice subagent
- JOB_ID: identificator local al sarcinii
- GOAL: o singură propoziție
- SCOPE / NON-SCOPE: fișiere și efecte permise/interzise
- FACTS: date și căi verificate (fără secrete)
- ACCEPTANCE: criterii observabile
- APPROVAL: exact referința aprobării utilizatorului sau NONE
- TIME_BUDGET/CONTEXT: bugete numai dacă sunt cunoscute
- DELIVERABLE: artefactul ce trebuie returnat

## Contractul de output
- FINDINGS: fapte sau rezultat verificabil
- EVIDENCE: referințe spre fișiere, comenzi, output sau timecodes reale
- DECISIONS: alegeri și justificare scurtă
- CHANGES: doar ceea ce s-a schimbat cu adevărat
- TESTS: PASS / FAIL / NOT RUN, cu sursă
- RISKS: risc, severitate, remediere
- NEXT_ACTION: o singură cerere sau acțiune

## Cooperare fără conflicte
1. Architect și QA pot analiza independent în read-only doar dacă au ipoteze diferite clar definite.
2. Builder este singurul responsabil de editarea unui lot aprobat; nu permite doi builders concurenți asupra acelorași fișiere.
3. Criticul verifică exact diff-ul și criteriile; nu generează altă implementare fără cerere explicită.
4. Manager poate decide ACCEPTED, NEEDS_CHANGES, BLOCKED sau INSUFFICIENT_EVIDENCE; argumentează numai cu dovezi.
5. Dacă apare conflict: Critic formulează o obiecție falsificabilă → Builder răspunde o dată cu probă → Manager decide; după o reinspecție fără progres, escaladează utilizatorului.

## Model policy recomandată, ajustabilă după măsurători
- L0–L1: sesiunea principală pe modelul ales de utilizator; fără subagent obligatoriu.
- L2: Builder și QA pe model `sonnet` prin frontmatter, dacă accesibil; manager păstrează modelul ales.
- L3: Architect `inherit` pentru proiectare cu risc, Builder `sonnet` implicit, QA `sonnet`. Pentru implementări delicate, manager poate propune un model mai puternic și compara cost/calitate după un pilot; nu îl comută arbitrar.
- Versiunile exacte și disponibilitatea modelelor depind de cont, provider și configurația locală; nu deducem din denumirea «ULTRA PLAN».

## Cazuri în care nu creăm echipa completă
- Întrebare punctuală despre cod;
- corectarea unei singure linii cu test evident;
- analiză read-only a unui script;
- schimbare cosmetică fără risc extern și fără nevoie de divergență creativă.
