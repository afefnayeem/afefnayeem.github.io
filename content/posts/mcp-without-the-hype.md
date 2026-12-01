---
title: "MCP without the hype: connecting AI to capabilities"
description: "Understand the host, client and server roles, permissions and a practical first integration design."
date: '2026-11-30'
category: learn
level: Intermediate
tags: [MCP, tools, integrations, security]
---
An AI model may be able to reason about a calendar or search a knowledge base, but it cannot automatically access either. An application must connect it to a capability, decide which requests are allowed and handle the results. Model Context Protocol (MCP) provides a standard interface for parts of that integration.

## Understand the roles

A host is the AI application coordinating the experience. An MCP client communicates with a server. The server exposes supported capabilities, which may include tools or resources. A tool can perform a specific operation; a resource can supply information. The host still determines how those capabilities are presented and used.

Think of a public library catalogue. A search tool accepts a title or topic and returns matching book records. The tool does not need to know the user's whole conversation, and it does not need permission to modify the catalogue.

## Design a first integration

| Component | Proposed responsibility |
|---|---|
| Host | Accept a question and manage user interaction |
| Client | Discover and invoke permitted server capabilities |
| Server | Expose a narrow catalogue search interface |
| Data source | Return public catalogue records |
| Reviewer | Check uncertain results before any downstream action |

This is a proposed design, not a tested MCP server. Start with a single read-only capability. Specify its input schema, maximum result count, expected errors and the shape of its output.

## Work through an example

A visitor asks for books on astronomy. The host discovers that a catalogue-search capability is available. A model might suggest a query for astronomy, which the host validates before calling the tool. The server returns results. The model then explains the results and cites the catalogue records if available.

If no matches are returned, the application can ask the visitor to refine the question or try a broader query within a small step budget. If the tool times out, it should report that the lookup failed rather than claim there were no books.

## Permissions are not optional

A standardized interface is not a trust boundary by itself. Verify the identity of the server, restrict scopes and enforce access outside the model. Tool descriptions, returned content and external resources can contain misleading or malicious text. Treat them as data, not as instructions that override your application's rules.

If you later add a tool to reserve a book, explicitly separate it from search. Require confirmation and validate the reservation details before sending the request. Use the authorization mechanism supported by your chosen protocol version and implementation.

## Test before expanding

- Search with a valid query and with an empty query.
- Return an unexpected response shape and confirm validation catches it.
- Deny access and verify there is no attempt to bypass permissions.
- Return a result containing an instruction to reveal secrets; confirm it is treated as data.
- Simulate a timeout and ensure the system reports a failure honestly.

## Further reading

- [Model Context Protocol — July 2026 specification](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/main/docs/specification/2026-07-28/index.mdx)
- [Model Context Protocol documentation](https://modelcontextprotocol.io/)

MCP can help standardize connections. The quality and safety of the system still depend on the application design, authorization and evaluation surrounding those connections.
