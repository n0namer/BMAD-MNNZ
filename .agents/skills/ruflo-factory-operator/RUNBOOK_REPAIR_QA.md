# Repair, Validation, QA and Reducer Runbook

## Classify first

A RED signal is not automatically a semantic defect.

Classify:

- SEMANTIC_PRODUCT_DEFECT
- TYPE_OR_COMPILE_DEFECT
- STALE_TEST
- ENVIRONMENT_FAILURE
- OWNERSHIP_OR_REVISION_FAILURE
- MIXED
- UNKNOWN

Timeout/EPERM/provider/sandbox issues do not consume semantic repair budget.

## Compile/type repair

If semantic behavior is already accepted/candidate and the blocker is TypeScript narrowing or JSON typing:

- do not restart architecture discovery;
- preserve exact semantic checks;
- launch one compile-only bounded repair;
- keep write scope minimal;
- rerun compile before spending reviewer tokens.

This is the reusable R10/R11 pattern.

## Deterministic order

candidate
-> static/compile
-> focused tests
-> no-effect/state/byte assertions
-> broader regression only if blast radius requires
-> independent QA.

## Independent QA

Implementer != verifier != reducer for critical/control-plane work.

Reviewer receives current source/diff + acceptance + deterministic evidence, not the implementer transcript.

Adversarial review should try to falsify:

- authority boundaries;
- replay/idempotency;
- stale generation/fence;
- mutation-before-validation;
- receipt corruption;
- exact no-effect guarantees;
- replan revision semantics;
- dependency/refill semantics.

## Reducer

Reducer resolves evidence, not votes.

Allowed outcomes:

- ACCEPT
- REPAIR_REQUIRED
- REPLAN
- BLOCK_INFRA

Reducer never terminalizes.

## After ACCEPT

Native terminal CAS/readback
-> affected closure recompute
-> immediate refill
-> BMad/project write-back
-> accepted learning.

## Local repair rule

Repair only the exact invalidated surface. Preserve accepted siblings unless new evidence invalidates them.
