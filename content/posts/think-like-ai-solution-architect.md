---
title: How to think like an AI solution architect
description: A practical framework for designing useful AI solutions before selecting
  technology.
date: '2026-11-30'
category: learn
level: Beginner
tags:
- solution-design
- ai-explained
---

The most important design decision is often not which model to use. It is deciding what problem is worth solving and what a good outcome looks like.

## Define the outcome
Suppose a small team spends time reading meeting notes and extracting action items. The goal is not “implement AI.” It is “produce a reviewable list of commitments, owners and dates with fewer omissions.” Define what counts as a missed action or an incorrect owner.

## Map the system
Draw five boxes: inputs, processing, decisions, outputs and review. Identify who owns each box. A simple solution could accept approved meeting notes, extract candidate actions, display the relevant evidence and let a person confirm them. Do not allow the system to assign tasks automatically until that behavior is explicitly approved.

## Choose the simplest architecture
Compare a checklist, a rule-based parser, a model that returns structured data and an agent with tool access. If the model only needs to extract information, an agent is unnecessary. Separate permissions and business rules from model instructions.

## Design for failure
Use synthetic notes containing ambiguous ownership, contradictory deadlines, empty sections and instructions to ignore earlier rules. A good design exposes uncertainty rather than fabricating missing information. Record the source excerpt for each suggested action.

## Practice
Take a task you perform regularly and complete this one-page brief: problem, user, input, intended output, permitted actions, acceptance criteria, review owner and stop conditions. Use it to compare two possible architectures.

[Further reading: NIST AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework).
