---
title: What is an AI agent, really?
description: A practical distinction between chatbots, workflows and agents.
date: '2026-11-30'
category: learn
level: Beginner
tags:
- agents
- AI fundamentals
---

An AI assistant can answer a question. An AI agent can be designed to pursue a goal by choosing actions, using tools and checking the results. That distinction matters because a system that can act has a different risk profile from a system that only produces text. The exact meaning of “agent” varies between products, so look at behaviour rather than the label.

## Three ways to solve a task

Imagine you want a weekly digest of public technology articles. A chatbot can summarize links you paste into a conversation. A predefined workflow can collect articles from an RSS feed every Monday, summarize each one and produce a digest. An agent could decide which sources to inspect, search for missing context and adjust its approach when a source is unavailable. The latter adds flexibility, but also makes its behaviour less predictable.

## Start with the smallest useful system

Before building an agent, ask whether a fixed workflow can solve the problem. If the steps are known, deterministic automation may be easier to test. An agent becomes more interesting when the route to the result depends on the information it finds along the way.

Give the system a clear goal, a restricted set of tools, a time or step budget, and a definition of completion. If it can publish, send a message or modify information, require approval for those actions until you have a good reason to change that boundary.

## Try this design exercise

Write down a task you do every week. Separate the steps that always happen from those that require judgment. Automate the predictable steps first. Then consider where AI might help with interpretation or decision support. You may discover that a full agent is unnecessary.

The goal is not maximum autonomy. It is a useful result with an appropriate level of control.

## Further reading

[Anthropic — Building effective agents](https://www.anthropic.com/research/building-effective-agents).
