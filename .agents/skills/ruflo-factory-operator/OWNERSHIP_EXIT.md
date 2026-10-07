# Native Ownership Exit

## Direction

Ruflo Native is the target orchestration and ownership authority.

CrewSync is transitional compatibility infrastructure only for semantics whose Native equivalence is not yet accepted. It is not a planner, scheduler, DAG or permanent required hop.

## Required ownership semantics

Before removing a responsibility from CrewSync hot path, prove:
- atomic claim/ownership;
- lease renewal/reclaim;
- generation fencing;
- exact resource/write locks;
- global capacity;
- crash/restart recovery;
- stale-worker fencing;
- controlled handoff;
- multi-coordinator race safety.

For each capability classify:

REUSE_GREEN
SMALL_GAP_REPAIR
MISSING

Reuse accepted evidence before implementing anything new.

## Removal protocol

prove
-> bypass one responsibility
-> Native-only bounded canary
-> adversarial race/restart proof
-> independent QA
-> reducer
-> promote
-> next responsibility.

Never use one global disable-CrewSync switch.

The ownership-exit reducer must cite concrete L3 evidence for every responsibility proposed for removal and fail closed on missing race/restart evidence.

## Target flow

Human intent
-> Gateway
-> planner/replanner
-> Native DAG
-> READY
-> Native ownership/fencing
-> Native Agent Runtime / bounded executor
-> Codex
-> deterministic evidence
-> independent QA/reducer
-> Native terminal
-> immediate refill
-> accepted learning.

Temporary compatibility mirrors may remain read-only during migration.
