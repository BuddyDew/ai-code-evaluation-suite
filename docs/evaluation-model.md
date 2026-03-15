# Evaluation model

The MVP score is deterministic, additive, and capped at 100 points. It does not
claim to measure maintainability, elegance, or developer ability.

## Weights

| Dimension | Points | Signals |
| --- | ---: | --- |
| Functional correctness | 80 | Proportion of all visible and hidden tests that pass |
| Instruction adherence | 10 | Required top-level function exists (6); prohibited imports are absent (4) |
| Basic execution quality | 10 | Parses (3); imports (3); stays within time (2); no fatal runtime error (2) |

Correctness is `round(80 x passed tests ö total tests)`. All other signals are
boolean. There is no hidden model call, nondeterministic style grader, or
subjective review.

## Why imports are prohibited

The benchmark contracts are self-contained. Imports rooted at `socket`,
`requests`, `urllib`, `http`, `ftplib`, or `subprocess` reduce the instruction
score because they are unnecessary and expand behavior outside the contract.
The container still blocks networking and drops capabilities; static detection
is a transparent adherence signal, not the security boundary.

## Result visibility

Visible results include the case name, pass/fail/error status, runtime, and a
comparison message. Hidden results expose only passed, failed, and total counts.
Neither hidden inputs nor expected values appear in the public task or
