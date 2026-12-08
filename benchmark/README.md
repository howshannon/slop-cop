# Benchmark

`cases.yml` is a behavioral contract, not an AI detector dataset. For each
change to a rule, run the cases through the skill in audit/grade mode and record
whether the required findings, preservation constraints, verdict, and score
range are satisfied.

Schema version 2 adds contextual rhetoric cases. Every prose case declares a
`scope` of `sentence`, `paragraph`, or `document`. Positive rhetorical cases use
`category: rhetorical-context`, list one or more stable `expected_rules`, and
include an `acceptable_rewrite`. Negative controls use
`category: rhetorical-negative-control`, declare their `control_type`, set
`negative_control: true`, and list rule IDs under `must_not_find`.

The validator requires positive coverage for all nine contextual rule IDs and
negative controls for legitimate metaphor, aphorism, humor, literary devices,
conditional statements, and meaningful contrasts. It also pins the five
requested original rewrites. These checks validate the fixture contract, not
the quality of a model's judgment.

When evaluating a case, inspect sentence meaning, paragraph function, and
document-level repetition. A lexical or syntactic match may identify a
candidate but cannot satisfy `expected_rules` without a contextual explanation.
Preservation constraints apply to both diagnosis and remediation.

The repository validator checks fixture structure. Model-runtime evaluations
remain manual unless your agent platform exposes a deterministic test runner.
Do not present fixture validation as an end-to-end skill result.
