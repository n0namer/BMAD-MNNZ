# Preflight Runbook

Use before every launch or mutation.

## Goal

Prove current project identity, planning revision, provider health, ownership and source freshness before spending worker tokens.

## Sequence

1. Resolve project from explicit user scope or current profile. Freeze project/root.
2. Read `runtime/native-dag-planning/CURRENT.json`.
3. Read project `profile.json` and `factory-policy.json`.
4. Read BMad/spec/status relevant to the current task.
5. Read `docs/errors.md` and `docs/FACTORY_ERRORS.md` when recovering a known incident.
6. Run live OpenCodex status and a real provider canary. Do not trust stale Guardian files.
7. Read Native task/lifecycle state.
8. Read CrewSync sessions + claims/leases + locks. `locks=[]` is not enough.
9. Check live process/thread/artifact/heartbeat evidence for claimed/RUNNING work.
10. Rehash every intended write file.
11. Compare candidate base SHA / planning revision / target binding.
12. Search runtime artifacts for newer accepted or candidate work that supersedes the handoff.
13. Classify launcher/artifact: RUN_THIS / CANDIDATE_ONLY / READ_ONLY_DO_NOT_RERUN / STALE / SUPERSEDED / NO_ACCEPTED_LAUNCHER.
14. Only then acquire bounded writer authority and launch.

## Concrete current-known checks

OpenCodex:

`ocx status`

Current Ruflo provider endpoint comes from `projects/ruflo/profile.json`; historical endpoint examples are not authority.

CrewSync client:

`C:\Users\NIKITA\.mnnz\crew-sync-client.mjs`

Use its current help/source before copying old syntax.

Planning pointer:

`D:\Users\NIKITA\Documents\DEV\ruflo\runtime\native-dag-planning\CURRENT.json`

## SHA gate

A patch with `baseSha=X` is mechanically applicable only when live source still hashes to X.

If not:

STOP mechanical apply -> inspect newer source -> classify supersession/conflict -> rebuild exact patch.

## Useful-worker truth

Never infer workers from claims or process counts.

Correlate:

task -> run -> holder/fence -> process/thread -> artifact/receipt/heartbeat.

## Output

A preflight decision should end with exactly one:

- ADMIT_WRITER
- ADMIT_READ_ONLY_WAVE
- BLOCK_PROVIDER
- BLOCK_OWNERSHIP
- BLOCK_STALE_SOURCE
- BLOCK_REVISION
- NO_USEFUL_READY_WORK
