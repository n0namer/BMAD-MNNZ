# Multi-chat coordination

This is an operating contract over the existing Factory, not another orchestrator.

## Authority and roles

- BMad/project records own intent, accepted plan and product status.
- Native Ruflo Q/DAG owns logical task identity, dependencies, READY transitions, validation and frontier recomputation. It is the only DAG.
- CrewSync is the one project-scoped ownership plane: claim, lease, lock, fencing generation and operator visibility. It is not a DAG or acceptance system.
- The coordinator owns bounded admission, reconciliation, handoff and refill decisions. A coordinator lease/epoch is fenced; only the current epoch may mutate coordination state.
- Chats may specialize by project, lane (for example PROD stabilization or DEV/vNext), task family, or exact write authority. These are examples, not a closed role list. Authority is the project/lane/task-family/write-scope tuple in the current profile and live policy.

Every chat/run carries unique `chat_id`, `operator_session_id`, `coordinator_epoch`, project/profile identity, task/run identity where applicable, authority mode and last-read native/CrewSync revision. Chat prose and snapshots are projections. Profile, policy and live canonical state win; stale, foreign or mismatched state fails closed.

## Launch protocol and conflict rules

1. Read a live snapshot and record its revision/freshness. Resolve the project only through its profile.
2. Re-read CrewSync immediately before every launch. Select only native READY work whose dependencies, exact write scope, declared `write_resources`, `resources`, `shared_resources` and `serial_resources`, Guardian/provider/host admission and QA/reducer capacity are currently valid.
3. Claim transactionally with a unique session and stable task/generation/idempotency key. Read back holder, session, task, project, scope, generation and expiry before invoking a worker. If another coordinator owns it, abandon the candidate and select another READY task.
4. A claim is not a worker. Count only live workers proven by process/thread identity plus current artifact, heartbeat or equivalent execution evidence. A configured concurrency cap is an upper bound; target maximum useful live concurrency, never filler.

Exact conflict rule: overlapping or unknown writable scope conflicts; empty writable scope is not permission. Any overlap in declared file or non-file resources conflicts unless the current policy explicitly proves safe sharing. Unknown scope, foreign project/profile, stale revision, missing dependency evidence, or uncertain admission is denied. No coordinator may release another live holder without fencing/reconciliation.

## Completion, recovery and handoff

Worker exit, artifact, timeout, Crew DONE, native terminal, QA and acceptance are separate facts. PASS is not acceptance; Crew DONE is not semantic acceptance; timeout is not failure. Writers do not self-accept. The only completion tail is:

`artifact -> validation -> independent QA/reducer -> Crew terminal -> native terminal -> frontier recompute -> immediate refill`.

If a finished worker or artifact has a lingering claim, reconcile and terminalize it or repair it immediately; never reserve capacity for a zombie claim. Verify process/thread, artifact, receipt and heartbeat before stale recovery. Age alone never closes a task or releases ownership. Duplicate/reordered events are idempotent.

Handoff/restart: acquire a new fenced coordinator epoch, re-read profile, BMad, native DAG and CrewSync, reconcile every claim/lease/receipt/artifact, then continue only from current state. Old chat prompts, epochs and snapshots are evidence, not authority. Record decisions and evidence durably enough to rebuild after message loss; no second SoT is permitted.

Canonical Autopilot/daemon is preferred. Manual dispatch is a fallback only when the canonical control plane is demonstrably unavailable, and must preserve the same task identity, claim/fence, exact scope, validation, independent QA, reducer, BMad readback and refill gates. Guardian/provider/host admission remains mandatory. Python/JS automation may inspect or reconcile, but cannot create a competing orchestrator.
