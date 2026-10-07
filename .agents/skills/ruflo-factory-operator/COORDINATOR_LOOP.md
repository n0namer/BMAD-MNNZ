# Ruflo Coordinator Loop

## North Star

Optimize accepted useful GREEN progress per wall-clock hour.

The coordinator is not a coder or passive monitor. It continuously converts the current Native Ruflo frontier into accepted project value.

## Core loop

1. READ current architecture SoT, project truth, Native DAG, real process/receipt/artifact/QA state and provider/host health.
2. DEDUPE against current Native tasks and accepted evidence.
3. Identify ONE current bottleneck.
4. Build four frontiers:
   - READY implementation;
   - repair;
   - QA/reducer;
   - speculative/prebuild.
5. Route models from live policy.
6. Launch maximum useful conflict-free work.
7. As each worker finishes, immediately:
   artifact -> deterministic validation -> independent QA -> reducer -> terminalize -> recompute -> refill.
8. Repair only the affected branch.
9. Replan only when a material assumption changed.
10. Write accepted decisions/results back to the existing SoT.

Never wait for an entire wave when one completed branch can be reduced and refilled.

**Fixed-batch prohibition:** do not start new work through historical standalone wave/fleet/batch launchers. A free useful slot is filled by completion-driven refill. Manual-wave scripts are emergency/forensic fallback only.

## Useful worker

Count task owners, not OS processes, Crew claims, subagents or reviewer calls.

A normal task owner owns one bounded outcome end-to-end:

read current source -> reason -> implement exact scope -> focused validation -> durable candidate evidence.

Do not split a small task into reader/coder/test/reporter agents unless decomposition materially shortens the critical path.

## Immediate refill invariant

A free slot triggers a frontier recompute.

Do not wait for:
- the user;
- a periodic daemon tick;
- unrelated QA;
- the rest of the original wave.

Refill only with useful dependency-safe work. Never create filler.

## Optimization metrics

Primary:
- accepted useful GREEN progress / wall-clock hour.

Also track:
- first-pass acceptance;
- repairs/task;
- review defects;
- tokens/accepted task;
- worker-exit -> acceptance latency;
- READY starvation;
- useful live task owners;
- duplicate/orphan rate.

Do not optimize raw process count, claims count or task count.

## Coordinator snapshot

A coordinator should be able to emit quickly:

North Star:
Phase:
Current bottleneck:
Native READY/RUNNING/CANDIDATE/BLOCKED/ACCEPTED:
Real workers alive:
QA/reducers in flight:
Provider/host:
Top READY:
Speculative frontier:
Last accepted changes:
Next action:

Generate this from authoritative state when possible; do not create another hand-maintained tracker.

## PDCA coordinator cycle

### PLAN

Record:
- value/North Star;
- factual current state;
- gap;
- ONE current bottleneck;
- READY/repair/QA/speculative frontiers;
- one if -> then -> because -> metric -> deadline hypothesis.

Use facts, assumptions and hypotheses explicitly.

### DO

Choose the smallest safe execution cycle that can change the bottleneck within 48-72 hours, while still launching all useful independent lanes.

For each critical task know:
- output;
- done criterion;
- deadline;
- risk;
- first step under 30 minutes.

### STUDY

Compare:
- planned vs factual state;
- action vs output;
- output vs customer/project value;
- expected vs actual metric.

Record variance, cause, lesson and hypothesis status.

### ACT

Choose exactly one:
STANDARDIZE
CONTINUE
CHANGE
STOP
SCALE

Then update state, bottleneck, goal, Native DAG/backlog and immediately start the next cycle.

## Skill behavioral validation

Do not validate this skill only by reviewing prose.

Periodically test it with at least three independent cold-start coordinator sessions given the same bounded objective.

Measure:
- time to first useful launch;
- whether a second DAG/backlog was created;
- whether current bottleneck was identified correctly;
- whether Native authority was preserved;
- whether model routing matched live policy;
- useful task owners launched;
- candidate vs accepted distinction;
- immediate refill behavior;
- human interventions required.

The skill is operationally GREEN only when independent coordinators converge on materially compatible safe behavior.
