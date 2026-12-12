# Validare ROMAN AI OS 2.0

## Teste locale executate

```text
PASS: 84 mapped entries; 69 unique paths; 15 aliases; 69 source hashes; 5 public skills; 10 modules; 168 lookup checks; invalid lookup rejected; manifests parsed.
```

- Arhiva v1 este păstrată bit cu bit; SHA-256: `a32dc35b1af3870ccf7485b3f0c6104afadc33007902ba426373e0c715612ed4`.
- Cele 15 aliasuri sunt consolidate în proceduri canonice, inclusiv checklisturile rapide.
- Structura pluginului și marketplace-ului urmărește documentația oficială consultată.

## Limite

- Acoperirea 84/84 este structurală, nu un benchmark funcțional al agenților. Nu s-au rulat Claude Code, Codex sau Gemini în acest mediu; `claude plugin validate` și smoke testul real se execută local conform START-HERE.md.
- Routerul semantic este ghidat de instrucțiuni; scriptul route.py validează doar căutarea exactă după ID, nu intenția naturală.
- NEXUS include 15 proceduri și protocol de transfer manual; adaptoarele automate, facturarea, supervisorul Overnight, watchdogul și sleep nu sunt implementate/activate în această versiune.
- Regulile de aprobare sunt instrucțiuni; enforcement-ul depinde de permisiunile și sandbox-ul configurate local. Nu sunt activate hooks legacy.
- QA browser/Figma și eficiența tokenilor necesită testare reală pe proiecte.

## Teste în Claude Code (12 decembrie 2026, Claude Code 2.1.331, macOS)

- `claude plugin validate .`: PASS, fără avertismente.
- Instalare din GitHub: `claude plugin marketplace add RomanAIPublic/roman-ai-os` și `claude plugin install roman@roman-ai-os`: PASS; `claude plugin list` arată pluginul activ.
- `/roman:help` într-o sesiune nouă: răspunde cu cele cinci comenzi, fără să modifice nimic.
- Instalare dintr-un folder local: `claude plugin marketplace add ./` merge; forma `claude plugin marketplace add .` (fără `/`) e refuzată de această versiune.
- `claude --plugin-dir …/plugins/roman`: comenzile se încarcă; Claude Code poate cere voie să citească fișierele pluginului.
