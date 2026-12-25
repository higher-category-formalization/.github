# How reliably can reviewers catch a change in mathematical meaning?

**Proposal only.** Recruitment and data collection require a separate decision. Participation is voluntary and has no bearing on merge eligibility.

**Study proposal for maintainer review · no participants recruited and no findings claimed**

A proof checker accepts a proof of the statement it receives. We want to measure when a reader can detect that the statement, or a definition it uses, has drifted from the cited text. This is a possible methods paper alongside HCF's mathematical work.

**Primary question.** Among unseen Lean examples with an adjudicated material discrepancy, does a source-first review with a dependency map detect more of the intended discrepancies than the same review without the map, at the same time budget? What happens to false alarms on valid formulations?

## Separate three sources of evidence

| Data | Use | Limit |
| --- | --- | --- |
| [Voluntary source checks](https://github.com/higher-category-formalization/.github/pull/22) | Find and correct concrete problems | Readers choose what to examine. |
| [Frozen HTT samples](https://github.com/higher-category-formalization/.github/pull/21) | Estimate reading time, disagreement and feasibility | The two populations answer different questions. Earlier checks remain visible. |
| New held-out benchmark | Compare review methods on matched cases | Deliberately enriched for faults. It cannot estimate the prevalence of errors in HCF. |

Public examples in [Book #1900](https://github.com/higher-category-formalization/higher-topos-theory/pull/1900), published Findings and cases discussed in training are practice material. Exclude them, translations, repairs of the same result and shared root causes from the held-out set. No automated score from these PRs measures human reliability.

## Stage 1 · Build and freeze a pilot

1. **Source specification.** A mathematician working from a fixed edition records the intended hypotheses, quantifiers, constructions, universe conventions and equality or equivalence required, plus an example separating nearby readings. Preserve the passage and page. Exclude genuinely ambiguous readings from the scored pilot before assignment. Keep their count and reasons.
2. **Case construction.** Select 24 independent source families, six in each stratum below. Within each family prepare one faithful formulation and one with a single material change. Both must compile at the same revision, pass the same axiom check and use comparable presentation. A mere change in whitespace, equivalent reformulation or proof technique is acceptable. Include such controls. Reject cases where a build failure or a name gives away the answer.
3. **Adjudication.** Two subject readers independently check each pair against the specification. They must agree on the exact defect, why it matters and a witness or argument. A third reader resolves disagreements. If unresolved, record exclusion and replace before freezing. Separate the person planting a fault from adjudicators and participants.
4. **Freeze.** Record anonymized IDs, edition, dependency pins, build logs, strata, shared-definition clusters, rationale, exclusion log and predeclared acceptable answers. Keep private material outside the repository. Publish a timestamped digest of the case manifest, assignment seed commitment, analysis plan and stopping rule before collecting judgments. Keep the key and assignment seed sealed until decisions are locked.

| Stratum | Example of what a case could test |
| --- | --- |
| Hypotheses and scope | An added assumption, a quantifier with a narrower universe, a hidden witness in a structure |
| Conclusions | Missing implication, weakening equality to equivalence, an untracked change of specified map |
| Shared definitions | Wrong boundary, variance, slice orientation or class of fibrations |
| Nonvacuity and application | A condition impossible for the intended examples, or a construction requiring the conclusion |

Known historical errors are useful for a separate retrospective study. Report those results separately from planted changes. Count a shared root cause once and report the number of affected statements alongside it.

## Stage 2 · Compare review procedures

All candidates undergo the same clean Lean build before review. Record build and axiom outcomes for screening. Because all included cases pass, build success is a selection criterion and cannot serve as a measured baseline for semantic detection.

| Arm | Material and procedure |
| --- | --- |
| A · Standard | A fresh reviewer gets the passage, fixed code and ordinary review instructions. |
| B · Source first | The reviewer records an independent reading and a distinguishing example before seeing the code, then compares both. |
| C · Source first with dependencies | As in B, plus a map of definitions, selected uses and relevant comparisons. Generate maps identically for faithful and changed cases, without judgments or hint labels. |

For the feasibility pilot, each of the 48 candidates is read once in every arm, giving **144 assignments**. Allocate six different readers per family, one to each arm and version combination. Block by subject expertise, permute assignment order, balance workload and vary arm order across families. A reader must never see both versions or the same family twice. Exclude authors and case designers from judging their own work. If six eligible readers are unavailable, run only an explicitly labelled usability rehearsal.

Use a proposed 20-minute cap per assignment, including specification time. At the cap record the current judgment or abstention. This requires up to 48 reader-hours in total, excluding training, adjudication and case design. Revisit these numbers after timing practice cases and before freezing the plan. Use identical access to source context and tools in all arms except the intervention. Record prior exposure. Reviewers know their instructions but do not see the answer key or others' judgments. Adjudicators score explanations without arm or author labels.

Run any AI-only comparison separately with fresh contexts, model identifiers, settings, tool budgets, prompts and costs recorded. Do not pool human and AI decisions. For unreleased work, verify permissions before exposing inputs to any service.

## Stage 3 · Report what the data support

- **Primary comparison** — C minus B in the proportion of changed cases where the reviewer identifies the intended defect and explains its effect. Count incorrect diagnoses and abstentions as missed detections. Record a separate wrong-reason count. Compare B minus A as secondary.
- **Guardrails** — Report false alarms divided by all clean cases, abstentions separately by truth class, completion, elapsed time per assigned case and cost per additional identified error when meaningful. Never reward abstention as a correct clean decision. Report unrelated genuine discoveries separately and re-adjudicate contested keys without revealing arm labels.
- **Missingness** — Lock the assignment roster first. Keep withdrawals and missing reports visible in the flow counts, with consent-compatible aggregate reporting. Do not silently substitute another case. Report best/worst bounds for unavailable outcomes. A withdrawn consent takes priority over retaining identifiable data.
- **Uncertainty** — Publish paired discordant counts by family, per-stratum outcomes and the raw denominators. For a later powered study predefine a crossed reader/family analysis with a statistician. Repeated readers and shared definitions can create correlated errors. Do not treat 144 judgments as independent. Use the pilot to plan sample size and a meaningful effect threshold. No efficacy or superiority claim from this feasibility run.
- **Stopping rule** — Stop at the frozen roster or the agreed end date. Log deviations, broken blinding and invalid cases by reason. Do not extend the experiment after inspecting which procedure appears to win.

## Before involving anyone

Seek co-founder review of the protocol, applicability of institutional ethics review and data handling requirements. Obtain informed consent for research participation and separate permission for public attribution or quotation. Ordinary GitHub participation does not enroll anyone. Explain time expectations, conflicts, withdrawal, retention period and access before any invitation. Publish aggregate data and permitted anonymized materials only after disclosure review. No private reviewer roster, identifying correspondence or hidden answer key belongs in a PR.

The [worksheet](worksheet.md) separates a reviewer response from the private scoring record. Plan to release a versioned protocol, attrition table, code, reproducible aggregates, approved examples and a limitations section. Report negative results and changes to the rubric. A paper would need to justify generalization beyond HTT, past exposed examples, reader expertise and the chosen model versions.
