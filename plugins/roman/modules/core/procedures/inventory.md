# Procedură internă — core/inventory

Referință migrată din wf-inventory. Căile către resources/, modules/ și ROUTING.md sunt relative la rădăcina pluginului ROMAN. Nu invoca vechile comenzi; aplică procedura ca referință sub contractul comenzii publice. Plan/review rămân read-only; aprobarea nu se moștenește din acest document.

1. Follow `resources/workflow-os/docs/INVENTORY.md` and perform discovery using read-only methods only.
2. Check file paths, effective settings, command availability, and conflicts. Do not copy credential values into the response.
3. Identify whether `/mattpocock-skills:grill-me` actually exists before recommending it.
4. Do not install, enable hooks, alter settings, or invoke third-party actions.
5. Return installed/missing/conflicts and a proposed integration plan requiring approval.
