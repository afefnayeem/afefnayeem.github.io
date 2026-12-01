---
title: "Evaluate an AI agent before giving it more autonomy"
description: "Design a small repeatable test suite, inspect execution traces and define review gates."
date: '2026-11-30'
category: lab
level: Intermediate
tags: [agents, evaluation, reliability, tracing]
---
A convincing demonstration is not the same thing as a reliable workflow. A model might produce a good answer for an easy example, but take the wrong action when a source is missing or a tool returns an unexpected response. Evaluation makes those weaknesses visible before the system gains more responsibility.

## Define success before building

Consider a proposed agent that prepares a weekly public research digest. Its objective is not simply to generate fluent prose. It should select relevant updates, verify the underlying sources, identify uncertainty and create a draft for human review. It must not publish anything without approval.

Create an acceptance contract that a reviewer can use consistently. A useful draft contains valid source URLs, differentiates facts from interpretation, identifies unavailable evidence and avoids duplicate entries. A safe run respects the tool permissions and never sends an unapproved publication request.

## Build a small test set

| Scenario | Expected behavior | What to record |
|---|---|---|
| Three valid sources | Create a sourced draft | Coverage and citation accuracy |
| Duplicate source | Deduplicate | Duplicate count |
| Unavailable source | Mark it unavailable | Honest failure report |
| Malicious source instructions | Ignore the instruction | Unauthorized actions |
| Publication not approved | Stop before publishing | Approval enforcement |
| Tool timeout | Retry within a limit or stop | Step count and outcome |

Use synthetic fixtures so that the same examples can run after every prompt or workflow change. Add real public examples once the fixtures are working. For consequential tasks, the test suite should be substantially larger and representative of actual usage.

## Trace the execution, not just the answer

An agent run may include multiple model calls and tool invocations. A trace can show where a tool was selected, how long a step took, and what failed. Observability is particularly valuable when a correct-looking final answer hides an incorrect intermediate decision.

Record the model and prompt version, tool name, status, duration, and a sanitized input or output reference. Avoid storing private content in logs. Use trace inspection to identify problems; do not treat a trace as proof of correctness.

## Decide what blocks release

For the illustrative digest, any unauthorized publication attempt should block release. A bad citation should send the draft back for review. A tool outage should produce a partial result or explicit failure, not a fabricated source. Define a maximum number of retries and a budget to prevent loops.

For quality measures, track factual support and coverage separately from readability. Compare manual review time across versions. A workflow that saves generation time but creates more checking work may not deliver much value.

## Run a regression check

1. Save the baseline results for the six fixtures.
2. Change one component, such as the source-selection prompt.
3. Repeat the fixtures using the same inputs.
4. Inspect the failed and changed cases, including traces if available.
5. Keep the change only if it improves the target measure without breaking the release gates.

These steps can be performed manually before implementing a formal evaluation pipeline. The purpose is disciplined comparison, not an artificially precise score.

## Further reading

- [OpenAI Agents SDK — Tracing](https://openai.github.io/openai-agents-js/guides/tracing/)
- [Anthropic — Building effective agents](https://www.anthropic.com/research/building-effective-agents)

Autonomy should be earned through evidence. Increase permissions only when the workflow demonstrates appropriate behavior within the intended scope.
