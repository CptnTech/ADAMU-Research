# Lean proofs accompanying the ADAMU introduction

The source file [ADAMU/PublicProofs.lean](ADAMU/PublicProofs.lean) contains four exact Lean declarations relevant to the [article](README.md):

| Declaration | Statement established |
|---|---|
| `ADAMU.Record031.shiftedSquare` | The completed-square identity for every integer quadratic `2n²+bn+c`. |
| `ADAMU.Record036.sequentialPosterior` | Two sequential observation relations restrict one unchanged source state. |
| `ADAMU.Record036.posteriorDiameterMonotone` | A bound on target diameter persists when the feasible set is restricted. |
| `ADAMU.Record036.adaptiveTwoStageDiameter` | A two-stage policy's leaf-diameter bound is equivalent to bounding every pair that shares a feasible adaptive transcript. |

The theorem bodies and names were extracted from the owner-held source at commit `7707f269992a353c2dc5c85105b21d82b664db17`. Independent verification run 26 passed on 2 December 2026 with Lean 4.24.0 and Mathlib commit `f897ebcf72cd16f89ab4577d0c826cd14afaafc7`. That run audited 79 declarations in a larger research corpus. **This public repository includes four of those declarations**, and its own [Lean CI workflow](.github/workflows/lean.yml) builds this four-theorem subset. GitHub will display its public build status under Actions.

These proofs establish their displayed mathematical statements. They do not formally verify the Python demonstration, the complete minimax recurrence, the sharp General Calculus midpoint bound or the integrated four-instrument application. Those parts of the article have their own analytic and executable evidence.

## Reproduce

The repository pins Lean 4.24.0 in `lean-toolchain` and Mathlib to the above commit in `lakefile.toml`. With Lean's `elan` installed:

```sh
lake update
lake exe cache get
lake build
```

The source prints the axiom dependencies of the included theorems when compiled. The public CI provides an alternative to installing Lean locally.
