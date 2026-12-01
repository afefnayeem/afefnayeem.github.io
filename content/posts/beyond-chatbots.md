---
title: 'Beyond chatbots: when AI becomes an agent'
description: Understand the difference between answering questions and pursuing a
  bounded objective.
date: '2026-11-30'
category: learn
level: Beginner
tags:
- agents
- ai-explained
---

A chatbot can draft a response to a question. An agentic system can use a goal to select a next step, consult an allowed tool, inspect the result and decide whether further work is needed. The distinction is about how the system behaves, not what its interface looks like.

## Start with a concrete example
Imagine a weekly digest of new articles about a topic. A chatbot summarizes the articles you paste into it. A fixed workflow retrieves an RSS feed every Monday and summarizes every item. A bounded agent might choose which permitted sources to inspect, notice that evidence is missing, and ask for clarification or return an incomplete draft.

These designs can coexist. A reliable system may use a fixed schedule and deterministic validation, with a model handling only the ambiguous research steps.

## Decide how much autonomy is useful
Before adding an agent, answer four questions: What is the goal? What information is allowed? What actions can be taken without approval? When must the system stop? In the digest example, fetching public sources is low impact; publishing an article on someone’s behalf requires a separate approval decision.

## Try it yourself
Write an objective for a small research task, list two allowed sources and require a draft containing citations and gaps. Compare the output to a hand-checked answer. Test a missing source and a misleading instruction embedded in a document. Do not grant additional permissions merely because a test fails.

## Takeaway
Agents are useful where the next step depends on information discovered along the way. If every step is already known, a simpler workflow may be more reliable and easier to maintain.

[Further reading: Building effective agents](https://www.anthropic.com/research/building-effective-agents).
