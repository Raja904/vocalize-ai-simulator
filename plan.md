# Project Plan

## Context

This is a time-boxed assessment for an AI voice calling system that should increase registrations for the NIAT AI Bootcamp.

## Constraints

- Very limited time, roughly 2 hours
- Keep the solution simple and demo-friendly
- Avoid heavy setup or long integration work
- Do not depend on fragile tooling unless absolutely necessary
- The final output must be easy to explain in a Loom walkthrough

## Available Tools

- Codex for building and editing the prototype
- Antigravity for extra coding or testing support
- Mistral API key for optional LLM-related simulation

## Working Assumptions

- The submission can be a simulated prototype instead of a fully deployed voice system
- The key evaluation area is workflow clarity, lead handling logic, and conversion thinking
- A rule-based fallback is acceptable if LLM usage is not needed for the demo

## Build Scope

### In scope
- lead list with 5 dummy records
- conversation simulation
- intent classification
- next-action routing
- lead scoring
- result tracking
- CSV export if time permits

### Out of scope
- full telephony integration
- production authentication
- complex dashboards
- multi-service orchestration

## Suggested Order

1. finalize architecture and assumptions
2. build the single-file Python prototype
3. run and verify sample output
4. prepare the Loom walkthrough
5. keep the explanation focused on business value and funnel improvement

## Definition of Done

- the script runs successfully
- the output is readable and convincing
- the architecture and plan files explain the system clearly
- the submission can be presented confidently within the time limit

