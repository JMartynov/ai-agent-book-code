# In practice

The examples here are small, so that one idea fits on a page. The **Support Agent Framework** is an open-source project that uses the same
ideas with a helpdesk. This page says where.

| Repository | What it is |
| --- | --- |
| [support-agent-core](https://github.com/JMartynov/support-agent-core) | The core: rules, states, memory, and a server with tools for Claude |
| [saf-adapter-hs](https://github.com/JMartynov/saf-adapter-hs) | Connector to HubSpot |
| [adapter-osticket](https://github.com/JMartynov/adapter-osticket) | Connector to osTicket |
| [osticket-ai-bridge](https://github.com/JMartynov/osticket-ai-bridge) | Plugin inside of osTicket, in PHP |

The project was tested with made-up data, and not with real customers. Its code is larger than the examples and differs in details: read
the example first, then the file.

## Which idea is where

| Chapter | Idea | In the project |
| --- | --- | --- |
| 1 | Decide what it must never do | The interface for helpdesks has no method that deletes something: [`protocol.py`](https://github.com/JMartynov/support-agent-core/blob/main/packages/adapter-sdk/src/saf_adapter_sdk/protocol.py). Code decides which ticket goes to a person: [`engine.py`](https://github.com/JMartynov/support-agent-core/blob/main/packages/core/src/saf_core/policy/engine.py) |
| 2 | Write the decision down, and guard it | Decision records with their reason: [`docs/adr`](https://github.com/JMartynov/support-agent-core/blob/main/docs/adr/README.md). The test [`test_architecture.py`](https://github.com/JMartynov/support-agent-core/blob/main/tests/test_architecture.py) guards one of them: the core knows no helpdesk |
| 3 | Ask first what could stop the project | Experiments with a real osTicket, each with "changes the design if": [`osticket-workflows.md`](https://github.com/JMartynov/adapter-osticket/blob/main/docs/osticket-workflows.md). They came before the connector was built |
| 4 | Ask what a helpdesk can do, not which one it is | Flags for each ability: [`capabilities.py`](https://github.com/JMartynov/support-agent-core/blob/main/packages/adapter-sdk/src/saf_adapter_sdk/capabilities.py). Connectors are found by name, and the core imports none: [`registry.py`](https://github.com/JMartynov/support-agent-core/blob/main/packages/adapter-sdk/src/saf_adapter_sdk/registry.py) |
| 5 | A contract that a program can check | The checks for every connector: [`conformance.py`](https://github.com/JMartynov/support-agent-core/blob/main/packages/adapter-sdk/src/saf_adapter_sdk/conformance.py). The osTicket connector runs them for four versions: [`test_conformance.py`](https://github.com/JMartynov/adapter-osticket/blob/main/tests/emulator/test_conformance.py). Each check is itself tested with a wrong connector: [`test_every_check_can_fail.py`](https://github.com/JMartynov/support-agent-core/blob/main/packages/adapter-sdk/tests/test_every_check_can_fail.py) |
| 6 | The customer and the rights never come from the model | Identity comes only from the local configuration: [`auth.py`](https://github.com/JMartynov/support-agent-core/blob/main/packages/mcp-server/src/saf_mcp_server/auth.py). Few tools, with clear refusals: [`test_grouped_tools.py`](https://github.com/JMartynov/support-agent-core/blob/main/packages/mcp-server/tests/test_grouped_tools.py) |
| 7 | Named states, and an end for every run | [`states.py`](https://github.com/JMartynov/support-agent-core/blob/main/packages/core/src/saf_core/fsm/states.py) and [`runner.py`](https://github.com/JMartynov/support-agent-core/blob/main/packages/core/src/saf_core/fsm/runner.py) |
| 8 | Mask, then cut, then mark | Masking: [`pii_strip.py`](https://github.com/JMartynov/support-agent-core/blob/main/packages/core/src/saf_core/guardrails/pii_strip.py). Borders around foreign text: [`prompt_boundary.py`](https://github.com/JMartynov/support-agent-core/blob/main/packages/core/src/saf_core/guardrails/prompt_boundary.py). The order for articles and tools: [`evidence.py`](https://github.com/JMartynov/support-agent-core/blob/main/packages/core/src/saf_core/fsm/evidence.py) |
| 9 | No value without a source; code counts, not the model | [`grounding.py`](https://github.com/JMartynov/support-agent-core/blob/main/packages/core/src/saf_core/guardrails/grounding.py) and [`sla_math.py`](https://github.com/JMartynov/support-agent-core/blob/main/packages/core/src/saf_core/guardrails/sla_math.py) |
| 10 | Policy is code | [`engine.py`](https://github.com/JMartynov/support-agent-core/blob/main/packages/core/src/saf_core/policy/engine.py) decides; [`topics.py`](https://github.com/JMartynov/support-agent-core/blob/main/packages/core/src/saf_core/policy/topics.py) finds topics without asking the model |
| 11 | Filter inside the search | Full-text search in SQLite, with the filter before the ranking: [`engine.py`](https://github.com/JMartynov/support-agent-core/blob/main/packages/core/src/saf_core/knowledge/engine.py). Labels of a web form are left out: [`web_form.py`](https://github.com/JMartynov/support-agent-core/blob/main/packages/core/src/saf_core/guardrails/web_form.py) |
| 12 | A timeout is not an error | [`ledger.py`](https://github.com/JMartynov/support-agent-core/blob/main/packages/core/src/saf_core/reliability/ledger.py) writes the intention down, [`reconciler.py`](https://github.com/JMartynov/support-agent-core/blob/main/packages/core/src/saf_core/reliability/reconciler.py) only searches. The osTicket client sends a write exactly once: [`client.py`](https://github.com/JMartynov/adapter-osticket/blob/main/src/saf_adapter_osticket/client.py). The plugin puts the mark into the note: [`correlation.php`](https://github.com/JMartynov/osticket-ai-bridge/blob/main/include/plugins/ai-bridge/lib/correlation.php) |
| 13 | Is the ticket still the same? Is this our own note? | [`echo_filter.py`](https://github.com/JMartynov/support-agent-core/blob/main/packages/core/src/saf_core/gateway/echo_filter.py). HubSpot changes a ticket by itself after a note: [`settle.py`](https://github.com/JMartynov/saf-adapter-hs/blob/main/src/saf_adapter_hs/settle.py) waits for that |
| 14 | Set aside, slow down, switch off | Tickets that fail again and again: [`dlq.py`](https://github.com/JMartynov/support-agent-core/blob/main/packages/core/src/saf_core/gateway/dlq.py). Stop asking a service that is down: [`circuit_breaker.py`](https://github.com/JMartynov/support-agent-core/blob/main/packages/core/src/saf_core/gateway/circuit_breaker.py). The switch, where an unreadable file means "off": [`kill_switch.py`](https://github.com/JMartynov/support-agent-core/blob/main/packages/core/src/saf_core/llm_router/kill_switch.py) |
| 15 | Who said it, until when, and where is it stored? | Level of trust: [`trust.py`](https://github.com/JMartynov/support-agent-core/blob/main/packages/core/src/saf_core/memory/trust.py). Erasure of what is stored about one person: [`retention.py`](https://github.com/JMartynov/support-agent-core/blob/main/packages/core/src/saf_core/memory/retention.py) |
| Interlude | One place that wires the parts | [`runner.py`](https://github.com/JMartynov/support-agent-core/blob/main/packages/core/src/saf_core/fsm/runner.py) walks through all states for one ticket |
| 16 | A test for each kind of failure | The old and the new rule on random texts: [`test_issue58_same_results.py`](https://github.com/JMartynov/support-agent-core/blob/main/packages/core/tests/test_issue58_same_results.py). Hostile texts: [`test_issue58_growth.py`](https://github.com/JMartynov/support-agent-core/blob/main/packages/core/tests/test_issue58_growth.py) |
| 17 | Ask the real product | One version of osTicket each week in Docker: [`real-osticket.yml`](https://github.com/JMartynov/adapter-osticket/blob/main/.github/workflows/real-osticket.yml). What osTicket does with a note, measured: [`correlation-id-note.md`](https://github.com/JMartynov/osticket-ai-bridge/blob/main/docs/correlation-id-note.md). Delete only what is proved to be ours: [`ownership.py`](https://github.com/JMartynov/saf-adapter-hs/blob/main/tests/smoke/ownership.py) |
| 18 | Measure the judge, too | Agreement alone is misleading: [`calibration.py`](https://github.com/JMartynov/support-agent-core/blob/main/packages/evals/src/saf_evals/calibration.py). The order of the steps: [`trajectory_evals.py`](https://github.com/JMartynov/support-agent-core/blob/main/packages/evals/src/saf_evals/trajectory_evals.py) |
| 19 | Who changed the tests? | Tests that a change deletes or shortens need a reason: [`old_tests.py`](https://github.com/JMartynov/support-agent-core/blob/main/packages/testkit/src/saf_testkit/check/old_tests.py) |
| 20 | Compare the behaviour of two versions | The same comparison as in chapter 16 after a rewriting: [`test_issue58_same_results.py`](https://github.com/JMartynov/support-agent-core/blob/main/packages/core/tests/test_issue58_same_results.py) |
| 21 | Save a real run and use it again | Saved runs are judged again without a model: [`regrade_claude_e2e.py`](https://github.com/JMartynov/saf-adapter-hs/blob/main/scripts/regrade_claude_e2e.py), with real runs as tests: [`test_regraded_real_runs.py`](https://github.com/JMartynov/saf-adapter-hs/blob/main/tests/claude/test_regraded_real_runs.py) |
| 22 | A green build must say what it checked | A skipped test fails, unless a file names the reason: [`allowed_skips.py`](https://github.com/JMartynov/support-agent-core/blob/main/packages/testkit/src/saf_testkit/allowed_skips.py). The pipeline is tested, too: [`test_ci_workflows.py`](https://github.com/JMartynov/saf-adapter-hs/blob/main/tests/unit/test_ci_workflows.py) |
| 23 | A good run does not erase a bad one | Several plays of one case are one result; a safety case must pass each time: [`repeats.py`](https://github.com/JMartynov/adapter-osticket/blob/main/acceptance/repeats.py) |
| 24 | A yes counts only for what it names | [`sender.py`](https://github.com/JMartynov/support-agent-core/blob/main/packages/core/src/saf_core/replies/sender.py) checks signature, text, conversation, recipient and time, and uses the approval once |
| 25 | Take the defence away, and see who notices | [`protections.py`](https://github.com/JMartynov/support-agent-core/blob/main/packages/testkit/src/saf_testkit/protections.py) does this with the protections in [`protections.toml`](https://github.com/JMartynov/support-agent-core/blob/main/tests/protections.toml). Each threat names its test: [`threats.md`](https://github.com/JMartynov/support-agent-core/blob/main/docs/threats.md) |
| 26 | Let the rule say that it is not sure | Doubtful passages are shown to a person one by one: [`doubts.py`](https://github.com/JMartynov/support-agent-core/blob/main/packages/core/src/saf_core/replies/doubts.py) |
| 27 | Stop before the money is spent | The highest possible price is reserved before each call: [`daily_limit.py`](https://github.com/JMartynov/support-agent-core/blob/main/packages/core/src/saf_core/llm_router/daily_limit.py) |
| 28 | A surprise in one system is a question to all | Characters that a helpdesk cannot keep are part of the interface: [`characters.py`](https://github.com/JMartynov/support-agent-core/blob/main/packages/adapter-sdk/src/saf_adapter_sdk/characters.py). Every connector answers: [`conformance_notes.py`](https://github.com/JMartynov/support-agent-core/blob/main/packages/adapter-sdk/src/saf_adapter_sdk/conformance_notes.py) |
| 29 | One name for everything that changes the behaviour | Which program, rules, prompt and model led to an answer: [`identity.py`](https://github.com/JMartynov/support-agent-core/blob/main/packages/core/src/saf_core/identity.py) |
| 30 | Sentences with an owner and a check | What nobody has tried yet, with a person for each point: [`not-proven-yet.md`](https://github.com/JMartynov/support-agent-core/blob/main/docs/not-proven-yet.md). The guide for emergencies has a test: [`test_runbook.py`](https://github.com/JMartynov/support-agent-core/blob/main/tests/test_runbook.py) |

The same practices from the view of the project, with excerpts of its code:
[best practices of the core](https://github.com/JMartynov/support-agent-core/blob/main/docs/best-practices.md),
[of the HubSpot connector](https://github.com/JMartynov/saf-adapter-hs/blob/main/docs/best-practices.md),
[of the osTicket connector](https://github.com/JMartynov/adapter-osticket/blob/main/docs/best-practices.md) and
[of the plugin](https://github.com/JMartynov/osticket-ai-bridge/blob/main/docs/best-practices.md).

## Three ideas side by side

| | The example | The project |
| --- | --- | --- |
| **Write once** | [`ch12/careful.py`](../chapters/12-timeouts/code/ch12/careful.py): a dictionary, a clock that moves by itself, one process | `ledger.py`: a table that is on the disk before the call, and a lease, so that two processes do not write at the same time |
| **An off switch** | [`ch14/switch.py`](../chapters/14-degradation/code/ch14/switch.py): two switches in a JSON file | `kill_switch.py`: a YAML file with a switch for each tenant (organisation). An environment variable can only switch off |
| **Approval** | [`ch24/bound.py`](../chapters/24-approval/code/ch24/bound.py): one class does both halves | `sender.py`: the server for the model never loads this file. Only the program of the person who approves does |

## Try the project

Without an account at a helpdesk, with made-up tickets: the template for
[HubSpot](https://github.com/JMartynov/support-agent-hubspot-template/blob/main/docs/quick-start.md) or for
[osTicket](https://github.com/JMartynov/support-agent-osticket-template/blob/main/docs/quick-start.md).
