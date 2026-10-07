# Model Routing

Always read live policy/profile before dispatch.

Current Ruflo policy intent:

Routine/mechanical/simple bounded work:
- gpt-5.6-luna
- low reasoning.

Problem solving:
- repair;
- blocker resolution;
- repeated failure;
- replanning;
- architecture/control-plane;
- high risk;
- high uncertainty/ambiguity

uses:
- gpt-5.6-terra
- medium reasoning.

Do not automatically route to Sol unless live policy changes.
Astra remains forbidden unless live policy changes.

After repeated materially identical failure, stop blind retry. Classify the failure and escalate according to current policy before another attempt.

The skill describes routing intent; factory-policy.json and project profile remain executable authority.
