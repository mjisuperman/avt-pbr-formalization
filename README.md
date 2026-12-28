# AVT/PBR — Lean 4 formalization companion

Machine-checked Lean 4 companion of the paper

> **Arithmetic Variational Theory and Periodic Block Reduction: Transcendence of
> Infinite-Dimensional Extremals with Cyclic Block Symmetry**
> (submitted to *Inventiones mathematicae*, December 2026)

## What is formalized

The formalization lives in a single self-contained file,
`src/AVT_PBR_UnconditionalClosure.lean` (105,328 lines; the four component files of
the chain were folded into it), and covers:

- the label-set intersection representation of Bell interaction graphs
  (`AVT_PBR` namespace; paper §2.1, Proposition 2.1);
- the periodic block reduction and the block-scaling identity
  (paper §2.2–2.3, Proposition 2.2, Corollary 2.3);
- the symmetry reduction for maximizing sequences (paper §2.3, Lemma 2.4);
- the limit-function theory: convergence, uniqueness and the coboundary
  characterization (paper §2.4, Lemma 2.6);
- the univariate transcendence theorem for the periodic tower
  (paper §4.3, Theorem 4.3), together with the generic countable-exception
  statement used for I3322;
- `LibM46`: the nondegeneracy theory behind the nondegeneracy condition —
  nondegenerate differential relations, exponential independence, the
  two-term exponential classification, the affine and Jordan cases, invariance
  under affine reparametrization, and multiplicity one for second-order linear
  ODE solutions.

## Verification status

- 5,596 top-level declarations; 3,417 axiom-gated results.
- `sorry`, `axiom`, `admit`, `native_decide`: **zero occurrences**
  (comment-stripped audit; run `tools/axiom_audit.py` on the main file to reproduce).
- The only axioms available to the development are the three standard Mathlib
  axioms `propext`, `Classical.choice`, `Quot.sound`; no external axioms are used.
- Every proof of the paper stands on its own in the text; the formalization is
  an independent check, not a premise.

## Building

Requires [elan](https://github.com/leanprover/elan) (Lean `v4.32.0`) and Mathlib.

```
lake exe cache get   # fetch the Mathlib cache (recommended)
lake build
```

The first build takes several hours without the cache.

## Tools

`tools/axiom_audit.py` counts real `sorry`/`axiom` occurrences in a Lean file
with comment stripping (nested block comments and string literals handled):

```
python3 tools/axiom_audit.py src/AVT_PBR_UnconditionalClosure.lean
```

## Provenance

The formalization was produced with substantial AI assistance and is
machine-checked end to end; see the statement above for the audit results.
