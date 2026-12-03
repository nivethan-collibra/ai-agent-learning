# Learning milestones

Phase 1's implementation and understanding checks are complete. Its documentation is awaiting learner approval, commit, and push. Future scope is provisional and may be adjusted as learning progresses.

| Phase | Milestone | Concept status | Completion target |
| --- | --- | --- | --- |
| 01 | Local LLM integration | Completed and understood | Validate input/configuration, call Ollama, parse an answer, handle an unavailable service |
| 02 | Tools and model tool calling | Not started | Implement and validate a tool, interpret a model tool request, return its result |
| 03 | Agent execution loop | Not started | Repeat model/tool steps with explicit termination and execution limits |
| 04 | Conversation and persistent memory | Not started | Manage history, persistence, and context limits |
| 05 | Retrieval-augmented generation (RAG) | Not started | Ingest, retrieve, and ground answers in relevant documents |
| 06 | Planning and multi-step execution | Not started | Execute and revise a bounded multi-step plan |
| 07 | Reliability, safety, and evaluation | Not started | Test behavior, handle failures, restrict actions, and measure quality |
| 08 | Framework tradeoffs and deployment | Not started | Compare a framework with the implementation and run a reproducible local deployment |
| 09 | Capstone | Not started | Independently design, build, explain, evaluate, and document a complete agent |

## Milestone 1 concept checklist

| Concept | Status |
| --- | --- |
| LLM request fundamentals and input validation | Completed and understood |
| Environment variables and missing versus empty values | Completed and understood |
| Function composition and dictionary unpacking | Completed and understood |
| Python virtual environments | Completed and understood |
| Local runner, model files, memory, and CPU/GPU responsibilities | Completed and understood |
| System/user messages and Ollama payload format | Completed and understood |
| HTTP POST, JSON serialization, and response parsing | Completed and understood |
| Non-streaming responses and context-manager cleanup | Completed and understood |
| Connection-error handling and phase challenge | Completed and understood |

## Current checkpoint

- Phase 1 walkthrough: [Local LLM integration](milestones/phase-01-local-llm-integration.md).
- Documentation review and Git publication: pending learner action.
- Phase 2 branch: not created.
- Phase 2's first exercise was assigned before the documentation checkpoint: create an independently testable addition tool. It has not been reviewed or counted as implemented. Resume only after Milestone 1 approval.

## Constraints that persist

The learner writes implementation code and owns commits/pushes. Work advances one small reviewed assignment at a time. Keep the project free of paid APIs and subscriptions; local deployment is the default. Each phase ends with a practical challenge and a durable milestone record. Safety and error handling can be introduced earlier when needed, even though a later phase treats them systematically.
