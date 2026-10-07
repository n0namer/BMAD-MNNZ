# Evidence, QA and Acceptance

## Never conflate states

PROCESS_EXITED != TASK_COMPLETED
WORKER_SUCCESS != QUALITY_GREEN
ARTIFACT_EXISTS != ACCEPTED
CREW_DONE != NATIVE_ACCEPTED
AUDIT_GREEN != CAPABILITY_IMPLEMENTED
CONFIGURED_CONCURRENCY != LIVE_USEFUL_CONCURRENCY

Canonical lifecycle:

Native task
-> admitted
-> worker
-> candidate
-> deterministic validation
-> independent QA
-> reducer
-> ACCEPTED_GREEN
-> Native terminal
-> immediate refill.

## Evidence ladder

L0 assertion.
L1 static/source inspection.
L2 deterministic test.
L3 live execution/race/restart proof.
L4 independent QA + correlated live proof.
L5 production/promotion evidence.

Architecture removal/migration requires L3+ evidence.
Concurrency promotion requires correlated live evidence, not config values.

An accepted audit proving a capability is absent is a successful audit, not proof the capability exists.

## Failure taxonomy

On timeout, spawn EPERM, sandbox denial, provider/transport error or permission failure, do not immediately repair product semantics.

Classify:
- ENVIRONMENT_FAILURE
- PRODUCT_FAILURE
- MIXED
- UNKNOWN

Check process -> artifact -> logs -> host deterministic validation.

Infrastructure failures do not consume semantic repair budget.

## Cross-plane contradiction

Compare, when relevant:
- Native state;
- transitional ownership/fencing plane;
- real process/thread;
- worker receipt;
- artifact;
- QA/reducer;
- provider/service health.

If planes disagree, emit CONTRADICTION and repair/read back authoritative state. Never guess from age.
