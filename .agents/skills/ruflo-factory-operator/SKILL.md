---
name: ruflo-factory-operator
description: Use when starting or resuming software development or planning in a project managed with Ruflo, BMad, CrewSync, Codex, Graphify or Codebase Memory, especially in a fresh agent/session, when refining a backlog into an executable DAG, or before releasing parallel work.
---

# Ruflo Factory Operator

## Core principle

> **Launch policy:** standalone fixed batch/manual-wave launchers are deprecated as a primary execution path. Normal execution is completion-driven refill through the canonical Factory Autopilot daemon or the current resident/mission refill maintainer. Historical launchers are forensic/emergency fallback only and must fail closed unless explicitly overridden after preflight.


Recover project truth, prove the plan, then spend worker tokens. This skill is project-agnostic: shared Factory rules never replace the target repository's BMad/AGENTS/Git/tests/runtime truth.

Keep this portable skill concise. Historical evidence may inform investigation, but must be labeled historical/superseded and never treated as current policy; current project/profile policy is authoritative. Do not create a duplicate manual, tracker, or source of truth.

## Mandatory operating protocols

Before coordinating Ruflo Factory, read and follow these local protocol files in this skill directory:

- [COORDINATOR_LOOP.md](COORDINATOR_LOOP.md) — continuous coordinator loop, immediate refill, useful-worker and throughput metrics;
- [PARALLELISM.md](PARALLELISM.md) — maximum useful parallelism, speculative future work and bounded direct-executor fallback;
- [QA_ACCEPTANCE.md](QA_ACCEPTANCE.md) — lifecycle distinctions, evidence levels, environment-vs-product failures and cross-plane contradictions;
- [OWNERSHIP_EXIT.md](OWNERSHIP_EXIT.md) — Native ownership migration and capability-by-capability CrewSync hot-path removal;
- [MODEL_ROUTING.md](MODEL_ROUTING.md) — live policy-driven Luna/Terra routing and repeated-failure escalation;
- [TASK_DISCIPLINE.md](TASK_DISCIPLINE.md) — reuse-before-build, semantic dedupe and bounded task creation;
- [ACCELERATOR_PARETO.md](ACCELERATOR_PARETO.md) — canonical accelerator registry, value-stream/Pareto ranking, Goal-Owner experiment waves and promotion gates.

For concrete operator execution, first read the single operator registry:

- `D:\\Users\\NIKITA\\Documents\\DEV\\ruflo\\docs\\RUFLO_NATIVE_OPERATOR_REGISTRY.md` — canonical operator map of components, stable paths, live authority pointers, launcher/script discovery, runbooks and prompt recipes. It is an index/registry, not a second runtime state store.

Then read the runbook that matches the current situation:

- [RUNBOOK_PREFLIGHT.md](RUNBOOK_PREFLIGHT.md) — exact fresh-session/live-state preflight, launcher classification, provider/Guardian, ownership and SHA gates;
- [RUNBOOK_BOOTSTRAP_NATIVE_REPAIR.md](RUNBOOK_BOOTSTRAP_NATIVE_REPAIR.md) — the only allowed direct/manual execution exception while canonical Native materialization is blocked;
- [RUNBOOK_MANUAL_WAVES.md](RUNBOOK_MANUAL_WAVES.md) — how to launch bounded manual waves without creating a second DAG, including one-writer + parallel-test/QA shapes;
- [RUNBOOK_REPAIR_QA.md](RUNBOOK_REPAIR_QA.md) — compile/type repairs, deterministic validation, independent QA, reducer, repair/replan and immediate refill;
- [PROMPT_RECIPES.md](PROMPT_RECIPES.md) — canonical few-shot prompt skeletons for implementer, test writer, verifier, adversarial reviewer, reducer and replanner;
- [SCRIPT_INDEX.md](SCRIPT_INDEX.md) — concrete current-known scripts/launchers and discovery rules. Script names are operational references, never permanent authority.

Concrete commands, paths and launcher names in these runbooks are intentionally practical but may change. Before execution, verify that the referenced file exists, inspect its current source/help, compare candidate base hashes with live source, and prefer the current project/profile/canonical launcher when it differs. A filename or historical artifact never grants write or execution authority by itself.

These protocols are normative extensions of this skill. If an older example or historical paragraph below conflicts with them, current project policy/profile + current architecture SoT + these protocols win.

### Current architecture direction

Ruflo Native is the target orchestration authority and the only logical task/DAG authority.

Target flow:

    Human intent
      -> Gateway
      -> planner/replanner
      -> Native Ruflo DAG
      -> READY frontier
      -> Native ownership/fencing when L3-proven
      -> Native Agent Runtime / bounded executor
      -> Codex worker
      -> deterministic evidence
      -> independent QA / reducer
      -> Native terminal
      -> immediate refill
      -> accepted learning

CrewSync is transitional compatibility infrastructure for ownership semantics not yet proven in Native Ruflo. It is not a planner, scheduler, DAG or permanent required hop. Shrink it capability-by-capability through the accepted ownership-exit gate; never remove all fencing in one switch.

### Coordinator objective

Optimize **accepted useful GREEN progress per wall-clock hour**, not raw process count, claims, generated tasks or token minimization.

Default behavior is active:

    read live truth
      -> dedupe/reuse
      -> identify one bottleneck
      -> build READY + repair + QA + speculative frontiers
      -> launch maximum useful conflict-free work
      -> consume completions immediately
      -> validate
      -> independent QA/reducer
      -> terminalize
      -> recompute
      -> immediate refill

Do not wait for the user between safe waves. Do not wait for an entire wave when a completed branch can already be reduced and refilled.

### Accelerator Pareto invariant

When optimizing Factory speed, do not choose accelerators by feature popularity, local microbenchmark percentage, or raw agent count. Follow `ACCELERATOR_PARETO.md`:

1. reconstruct the current goal -> ACCEPTED_GREEN value stream from correlated evidence;
2. identify the largest avoidable accepted-wall stages;
3. rank accelerator hypotheses by expected end-to-end wall saving, confidence, implementation effort, and authority/quality risk;
4. dispatch one bounded Goal Owner per independent accelerator hypothesis for discovery/A-B design;
5. reduce the discovery wave before implementing;
6. implement only the top non-dominated candidates;
7. promote only after matched deterministic + independent acceptance evidence.

If the top measured bottlenecks explain most avoidable wall time, stop exploring lower-ranked accelerators until those bottlenecks are reduced, disproven, or no longer critical-path.

### Goal-owner execution contract

For multi-step implementation, repair, integration, QA-preparation, or bounded subsystem work, the default unit of delegation is a **local North Star owned end-to-end by one agent**, not a sequence of coordinator-issued microtasks.

Give one agent one bounded outcome with:
- the local North Star and why it matters to the project North Star;
- current accepted facts and reusable evidence;
- exact write scope / declared resources;
- observable acceptance criteria;
- a suggested starting route, not a mandatory click-by-click script;
- explicit stop conditions: READY_FOR_INDEPENDENT_QA / READY_FOR_INTEGRATION, material contract contradiction, external blocker, or bounded iteration budget exhaustion.

The owner is responsible for the local loop inside its scope:

```text
read current truth
-> choose local steps
-> implement / inspect
-> run focused deterministic validation
-> diagnose failures
-> repair the same bounded branch
-> rerun relevant regression / cross-regression
-> emit durable candidate evidence
```

Do not make the coordinator issue separate "read", "edit", "test", "report" tasks when one agent can safely own the whole outcome. Split work only when:
- write/resource scopes are genuinely independent;
- a fresh independent identity is required by QA/reducer rules;
- the task crosses an authority boundary;
- one subproblem materially blocks another and independent parallel work shortens the critical path.

The owner may revise its local sequence as evidence changes, but may not widen mission scope, write scope, authority, interfaces, logical task identity, or acceptance authority. A goal-owner is still a candidate producer and never self-accepts.

For problem-solving directions, use the current policy's problem-solving route (currently Terra/medium for Ruflo) when live policy permits it. Routine bounded mechanics may remain on the cheaper route.

### Goal-owner versus atomic-worker routing

Use a goal-owner when the work contains a meaningful feedback loop, for example:
- inspect -> diagnose -> repair -> retest;
- multi-file integration inside one bounded subsystem;
- blocker resolution where the next step depends on evidence;
- candidate preparation that may require several local repairs;
- bounded replanning or migration where context continuity reduces coordinator round-trips.

Use an atomic worker when the accepted outcome is genuinely mechanical and shorter than the coordination/context overhead, for example:
- one exact rename or constant change;
- one already-specified test fixture edit;
- deterministic formatting/generated-file repair;
- one narrow read-only extraction with no branching diagnosis.

Do not convert every task into a goal-owner. The optimization target is accepted useful GREEN progress / wall-clock hour, not autonomy for its own sake.

### Goal-owner context-efficiency rule

Goal-owner autonomy is valuable only when the worker starts from compact current truth instead of rediscovering the project.

Before launch, give the owner:
- the exact local North Star;
- current candidate/source SHA and planning revision;
- accepted predecessor evidence and known reviewer findings;
- the few canonical files/symbols that bound the direction;
- exact tests/commands or deterministic checks already known;
- explicit facts that MUST NOT be rediscovered or rerun unless invalidated.

Prefer targeted context over broad repository study. If an accepted artifact already proves a fact, cite/reuse it instead of asking the goal-owner to derive it again.

Track goal-owner efficiency separately from correctness:
- coordinator interventions / accepted direction;
- worker turns / accepted direction;
- wall-clock to READY_FOR_INDEPENDENT_QA;
- tokens / accepted direction;
- rediscovery turns;
- repair loops;
- first-pass independent-QA acceptance.

If a goal-owner repeatedly spends turns rediscovering known facts, tighten its starting packet or reduce its scope. If a sequence of atomic tasks creates repeated coordinator round-trips, promote that bounded branch to a goal-owner.

### Mediated autonomous execution

When a goal-owner needs multi-turn autonomy but direct agent tooling would violate project execution policy, use a **mediated controller** instead of relaxing policy:

```text
persistent agent thread
-> agent requests one typed bounded action
-> controller validates scope
-> controller executes Python/Node direct argv with shell:false
-> result returns to the same agent thread
-> repeat until candidate-ready or blocked
```

The controller, not the agent, owns filesystem/process side effects. On Windows control-plane execution:
- no PowerShell / pwsh / .ps1;
- no cmd / .cmd / .bat;
- no shell pipes or `shell:true`;
- use Python/Node direct argv and hidden child processes.

Do not treat a direct-tool policy violation as a product defect; stop or re-route execution through the mediated controller.

### Isolated test-root binding invariant

Every speculative/repair/goal-owner lane that copies source/tests into an isolated workspace must prove that validation actually executes **that lane's files**.

Before accepting RED/GREEN evidence:
1. bind test runner `root`, cache, temp/output files, and typecheck target to the current isolated lane;
2. inspect the produced test report, not only the config text;
3. verify every relevant `testResults[].name` resolves under the lane's own workspace/fixture;
4. verify expected new regressions increase or otherwise appear in the executed test inventory;
5. fail the lane as `TEST_HARNESS_DEFECT` if the report points at a parent/shared fixture.

A GREEN run against the wrong fixture is not evidence for the candidate. Fix the harness first; do not spend product repair budget on that failure.

### Reuse-before-build invariant

Before implementing an orchestration capability:

1. search current Native Ruflo/source;
2. search accepted evidence;
3. search current Native DAG/history;
4. classify REUSE_GREEN, SMALL_GAP_REPAIR, or MISSING;
5. implement only a proven gap.

An accepted audit proving absence is not proof of implementation.

### Lifecycle invariants

Never conflate:

- process exit with task completion;
- worker success with QUALITY_GREEN;
- artifact existence with acceptance;
- Crew DONE with Native acceptance;
- audit GREEN with capability implementation;
- configured concurrency with live useful concurrency.

Candidate work becomes accepted only after required deterministic validation, independent QA/reducer and authoritative terminal readback.

### Failure classification

Timeout, spawn EPERM, sandbox denial, provider/transport failure and permission errors are not automatically product failures. Check process -> artifact -> logs -> host deterministic validation and classify ENVIRONMENT_FAILURE, PRODUCT_FAILURE, MIXED or UNKNOWN. Infrastructure failure does not consume semantic repair budget.

### Model routing summary

Always obey live policy/profile. Current Ruflo routing intent is routine/mechanical -> Luna/low; repair, blockers, repeated failure, replanning, architecture/control-plane, high risk or high uncertainty -> Terra/medium. Sol is not automatically selected and Astra remains forbidden unless live policy changes.
## Mandatory startup

1. Resolve one **mission scope** and its primary `project_id` from explicit user intent, cwd/Git root, or Ruflo registry. By default a mission is project-local. A multi-project mission is allowed only when the user/accepted plan explicitly names the participating projects; each project remains a namespaced Native subgraph with its own root/profile/target binding. Freeze this scope before reading any global READY backlog.
2. Read the target project's AGENTS/BMad/Git/tests/runtime evidence first. Existing dirty work belongs to its current owner unless explicitly assigned.
3. If the shared Ruflo runtime is available, read fully:
   - `D:\Users\NIKITA\Documents\DEV\ruflo\docs\RUFLO_FACTORY_OPERATOR.md`
   - `D:\Users\NIKITA\Documents\DEV\ruflo\docs\AI_FACTORY_BOOTSTRAP.md`
   - `D:\Users\NIKITA\Documents\DEV\ruflo\docs\NATIVE_RUFLO_OPERATOR_GUIDE.md`
   - `D:\Users\NIKITA\Documents\DEV\ruflo\docs\NATIVE_CONTROL_LOOP_INTERFACES.md` when planning or implementing control-plane changes
   - `RUFLO_OPERATING_CONTRACT.md` when changing Factory/retrieval/learning behavior.
4. Activate canonical `bmad-help`, recover the active authoritative plan/status, and never create a competing PLAN/TODO/status source.
5. Inspect branch/HEAD/recent commits/dirty state, deterministic tests/runtime evidence, Ruflo profile/evidence, and the **project-scoped** live CrewSync state.
6. When a curated Factory Codex home exists, use it instead of inheriting unrelated global skills/plugins/auth.
7. Inventory existing capabilities/resources before proposing new infrastructure.
8. When a rebuildable local Factory snapshot is available, capture/validate it
   once for the target project and use that snapshot for repeated status reads
   during the run. Rebuild it after material state changes; never treat a stale
   or failed snapshot as live truth.


## Single ChatGPT ingress

There is exactly one ChatGPT-to-Factory entry contract.

1. **Human/chat bootstrap:** start from this `ruflo-factory-operator/SKILL.md`. A fresh ChatGPT session must not choose a lower-level Ruflo/CrewSync/Swarm/Hive/manual-wave command as its entry point.
2. **Runtime intake:** after resolving the target project/root and objective, submit new work only through `D:\\Users\\NIKITA\\Documents\\DEV\\ruflo\\bin\\factory_submit.mjs` (programmatically: `submitFactoryIntake()` in `lib/factory-project-intake.mjs`).
3. The intake result's stable `run_id`, `status`, and `next_state` are the handoff into the existing native Ruflo Q/DAG. `CANDIDATE`, `BLOCKED`, or `RESUMED` intake is not semantic acceptance or execution release by itself.
4. **Forbidden alternate ingress:** do not create new Factory work with raw `ruflo task create`, direct native `task_create`, CrewSync task creation, manual-wave runners, Swarm, Hive Mind, or Codex subagents. Those are downstream execution/coordination capabilities only after a canonical intake/native task identity exists.
5. Existing-task recovery is not new intake: a coordinator may read/claim/reconcile an already-existing stable native task under the normal ownership and QA rules, but must not materialize replacement work through a second path.
6. Manual wave or direct Codex remains a bounded executor fallback only when canonical dispatch for an already-authorized task is proven blocked. It never owns task creation, DAG state, or acceptance.

Canonical flow:

    ChatGPT
      -> ruflo-factory-operator/SKILL.md
      -> bin/factory_submit.mjs
      -> native Ruflo Q/DAG
      -> CrewSync claim/lease/fence
      -> mini-Q / Autopilot execution
      -> Codex worker
      -> deterministic validation
      -> independent QA / reducer
      -> Crew terminal
      -> native terminal
      -> refill

If any other path can create a `FACTORY_QUEUE_TASK_V1` record directly, treat that as a control-plane defect. In particular, never hand-build the marker payload: canonical task encoding must go through Factory queue/intake APIs.

### Canonical control-plane ownership

- Resolve the project profile and root before any queue, DAG, retrieval, or
  worker action. Profile-root resolution is authoritative; never infer a
  project from a global READY item, a worker's cwd, or a stale snapshot.
- Ruflo owns the logical Q/DAG: decomposition, dependencies, role planning,
  retrieval, routing, admission, and accepted learning. Do not replace these
  with an ad-hoc queue, hand-maintained DAG, or parallel status tracker. When
  the accepted task schema exposes them, keep priority separate from derived
  dependency level, use parallel_group only as scheduling/visibility intent,
  and use barrier as a dependency-local reconciliation/acceptance gate. Live
  readiness/conflict/resource checks remain authoritative; see the canonical
  Operator task-packet and dynamic-scheduler sections for the full semantics.
- Ruflo Native is the target ownership authority. CrewSync is a transitional
  transactional fence only for ownership capabilities whose Native replacement
  is not yet accepted. A CrewSync holder is not a logical Ruflo role, a claim
  is not a live worker, and a worker receipt is not permission to mutate.
  Shrink this boundary capability-by-capability through OWNERSHIP_EXIT.md.
- Refill only through the canonical daemon completion path:
  `completion -> reconcile -> QC -> refill`. Reconcile receipts, leases,
  scopes, generations, and deterministic evidence before admitting dependants
  or refilling the runnable frontier.
- The configured replanner role owns replan/HITL escalation when material
  source-of-truth, architecture, security, ownership, resource, or acceptance
  assumptions change. Select its model through current Factory policy/profile;
  never hardcode a model name into the role contract. Pause admission and
  require the configured human decision at the boundary; do not silently
  continue on an invalidated plan.
- Guardian governs token/network admission and safety. Enforce the current
  project/profile budgets, transport and outbound-permission policy at dispatch
  and mutation hooks; record `selected`, `invoked`, `contributed`, `effective`,
  and `skip_reason` for considered capabilities. Token or network availability
  never expands task scope.
- Independent QA remains mandatory for writer outcomes. Use distinct verifier
  and reviewer identities/threads, then let the reducer adjudicate findings
  against current source and tests. A DONE receipt, timeout, or wrapper result
  is candidate evidence only.

Prefer existing Ruflo tools, skills, profiles, and primitives. Add the minimum
new code needed only when the canonical capability is unavailable or cannot
express the accepted requirement. This skill is a portable entry point: link
to the canonical Ruflo docs above when available and avoid copying their
implementation details here. It grants no destructive git, deploy, push, or
outbound permission.

If local Factory docs are unavailable, do not invent machine capabilities. Continue read-only from this skill plus project truth and report the missing evidence.

## Mandatory multi-coordinator / multi-chat contract

Use one native Ruflo Q/DAG and one current accepted ownership/fencing plane. Ruflo is authoritative for tasks, dependencies, READY state, validation and frontier. During migration, CrewSync may remain authoritative only for the specific transactional capabilities not yet replaced by accepted Native L3 evidence; that boundary must shrink through OWNERSHIP_EXIT.md. Never create a second DAG, status tracker or source of truth. Follow [MULTI_CHAT_COORDINATION.md](MULTI_CHAT_COORDINATION.md) and use [CO_COORDINATOR_BOOTSTRAP.md](CO_COORDINATOR_BOOTSTRAP.md) for a fresh coordinating chat.

Every chat has a unique session identity, project/profile identity, coordinator epoch, authority mode and last-read revision. Specialization may be by project, lane (including PROD stabilization or DEV/vNext), task family or exact write authority; it never overrides project/profile policy or live state. Before every launch, re-read the live CrewSync snapshot, verify revision/freshness and claim-readback. If another coordinator owns the task, choose another conflict-free READY task. A claim is not a live worker: prove liveness with process/thread evidence plus artifact or heartbeat evidence.

Admit the maximum useful live concurrency, not a fixed target; claimed tasks are not counted as live workers. Apply exact write-scope and declared resource conflict rules, Guardian/provider/host admission, and no filler work. Preserve the gates: PLAN_ACCEPTED before non-trivial release, worker PASS and Crew DONE are candidate evidence only, writers do not self-accept, and independent QA/reducer plus BMad/project readback are required. The daemon/autopilot is canonical; manual dispatch is only a bounded fallback preserving every gate.

Completion is ordered: artifact -> deterministic validation -> independent QA/reducer -> Crew terminalization -> native terminalization -> frontier recompute -> immediate refill. Detect the completion tail and reconcile/repair lingering claims; never keep capacity occupied by zombie claims. Recover stale claims only after process/thread/artifact/heartbeat reconciliation, never by age alone. Coordinator handoff/restart requires a fresh epoch, current readback and fencing; old-chat decisions cannot authorize writes or acceptance.

## Hard project-scope guard

The global Factory/CrewSync backlog is **not** permission to work on another project. A free worker slot may be filled only with:
- READY work owned by the current target project; or
- a shared Factory task whose description/evidence explicitly states that it blocks the current target project.

Never launch, stop, repair, replan, index, deploy, or otherwise mutate a foreign project merely to keep workers busy. Cross-project work requires explicit user scope or a separately authorized coordinator.

## Planning and release gate

For unfamiliar, multi-step, architectural, cross-repository, or materially changed work, no product implementation task is released before `PLAN_ACCEPTED`. A tiny already-accepted task may skip the multi-node planning DAG only when BMad/project truth already defines dependencies, exact scopes, acceptance, deterministic validation and evidence.

Planning must cover: source-of-truth freeze; TRIZ/ideal result; resource/capability inventory; constraints/contradictions; Value of Information; pre-mortem; dependency/resource DAG; critical and near-critical path; independent plan reviews; replan triggers; release gate.

Plan just enough for the next safe decision. Default refinement ceilings are roughly one pass for small/reversible work, two for standard work, and three for architecture-sensitive/high-uncertainty/high-risk work; beyond that, release the smallest safe next step, create bounded read-only discovery, or mark the unknown explicitly blocked/replan-required. Do not spend another review pass merely to improve prose.

Use progressive precision: a discovery task may have a bounded coarse read scope, but mutation authority waits for exact write/resource scope. Risk and uncertainty are separate dimensions: uncertainty drives discovery/refinement; risk drives QA/barriers/acceptance strength.

Materialize planning state in the existing BMad/Ruflo path, not a parallel plan; CrewSync remains transactional ownership/fencing visibility only. Every implementation node must define one outcome, dependencies, read scope, exact write scope, declared non-file resources when applicable, acceptance, deterministic validation, evidence, risk/model policy, and `replan_if`. Carry derived level/parallel_group/barrier metadata when the accepted task schema exposes it, but recompute live readiness and conflicts before launch. Treat `parallel_group` as intent/visibility, `level` as a derived projection, and barriers as sparse dependency-local gates rather than a default after every task.

## Planning Factory

Do not parallelize planning by asking many agents to rebuild the same full plan. Use a Ruflo planning DAG over one frozen planning packet.

- Freeze one project/profile + BMad/source/DAG/evidence revision or fingerprint. Every planning proposal must bind to that `planning_revision`; stale or mismatched proposals fail closed.
- Derive only the orthogonal planning roles justified by current questions, risk, uncertainty and missing evidence. Typical roles: inventory/dedupe, DAG/decomposition, scope/resources, risk, uncertainty, evidence/validation, critical-path/cost, and triggered specialist review.
- Give each role the smallest relevant task/cluster slice, graph neighborhood, source refs and evidence refs. Do not rebroadcast the whole project/BMad to every planner. Use exact context first; Graphify/Codebase Memory may select or enrich the bounded slice.
- Require typed proposals with facts, proposals, unknowns, evidence refs, revision and allowed mutation dimensions. Planning roles are advisory and have no implementation authority.
- Deterministic code owns mechanical planning checks: schema, stable IDs, freshness, duplicates, dangling/cyclic dependencies, derived levels, scope/resource conflicts, barrier consistency, required task-contract fields and structural critical path when inputs allow it.
- Use semantic reduction only for genuine judgment or contradictory evidence, then run deterministic validation again before `PLAN_ACCEPTED`, `REFINE` or `BLOCKED`.
- Use two scales: portfolio planning for coherent requirement families (dedupe/grouping/split-merge/capability overlap/critical branches) and task planning only for the short-horizon executable frontier.
- Prefer one cluster-aware specialist over N requirements × M planners when context can be reused safely.
- Planning repair is local: rerun only the invalidated role and affected downstream planning nodes while preserving fresh independent findings bound to still-valid frozen inputs.
- Rebuild the whole planning DAG only when intent/source truth or load-bearing decomposition assumptions materially change.

Planning Factory is a Ruflo mode, not a new outer orchestrator. BMad remains intent/accepted-plan truth; Ruflo owns planning/execution DAGs; CrewSync owns transactional fencing; Codex executes bounded planning/implementation roles.

If a project already has a Planning Factory prototype/snapshot, validate its hashes/revision before reuse. Prototype evidence does not prove autonomous Planning Factory GREEN unless dynamic role demand, context slicing, deterministic compilation/release and stale-snapshot recovery are themselves evidenced.

## Execution after acceptance

Use current `factory-policy.json` and the target project profile, not examples embedded in old docs.

### Full-code vectorization path

When project bootstrap/retrieval requires a full-code HNSW index, inspect the planned chunk count before launching writers.

- For large stores (practical default: about `>1000` chunks, or when serialized indexing would dominate wall time), prefer `D:\Users\NIKITA\Documents\DEV\ruflo\harness\ruflo-fullcode-fast-index.mjs <project>`.
- The fast indexer is the canonical batch path: initialize schema, batch embeddings, transactional batch writes, HNSW rebuild, marker verification, retrieval probes.
- Keep exactly one writer per project full-code store. Never run `ruflo-fullcode-fast-index.mjs` and `ruflo-fullcode-index.mjs` concurrently against the same store. Independent project stores may run in parallel within host budget.
- Use `ruflo-fullcode-index.mjs` for small stores, diagnosis, compatibility/fallback, or when the fast path cannot initialize/rebuild safely.
- If fast schema init fails, inspect live DB handles/schema evidence before retry/fallback. Do not classify a source/index as bad from an initialization/lock error alone.
- GREEN still requires complete stored/embedded coverage, retrievable marker, rebuilt/present HNSW, and expected-file retrieval probes. Batch completion alone is not acceptance.

- Ruflo owns the logical DAG, dynamic role planning, retrieval, routing and accepted learning.
- CrewSync is the transactional guard for project-scoped ownership/blocking; CrewSync holder identity is **not** the logical agent role.
- Select local or cloud execution transport from the target project profile; do not infer transport from worker availability or old examples.
- Official `@claude-flow/codex` is the bounded repository executor.
- Prefer Ruflo Agent Pool/Agent Teams for decomposable work. Swarm is conditional. Hive/native Codex multi-agent remain experimental until full correctness/recovery evidence passes.
- Active concurrency is dynamic: min(project READY depth, disjoint writable scopes, project/profile cap, host/token budget). Do not optimize agent count.
- Use up to the configured cap only for useful independent work. Do not create read-only filler tasks to reach a number.
- Multiple writers may run concurrently only when exact write scopes are proven disjoint. Otherwise serialize the conflicting surface.
- Freeze the target project before scheduling. A worker slot is useful only when it advances accepted, project-scoped work; never fill capacity with foreign or filler work.

The portable model rule is: use the cheapest currently allowed model/reasoning sufficient for the bounded role. Never silently inherit or escalate. The central policy/profile is authoritative.

## Dynamic quality team

A writer never self-accepts. Run deterministic validation before spending reviewer tokens, then use the minimum independent QA allowed by the current accepted risk policy. The desired policy is risk-proportional: FAST for small/reversible low-risk work, STANDARD for ordinary bounded work, HIGH-RISK for security/migration/production/destructive/shared-architecture work, with extra roles only when a trigger earns them.

Current runtime boundary matters: until the accepted Factory policy/runtime proves a lighter quorum, writable tasks still require the current baseline implementer -> verifier/tester + independent reviewer -> reducer, with architect/security/performance or other specialists added only when triggered. Do not claim FAST-lane support by silently dropping required roles.

Verifier/reviewer roles use distinct Ruflo agent identities and fresh Codex threads. Read-only QA roles may fan out in parallel after the candidate exists. Prefer deterministic reducer logic when evidence is machine-decidable; use stronger semantic review/replanning only for ambiguity, disagreement or a triggered risk boundary.

## Write authorization and stale-worker safety

Caller-supplied booleans such as `valid:true` never grant write authority. Factory writers require a central, project/task/scope-bound signed permission derived from current CrewSync ownership/resource blocks. Permission must be short-lived and tied to a monotonically increasing generation so an older worker cannot write after ownership changes. Verify the signature, task, project, exact scope, expiry, and generation before spawn and again at mutation hooks; deterministic post-work scope/readback remains required.

## Completion reconciliation

Worker exit, CrewSync DONE, wrapper timeout and deterministic result are separate facts. Completion must be idempotent. A duplicate completion of the same terminal task is not a new failure. A wrapper timeout must not erase already-produced deterministic GREEN evidence, and a stale RUNNING receipt after process exit must become explicit repair/reconcile work rather than silent success.

The completion path is ordered and automatic: `completion -> reconcile -> QC ->
refill`. Reconcile all receipts, ownership/leases, scope/readback and
deterministic evidence before quality control; only QC-accepted work may unblock
dependants or refill the runnable frontier. Rebuild the local Factory snapshot
after reconciliation when one is available. Do not refill from a merely exited,
DONE, timed-out, stale, or unreconciled worker.

## Capability and admission evidence

For every capability considered by scheduling or retrieval, record the compact
telemetry fields `selected`, `invoked`, `contributed`, `effective`, and
`skip_reason`. `contributed` and `effective` require task-level evidence; do not
claim retrieval, SONA, HNSW, or another capability helped from selection or
invocation alone. If a capability is not used, record a concrete
`skip_reason` (for example: unavailable, out of scope, stale snapshot, resource
conflict, or not cost-effective).

Priority admission is resource-aware: admit a READY node only when its project
scope, dependency/ownership receipts, exact write scope, model/token budget,
host capacity, required shared/serial resources, and downstream integration or
reducer capacity are currently supportable. Rank admissible work by
unblock/critical-path value and acceptance evidence, subject to those limits;
do not admit work that merely maximizes active workers while creating an
integration backlog. Until an explicit integration-capacity controller exists,
represent known bottlenecks through profile caps and serial resources. Recheck
resources at dispatch, completion, and refill.

## Acceptance and learning

Qualified acceptance is ordered lexicographically: correctness/SoT integrity -> triggered architecture/security/performance gates -> deterministic tests/runtime evidence -> BMad write-back/readback -> then speed/token/cost. Worker/CrewSync DONE is candidate evidence only. Only accepted outcomes may become Ruflo success learning.

## Mini-Q PROD/DEV and manual-wave fallback

**Migration override:** this section describes the legacy/transitional executor path. Any CrewSync claim/lease/lock/terminal step below is mandatory only while the current accepted Native ownership-exit matrix still classifies that capability as CrewSync-backed. When an ownership responsibility has accepted Native L3 replacement and a promoted Native-only canary, use the Native path from OWNERSHIP_EXIT.md instead. Never reintroduce CrewSync into a capability already removed from the hot path.

Treat execution mode as a live, project-scoped decision, not a historical global status. Canonical order: **Mini-Q/Autopilot daemon -> bounded factory_autopilot one-task execution -> direct Codex stdin only as last infrastructure fallback**.

For Ruflo itself, a canonical PROD-light service may be available through `bin/factory_autopilot_daemon.mjs --project <project> --mode prod-service`. Never generalize Ruflo's current PROD status to another project: inspect that project's profile, BMad, native Q, daemon heartbeat and current evidence. PROD, DEV and AUTO are routing lanes of the same logical task/DAG, not separate task stores. Stable task identity survives lane selection; run identity, lane version, ownership and terminal evidence remain explicit. DEV->PROD fallback is allowed only when current accepted runtime/policy proves a bounded fenced fallback.

Manual waves are allowed only when the canonical Queue/control plane is demonstrably unable to execute the accepted project frontier correctly. Manual mode replaces **dispatch/refill mechanics only**. It does not replace BMad as product/status truth, Ruflo Q/DAG as logical execution truth, CrewSync claim/lease/fencing/visibility, Codex execution, deterministic validation, independent QA/reducer, or accepted BMad write-back.

### Manual-wave startup and fallback order

1. Resolve the project only through `projects/<project>/profile.json`; never trust a handoff cwd or foreign READY backlog.
2. Read current BMad spec/status, Git/dirty state, native Ruflo Q/DAG, project CrewSync state, Guardian/provider health and current daemon/service heartbeat.
3. If the canonical daemon is healthy and can release/refill the current READY frontier, use it; do not start manual writers.
4. If Queue/control-plane execution is proven broken, compute the current safe READY frontier from the accepted DAG: correct project, successful dependencies, no live owner, exact disjoint write/resource scopes, Guardian healthy, and sufficient host/token/QC capacity.
5. Prefer `bin/factory_autopilot.mjs --execute --project <project> --file <snapshot>`. Current source accepts `--file`, `--snapshot`, or snapshot JSON on stdin; inspect live source/help before copying historical flags.
6. Only when the Factory executor/control plane itself is unavailable may an operator launch direct Codex workers. Generate one bounded prompt file per task under `runtime/manual-wave-prompts/<task-id>.txt` (or the project-equivalent runtime path) and launch a **fresh** Codex exec. Do not resume an old sticky writer thread by default after a failed/restricted sandbox; prior rollouts are evidence/context, not mutation authority.
7. Control-plane launchers are Node.js or Python with direct argv spawning, stdin prompt delivery and hidden Windows child processes. Do not introduce PowerShell, `.ps1`, `.cmd` shims, `cmd /c`, shell pipes, `shell:true`, or a new scheduler. Resolve the curated CODEX_HOME, Codex executable, OpenCodex endpoint, model/reasoning, sandbox and approval flags from current profile/policy/live runner; do not freeze historical CLI flags in the skill.

### Manual-wave transactional sequence

Manual fallback is a temporary executor only. The required order is:

`BMad/intent -> native Ruflo task/DAG -> CrewSync claim+lease -> claim readback -> native in_progress -> fresh Codex worker -> durable artifact -> deterministic validation -> fresh independent QA/reducer -> CrewSync done -> CrewSync readback -> native terminal -> result-index/evidence -> dependency recompute/refill`.

Before every writer, perform live CrewSync dedupe/readback and verify task status, blockers, dependencies, holder/session/lease, exact write scope, resources, acceptance, validation and `execution_authority=true`. Use a unique CrewSync session per writer. After claim, fail closed unless readback proves the expected `claimed_by` and `claimed_session`; never launch a duplicate while another live holder owns the task. Mark the matching native task `in_progress` only after successful claim readback.

A wrapper timeout or lost shell is not product failure. Check process/tree, durable artifact, changed files, deterministic tests and Codex rollout before classifying it. If the worker is gone and the claim is stale with no usable artifact, release/reconcile the stale claim through the same canonical CrewSync identity/session path, then make a fresh claim and launch a fresh worker. Infrastructure/provider failures become `BLOCK_INFRA` and do not consume semantic repair budget.

Terminalization order is strict: candidate artifact -> deterministic GREEN -> independent QA/reducer GREEN -> CrewSync done/readback -> native complete/readback -> rebuild/recompute READY frontier -> immediate refill. Never terminalize native first, never treat worker PASS or CrewSync DONE as semantic acceptance, and never run a dependant before its predecessor is reconciled terminal.

For the current A55 Ruflo installation, revalidate these reference paths before use: Ruflo root `D:\Users\NIKITA\Documents\DEV\ruflo`; CrewSync client `C:\Users\NIKITA\.mnnz\crew-sync-client.mjs`; curated CODEX_HOME `D:\Users\NIKITA\Documents\DEV\ruflo\codex-home`; Codex executable under `D:\npm-global\node_modules\@openai\codex\node_modules\@openai\codex-win32-x64\vendor\x86_64-pc-windows-msvc\bin\codex.exe`; native task store `.claude-flow/tasks/store.json`; runtime `runtime/`. Ruflo Q talks directly to the OpenCodex endpoint from the current project profile (currently `http://127.0.0.1:10110/v1` for Ruflo); do not insert FCM between Ruflo Q and OpenCodex.

Model choice is always policy/profile-driven; re-read live policy before dispatch. Current Ruflo policy routes routine/mechanical bounded work to `gpt-5.6-luna` with low reasoning and problem-solving work (repair, blocker resolution, repeated failure, replanning, architecture/control-plane, high risk, high uncertainty or ambiguity) to `gpt-5.6-terra` with medium reasoning. `gpt-5.6-sol` is not automatically selected and `gpt-6-astra` remains forbidden unless live policy explicitly changes. After repeated materially identical failure, stop blind retry and escalate/classify the failure according to current policy.

### Manual READY frontier and parallelism

Launch the maximum **useful** conflict-free frontier, never a fixed number of agents. Historical 5-8 worker waves or 10-12 throughput tests are evidence, not policy. Before each writer prove exact project/task identity, accepted dependencies/revision, no live owner for the same task/run, exact scopes, no file/resource conflict, current CrewSync claim/lease/session/fence when available, and healthy Guardian/provider/network/token/host admission.

Treat manifests/locks, registries, schema indexes, migrations, shared config and BMad status files as serialized resources unless current evidence proves otherwise. Multiple writers require proven disjoint scopes. Read-only QA may fan out independently.

### Manual task contract

When supported by current schema, carry: `task_id`, `depends_on`, derived `level`, `stage`, `priority`, `critical_path_score`, `role`, `risk`, `uncertainty`, `read_scope`, exact `write_scope`, `shared_resources`, `serial_resources`, `acceptance`, `validation`, `barrier`, `parallel_group`, estimated token/wall cost, `repair_budget`, `replan_triggers`, `evidence_required`, and `diagnostic_invariants`. `serial_resources` is the current canonical exclusive-resource form; do not invent an `exclusive_resources` alias unless live schema/runtime explicitly proves support. Derived level/parallel hints never grant authority.

Give each worker one bounded outcome: read current source, revalidate assumptions, mutate only authorized scope, preserve foreign dirty work, run focused executable tests, and emit evidence containing changed files, commands/exit status, candidate PASS/FAIL, blockers, invalidated assumptions and artifact paths. A worker never self-accepts or calls itself GREEN.

Every normal worker should leave a durable machine-readable result artifact (`runtime/<task-id>.json` when that is the project's current contract) or equivalent canonical receipt referenced by the task. Full Codex rollout logs under `codex-home/sessions/YYYY/MM/DD/rollout-*.jsonl` are diagnostic evidence, not the result index or acceptance authority.

### Validation, QA, reducer and refill

Run deterministic focused validation as soon as a writer finishes. Do not wait for the original whole wave when a completed branch can already be reduced and refill a free slot.

Independent QA receives the acceptance contract, current source/diff and deterministic evidence, not the writer implementation prompt. It tries to falsify semantics, boundaries, scope discipline, side effects, regressions and stale assumptions. Add adversarial/architect/security/performance review only when risk triggers justify it.

Reducer outcomes are:
- `ACCEPT`: reconcile CrewSync/native terminal state, write accepted evidence to BMad, read it back, recompute DAG and refill immediately;
- `REPAIR`: release one bounded repair on the affected branch;
- `REPLAN`: material assumptions/dependencies/architecture changed; return to Planning DAG and invalidate stale downstream readiness;
- `BLOCK_INFRA`: preserve product repair budget and fix/wait for provider, VPN/network, process policy, CrewSync/control-plane or host infrastructure.

Worker PASS and CrewSync DONE remain candidate evidence. Infrastructure failures never consume semantic repair budget.

### Manual-wave anti-drift

Manual mode must not become a parallel orchestration product. Do not create a manual task tracker, hand-maintained DAG, permanent wave-size policy, or launcher-specific source of truth. Existing helpers/materializers and historical `runtime/wave*.txt` receipts are examples/evidence only; inspect current Ruflo before reuse.

Count logical workers by task/run/thread/claim/receipt, not raw OS processes: one Codex worker can appear as a Node wrapper plus `codex.exe`.

**Invariant:** manual fallback replaces dispatch/refill only; it never replaces Ruflo DAG, CrewSync fencing, Codex execution, deterministic validation, independent QA/reducer or BMad SoT.


## Anti-drift

- no foreign-project work from a global READY list;
- no duplicate project plan/status;
- no many-agent full-plan duplication: split semantic planning by orthogonal questions and reuse one frozen snapshot;
- no stale planning snapshot/proposal reuse after bound source/BMad/DAG/evidence fingerprints change;
- no LLM planning for mechanical graph/schema/freshness/conflict checks that deterministic code can perform;
- Factory orchestration/control-plane code is Node.js or Python with direct argv process launch; do not introduce `.ps1`, `.cmd` shims, `cmd /c`, `powershell -Command`, `pwsh -Command`, or `shell:true`. On Windows, Factory-spawned child processes use hidden-window mode so parallel workers never open desktop console windows;
- no broad repo study when exact scope is known;
- no overlapping writers on the same surface;
- no destructive reset/clean/stash of foreign work;
- no claiming retrieval/SONA/HNSW helped unless invocation and task-level contribution are evidenced;
- replan on material SoT/architecture/security/ownership change, invalidated capability/resource assumption, repeated critical-path failure or reviewer disagreement.

## Mandatory MAXIMUM_USEFUL_PARALLELISM gate

Before executing a task, expose the useful independent frontier, but decompose
only while expected critical-path/coverage gain exceeds coordination and review
cost. Start the maximum **useful**, not maximum possible, safe non-overlapping
work that current host/provider/token/integration capacity can absorb. Do not
create filler work merely to increase concurrency.

Keep a short moving planning horizon, automatically refill as frontier tasks
finish, and recompute after completion, repair or material new evidence. A large
READY set is not an obligation to fill every slot. Preserve dependency ordering,
exact write/resource isolation, sparse meaningful barriers and required
verification; never parallelize conflicting writes or skip focused tests to
increase throughput.

## Canonical Planning Factory contract (r2)

The lifecycle is **Capture → Freeze → orthogonal multi-pass planning → typed reduction → deterministic compilation → triggered plan-QA → PLAN_ACCEPTED → executable DAG**. Freeze binds one project/profile, BMad/plan revision, evidence fingerprint, and policy/profile revision; stale or mismatched `planning_revision` proposals fail closed.

Planning roles are derived-only and advisory. Derive only roles justified by current questions, risk, uncertainty, and missing evidence; reuse bounded planning clusters and context slices instead of a fixed agent count or whole-project rebroadcast. Typed proposals carry facts, proposals, unknowns, evidence references, revision, and allowed mutation dimensions, and grant no execution authority.

The reducer adjudicates semantic disagreement. The deterministic compiler owns schema, stable IDs, duplicate/dangling/cyclic dependency checks, derived `level`, exact/progressive scopes, declared non-file resources, resource conflicts, sparse dependency-local barriers, required task fields, and critical/near-critical paths. `level` is derived-only; `parallel_group` is a scheduling/visibility hint. Use barriers only when a meaningful dependency-local reconciliation or acceptance gate exists.

Every implementation node declares one outcome, dependencies, read scope, exact write scope, non-file resources when applicable, acceptance, deterministic validation, evidence, model/risk policy, and `replan_if`. READY requires live support for dependencies, project ownership, leases, scopes, resources, model/token budget, host capacity, and downstream QC/reducer capacity. Recompute readiness; never infer authority from READY, level, parallel hints, or worker receipts.

Schedule critical-path and short-horizon work first. Admit maximum useful parallelism supported by disjoint scopes, profile caps, resources, and QC/integration throughput—not maximum possible agent count. Use `completion → reconcile → QC → refill`, immediately refilling newly runnable useful work; never refill merely exited, DONE, timed-out, stale, or unreconciled work. Planning repair is local: rerun invalidated roles and affected downstream nodes while reusing fresh findings bound to the unchanged frozen revision.

Risk and uncertainty are separate: uncertainty drives discovery/refinement; risk drives QA, barriers, and acceptance strength. Bound planning passes and budget. Target adaptive FAST/STANDARD/HIGH-RISK QA, but until lighter policy is runtime-proven retain the current STANDARD verifier+reviewer baseline for writable work, followed by reducer adjudication. Do not claim FAST support from documentation alone.

Triggered plan-QA must confirm revision/fingerprint, scopes/resources, DAG integrity, compiler evidence, stale-snapshot rejection/recovery, and acceptance criteria. Only deterministic GREEN plus current independent QA may record `PLAN_ACCEPTED`; only then may the compiled plan become executable. This artifact defines the contract and does not mutate or replace canonical external BMAD source.

Machine-checkable task packets must include `depends_on` and exact `write_scope`; exclusive resources are represented by current canonical `serial_resources` unless live schema proves another form, and planning proposals have no `execution_authority`.


## Native multi-cycle planning and launch protocol

For Ruflo-managed execution, the canonical planning pointer is `runtime/native-dag-planning/CURRENT.json`.

A fresh coordinator must:
1. read the current planning revision and snapshot fingerprint;
2. read H3/H2/H1 before proposing work;
3. preserve H3/H2 as intent-only;
4. refine H1 through successor planning revisions;
5. never use raw task creation to bypass a blocked materialization seam;
6. release only complete H1 packets after PLAN_ACCEPTED and Native materialization/readback;
7. execute only current Native READY work.

Use multi-cycle planning:
- architecture/capability cycle;
- subsystem decomposition cycle;
- H1 packet/scope cycle;
- global planning QA/reducer cycle;
- frozen successor revision.

All H1 packets are planning artifacts until Native materialization. A planning packet being `planning_ready` or `review_ready` is not execution authority.

### Native launch loop

After accepted materialization:

```text
Native READY
-> stale/superseded filter
-> dependency/resource/ownership/Guardian/host/QA gates
-> priority + critical-path + unblock ranking
-> maximum useful conflict-free dispatch
-> candidate
-> deterministic validation
-> independent QA/reviewer
-> reducer disposition
-> Native terminal CAS/readback
-> affected-closure recompute
-> immediate refill
```

Do not wait for an entire batch before reducing/refilling completed branches.

### Multi-project Native topology

The Native system may supervise multiple projects, but they are namespaced subgraphs, not one flat unscoped task graph.

Each logical run/task must bind:
`project_id`, `project_root_fingerprint`, `profile_revision`, `run_id` or `mission_id`, `planning_revision`, `target_binding`, and stable logical task identity.

By default dependencies remain project-local. Cross-project dependencies should use immutable artifact/milestone receipts rather than direct dependencies on another project's internal task IDs. Shared resources must be explicitly declared shared and namespaced.

Future cloud CrewSync/project coordination may manage portfolio/project governance and cross-project milestones, but it must not own Ruflo internal READY, lifecycle, routing, acceptance or terminalization.


## Native control-loop interface spine

Before parallel implementation of a new control-plane capability, read and obey:

- `D:\Users\NIKITA\Documents\DEV\ruflo\docs\NATIVE_CONTROL_LOOP_INTERFACES.md`
- machine contract: `runtime/native-dag-planning/interface-final/interfaces.json`

The interface spine freezes function boundaries before implementation so disjoint writers cannot invent incompatible contracts.

Hard interface rules:

- policy/admission/routing/reducer helpers are pure or advisory unless the contract explicitly marks them Native-mutating;
- reducer emits disposition only; reducer never terminalizes;
- only the Native mutation boundary may commit admission, claim/fence, dispatch authorization, terminal CAS, replan CAS, dependency unlock or refill;
- Agent Pool/Swarm consume Native decisions; they are not schedulers or lifecycle authorities;
- retrieval/learning/observability are advisory and may not create READY, priority, acceptance, terminal or replan authority;
- shell-free worker invocation uses direct argv with `shell:false`; PowerShell/cmd/batch are forbidden dependencies;
- public goal/run APIs expose goal, run state and outcome, not internal task/fence/route/reducer mechanics.

When interfaces are stable, use interface-first parallel implementation:

1. freeze signatures/types/errors/idempotency/tests;
2. partition disjoint writer scopes;
3. run implementer wave;
4. run independent review wave;
5. integrate only reviewed exact-scope patches;
6. run focused + cross-regression;
7. Native QA/reducer;
8. refill.

Do not let parallel writers change shared signatures independently. Shared interface changes require a new accepted interface revision first.

## Planning-state versus execution-state semantics

Planning and execution are separate dimensions.

Default planning state for future H1 work is:

`PLANNED_NOT_RELEASED`

The following fields are distinct:

- `planning_ready`: bounded enough for planning/discovery work;
- `review_ready`: exact scope/target/verification/release requirements are complete enough for plan review;
- `native_execution_eligible`: false until PLAN_ACCEPTED and canonical Native materialization/readback;
- `execution_authority`: false in planning artifacts; execution authority is created only by Native lifecycle state.

H2/H3 remain `INTENT_ONLY`; their dependency satisfaction never directly releases or executes them.

Do not use one ambiguous `release_ready` flag for both planning and execution.

The first planning frontier is not the first Native release frontier. A planning frontier may contain read-only discovery/contracts that still require plan review/materialization before execution.

## Public goal-to-outcome contract

The target operator experience is one broad goal in, one correlated outcome out:

```text
submitGoal(goal)
-> RunHandle
-> Native planning / materialization / execution / QA / replan / refill
-> getRun / observeOutcome
-> SUCCEEDED | BLOCKED | FAILED | CANCELLED
```

Public APIs must not require the user to understand Native task IDs, claims, fences, team-mode names, reducers or CrewSync.

The public contract is conceptually:

- `validateGoalInput(...)`
- `submitGoal(...)`
- `getRun(...)`
- `requestControlIntent(...)`
- `observeOutcome(...)`

Submission never implies PLAN_ACCEPTED, READY or execution. Only Native authoritative readback may expose a terminal result.

## Frozen planning pointer and continuation

`runtime/native-dag-planning/CURRENT.json` is the mandatory pointer for continuing Ruflo planning.

A fresh coordinator must read:
- planning revision;
- frozen snapshot path;
- snapshot fingerprint;
- materialization state;
- interface spine / interface contract refs;
- current operator guide.

Semantic changes create a successor planning revision and new fingerprint. Never rewrite an accepted/frozen revision in place.

A stale proposal is advisory evidence only. Do not auto-rebase it; regenerate or explicitly reconcile it against current Native readback.

## Current bootstrap limitation

If `CURRENT.json` reports `BLOCKED_CANONICAL_M1_GAP`, the frozen planning graph is durable but not yet physically materialized as fresh Native task records.

In that state:
- continue architecture/interface planning and safe existing Native work;
- allow disjoint pure-policy implementation only when its task/scope is already authorized by current project truth;
- do not use raw task creation/enqueue as bootstrap;
- prioritize closing canonical PLAN_ACCEPTED -> Native materialization/readback.



## BOOTSTRAP_NATIVE_REPAIR before M1 GREEN

The rule "new logical work enters through canonical Factory intake" remains the default. However, when `runtime/native-dag-planning/CURRENT.json` explicitly reports `BLOCKED_CANONICAL_M1_GAP`, applying that rule literally can create a bootstrap deadlock: the missing M1 materialization capability would be required in order to create the very Native work needed to implement M1.

In that state only, a narrow one-time **BOOTSTRAP_NATIVE_REPAIR** mode is allowed.

BOOTSTRAP_NATIVE_REPAIR is not a new queue, second DAG, alternate scheduler, or product-work intake. It is an execution exception for already-authorized Native-control-plane bootstrap work.

Bootstrap work is allowed only when all of the following are true:

1. the work is already represented by the current frozen planning revision, accepted architecture/reducer evidence, or an accepted successor contract;
2. the work is necessary to close the canonical Native path itself, normally M1/M2 substrate, NativeLifecycleService, Native task-tool delegation, gateway materialization binding, or their required tests/Windows proof;
3. semantic dedupe proves there is no newer accepted implementation or equivalent task;
4. current source, current runtime artifacts, live claims/locks/processes, and other coordinator scopes have been re-read immediately before launch;
5. exact bounded read/write scope is known;
6. overlapping shared Native mutation scope has exactly one integration writer;
7. independent test, verifier/reviewer, and reducer roles remain separate from the shared writer;
8. the execution transport does not create new logical authority: direct Codex/manual launcher may execute the pre-authorized bootstrap packet, but may not create a new backlog, task identity, DAG, acceptance authority, or lifecycle authority;
9. CrewSync may remain only as the currently accepted transitional ownership/fencing guard; it must not become the bootstrap DAG or scheduler;
10. raw `task_create`, raw enqueue, direct store mutation, or CrewSync task creation are still forbidden as a substitute for M1 materialization.

Bootstrap authority must be traceable to:
- current planning revision and fingerprint;
- accepted architecture/contract/reducer artifact;
- stable bootstrap logical task/scope identity;
- exact source target;
- reviewer/acceptance evidence.

A bootstrap implementation result is only a CANDIDATE until normal deterministic validation, independent QA/reviewer, reducer, and accepted evidence complete.

### Bootstrap target-file semantics

When a handoff or plan names a file that is expected to be created by the bootstrap implementation, mark it explicitly:

`EXPECTED_NEW_FILE: <path>`

Do not present an expected-new file as if it already exists in current source.

A fresh coordinator should verify once whether the file has since appeared, whether another coordinator owns its scope, and whether a fresher accepted artifact supersedes the plan. If not, do not spend repeated discovery cycles searching for a file that the accepted plan says must be created.

### Bootstrap exit

BOOTSTRAP_NATIVE_REPAIR automatically expires when canonical PLAN_ACCEPTED -> Native materialization/readback is accepted GREEN for the relevant project/runtime.

After that point:
- all new logical work returns to canonical Factory intake;
- bootstrap direct execution may not be used for new work;
- temporary bootstrap launchers/artifacts are evidence only and grant no future authority.

## Mandatory handoff contract for another LLM

A handoff is a **continuation packet**, not write authority by itself.

Write a handoff whenever:
- the user asks another LLM/chat to continue;
- the current context is becoming too long;
- a shared-writer task must move to another coordinator;
- a material blocker requires a different execution environment;
- a multi-chat project needs a precise continuation point.

A useful handoff must let a fresh coordinator continue without relying on prior chat history.

### Handoff must contain

#### 1. Mission scope and role

State exactly:
- project / mission name;
- project root;
- Ruflo root if different;
- coordinator role;
- what project(s) are in scope;
- explicit instruction not to switch projects or create a second DAG/backlog.

For multi-project work, list every accepted participating `project_id`; otherwise state that the mission is project-local.

#### 2. Mandatory entrypoint / SoT

List the exact files the new LLM must read first, normally:
- operator skill;
- supporting protocols;
- `docs/RUFLO_NATIVE_ARCHITECTURE.md`;
- `docs/NATIVE_RUFLO_OPERATOR_GUIDE.md`;
- `docs/NATIVE_CONTROL_LOOP_INTERFACES.md`;
- `runtime/native-dag-planning/CURRENT.json`;
- current project profile / policy / BMAD;
- current accepted lifecycle/contract artifact when applicable.

Never tell the next LLM to rely on the handoff instead of canonical files.

#### 3. Current planning identity

Record the current:
- `project_id`;
- `project_root_fingerprint`;
- `profile_revision`;
- `run_id` / `mission_id` if applicable;
- `planning_revision`;
- planning snapshot path;
- fingerprint;
- materialization status;
- target binding.

If any are unknown, mark them UNKNOWN and instruct the next coordinator to resolve them before mutation.

#### 4. North Star and measurable success

State the end-to-end result, not just current implementation activity.

For Ruflo Native work the default North Star is:

```text
broad goal
-> accepted planning
-> Native materialization
-> READY/admission
-> maximum useful conflict-free execution
-> deterministic validation
-> independent QA
-> repair/replan when needed
-> Native terminal/readback
-> immediate refill
-> mission outcome
```

Include measurable proof criteria such as zero duplicate writers, zero stale-fence writes, no second DAG, restart recovery, or one terminal MISSION_GREEN receipt where applicable.

#### 5. What was actually completed

Separate:
- `ACCEPTED_GREEN / QUALITY_GREEN`;
- deterministic PASS but not independently accepted;
- candidate/prebuild proposal only;
- discovery/audit only;
- infrastructure-only observations.

Do not write "done" for:
- worker exit;
- artifact existence;
- CrewSync DONE;
- audit GREEN that only proves absence;
- proposal generation;
- unreviewed source edits.

Include exact artifact/test/evidence paths for accepted or important results.

#### 6. What remains

List remaining work as a dependency-aware frontier, not a random backlog.

For each critical remaining item state:
- stable logical ID or descriptive identity;
- depends_on;
- exact read/write scope or `DISCOVERY_REQUIRED`;
- expected output;
- acceptance/tests;
- current blocker;
- whether it is READY, BLOCKED, QA, REPAIR, REPLAN, or SPECULATIVE.

Prefer one explicit critical path plus parallel side lanes.

#### 7. Shared-writer and live ownership state

Before handoff, re-read and record:
- current Native task state;
- current ownership/fencing state where still transitional;
- live processes/claims/locks;
- active other-coordinator write scopes;
- shared files that must have one integration writer.

The next LLM must re-read these live planes again before mutation; the handoff is only a snapshot.

#### 8. Existing file versus future file

For every important path, classify it as one of:
- `EXISTING_SOURCE`;
- `EXPECTED_NEW_FILE`;
- `GENERATED_ARTIFACT`;
- `UPSTREAM_CHECKOUT_FILE`;
- `RUNTIME_EVIDENCE`.

This prevents a fresh LLM from wasting time searching for a target file that has not been created yet.

#### 9. Exact next move

End the handoff with one concrete next sequence, for example:

```text
1. re-read CURRENT + live claims/locks/source;
2. verify no newer accepted implementation exists;
3. if bootstrap mode is active and shared scope is free, run one bounded integration writer;
4. in parallel run independent tests/redteams/harness lanes;
5. deterministic validation;
6. independent QA/reducer;
7. reconcile Native state and refill.
```

Do not end with vague instructions such as "continue working", "finish M1", or "see what remains".

#### 10. Forbidden moves / anti-drift reminders

Include only the prohibitions relevant to the current continuation, typically:
- no second DAG/backlog/store;
- no raw task creation/enqueue;
- no duplicate shared writer;
- no stale handoff as write authority;
- no CrewSync promotion to scheduler;
- no partial authority implementation promoted as complete;
- no blind retry of infrastructure failures;
- no foreign-project work to fill capacity.

### Handoff freshness rules

A handoff must include a timestamp or clearly named current artifact/revision and should be treated as stale immediately when:
- source fingerprint changes materially;
- planning revision changes;
- ownership/fence changes;
- another coordinator lands an accepted implementation;
- lifecycle contract is superseded;
- provider/host topology changes relevant to execution.

A stale handoff remains historical evidence only.

### Handoff style

Prefer compact factual sections:
- SCOPE
- READ FIRST
- CURRENT IDENTITY
- NORTH STAR
- ACCEPTED/DONE
- CANDIDATE/DISCOVERY ONLY
- LIVE OWNERSHIP / SHARED WRITER
- REMAINING DAG
- EXPECTED_NEW_FILE
- BLOCKERS
- EXACT NEXT MOVE
- DO NOT DO

Use exact paths, IDs, revisions, test counts, and evidence references. Avoid narrative chronology unless it explains a critical design decision.

### Handoff bootstrap note

If `CURRENT.materialization.status == BLOCKED_CANONICAL_M1_GAP`, explicitly state whether BOOTSTRAP_NATIVE_REPAIR is enabled for the described packet.

The handoff must say:
- which bootstrap work is pre-authorized;
- which accepted artifact/revision grants that authorization;
- exact bounded write scope;
- whether shared writer scope is currently free;
- which files are EXPECTED_NEW_FILE;
- that direct execution is transport only and creates no new logical authority;
- that bootstrap mode ends after M1 GREEN.



### Mandatory WAVE / TASK / ARTIFACT / RUN map in every handoff

A handoff is incomplete unless it contains an explicit continuation map for the next coordinator.

For every planned wave, include a compact table or equivalent structured block with:

- `wave_id`;
- purpose / bottleneck changed;
- task IDs or stable task names;
- **local North Star / finished behavior for each goal-owner direction**;
- `depends_on`;
- role for each task;
- goal-owner stop condition (`READY_FOR_INDEPENDENT_QA`, `READY_FOR_INTEGRATION`, material blocker, or budget exhaustion);
- exact read scope;
- exact write scope or `READ_ONLY`;
- expected output;
- acceptance / tests;
- model-routing class;
- whether the task is READY / BLOCKED / QA / REPAIR / SPECULATIVE;
- artifact/output path;
- launcher or exact command to run, if one already exists;
- whether rerunning the wave is allowed, forbidden, or only allowed after invalidation.

The handoff must distinguish:

`RUN_THIS`
= a current approved launcher/command for the next step.

`READ_ONLY_DO_NOT_RERUN`
= historical discovery/review/reducer evidence that should be read but not relaunched unless invalidated.

`EXPECTED_NEW_FILE`
= source file the accepted plan expects to create.

`EXISTING_SOURCE`
= source file that currently exists.

`GENERATED_ARTIFACT`
= runtime/review/planning output.

`SUPERSEDED`
= old artifact retained for history but not current authority.

For each current critical-path wave, the handoff must answer four questions explicitly:

1. **What exactly should the next LLM launch?**
2. **What must it read first?**
3. **Where will the resulting artifacts appear?**
4. **What condition allows the following wave to start?**

Do not write a handoff that merely says "continue M1", "run tests", "review outputs", or "launch more agents".

### Exact launcher rule

If a launcher already exists and is still valid, provide its exact repo-relative path, for example:

`node runtime/native-dag-planning/<launcher>.mjs`

If the launcher has already been run and its outputs are current, label it `READ_ONLY_DO_NOT_RERUN` and point to the output directory instead.

If no accepted launcher exists, say:

`NO_ACCEPTED_LAUNCHER — build only after live dedupe/ownership check`

Do not invent a command in the handoff merely to make it look executable.

### Artifact map rule

At minimum, map:

- current planning pointer;
- current frozen planning snapshot;
- current contract/architecture artifact;
- latest proposal package;
- latest independent review;
- latest reducer;
- current live implementation/test evidence;
- current blocker evidence;
- expected next output directory.

When multiple chats have created newer artifacts, the handoff must identify which artifact supersedes which older artifact and why.

### Wave invalidation rule

A completed planning/review wave must not be rerun merely because a new chat started.

Rerun only when at least one of these changed materially:
- planning revision/fingerprint;
- lifecycle/interface contract;
- bound source/API;
- write scope;
- authoritative runtime behavior;
- reviewer found a defect that requires a repaired proposal;
- another coordinator landed a conflicting accepted implementation.

Otherwise reuse the existing artifacts and continue from the next wave.
