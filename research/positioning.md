# Scorensic: positioning & UK go-to-market wedge

## 1. Primary door
**Bet on Door B (business); use Door A as proof and distribution.** YC W27’s “Own Your Intelligence” and “AI for the Air-Gapped Economy” point toward turning workflows into evaluations and running AI in customer-controlled environments. Door B ties that tailwind to a buying decision and has an initial task pack and exploratory run. Door A has proof, but grader integrity alone risks being a feature. Cloud-run harness/training means do not promise air-gapped operation or data containment until data flows are verified.

## 2. One-line pitch
**Before you trust a local model with customer complaints, Scorensic checks that the test marking it is honest—then shows how it handles your cases.**

## 3. UK beachhead
**UK retail financial-services complaints operations**, for teams assessing AI to triage complaints or draft replies—not make autonomous final decisions. FCA DISP gives concrete rules, including an eight-week final-response limit for most complaints, with exceptions. The first pack (54 tasks, 8 letters) and exploratory run (two local 3B models: 0/8 deadlines and neither compliant final response) make a sharper starting point than generic “regulated AI.” This is one small run, not sector-wide performance evidence. Integrity-checked marking matters: a bad rubric could wrongly green-light a pilot.

## 4. Lab adoption wedge
Offer **a CI check through the existing Inspect adapter**; first seek an upstream contribution to Inspect/inspect_evals, not a dashboard or new platform. Labs can test their own known-good/known-bad outputs before trusting scorer results. The inspect_evals #2334 bug gives a concrete motivation. Harbor can follow when its adapter is ready. “UK-wide leading” would require repeated use across UK labs/maintainers, reproducible findings, and upstream distribution—not just a PR. With harness work in the cloud, UK-wide initially means remotely distributable tooling, not proven on-prem coverage or institutional adoption.

## 5. Moat & the “feature vs company” risk
**Today, this looks more like a feature than a standalone company.** Inspect, Harbor, W&B, Braintrust, or Hugging Face could add basic grader checks; probes are easy to copy. A possible moat is a permissioned, independently reviewed library of task-specific valid/invalid examples, linked to rubric rules and provenance across frameworks and regulated workflows. Checks are copyable; trusted coverage and review history take time. This is a hypothesis, not a moat yet. Prove repeat use and willingness to pay first.

## 6. 5-conversation validation script
Have exactly these five conversations within three weeks; ask only the question shown.

1. **Complaints operations director, FCA-regulated retail lender/bank:** “Tell me about the last AI complaint-handling decision you delayed because you could not trust the outputs.”
2. **Conduct-risk / complaints QA lead, same segment:** “How did you last test whether an AI-drafted response met DISP rules, and what did that test miss?”
3. **AI product or model-risk owner, same segment, with pilot influence:** “What upcoming decision would a test on your own complaint cases change?”
4. **Inspect AI / inspect_evals maintainer:** “Would you run an integrity check on a real scorer in CI through an Inspect adapter, and what would block it?”
5. **Evaluation lead at a UK AI safety lab or benchmark team:** “When did a grader issue last change a result you relied on, and what test would you adopt now?”

**Door B pass:** at least **2/3** business conversations yield a named live decision, a data owner willing to provide de-identified cases, and a dated pilot next step. Otherwise fail; compliments do not count. **Door A pass:** at least **1/2** lab conversations yields a scheduled CI trial on a real scorer or an upstream PR with a named maintainer and date. Otherwise fail; interest alone does not count.

## 7. Sources/Assumptions
- Product capabilities and results are **brief-reported**, not independently reproduced: one real grader bug (2/3 defect types; zero false alarms on fixed scorers) and one small complaints run. Do not generalize.
- YC, “Requests for Startups: Winter 2027,” “Own Your Intelligence” and “AI for the Air-Gapped Economy” (ycombinator.com/rfs), fetched for this report. Tailwind, not demand evidence.
- FCA Handbook, **DISP 1.6.2R** (handbook.fca.org.uk): final-response timing; verify firm/product applicability and exceptions before buyer-facing claims.
- Inspect scorer docs (inspect.aisi.org.uk/scorers.html) and Scorensic `research/evidence.json` E09, E15–E16 support context; E16 classifies absence of built-in validation as a hypothesis.
- **HYPOTHESIS:** complaints teams will pay for integrity proof; upstream CI adoption can create a UK lab wedge; reviewed cross-domain fixtures can become a moat. Web search was unavailable; no market-size, demand, or adoption figures asserted.

VERSION=1
