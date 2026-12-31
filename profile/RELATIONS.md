# Relations with Other Projects

[HCF overview](https://github.com/higher-category-formalization#research-overview) · [Technical comparisons and reuse decisions](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/blob/main/okf/references/lean-infty-prior-art.md) · [Findings from Formalization](FINDINGS.md)

HCF follows numbered results in Jacob Lurie’s *Higher Algebra* (HA) and *Higher Topos Theory* (HTT) into Lean. We also study what it takes to interpret a synthetic proof in a concrete model of ∞-categories. These comparisons raise a practical question. **When two developments name the same theorem, what exactly do their proofs give us?**

## How Higher Algebra uses Higher Topos Theory

HA Definition 1.1.1.1 calls an object zero if it is both initial and final. How does this agree with the definition already in the shared Lean library?

| Where to look | What to compare |
| --- | --- |
| [HA statement](https://github.com/higher-category-formalization/higher-algebra/blob/048b25b8b61d269b684e38216c5d4cec18d0d315/HASpec/Ch01/S01/S01/I001.lean) | The statement relates the shared predicates `IsZero` and `IsPointed` to initial and final objects. |
| [HA proof](https://github.com/higher-category-formalization/higher-algebra/blob/048b25b8b61d269b684e38216c5d4cec18d0d315/HABook/Ch01/S01/S01/I001.lean) | The proof applies HTT’s `isZeroObject_iff_isHInitial_and_isHFinal` to an object, then uses the same equivalence under an existential quantifier for pointedness. |
| [Review record](https://github.com/higher-category-formalization/higher-algebra/blob/048b25b8b61d269b684e38216c5d4cec18d0d315/metadata/1.1.1.1.json) | Separate links identify the reviews of the statement and the proof. |

For this example, use the [HA dependency versions](https://github.com/higher-category-formalization/higher-algebra/blob/048b25b8b61d269b684e38216c5d4cec18d0d315/lake-manifest.json). HA pins HTT directly and inherits the shared library through HTT. The [Hub progress report](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/blob/main/okf/generated/progress.md#higher-algebra-in-lean) identifies the HA revision used for the current counts. Its HTT chart can use a different HTT revision.

## One theorem in two Lean libraries

Consider Joyal’s cofinality criterion (HTT 4.1.3.1). For a map of simplicial sets $p : S \to C$ with $C$ a quasicategory, the map is cofinal if and only if, for each vertex $c$, the pullback $S \times_C C_{c/}$ is weakly contractible.

| Where to look | How the criterion appears |
| --- | --- |
| [lean4-simplicial](https://github.com/yun2liu3/lean4-simplicial/blob/f70a6b4288c10e77ddbcf4ba6f24ef25c29b2b83/SimplicialHomotopy/Cofinal/TheoremA.lean#L115-L138) | Two theorems give the two implications separately, using `C.underProj c`. |
| [HCF’s HTT Book](https://github.com/higher-category-formalization/higher-topos-theory/blob/bc5b14c375e2f96467bddb248483541777a63b6f/HigherToposTheory/Chapter4/QuillenTheoremA.lean#L96-L128) | `isCofinal_iff_isWeaklyContractible_pullback` gives both directions together. The dual criterion uses the overcategory. |

The orientation matters. In the category with a single nonidentity arrow $0 \to 1$, the inclusion of the terminal object is cofinal. Reversing the slice tests the other endpoint. To reuse a proof across libraries we must compare the projections and the definitions of cofinality and weak contractibility. Our [reuse notes](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/blob/main/okf/references/lean-infty-prior-art.md#other-reuse-decisions) point to the existing Book theorem. The table records mathematical overlap and makes no claim of a direct import.

## Other approaches to higher categories

- **Synthetic ∞-categories.** The [Yoneda project](https://github.com/emilyriehl/yoneda) formalized the synthetic Yoneda lemma in Rzk and points to [sHoTT](https://github.com/rzk-lang/sHoTT) for continuing development. HCF’s [synthetic mathematics blueprint](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/blob/main/okf/blueprint/synthetic-proof-transfer.md) asks which assumptions suffice for constructions such as extension along Yoneda. For transfer, we also need to identify the resulting maps in a concrete model and verify their equations.
- **Model-independent ∞-category theory.** [Infinity Cosmos](https://github.com/emilyriehl/infinity-cosmos) develops the Riehl–Verity framework in Lean. HCF’s [work on *Elements of ∞-Category Theory*](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/8) shares that source. To compare definitions of an ∞-cosmos, useful starting points include the universe bounds, the cotensors required and the chosen class of isofibrations.

## How can readers check what was formalized?

[Tools for Building a Golden Library for All of Mathematics](https://www.anthropic.com/research/tools-for-a-golden-library) raises a question relevant to HCF. How can a reader check that a formal definition captures its intended meaning? Two public examples illustrate different parts of the problem.

- [Quantum topology in Lean](https://github.com/formal-math-library/quantum-topology) uses higher categories in the study of field theories and bordisms. Its [AI audit tables](https://github.com/formal-math-library/quantum-topology/tree/4934c65b02a1a91fbdcd7ddc4a69bfd1e335ccbf/audit) record discrepancies in formal definitions. One [entry on adjunctions](https://github.com/formal-math-library/quantum-topology/blob/4934c65b02a1a91fbdcd7ddc4a69bfd1e335ccbf/audit/known-faults.csv) asks whether the endpoints of the morphisms stay fixed.
- The [Polynomial Freiman–Ruzsa project](https://github.com/teorth/pfr#palomar-registration) separates the statements selected for comparison from the proofs that derive them in the library. This gives reviewers a small set of statements to inspect.

In HCF the [Book ledger](https://github.com/higher-category-formalization/higher-topos-theory/blob/main/docs/ledger.csv) connects passages to declarations and qualifications. For example, [HTT 2.1.2.11](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/355) distinguishes a homotopy over the base from one that also fixes a section. A [counterexample and a corrected result](https://github.com/higher-category-formalization/higher-topos-theory/pull/82) answer different questions. [Findings](FINDINGS.md) lets readers inspect the evidence and challenge our reading of the source.

For a correction or a missing comparison, [open a Hub issue](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/new) with the relevant revision, declarations and source passage.
