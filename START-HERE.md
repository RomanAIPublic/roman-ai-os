# ROMAN AI OS 2.0 — Community Edition

Un singur plugin Claude Code. Cinci comenzi publice. Nu trebuie să instalezi toate workflow-urile separat.

## Instalare din GitHub (recomandată)
```
claude plugin marketplace add RomanAIPublic/roman-ai-os
claude plugin install roman@roman-ai-os
```
Verifică `claude plugin list`, apoi deschide o sesiune nouă și scrie `/roman:help`.

## Instalare rapidă (test local)
1. Extrage ZIP într-un folder stabil. Deschide terminalul din proiectul tău (VS Code/Cursor). Claude Code trebuie instalat și autentificat separat.
2. Rulează `claude --version` și `claude --help`. Pornește `claude --plugin-dir "/cale/ROMAN_AI_OS_2_0/plugins/roman"` (înlocuiește calea cu cea reală). Aceasta încarcă pluginul pentru sesiune, fără copierea configurației proiectului.
3. În Claude Code: `/roman:help`. Verifică dacă sunt disponibile cele cinci comenzi. Alte pluginuri sau skills deja instalate pot avea comenzi proprii; acest pachet nu le dezinstalează.

## Instalare persistentă (opțional)
În terminal, din rădăcina arhivei extrase:
```
claude plugin validate .
claude plugin marketplace add ./
claude plugin install roman@roman-ai-os
```
Verifică `claude plugin list`, apoi deschide o sesiune nouă. Nu folosi simultan încărcarea temporară și instalarea persistentă a aceluiași plugin. Menține folderul marketplace disponibil. Pentru revenire: `claude plugin uninstall roman@roman-ai-os` și, dacă dorești, elimină marketplace-ul prin managerul de pluginuri.

## Cele 5 comenzi
- `/roman:build` — construiește, repară, implementează, creează video. Aprobă planul înainte de modificări.
- `/roman:plan` — strategie, brief, arhitectură, specificații; fără modificări.
- `/roman:review` — audit independent și verificări; fără modificări de sursă.
- `/roman:overnight` — preflight și configurare propusă, nu launcher autonom.
- `/roman:help` — ghid, inventar, capabilități.

Exemple:
```
/roman:build Creează un website premium pentru un studio de arhitectură.
/roman:build Repară bugul de autentificare și testează regresia.
/roman:build Creează un reel vertical cu Remotion din scriptul meu.
/roman:plan Construiește strategia de marketing pentru 30 de zile.
/roman:plan Proiectează o automatizare AI pentru procesarea leadurilor.
/roman:review Verifică aplicația înainte de predarea clientului; nu modifica nimic.
/roman:review Folosește NEXUS dual-review, cu Codex numai după aprobarea transferului.
/roman:overnight Pregătește execuția autonomă pentru task-urile aprobate.
```

Poți cere o procedură exactă prin argument: `/roman:plan Folosește atelier/creative-direction`. Vezi CATALOG.md pentru toate ID-urile istorice. Nu activa manual folderele legacy.

## Ce faci înainte de client work
Folosește Plan Mode și configurează permisiunile proiectului. Nu permite modificări fără acord. Nu activa bypass. Pluginul include instrucțiuni, nu impune tehnic toate aceste reguli; permisiunile și sandbox-ul Claude sunt obligatorii. Figma MCP, browser, test runner, FFmpeg și modele secundare sunt opționale și trebuie configurate separat. Nu trimite datele clienților altor furnizori fără autorizare.

## Nivel avansat
- `plugins/roman/PROTOCOL.md`, `ROUTING.md` — reguli și router.
- `plugins/roman/modules/` — 10 module interne; nu sunt comenzi vizibile.
- `plugins/roman/resources/` — template-uri, documentație, QA și master prompt Overnight.
- `plugins/roman/resources/NEXUS_INTEGRATION.md` — handoff cross-provider manual; automatizarea live nu este inclusă.
- `legacy/` — ZIP v1 intact, pentru migrare și compatibilitate, nu se instalează automat.
- `CATALOG.md` — trasabilitate 84 intrări.
- `VALIDATION.md` — testele reale și limitele.

Documentație Claude Code: https://code.claude.com/docs/en/plugins ; https://code.claude.com/docs/en/plugin-marketplaces ; https://code.claude.com/docs/en/skills .
