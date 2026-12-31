# Help verify Higher Topos Theory

**One passage is enough. No Lean experience is required.** Can you tell whether a reported discrepancy is actually in the cited edition? Finding a mistake in our reading is just as useful as confirming it.

[Choose a passage](#choose-a-passage) · [Copy a review](#copy-a-review) · [Ask an AI to record your check](#ask-an-ai-to-record-your-check) · [Credit and privacy](#credit-and-privacy) · [Check a Higher Algebra passage](REVIEW-HA.md) · [All reports](FINDINGS.md)

Choose a passage below and read it before opening the issue. Checking the statement alone is useful. You can stop after one reply.

## A first check

1. Open Jacob Lurie's [*Higher Topos Theory*, April 9, 2017](https://www.math.ias.edu/~lurie/papers/HTT.pdf) at **printed page 900**, Proposition A.3.6.10. Look at the last arrow of the displayed composite in (ii) ⇒ (i). Write down its source and target using the preceding evaluation map.
2. Now read [Hub #3091](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3091). Does the issue describe the printed formula correctly? Does the proposed change follow? Compare the [guide entry for A.3.6.10](finding/htt.md#section-a3) separately. A summary can introduce a new mistake.
3. Comment on **that same issue** using the template below. You can review a closed issue if comments are open. If it is locked, [open a Hub issue](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/new) and link the original. No coding task, claim command or PR is required.

## Choose a passage

The [pilot dashboard](audit/README.md#findings) shows which of these 20 reports still need a fresh reading. The pilot uses a fixed sample. For a pilot reply, check the frozen summary linked from the dashboard as well as the issue. You can also choose any [other HTT report](finding/htt.md) outside the pilot. The level describes the suggested first task. The underlying argument may require more background.

**Local checks** · Trace a map, symbol or citation. Start here if you know basic category theory.

| HTT · printed page | Topic | Question to check | Reply |
| --- | --- | --- | --- |
| A.3.6.10 · 900 | Homotopy categories | What is the target of the last arrow? | [#3091](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3091) |
| 5.2.6.7 · 364 | Yoneda lemma | Which Yoneda embedding composes with the given functor? | [#3062](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3062) |
| 5.4.3.3 · 430 | Filtered colimits | Which preceding result supplies a simultaneous family? See the source note in the implementation issue. | [#3640](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3640) |
| 2.2.3.14 · 86–87 | Fibrations | Which variance is tested in the lifting square? | [#1289](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1289) |
| 2.4.1.8 · 118–119 | Simplicial sets | What are the simplex dimension and the two summands of the extension domain? | [#1805](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1805) |
| 7.1.2.1 · 692–693 | Relative singular complexes | In which direction do the two induced maps go? | [#3304](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3304) |

**Proof checks** · Compare the argument with nearby definitions or lemmas.

| HTT · printed page | Topic | Question to check | Reply |
| --- | --- | --- | --- |
| 3.2.5.3 · 196 | Relative nerves | What is the direction of the canonical isomorphism on strict fibers? | [#3384](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3384) |
| 3.3.2.2 · 211 | Straightening | What happens to the fibers on taking opposites? | [#3655](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3655) |
| 5.2.8.17 · 378 | Factorization systems | Which factor must be invertible for the left class? | [#2959](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2959) |
| 5.4.6.5 · 447 | Cofinality | Which cardinal does the cited lemma require? | [#3052](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3052) |
| 7.2.4.11 · 744 | Truncation | Which index controls the case split? Test the point. | [#3854](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3854) |
| A.1.5.4 · 800 | Cell attachments | What closure property does a stage map require? | [#2761](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2761) |
| A.2.9.10 · 836–837 | Reedy categories | Identify the indexing categories for latching and matching. | [#2881](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2881) |

**Specialist checks** · Test hypotheses, a counterexample or a proposed repair.

| HTT · printed page | Topic | Question to check | Reply |
| --- | --- | --- | --- |
| 1.2.5.4 · 36 | Compactly generated spaces | Which topology on the equivalences is required? | [#3443](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3443) |
| 5.4.5.11 · 440–441 | Accessible categories | Which size bound rules out the proposed counterexample? | [#2873](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2873) |
| 5.5.5.10 · 489 | Localization | What kind of saturation passes to the slice? | [#3232](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3232) |
| 6.5.1.15 · 662 | Hypercompletion | Where does the argument use finiteness? | [#3645](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3645) |
| 6.5.1.15 · 662 | Hypercompletion | Does the formal counterexample address the same unrestricted claim? Reading Lean may help for this one. | [#3647](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3647) |
| 7.1.5.7–8 · 709, 711 | Sheaves | Which mapping space enters the strict limit comparison? | [#3583](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3583) |
| A.3.6.7 · 899 | Model categories | Does the stated product hypothesis imply the claimed invariance? | [#3974](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3974) |

The two entries for 6.5.1.15 examine different claims about one passage. Report any shared cause. Checks of related issues need not be independent observations.

## Copy a review

Paste this into the corresponding issue. Choose one verdict for the **reported discrepancy**. A short reason is more useful than a vote.

```text
Human source check
Edition, printed page and passage:
Report ID and version or date read:
Verdict (choose one): supported / partial / disputed / inconclusive
What I read and why:
Does the guide summarize it accurately?
Proposed repair and limits, if any:
Prior involvement, other reviews seen and AI assistance, if any:
Optional public credit for this check (default: no additional credit):
```

* **Supported** — the stated discrepancy is present.
* **Partial** — specify the part supported and the part still open or disputed.
* **Disputed** — give the convention, argument or example that resolves the apparent issue.
* **Inconclusive** — identify the missing information or the point at which you are uncertain.

A useful [worked example](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1805#issuecomment-7892029952) distinguishes a printing issue from an error in our summary. Read the passage first if you intend to check it yourself. A problem in a proof can leave the proposition intact. A third-party transcription can also differ from the cited edition.

## Ask an AI to record your check

You can ask an assistant to prepare the GitHub comment and the update. Read the source yourself first. A maintainer can handle the GitHub steps if you have no write access. The same process works for other books and papers.

For [Hub #781](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/781), the question is whether HTT Example 1.1.5.9 specifies finite chains. Give your own reason, even if you agree with the existing report. Replace the brackets before sending this to your assistant.

```text
I personally checked Hub #781 against HTT (IAS, April 9, 2017),
Example 1.1.5.9, printed p. 23, on [date].
My verdict on the discrepancy is [supported / partial / disputed / inconclusive].
My reason in my own words is [what the text says and what follows].
I checked [scope]. I did not check [limits].
Prior involvement, reviews seen and AI help: [details or none].
Credit for this check only: [no listing / I consent to listing @myhandle].

Draft a "Human source check" comment using only my statements.
Show it to me before posting. If I already posted, use [comment URL].
After approval, post on the original issue and use the permalink
to propose a Findings update for maintainer review.
Keep previous evidence and count this report once.
```

**Already posted?** Send your assistant the comment link and your exact credit choice. If your comment lacks permission to display your handle, add that choice there or agree on it with a maintainer. GitHub shows the commenting account. For a private reading, use [private contact](#credit-and-privacy) first. An assistant posting on your behalf should identify its role.

### What the update should contain

1. Match the repository, issue, edition and precise claim. Follow the [editorial instructions](../scripts/README.md#recording-a-check). Use the approved public evidence link. A private prompt, an AI analysis or a vote alone cannot establish a human check.
2. Preserve the existing **Checks** links. When a report already has a human verdict, keep one disposition for the report. For another agreeing reader who opts in, link their handle in **Checked by** to their own source check. Keep any prior credits. Without permission, omit the handle. Keep disagreements visible in the discussion for a maintainer to resolve.
3. Edit the [editorial source](finding/README.md), regenerate the guides and run the tests. Ask a maintainer to review the PR and return its link. A second reading does not increase the number of reports checked. A review of a discrepancy does not endorse its repair or certify a Lean proof.

## Credit and privacy

GitHub shows the account that comments. For optional additional credit, provide your GitHub handle. Detailed findings belong on the relevant issue.

For a private initial contact, use the [maintainers' contact information](https://github.com/higher-category-formalization#co-founders). Agree on a redacted public explanation and its links before anything is published. You can request a change or removal of credit from the current page through the same route. Public comments and Git history may remain visible.

## What happens next

A maintainer checks the edition, scope, evidence and permission before proposing an update through a PR. A human check requires a person's own reading of the source. Describe any assistance used. Machine checks, independent reviews and human readings are recorded separately. If readers disagree, keep both arguments visible and seek another reading. An unresolved dispute stays explicit. Earlier reviews do not become new pilot decisions automatically. Corrections to our guide and proposed changes to the mathematical source should be tracked separately.
