# Parallelism and Speculation

## Maximum useful parallelism

Launch the maximum useful conflict-free frontier supported by:
- accepted dependencies;
- exact disjoint write scopes/resources;
- project/profile caps;
- provider/host/token capacity;
- QA/reducer/integration capacity.

A large READY set is not permission to create filler.

## Speculative future work

When architecture/interfaces are stable enough, downstream work may be prebuilt before all predecessors finish.

Pattern:

stable interface
-> speculative candidate
-> hold before acceptance
-> predecessor result
-> validate assumptions
-> promote / repair / discard

Speculation is allowed only when:
- write/resource scopes are disjoint;
- no irreversible production action occurs;
- assumptions are explicit;
- candidate is not treated as accepted;
- stale work can be cheaply repaired/discarded.

Prefer broad useful waves over artificial serialization.

## Direct executor fallback

Direct Codex execution is allowed only when:
1. the Native task already exists;
2. Native task identity is preserved;
3. canonical execution is proven blocked by infrastructure/control-plane failure;
4. exact read/write scope and acceptance are preserved;
5. no second DAG/task store is created;
6. output remains CANDIDATE until normal independent QA/reducer;
7. Native remains lifecycle authority.

Direct fallback executes existing Native work. It never invents work.

## Multi-coordinator race rule

Immediately before mutation/launch:
- reread Native state;
- reread current ownership state when that layer is still required;
- check exact scope/resource conflicts;
- launch;
- read back execution/liveness.

A chat is not an ownership boundary. Native task identity is.
