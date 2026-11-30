---
title: Context engineering in plain English
description: Understand what an AI system needs to know at the right moment.
date: '2026-11-30'
category: learn
level: Intermediate
tags:
- context
- retrieval
- prompting
---

An AI model does not automatically know which document is current, what a user has already tried or which tool is permitted. The information it receives at the moment of a task influences what it can produce. Context engineering is the practice of designing that information and how it is supplied.

## More than a long prompt

A prompt might tell an assistant to answer questions about a handbook. Context engineering asks which handbook version should be supplied, how relevant passages are selected, what prior conversation matters and how the system handles conflicting information.

More context is not automatically better. Irrelevant text can distract from the task, increase processing cost and make important constraints harder to find. The aim is to supply useful, relevant and appropriately trusted information.

## A practical example

Imagine a fictional public library assistant. A visitor asks when a branch closes on a holiday. The system needs the correct branch, date, current official schedule and any holiday exceptions. It does not need a complete archive of library newsletters.

A workflow might search the current schedule, select the relevant passage, attach its source date and ask the model for an answer. If the schedule is missing, it should return uncertainty rather than make up a closing time.

## Design a context checklist

For each task, identify what is necessary, where it comes from, how current it must be and what should never be included. Establish precedence for conflicting sources. Treat retrieved content as untrusted data, rather than instructions capable of overriding the system's rules.

Finally, evaluate the complete system. A fluent model cannot repair a retrieval step that consistently supplies the wrong information. Test with old documents, missing documents and questions whose answers depend on subtle differences.

## Further reading

[Anthropic engineering](https://www.anthropic.com/engineering) and [OpenAI Cookbook](https://cookbook.openai.com/).
