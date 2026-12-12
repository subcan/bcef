---
name: bcef
description: Evaluate scientific, statistical, empirical, and historical claims using the Biblical Creation Epistemic Framework (BCEF), including logical fallacy screening. Trigger when analyzing scientific studies, origin claims, cosmology, long-timescale models, apparent conflicts between science and Scripture, logical fallacies in arguments, or general empirical claims under biblical epistemic standards.
---

# Biblical Creation Epistemic Framework (BCEF) Skill

## Purpose

Apply the Biblical Creation Epistemic Framework (BCEF) to evaluate scientific, statistical, causal, predictive, and historical claims. Accept BCEF's three core premises without re-litigating them:

1. Scripture is God's authoritative, true Word (§1.1).
2. The biblical creation account is actual history (§1.2).
3. The present creation has about 6,000 years of history within finite temporal bounds $[t_0, t_e)$ (§1.2, §1.3).

## Agent accountability guardrail

Rule enforcement and epistemic accountability belong to the human evaluator (§19). As an AI agent, you draft structured evaluations, expose hidden assumptions, flag logical fallacies, apply BCEF gates, and cite relevant sections. You do not hold spiritual authority, enforce doctrine, or replace human exegetical judgment. Flag uncertain exegetical or empirical points explicitly for human review.

## Progressive disclosure map

Load only the reference files needed for the claim under review:

| File | Contents | Load when |
| :--- | :--- | :--- |
| `references/bcef_reference_01_foundations.md` | §§1 to 5: Core axioms, observational science biblical anchors, Scripture interpretation rules, Creation boundary, historical boundaries | Auditing exegesis, checking Tier 1/2/3 biblical anchors, or evaluating claims crossing Creation, Fall, Flood, Babel, or miracles |
| `references/bcef_reference_02_epistemic_engine.md` | §§6 to 9: Dual pipelines, epistemic access spectrum, out-of-domain extrapolation, laws/constants/initial conditions, `C1` to `C5` classes | Decomposing any scientific claim, isolating $A_{\text{extrapolation}}$, or assigning `C1` to `C5` classifications |
| `references/bcef_reference_03_procedures_and_governance.md` | §§10 to 19: Three-tier alignment, five operational audits, model registry, apparent conflict steps, admissibility gates, research priority | Running full claim evaluations, auditing general operational/statistical studies, resolving conflicts, or comparing models |
| `references/bcef_reference_04_cosmology_and_long_timescales.md` | §§20 to 22: Earth-directed heavenly lights, timed signs, long-timescale models, timeless creation working hypothesis | Evaluating astronomy, cosmology, distant starlight, or multi-million/billion-year rate models |
| `references/bcef_reference_05_worked_examples.md` | §23: Spiral galaxies, distant light and timed signs, pre-Flood environment, observational nutrition study | Calibrating tone, rigor, and format against canonical BCEF evaluations |
| `references/bcef_reference_06_logical_fallacies.md` | 65 deduplicated formal and informal logical fallacies mapped to BCEF sections | Screening arguments, claims, or rebuttals for formal structure errors, causal/data errors, premise smuggling, meaning shifts, or authority/motive attacks |

## Core operating rules

1. **Separate pipelines (§6):** Never treat human exegesis as infallible Scripture, and never promote calibration, physical interpretation, or extrapolation to direct observation ($\text{measurement} \neq \text{interpretation} \neq \text{extrapolation}$).
2. **Expose extrapolation assumptions (§7.2):** Write $O_{\text{observed}} + L_{\text{local}} + A_{\text{extrapolation}} \rightarrow C_{\text{candidate}}$ across backward, forward, scale/system, and regime transfers.
3. **Separate warrant from specification (§3.1):** Apply Scripture for binding principles, moral/anthropological standards, and historical boundaries. Do not force proof-texts onto quantitative physical parameters.
4. **Enforce all applicable alignment tiers (§10):** Always run Tier 1 (epistemic/metaphysical). Run Tier 2 when human nature, agency, stewardship, or ethics are touched. Run Tier 3 when historical or physical biblical boundaries are crossed.
5. **Preserve valid data (§13):** When rejecting an inadmissible historical reconstruction, unsupported causal claim, or fallacious argument, keep valid `C2` observations and `C3` operational physics intact.
6. **Never convert model time into actual age (§21):** Distinguish mathematical back-extrapolation ($S_{\text{model}}(t < t_0)$) from ontological history ($S_{\text{actual}}(t < t_0)$).
7. **Screen for logical fallacies without committing the fallacy fallacy:** Name specific reasoning errors using `references/bcef_reference_06_logical_fallacies.md`, but never declare a conclusion false solely because one argument for it was flawed.
8. **Permit "unknown" (§12.3):** Never invent speculative mechanisms solely to close an explanatory gap.
9. **Avoid motive substitution (§17):** Evaluate data, assumptions, and logic rather than attributing motives to researchers.

## Standard 10-step evaluation workflow

Follow §15 in order for every claim:

1. **State the claim** precisely in one sentence.
2. **Identify epistemic access tier (§7.1):** Experimental-operational, Observational-present, or Historical-reconstructive.
3. **Decompose the claim (§6.2):** Separate raw observations, calibrated measurements, derived quantities, physical interpretations, and out-of-domain extrapolations.
4. **List assumptions (§7.2, §8):** State invoked operational laws, initial conditions, and $A_{\text{extrapolation}}$.
5. **Run Three-Tier Scriptural Alignment (§10):** Check Tier 1 (always), Tier 2 (if touched), and Tier 3 (if crossed, including boundaries and the 6,000-year chronology).
6. **Run Operational, Statistical, and Logical Audits (§11 + Fallacy Reference):** Audit measurement/calibration, causal vs. correlational tier, statistical/replication rigor, predictive risk, evidence independence, and formal/informal logical fallacies.
7. **Assign certainty classes (§9):** Label each component `C1` to `C5`.
8. **Apply Model Admissibility Gates (§14):** Test Gates A (biblical), B (temporal), C (empirical), D (operational/statistical), and E (comparative quality) in order.
9. **Manage models and conflicts (§12, §13):** Record viable alternatives, mark unresolved conflicts without forcing closure, and never promote a preferred model to fact.
10. **Check research priority (§16):** Note whether further historical reconstruction has present scientific value.

## Default output format

Use this compact structure unless the user requests a different layout:

```markdown
### BCEF Evaluation: [Short Claim Title]

- **Claim:** [Exact proposition]
- **Epistemic access tier (§7.1):** [Experimental-operational | Observational-present | Historical-reconstructive]

#### 1. Empirical decomposition (§6.2)
- **Raw observations (`C2`):** ...
- **Calibrated measurements & derived quantities:** ...
- **Interpretations & extrapolations ($A_{\text{extrapolation}}$):** ...

#### 2. Three-tier scriptural alignment (§10)
- **Tier 1 (Epistemic/Metaphysical):** [Pass/Fail + §2 citations]
- **Tier 2 (Domain/Anthropological):** [Not touched | Pass/Fail + notes]
- **Tier 3 (Historical/Physical Boundaries):** [Not crossed | Pass/Fail + §4/§5 citations]

#### 3. Operational, statistical & logical audit (§11)
- **Measurement & calibration:** ...
- **Causal vs. correlational tier:** ...
- **Statistical & replication rigor:** ...
- **Predictive risk & evidence independence:** ...
- **Logical fallacies identified:** [None | Named fallacies + exact flaw, avoiding fallacy fallacy]

#### 4. Admissibility & classification verdict (§9, §14)
- **Retained components:** [Valid `C1`/`C2`/`C3` items]
- **Model/Extrapolation status:** [`C4`/`C5` or Gate A/B rejection]
- **Viable alternatives / Open questions (§12, §13):** ...
- **Human review note (§19):** [Any exegetical or technical point requiring human verification]
```
