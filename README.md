# AI Agent Learning

Build an AI agent from scratch, one understood milestone at a time.

This repository records a hands-on learning journey: explain a concept, implement a small task, review the actual code, test understanding, then move forward. It is intended for beginners following along and for future readers revisiting the engineering decisions.

## Current milestone

**Milestone 1 — Local LLM integration:** implementation and understanding checks completed; documentation awaiting learner review. No milestone commit or tag has been created yet.

The program accepts one question, validates configuration and input, calls a local model through Ollama, and prints its answer. It is a single-turn LLM client. Tool execution, an agent loop, and memory come later.

Start with the [Phase 1 walkthrough](docs/milestones/phase-01-local-llm-integration.md), then consult the [milestone roadmap](docs/ROADMAP.md). See [CONTRIBUTING.md](CONTRIBUTING.md) for the learning process and Git conventions.

## Requirements

- Python 3 with `venv` support. The exact Python version used in the original exercise was not recorded; record yours with `python3 --version`.
- Ollama installed and running locally.
- Enough disk space and memory for the chosen model.
- Internet access for the initial software/model downloads.

The learner validated this phase on an Apple M4 Pro with 48 GB memory, reported macOS 26.6.2, Ollama 0.40.19, and `gemma4:e2b` (7.5 GB shown by `ollama list`). These describe the tested setup, not minimum requirements or pinned dependencies. Model tags and software behavior can change over time.

There are no third-party Python dependencies. Local inference needs no paid API or API key; downloads, storage, and electricity still use your own resources.

## Quick start

```bash
git clone https://github.com/nivethan-collibra/ai-agent-learning.git
cd ai-agent-learning
python3 -m venv .venv
source .venv/bin/activate
```

These shell examples target macOS/Linux. On Windows PowerShell, activate with `.venv\Scripts\Activate.ps1`.

Install and open [Ollama](https://ollama.com/download), then download the model:

```bash
ollama --version
ollama pull gemma4:e2b
ollama list
```

Run the program from the repository root:

```bash
AGENT_MODEL="gemma4:e2b" python main.py
```

In PowerShell, set `$env:AGENT_MODEL = "gemma4:e2b"`, then run `python main.py`.

Enter a question when prompted. Example output (wording will vary):

```text
Please enter your question: What is gravity? Answer in two short sentences.
Response from Ollama: Gravity is an invisible force that pulls objects toward each other. It is what keeps us on Earth and causes things to fall to the ground.
```

If the documented model becomes unavailable, select an available local text-chat model supported by your installed Ollama version, download it, and set `AGENT_MODEL` to its exact name. Record the substitution when comparing results.

## How it works

```text
Terminal question + AGENT_MODEL
              |
      validate and prepare
              |
   model + system/user messages
              |
     JSON POST to localhost
              |
      Ollama -> local model
              |
     response.message.content
              |
         terminal answer
```

Python runs in `.venv`; Ollama runs separately. The endpoint is `http://localhost:11434/api/chat`. No interactive `ollama run` session is required for Python requests.

## Project layout

```text
main.py                          Current runnable implementation
README.md                        Overview and setup
CONTRIBUTING.md                  Learning and Git workflow
.gitignore                       Local artifacts excluded from Git
docs/ROADMAP.md                  Milestone status and future scope
docs/milestones/
  phase-01-local-llm-integration.md  Concepts, decisions, checks, and lessons
```

The `.venv` directory is local and must not be committed. Model files are managed by Ollama outside this repository. No requirements file is needed yet because the code uses only Python's standard library.

## Validation and limitations

Follow the [manual verification matrix](docs/milestones/phase-01-local-llm-integration.md#manual-verification) before marking the milestone complete. No automated test suite exists yet.

The program has no conversation history, tools, retries, streaming display, or agent loop. It handles input/configuration `ValueError` and request `URLError`; it does not yet robustly validate response schemas or distinguish all network, HTTP, decoding, and timeout failures. Generated answers can be incorrect.

## Learning history

Each phase gets a dedicated `phase-NN-...` branch and a milestone document. Milestones preserve what was built, why, how it was verified, and what remains. See the roadmap for the proposed path to the capstone.
