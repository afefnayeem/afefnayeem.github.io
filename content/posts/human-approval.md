---
title: Human approval is a feature, not a bottleneck
description: Design meaningful approval checkpoints for AI-powered work.
date: '2026-11-30'
category: insights
level: Intermediate
tags:
- guardrails
- human oversight
---

When an AI system can act outside a conversation, an error can travel farther than a mistaken answer. A draft can be corrected quietly. An email sent to the wrong person or an overwritten file may be harder to undo. Good approval design accounts for that difference.

## Approve at the boundary of consequence

A fictional publishing assistant can research topics, propose headlines and prepare article drafts without publishing anything. The consequential boundary is when a draft becomes public. A reviewer should see the exact text, references and proposed destination before approving it.

This is more useful than asking a person to approve every individual search. Excessive approvals encourage people to click without reading. Approval should concentrate attention where judgment changes the outcome.

## Make the decision understandable

Show the original goal, proposed action, affected information, key uncertainties and alternatives. Give the reviewer options to approve, reject or request changes. Do not hide important details in logs that only an engineer can interpret.

Record what was approved. If the system changes the proposal after approval, invalidate that approval and ask again. A timeout or unavailable reviewer should stop the consequential action rather than silently authorize it.

## Design for failure

Try a wrong recipient, a duplicate request, a malicious instruction in a source and an unavailable tool. The system should fail safely, not invent a workaround that exceeds its permissions. For actions with irreversible consequences, consider whether the action belongs in the automated system at all.

Human oversight does not guarantee safety. Reviewers need enough time, information and authority to make a meaningful decision. A well-designed workflow makes that responsibility clear.

## Further reading

[NIST AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework) and [People + AI Guidebook](https://pair.withgoogle.com/guidebook/).
