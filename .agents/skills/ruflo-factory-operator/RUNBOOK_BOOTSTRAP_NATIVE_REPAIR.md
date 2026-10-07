# BOOTSTRAP_NATIVE_REPAIR Runbook

Use only while canonical PLAN_ACCEPTED -> Native materialization is itself blocked.

Typical trigger:

`CURRENT.materialization.status == BLOCKED_CANONICAL_M1_GAP`

This is an execution transport exception for already-authorized Native control-plane bootstrap work. It is not a second intake path.

## Preconditions

All must be true:

- work is already represented by current frozen planning / accepted reducer / accepted architecture contract;
- work closes Native control-plane capability itself;
- semantic dedupe finds no newer accepted implementation;
- exact read/write scope is known;
- live source/claims/locks/processes were reread;
- provider/Guardian is GREEN;
- exactly one writer owns overlapping shared Native core scope;
- independent QA/reducer remain separate.

## Forbidden

- raw task_create;
- raw enqueue;
- CrewSync task creation as logical work;
- direct task-store mutation;
- new chat-local DAG/backlog;
- multiple overlapping core writers;
- writer self-acceptance.

## Recommended wave shape

ONE integration writer
+ test-only lanes on disjoint files
+ read-only reviewers
-> compile
-> focused tests
-> independent QA
-> reducer
-> Native reconcile/terminal
-> immediate refill.

## Concrete W1-style example

Shared core:

`v3/@claude-flow/cli/src/services/native-lifecycle-service.ts`

Possible test-only lanes:

- historical batch replay;
- claim/handoff/reclaim;
- refill boundary;
- durable idempotency lookup.

The exact filenames and launcher names may change. Discover them under the current runtime directory and verify their source/base SHA before use.

## Bootstrap exit

The exception expires when canonical PLAN_ACCEPTED -> Native materialization/readback is accepted GREEN.

After that, new logical work returns to canonical Factory intake only.
