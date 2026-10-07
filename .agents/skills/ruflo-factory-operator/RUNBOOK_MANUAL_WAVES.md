# Manual Bounded Waves Runbook

> **DEPRECATED AS PRIMARY EXECUTION.** Manual/fixed waves are forensic/emergency fallback only. Normal work uses completion-driven refill. Shared redirect: `D:\Users\NIKITA\Documents\DEV\ruflo\runtime\scale20-wave-20261006-2110\launch-resident-maintainer.py`; current Universal Solver mission redirect: `D:\Users\NIKITA\Documents\DEV\ruflo\runtime\universal-solver-megawave-20261007\launch-megawave-refill.py`. Guarded historical launchers require explicit `RUFLO_ALLOW_DEPRECATED_BATCH=1` only for forensic replay after preflight.


Manual waves are a dispatch fallback for already-authorized Native work. They never own task creation, DAG state, READY, acceptance or terminalization.

## When allowed

Use only when canonical Autopilot/dispatch is proven unable to execute the already-authorized task correctly, or when BOOTSTRAP_NATIVE_REPAIR explicitly applies.

## Wave patterns

### Shared-core repair

ONE core writer
+ N disjoint test-only writers
+ M read-only reviewers
-> reducer.

### Pure/read-only analysis

Fan out aggressively only when each lane answers a distinct question and reduces critical path or uncertainty.

### Repair tail

Reducer finding
-> ONE bounded repair writer
-> focused deterministic validation
-> fresh QA only for invalidated surface
-> reducer.

Do not rerun unaffected siblings.

## Launcher discovery

Runtime convention often looks like:

- `build-*.mjs` — build prompt/spec/manifest;
- `launch-*.mjs` — launch bounded workers;
- `apply-*.mjs` — apply candidate patch/content;
- `run-*.mjs` — deterministic validation;
- `*-wave-<timestamp>/wave.json` — wave receipt.

These names are conventions, not authority.

Before `launch-*.mjs`:

1. read launcher source;
2. read associated spec/prompt;
3. verify current planning revision;
4. verify model route against live policy;
5. verify base SHA;
6. verify ownership;
7. verify provider health.

## Worker contract

Every writer receives:

- one outcome;
- exact read scope;
- exact write scope;
- current planning/source identity;
- acceptance;
- validation;
- forbidden side effects;
- evidence format.

Writer must not:

- commit/push/deploy;
- broaden scope;
- create tasks;
- terminalize;
- accept itself.

## Continuous-flow rule

Do not wait for all lanes if one completed branch can already be validated/reduced/refilled.

completion -> reconcile -> QC -> refill.
