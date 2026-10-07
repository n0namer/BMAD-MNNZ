# Ruflo Operator Script Index

This is a concrete discovery aid, not execution authority. Script names can change.

**Launch-policy override:** historical `launch-*wave`, `manual-wave-*`, fixed fleet/batch and one-shot refill scripts are deprecated by default. Do not run a launcher because its filename looks relevant. Use completion-driven refill and classify historical scripts as forensic evidence/fallback.

## Stable high-level entries

Factory intake:

`D:\Users\NIKITA\Documents\DEV\ruflo\bin\factory_submit.mjs`

Factory Autopilot CLI:

`D:\Users\NIKITA\Documents\DEV\ruflo\bin\factory_autopilot.mjs`

Autopilot daemon entry:

`D:\Users\NIKITA\Documents\DEV\ruflo\bin\factory_autopilot_daemon.mjs`

CrewSync client:

`C:\Users\NIKITA\.mnnz\crew-sync-client.mjs`

Current planning runtime:

`D:\Users\NIKITA\Documents\DEV\ruflo\runtime\native-dag-planning`

## Native planning runtime conventions

Common current patterns:

- `build-*.mjs`
- `launch-*.mjs`
- `apply-*.mjs`
- `run-*.mjs`
- `*-prompts/`
- `*-wave-<timestamp>/wave.json`
- worker `*.json`, `*.jsonl`, `*.stderr.txt`

Do not execute by filename pattern alone.

## Current W1 lineage examples

Historical/current evidence may include:

- `build-w1-r7-prompts.mjs`
- `build-w1-r8-prompts.mjs`
- `launch-w1-r8-repair-agents.mjs`
- `launch-w1-r8-test-agents.mjs`
- `launch-w1-r8-reducer.mjs`
- `build-w1-r9-integrated-repair.mjs`
- `launch-w1-r9-integrated-repair.mjs`
- `launch-w1-r9-postpatch-review.mjs`
- `build-w1-r10-compile-only.mjs`
- `launch-w1-r10-compile-only.mjs`
- `launch-w1-r11-repair-wave.mjs`
- `launch-w1-r11b-embedded-wave.mjs`
- `launch-w1-r11c-test-repairs.mjs`
- `launch-w1-r11d-core-compile-repair.mjs`

These are examples of evolution and repair patterns. Their existence does not mean they are current RUN_THIS launchers.

## How to select a launcher

Read:

1. CURRENT.json
2. launcher source
3. its wave/spec/prompt
4. candidate base SHA
5. live source hash
6. ownership state
7. provider state
8. newer artifacts

Then classify:
RUN_THIS / CANDIDATE_ONLY / READ_ONLY_DO_NOT_RERUN / STALE / SUPERSEDED / NO_ACCEPTED_LAUNCHER.

## Shell-free rule

Factory control-plane scripts are Node.js or Python and spawn direct argv with shell:false and windowsHide:true on Windows.

Do not introduce PowerShell/PS1/CMD/BAT/shell:true wrappers.
