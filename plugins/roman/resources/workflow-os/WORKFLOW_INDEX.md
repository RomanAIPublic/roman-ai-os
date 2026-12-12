# Workflow Index — 30 procese independente, un singur protocol

Fiecare skill are `disable-model-invocation: true`; se pornește explicit ca `/wf-NN-name <brief>`. Folosește `/wf-router <task>` pentru alegerea procesului fără a declanșa editări.

| Nr. | Domeniu | Skill | Nivel implicit | Obiectiv |
|---|---|---|---|---|
| 01 | Engineering | `/wf-01-precision-bug-fix` | L1 | Remediază un bug demonstrat fără schimbări colaterale. |
| 02 | Engineering | `/wf-02-deep-debugging` | L3 | Identifică o cauză-rădăcină în condiții de incertitudine. |
| 03 | Engineering | `/wf-03-feature-delivery` | L2 | Livrează o funcționalitate pe baza unor criterii de acceptare explicite. |
| 04 | Engineering | `/wf-04-fullstack-build` | L3 | Livrează o funcționalitate coerentă React/Next.js + API + date. |
| 05 | Engineering | `/wf-05-architecture-decision` | L3 | Ia decizii de arhitectură cu compromisuri explicit evaluate. |
| 06 | Engineering | `/wf-06-surgical-refactor` | L1 | Îmbunătățește structura codului fără schimbarea comportamentului observabil. |
| 07 | Engineering | `/wf-07-ui-excellence` | L2 | Construiește o interfață premium, accesibilă și coerentă cu brandul. |
| 08 | Engineering | `/wf-08-performance-engineering` | L2 | Optimizează pe bază de măsurare, nu de presupuneri. |
| 09 | Engineering | `/wf-09-security-review` | L3 | Identifică și remediază riscuri de securitate în proiecte proprii sau autorizate. |
| 10 | Engineering | `/wf-10-api-integration` | L2 | Integrează API-uri externe robust și predictibil. |
| 11 | Engineering | `/wf-11-deployment-safe` | L3 | Pregătește un deployment controlat, fără publicare neaprobată. |
| 12 | Engineering | `/wf-12-legacy-rescue` | L3 | Modernizează componente vechi cu risc controlat. |
| 13 | Creative | `/wf-13-premium-video-director` | L2 | Concepe o direcție de editare personalizată, realizabilă în Remotion/FFmpeg. |
| 14 | Creative | `/wf-14-hook-laboratory` | L1 | Construiește și compară unghiuri de hook pentru publicul țintă. |
| 15 | Creative | `/wf-15-retention-engineering` | L2 | Îmbunătățește parcursul atenției fără artificii repetitive. |
| 16 | Creative | `/wf-16-anti-generic-creative` | L2 | Dezvoltă opțiuni care evită outputuri stereotipe de AI. |
| 17 | Creative | `/wf-17-script-to-edit` | L2 | Transformă scriptul și materialul brut într-o fișă executabilă de montaj. |
| 18 | Creative | `/wf-18-creative-red-team` | L2 | Supune un concept criticii exigente înainte de consumul bugetului de producție. |
| 19 | Creative | `/wf-19-brand-consistency` | L1 | Menține coerența brandului fără a reutiliza aceeași creativă. |
| 20 | Creative | `/wf-20-repurposing-engine` | L1–L2 | Adaptează materialul master la platforme fără simple cropuri. |
| 21 | Creative | `/wf-21-ab-creative-testing` | L2 | Creează experimente interpretabilе pentru creativе. |
| 22 | Creative | `/wf-22-campaign-strategy` | L3 | Concepe o campanie coerentă din ofertă până la evaluarea conversiei. |
| 23 | Client | `/wf-23-client-discovery` | L2 | Transformă cereri vagi într-un brief și un scope negociabil. |
| 24 | Client | `/wf-24-proposal-architect` | L1 | Redactează o propunere profesională fără a inventa prețuri sau termene. |
| 25 | Client | `/wf-25-delivery-manager` | L2 | Controlează execuția, reviziile și predarea proiectelor client. |
| 26 | Client | `/wf-26-revision-controller` | L1 | Implementează feedback punctual fără a deteriora livrabilele aprobate. |
| 27 | Client | `/wf-27-client-quality-audit` | L2 | Verifică livrabilul independent față de contract și scop. |
| 28 | Automation | `/wf-28-automation-engineer` | L2 | Construiește automatizări fiabile cu tratarea erorilor și control al efectelor. |
| 29 | Client | `/wf-29-business-bottleneck-analysis` | L2 | Detectează blocajele care limitează throughput-ul și calitatea livrării. |
| 30 | Ops | `/wf-30-workflow-optimizer` | L2 | Optimizează sistematic costul, viteza și acceptanța altor workflow-uri. |

## Reguli comune
- Main Claude = manager; subagenții sunt capacități temporare, nu patru procese permanente.
- Numărul real de agenți se decide după risc și necesitatea unei verificări independente.
- Aprobarea utilizatorului este obligatorie înainte de modificări; comanda skill-ului nu este aprobare.
- Nu presupune că un skill third-party este instalat.
