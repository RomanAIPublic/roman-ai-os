# NEXUS — integrare multi-model (manuală, opțională)

Versiunea 2.0 livrează protocoale și rutare, nu un serviciu automat cross-provider. Claude Code rămâne runtime-ul principal. Codex/Gemini nu sunt subagenți Claude nativi. Nu este necesar să ai toate abonamentele.

1. Verifică `claude --version`, `codex --version`, `gemini --version` și `--help` local. Nu instala automat. Antigravity este o interfață distinctă; Gemini CLI nu echivalează cu Antigravity.
2. În Claude `/roman:plan` sau `/roman:review`, cere NEXUS și indică ce furnizor autorizezi. Creează în chat un packet conform context-packet.schema.json. Revizuiește manual datele, elimină secretele și confirmă că politica clientului permite transferul. Schema nu este un filtru de secrete.
3. Copiază doar packetul autorizat în sesiunea furnizorului ales. Pentru Codex review folosește o sesiune read-only, fără acces la repository-ul complet dacă nu e necesar. CLI suportă `codex exec --sandbox read-only` (verifică versiunea). Pentru Gemini folosește conversația/planificarea fără instrumente cu efecte; headless `gemini -p` este disponibil în CLI, nu este automat izolat. Nu automatiza transferul fără controale și testare.
4. Cere raport structurat: task ID, verdict, findings cu severitate, fișier/linie, reproducere și dovezi. Adu raportul în Claude, validează fiecare finding înainte de fix. Nu transmite automat transcripturi sau fișiere întregi.
5. Pentru automatizare reală proiectează adaptor separat cu auth, sandbox, allowlist, timeouts, audit, cost, validarea JSON și verificarea permisiunilor. Testează cu mock-uri și apoi proiecte sintetice. Un model nu trebuie să își poată modifica propriul watchdog. Nu declara integrat dacă nu a fost rulat.

Surse: https://code.claude.com/docs/en/skills ; https://developers.openai.com/cookbook/examples/codex/build_code_review_with_codex_sdk ; https://geminicli.com/docs/cli/headless/ .
