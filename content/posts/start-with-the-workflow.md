---
title: Stop starting with AI. Start with the workflow.
description: A simple way to identify what should be automated before choosing a tool.
date: '2026-11-30'
category: playbooks
level: Beginner
tags:
- automation
- workflow
---

A new AI tool can make almost any task sound easier. But if you cannot describe the task clearly, it is difficult to know whether the tool is helping. Start by understanding the work itself.

## Map the current process

Consider a fictional community club that receives event registrations. A volunteer reads each submission, checks for missing fields, copies the information into a spreadsheet and sends a confirmation. The process is repetitive, but it contains both predictable steps and judgment calls.

List the trigger, inputs, steps, expected output and exceptions. In this example the trigger is a form submission; the expected output is a valid registration and a confirmation. Missing information and duplicate entries are exceptions.

## Divide the work into three types

- **Rules:** Is the email address present? Has this submission already been processed? Use deterministic checks.
- **Interpretation:** Does a free-text request contain an accessibility question? AI might help classify it, with review for uncertain cases.
- **Accountability:** Who decides whether a registration should be rejected or a sensitive request shared? Keep a person responsible.

## Design a small first version

Connect the form to a spreadsheet, validate required fields and prepare a confirmation draft. Run it against synthetic registrations. Include missing fields, duplicates and unexpected text. Check that a retry cannot send two confirmations. Keep external sending behind approval during testing.

Measure how long the original process takes and how long the new one takes, including corrections. If the improvement is small or the failure consequences are high, reconsider the automation.

A workflow diagram should be understandable without mentioning a model. Once the workflow is clear, selecting a model or a no-code platform becomes a much more useful discussion.

## Further reading

[n8n workflow templates](https://n8n.io/workflows/) and [People + AI Guidebook](https://pair.withgoogle.com/guidebook/).
