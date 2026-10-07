# Ruflo Accelerator Pareto Program

## Purpose

Choose and promote Ruflo acceleration mechanisms by measured improvement in **accepted useful GREEN progress / wall-clock hour**.

This is an evidence/optimization protocol. It does not create a second DAG, queue, scheduler, task store, lifecycle, or acceptance authority. Native Ruflo remains the sole logical task/DAG/lifecycle authority.

## Canonical accelerator registry

Keep this registry stable enough to compare experiments. Reorder only from current measured evidence, not preference.

| ID | Accelerator | Primary bottleneck removed | Default status |
|---|---|---|---|
| A0 | Goal Owner + sticky/resumable mission thread | coordinator handoffs, repeated rediscovery, fragmented repair loops | KEEP_EXPERIMENTAL_POSITIVE |
| A1 | Continuous refill + critical-path scheduling | READY starvation, idle slots, batch-wave barriers | TEST_NEXT |
| A2 | Maximum useful parallelism: parallel reads, disjoint writers, interface-first fan-out | artificial serialization | TEST_NEXT |
| A3 | Speculative prebuild / speculative QA under frozen interfaces | downstream waiting after predecessor completion | TEST_NEXT |
| A4 | Context fast path: mandatory authority + compact mission state + delta-only context + bounded retrieval + thread rotation | repeated context load, duplicate reads, uncached input | TEST_NEXT |
| A5 | Acceptance fast path: deterministic-first, parallel independent QA, immediate reducer | worker-exit -> ACCEPTED_GREEN latency | TEST_NEXT |
| A6 | Affected-only repair / local replan | whole-branch reruns and unnecessary global replanning | TEST_NEXT |
| A7 | Adaptive model/reasoning routing | expensive/slow model use on mechanical work | TEST_NEXT |
| A8 | Reuse/dedupe/accepted-evidence cache before work | duplicate tasks, rediscovery, repeated validation | TEST_NEXT |
| A9 | Structural/semantic retrieval: Codebase/CBM + Graphify + SmartRetrieval | code localization and dependency discovery | TEST_AFTER_FAST_PATHS |
| A10 | Provider/host fast-fail + Guardian admission/recovery | wasted blocked dispatch, retry storms, timeout waste | TEST_AFTER_FAST_PATHS |
| A11 | Workflow learning / routing learning / Q-learning from accepted traces | repeated suboptimal orchestration choices | DEFER_UNTIL_TRACE_VOLUME |

A feature is not an accelerator merely because it exists or benchmarks well elsewhere. It must improve end-to-end accepted throughput on Ruflo workloads without weakening correctness, authority, scope safety, or independent acceptance.

## Pareto selection rule

First measure the end-to-end value stream for recent comparable work:

```text
goal/intake
-> planning/context
-> READY wait
-> admission
-> execution
-> deterministic validation
-> QA/reviewer wait + work
-> reducer
-> terminal/readback
-> refill
```

For each candidate accelerator estimate:

- `affected_share`: fraction of current end-to-end accepted wall spent in the stage it can change;
- `local_reduction`: realistic fractional reduction of that stage from Ruflo evidence or a bounded probe;
- `quality_factor`: 1 only when expected acceptance quality is non-inferior; otherwise <1 or fail closed;
- `confidence`: evidence confidence from 0..1;
- `effort_hours`: bounded implementation + validation effort;
- `risk_penalty`: authority/scope/recovery/integration risk.

Primary expected end-to-end saving:

```text
expected_wall_saving = affected_share * local_reduction * confidence
```

Prioritize by:

```text
pareto_value =
  expected_wall_saving * quality_factor
  / max(effort_hours * (1 + risk_penalty), small_floor)
```

Do not rank by local percentage speedup alone. A 50% improvement to a stage that consumes 5% of accepted wall is normally weaker than a 20% improvement to a stage consuming 60%.

If telemetry cannot estimate `affected_share`, the first task is measurement, not implementation.

## Required measurements

At minimum reconstruct or record:

- goal/intake -> first useful launch;
- READY starvation time;
- useful slot idle while admissible READY exists;
- context/planning wall;
- worker wall;
- deterministic validation wall;
- worker-exit -> QA-start;
- QA/reviewer wall;
- QA-complete -> reducer;
- reducer -> terminal/readback;
- terminal -> refill;
- total accepted wall;
- input/cached/uncached/output tokens;
- coordinator interventions;
- duplicate reads/retrievals;
- repairs;
- first-pass independent acceptance;
- stale/orphan/duplicate-writer events.

Unknown values stay UNKNOWN. Never silently treat missing telemetry as zero.

## Goal-owner accelerator wave

Use Goal Owners for accelerator discovery and experiments. One owner = one accelerator hypothesis / bounded local North Star.

Each owner must:

1. read current source, current accepted evidence, policy/profile and relevant runtime receipts;
2. classify existing capability as `REUSE_GREEN`, `SMALL_GAP_REPAIR`, or `MISSING`;
3. identify the exact bottleneck stage affected;
4. estimate `affected_share` from current traces where possible;
5. identify already-existing Ruflo/claude-flow primitives before proposing code;
6. propose the smallest matched A/B or canary that can falsify the speedup hypothesis;
7. define correctness/authority guardrails and independent acceptance;
8. return a durable candidate evidence artifact;
9. stop at `READY_FOR_INDEPENDENT_QA`, a real blocker, or budget exhaustion.

Discovery/research owners are read-only unless an accepted experiment explicitly grants an isolated Capability Lab write scope.

Do not let every owner implement its accelerator. First reduce the discovery wave, rank Pareto value, then implement only the top non-dominated candidates.

## Wave shape

Preferred first wave:

- A1 continuous refill / critical-path scheduling;
- A2 useful parallelism / interface-first fan-out;
- A4 context fast path;
- A5 acceptance fast path;
- A7 adaptive routing;
- A8 reuse/dedupe.

Run these as independent read-only Goal Owners when their evidence scopes do not conflict.

Second wave only if justified:

- A3 speculative prebuild / speculative QA;
- A6 affected-only repair;
- A9 retrieval;
- A10 provider fast-fail.

A11 workflow learning waits until enough accepted correlated traces exist to train/evaluate against stable metrics.

A0 Goal Owner is the current experimental execution primitive and a cross-cutting treatment, not a reason to skip testing the other accelerators.

## Promotion gate

An accelerator may move toward Factory DEV only when matched evidence shows:

1. correctness and independent acceptance are non-inferior;
2. no Native authority/scope/fencing regression;
3. end-to-end accepted wall improves materially on the affected task class;
4. no hidden transfer of latency into QA/reducer/integration;
5. telemetry is correlated to the same logical run/task;
6. replay/restart behavior is safe where relevant.

Default experiment disposition:

- `PROMOTE_DEV`
- `KEEP_EXPERIMENTAL`
- `REPAIR_EXPERIMENT`
- `REJECT`
- `DEFER_NO_BOTTLENECK`

Do not promote from one favorable sample. Prefer at least two matched instances per task class and more for noisy/concurrency-sensitive accelerators.

## 80/20 rule

At any time, implement at most the small set of accelerators that jointly explain most current avoidable accepted-wall time.

If the top three measured bottlenecks account for >=80% of avoidable wall, stop exploring lower-ranked accelerators until those three are reduced or rejected.

Do not optimize a stage that is no longer on the acceptance critical path.

## Current evidence note

Historical Capability Lab evidence indicates Goal Owner/sticky-thread execution is technically viable and has shown a positive wall/handoff signal, but it is not automatically promoted to global default from that evidence alone. Use current Capability Lab reducer/readback before citing exact percentages or status.

