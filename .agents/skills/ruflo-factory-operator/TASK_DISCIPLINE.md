# Task Creation and Reuse Discipline

Before creating work:

1. search current Native DAG;
2. semantic dedupe;
3. search accepted evidence;
4. inspect current source/capabilities;
5. classify the needed capability:
   - REUSE_GREEN
   - SMALL_GAP_REPAIR
   - MISSING

Prefer:
- repair of an existing task;
- verifier/reducer on an existing candidate;
- speculative candidate under an existing objective

over creating another task.

Create a new Native task only when a real missing unit of work remains.

Do not create tasks merely because useful future work can be imagined.

## Reuse before build

Before implementing orchestration infrastructure:
- search installed Ruflo/claude-flow primitives;
- search accepted runtime evidence;
- search Native task history;
- prove the semantic gap.

Implement only the smallest proven gap.
