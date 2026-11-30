---
title: 'From idea to solution: a practical AI design canvas'
description: A proposed design for turning a vague idea into a testable solution.
date: '2026-11-30'
category: lab
level: Intermediate
tags:
- solution design
- blueprint
---

“Build an AI assistant for my documents” sounds like a reasonable project. It is also too vague to evaluate. A useful solution starts with a narrow problem and a measurable outcome. This is an illustrative design, not a tested implementation.

## Problem and requirements

Suppose a fictional neighbourhood association has ten public policy documents and receives questions about meeting rules. The goal is to help volunteers find relevant passages without reading all ten documents every time. The assistant must cite the source, indicate uncertainty and avoid inventing rules.

## Proposed design

Use a document search or retrieval step to find relevant excerpts. Send those excerpts and the question to a language model. Require an answer with document title and passage reference. If the excerpts do not support an answer, return a message asking the volunteer to check with the association.

A hosted assistant with file retrieval could be enough for a small collection. A larger solution might use a dedicated retrieval system. Compare privacy controls, document update processes, source citations and cost before choosing a platform.

## Implementation and testing

Prepare a set of public or synthetic documents. Write ten known-answer questions, five ambiguous questions and five questions that cannot be answered from the documents. Establish the expected passages before evaluating the assistant.

Test the system with outdated documents, contradictory rules and instructions embedded inside a document. Treat retrieved text as data, not authority to change system behaviour. Restrict access to the intended collection and avoid personal information.

## Guardrails and success criteria

The assistant should never modify documents or make binding decisions. A human owns the final answer when the stakes matter. Measure citation accuracy, answer correctness, abstention on unsupported questions and review time. Only expand the scope if the narrow version performs acceptably.

The canvas is reusable: problem, inputs, output, constraints, design, tests, approval and measurable benefit. Start there before choosing tools.

## Further reading

[OpenAI Cookbook](https://cookbook.openai.com/) and [OWASP GenAI security risks](https://genai.owasp.org/llm-top-10/).
