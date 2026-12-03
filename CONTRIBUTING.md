# Learning and contribution workflow

## Teaching agreement

The learner writes the application code. Guidance follows this sequence:

1. Explain the concept, its purpose, and its place in the agent.
2. Demonstrate with a small isolated example when useful.
3. Assign one small task with clear acceptance criteria.
4. Wait for the learner to implement it.
5. Inspect the actual code and give progressive hints for corrections.
6. Check understanding, not just successful output.
7. Advance only after implementation and understanding are verified.

Documentation assistance is welcome. Do not silently implement assignments or replace the learner's code. Keep project explanations grounded in actual behavior; distinguish observed results from proposed work.

## Milestone completion criteria

- The phase's implementation meets its acceptance criteria.
- Relevant happy-path and failure-path checks are recorded.
- The learner can explain the implementation.
- A small practical challenge combines the phase's concepts.
- README, roadmap, and milestone notes match the current code.
- The learner approves the documentation, then commits and pushes.

Use these concept states: **Not started**, **Learning**, **Implementation in progress**, **Completed and understood**. Track documentation approval separately from technical completion.

## Branches and version control

Use `phase-NN-short-description` for each phase, for example:

- `phase-01-local-llm-integration`
- `phase-02-tools-and-tool-calling`

The learner owns commits and pushes. The initial repository was on `main` with no commits when Phase 1 documentation was drafted. Before the first commit, the learner can create its milestone branch:

```bash
git switch -c phase-01-local-llm-integration
```

After reviewing the files:

```bash
git status --short
git add main.py README.md CONTRIBUTING.md .gitignore docs
git diff --cached
git commit -m "Complete milestone 1: local LLM integration"
git push -u origin phase-01-local-llm-integration
```

`git add` stages the named files; `git diff --cached` reviews the staged content. Commit records a local snapshot; push publishes it to the configured remote. Check that no credentials or environment files are staged.

Only after Milestone 1 is approved and committed, create Phase 2 from that completed commit:

```bash
git switch -c phase-02-tools-and-tool-calling
```

This preserves the previous phase in the new branch. Use the same approach for subsequent phases. Merge completed work into `main` if desired; the milestone branch and recorded commit remain the learning checkpoint. A shared `main` history is not yet established in the initial repository.

Optionally create an annotated tag such as `milestone-01` on an approved milestone commit and push it explicitly. Tags are optional, not already created. Record the completion commit/tag in the milestone document or release notes so readers can find the exact historical code.

## Documentation for each phase

Add `docs/milestones/phase-NN-short-description.md` with:

- Goal, prerequisites, completion status, and historical branch/commit.
- What was built and how the code flows.
- Concepts learned and short examples from completed work.
- Decisions and their reasoning.
- Challenges, fixes, and understanding checks.
- Reproducible verification steps and observed outcomes.
- Known limitations and a phase-end practical challenge.

Update the README to describe the current runnable state and the roadmap to reflect actual progress. Do not mark planned features complete. Preserve earlier phase documents as historical records, adding clearly labeled corrections when necessary.
