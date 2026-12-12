# ROMAN AI OS 2.0 · Community Edition

Un singur plugin pentru Claude Code, cu cinci comenzi: `build`, `plan`, `review`, `overnight` și `help`. În spate sunt
10 module cu 70 de proceduri pentru software, design, video, marketing, automatizări, lucru cu clienți, QA, context,
lucru cu mai multe modele și pregătirea sesiunilor autonome. Nu instalezi fiecare workflow separat: instalezi pluginul o
dată și folosești cele cinci comenzi.

Făcut pentru membrii AI BUILDERS CLUB. Licență MIT.

## Ce îți trebuie

- **Claude Code** instalat și autentificat (`claude --version` trebuie să meargă în terminal).
- **Git**, doar dacă instalezi din GitHub sau clonezi repo-ul.
- **Python 3**, doar dacă vrei să rulezi testul pachetului (`tests/validate.py`) sau căutarea după ID (`scripts/route.py`).
- Opțional, doar pentru unele proceduri: Playwright (QA de browser), FFmpeg (video), Figma MCP, Codex sau Gemini (review
  cu alt model). Nimic din ele nu se instalează automat.

## Instalare

### Varianta 1: din GitHub (recomandată)

În terminal:

```bash
claude plugin marketplace add RomanAIPublic/roman-ai-os
claude plugin install roman@roman-ai-os
```

Verifici:

```bash
claude plugin list
```

Apoi deschizi o sesiune nouă de Claude Code și scrii `/roman:help`. Trebuie să vezi cele cinci comenzi.

### Varianta 2: probă, fără instalare

Descarci repo-ul (butonul **Code → Download ZIP** sau `git clone https://github.com/RomanAIPublic/roman-ai-os.git`), apoi
din proiectul tău pornești Claude Code cu pluginul încărcat doar pentru sesiunea asta:

```bash
claude --plugin-dir "/calea/catre/roman-ai-os/plugins/roman"
```

Înlocuiești calea cu cea reală. Pe Windows, în PowerShell, calea arată așa:
`claude --plugin-dir "C:\Users\nume\roman-ai-os\plugins\roman"`.

Nu folosi în același timp proba (varianta 2) și instalarea permanentă (variantele 1 sau 3) pentru același plugin.

La prima comandă, Claude Code îți poate cere voie să citească fișierele pluginului (de exemplu `ROUTING.md` și
`PROTOCOL.md`). Sunt doar instrucțiunile pluginului: răspunzi Yes.

### Varianta 3: instalare permanentă dintr-un folder local

Din folderul repo-ului descărcat:

```bash
claude plugin validate .
claude plugin marketplace add ./
claude plugin install roman@roman-ai-os
```

Ține folderul în același loc: Claude Code citește pluginul de acolo.

### Actualizare și dezinstalare

```bash
claude plugin marketplace update roman-ai-os
claude plugin update roman@roman-ai-os
```

```bash
claude plugin uninstall roman@roman-ai-os
claude plugin marketplace remove roman-ai-os
```

## Cele 5 comenzi

| Comandă | Ce face | Modifică fișiere? |
|---|---|---|
| `/roman:build` | Construiește, repară, implementează, creează livrabile (inclusiv video) | Da, doar după ce aprobi planul |
| `/roman:plan` | Strategie, brief, arhitectură, specificații | Nu |
| `/roman:review` | Audit independent și verificări | Nu modifică sursa |
| `/roman:overnight` | Preflight și configurare propusă pentru o sesiune autonomă | Nu pornește nimic singur |
| `/roman:help` | Ghid, inventar, capabilități | Nu |

Exemple:

```text
/roman:build Creează un website premium pentru un studio de arhitectură.
/roman:build Repară bugul de autentificare și testează regresia.
/roman:build Creează un reel vertical cu Remotion din scriptul meu.
/roman:plan Construiește strategia de marketing pentru 30 de zile.
/roman:plan Proiectează o automatizare AI pentru procesarea lead-urilor.
/roman:review Verifică aplicația înainte de predarea către client; nu modifica nimic.
/roman:review Folosește NEXUS dual-review, cu Codex numai după aprobarea transferului.
/roman:overnight Pregătește execuția autonomă pentru task-urile aprobate.
```

Poți cere o procedură exactă: `/roman:plan Folosește atelier/creative-direction`. Toate ID-urile sunt în
[CATALOG.md](CATALOG.md).

Comenzile pornesc doar când le scrii tu: Claude nu le invocă singur.

## Cele 10 module

Fiecare comandă alege singură modulul potrivit după ce ceri (regulile sunt în `plugins/roman/ROUTING.md`).

| Modul | Pentru ce | Proceduri |
|---|---|---|
| `forge` | Cod, API, bug-uri, refactor | 9 |
| `atelier` | Website, Figma, UI, design system | 21 |
| `frame` | Video, script, motion, Remotion | 5 |
| `pulse` | Campanii, hook-uri, retenție, growth | 4 |
| `flow` | Agenți AI, n8n, integrări | 1 |
| `command` | Brief, oferte, revizii, livrare către client | 5 |
| `sentinel` | Teste, securitate, regresie, release | 4 |
| `core` | Context, inventar, buget, checkpoint | 4 |
| `nexus` | Review și orchestrare cu mai multe modele (Codex, Gemini) | 15 |
| `nocturne` | Pregătirea sesiunilor autonome (noaptea) | 2 |

## Siguranță

- **Aprobi înainte de orice modificare.** `build` îți arată planul, fișierele și testele și așteaptă „da”. `plan`,
  `review` și `help` nu modifică nimic.
- **Git push, deploy, plăți, trimiteri către client sau către alt furnizor AI** cer un acord separat, de fiecare dată.
- **Pluginul dă instrucțiuni, nu impune tehnic regulile.** Permisiunile Claude Code rămân obligatorii: folosește Plan Mode,
  setează permisiunile proiectului și nu activa modul bypass. Un exemplu de setări e în
  `plugins/roman/resources/design/roman-design/docs/settings.example.json`.
- **Nu activează nimic automat:** nici hook-uri, nici servere MCP, nici dependențe. Hook-ul `approval_guard.py` din
  `resources/workflow-os/.claude/hooks/` e un model pe care îl activezi tu, dacă vrei, în proiectul tău.
- Nu trimite datele clienților către alți furnizori fără acordul lor.

## Structura repo-ului

```text
.claude-plugin/marketplace.json   marketplace-ul (numele: roman-ai-os)
plugins/roman/                    pluginul
  .claude-plugin/plugin.json      numele, versiunea
  skills/                         cele 5 comenzi (build, plan, review, overnight, help)
  agents/                         agenții architect, builder, qa
  modules/                        cele 10 module și procedurile lor
  resources/                      template-uri, documentație, QA, promptul Overnight
  PROTOCOL.md, ROUTING.md         regulile comune și alegerea modulului
  manifest.json                   cele 84 de intrări (ID istoric → procedură)
  scripts/route.py                căutare exactă după ID (doar citire)
examples/studio-nord/             un exemplu de proiect de design: brief, contract, tokens, site, criterii de acceptanță
legacy/                           arhiva v1, păstrată pentru migrare (nu se instalează)
tests/validate.py                 testul pachetului
CATALOG.md                        toate cele 84 de intrări
START-HERE.md                     ghidul scurt de pornire
VALIDATION.md                     ce s-a testat și limitele
```

## Testul pachetului

```bash
python3 tests/validate.py
```

Verifică structura: cele 84 de intrări, cele 5 comenzi, cele 10 module, că fiecare procedură există și că arhiva v1 e
intactă. Ce s-a testat în Claude Code și limitele sunt în
[VALIDATION.md](VALIDATION.md).

## Licență

MIT, vezi [LICENSE](LICENSE).
