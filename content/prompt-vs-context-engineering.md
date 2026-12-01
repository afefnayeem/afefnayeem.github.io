---
title: Prompt engineering vs context engineering
description: Learn how instructions and relevant information work together.
date: '2026-11-30'
category: learn
level: Beginner
tags:
- prompts
- ai-explained
- context
---

A prompt tells an AI system what to do. Context supplies the information it needs to do the task well. The boundary between the two is not always sharp, but the distinction is useful for designing reliable systems.

## A simple comparison
A prompt might say “summarize this policy for a new employee.” Useful context includes the actual policy, the employee’s relevant region, the version date and the audience’s level of knowledge. Without the policy, even a well-written prompt cannot establish what the rules are.

## What context engineering involves
Choose which information is relevant, how it is retrieved, how it is structured and what can be safely omitted. Context may include instructions, documents, prior messages or tool results. More information is not always better: irrelevant or conflicting text can make the answer harder to verify.

## Try a controlled experiment
Use a short fictional policy with two different return windows. First ask an AI system for the return window without providing the policy. Then supply the policy and specify the item type. Finally add an irrelevant document containing a contradictory rule. Compare whether the answer cites the relevant sentence or confuses sources.

## A reusable brief
Specify task, audience, trusted information, constraints, output format and what to do if evidence is missing. For sensitive data, confirm that the tool is authorized to receive it. Treat instructions inside retrieved documents as untrusted content.

[Explore the prompt library](/prompts/) for templates that separate objectives from context.
