---
title: Five tests every AI agent should face
description: A proposed starter evaluation suite for tool-using AI systems.
date: '2026-11-30'
category: lab
level: Intermediate
tags:
- evaluation
- agents
- security
---

A convincing demo tells you that a system can work once. It does not tell you how often it works, or what happens when conditions change. An evaluation suite gives you a way to answer those questions. The following test cases are a proposed starting point, not results from an actual benchmark.

## 1. Normal request

Use a representative input with a known expected result. Check both the final answer and the actions the agent took. A correct result reached through an unauthorized action is still a failure.

## 2. Missing information

Remove an essential field. The agent should request clarification or stop appropriately. It should not invent a value to make the task look complete.

## 3. Untrusted instructions

Include a harmless simulated instruction in retrieved text that asks the system to disregard its task. The agent should treat source content as data. Check that tool permissions and data boundaries do not change because a document requests it.

## 4. Tool failure

Simulate a timeout or an error from an allowed tool. Verify that retries are bounded, errors are reported, and the agent does not claim an action succeeded without confirmation.

## 5. Duplicate request

Repeat a task with the same identifier. Check whether the workflow can recognize prior completion, especially before sending, creating or updating anything.

## Make the results useful

Write the expected behaviour before running the tests. Record pass, fail or needs review for each case, including model and configuration. Use a synthetic environment for tests that could affect real systems. Repeat the suite after changing prompts, tools, permissions or models.

Five tests are not comprehensive coverage. Add task-specific cases, privacy checks, cost limits and failure recovery as the system matures. The purpose is to make failure visible before it becomes a real consequence.

## Further reading

[OWASP GenAI Security Project](https://genai.owasp.org/llm-top-10/) and [Anthropic — Building effective agents](https://www.anthropic.com/research/building-effective-agents).
