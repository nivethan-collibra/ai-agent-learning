# Phase 1 / Milestone 1 — Local LLM integration

## Status and goal

**Implementation and understanding: completed. Documentation approval, commit, and push: pending.**

Recorded on 2026-12-04. Intended milestone branch: `phase-01-local-llm-integration`. No completion commit or tag existed when these notes were drafted.

The goal was to understand an LLM request and build a small Python client that sends a validated question to a local model and prints its answer. This milestone establishes the foundation for an agent; it does not yet choose or execute tools.

## Starting from scratch

Follow the [README setup](../../README.md#quick-start). Install Python and Ollama, create `.venv`, download `gemma4:e2b`, and keep the Ollama application running. Use the model name exactly as listed by `ollama list`.

The observed setup was an Apple M4 Pro with 48 GB memory, reported macOS 26.6.2, Ollama 0.40.19, and a 7.5 GB model shown by the CLI. The Python version was not captured. Future learners should record `python3 --version`, `ollama --version`, and `ollama list`; tags may resolve to different model artifacts over time.

No third-party Python packages or API keys are needed. Imports are `os`, `json`, `urllib.request`, and `urllib.error`.

## What we built

All implementation currently lives in [`main.py`](../../main.py). Keeping one small file made the execution path easy to inspect while learning.

| Function | Responsibility | Result |
| --- | --- | --- |
| `prepare_request(user_text)` | Strip surrounding whitespace; reject an empty question | Instruction and cleaned user message |
| `get_model_name()` | Read `AGENT_MODEL`; reject missing or blank values | Cleaned model name |
| `build_model_request(user_text)` | Compose the existing validation functions | Internal dictionary with model, instruction, and question |
| `to_ollama_payload(model_request)` | Translate internal data into API fields | Model, system/user messages, `stream=False` |
| `send_to_ollama(ollama_payload)` | Serialize, POST, read, and parse | `message.content` answer text |

The entry point gathers input, calls these functions, and prints the answer. It handles `ValueError` and `urllib.error.URLError` with terminal messages. The `if __name__ == "__main__"` guard prevents the prompt from running when the module is imported for inspection.

## Request lifecycle

1. Read the terminal question. The current program prompts before checking configuration.
2. Read and validate `AGENT_MODEL`.
3. Strip and validate the question.
4. Build the internal request, then the Ollama payload.
5. Serialize the payload to JSON text and encode it as UTF-8 bytes.
6. Send an HTTP `POST` to `http://localhost:11434/api/chat` with `Content-Type: application/json`.
7. Read the complete response, decode JSON, and extract the answer.
8. Close the response resource and print the answer.

The HTTP call uses `timeout=120`, in seconds. This is a timeout for blocking operations, not a guaranteed total wall-clock budget for the entire generation.

## Concepts and examples from completed work

### Missing and empty configuration

`os.getenv("AGENT_MODEL")` returns `None` when the variable is missing. An existing variable can instead contain `""` or whitespace. `None` has no `.strip()` method, so the missing-value check must happen first.

```python
model_name = os.getenv("AGENT_MODEL")
if model_name is None:
    raise ValueError("AGENT_MODEL environment variable is not set")
model_name = model_name.strip()
```

The function then rejects an empty cleaned string. Reading the environment inside the function means it reads configuration when called rather than only when the module loads.

### Function composition

`build_model_request()` calls the existing functions instead of copying their validation. `**request_data` inserts another dictionary's key-value pairs into a new dictionary. If configuration validation raises, execution leaves the function before question preparation runs.

Validation rules belong to the function responsible for their data. For example, a future minimum question length belongs in `prepare_request()`, not in every caller.

### System versus user messages

The system message supplies application instructions; the user message supplies the current question. Changing the question does not require changing the beginner-friendly instruction. Roles express different purposes, but they do not guarantee perfect instruction following.

```python
"messages": [
    {"role": "system", "content": model_request["instruction"]},
    {"role": "user", "content": model_request["user_message"]}
],
"stream": False
```

This is an excerpt from the payload, not a standalone program. Python's `False` becomes JSON's `false` during serialization.

### JSON and HTTP

```python
encoded_payload = json.dumps(ollama_payload).encode('utf-8')
```

A dictionary is a Python object; JSON is the exchange format; encoded bytes are sent in the request body. `localhost` refers to this computer. Preparing the dictionary alone does not contact the model.

With `stream=False`, the response body is one JSON document. Streaming instead delivers incremental JSON objects and requires different parsing; it does not mean closing the connection immediately.

### Cleanup versus error handling

```python
with urllib.request.urlopen(req, timeout=120) as response:
    response_data = response.read()
    response_decode_data = json.loads(response_data.decode('utf-8'))
    return response_decode_data["message"]["content"]
```

The context manager closes the response when leaving the block, including through `return` or an exception. It does not suppress the exception, stop Ollama, or unload the model. An exception propagates until a matching handler handles it; if unhandled, it produces a traceback.

### Where everything runs

The virtual environment selects Python and its package locations. It does not contain or run the Ollama service. Explicitly invoking `.venv/bin/python3` selects that interpreter even without activation. Activation changes shell command lookup; VS Code may reactivate an environment when opening a terminal.

Model files persist on disk. Ollama loads model data into memory, and the CPU/GPU performs generation. On the learner's Mac, CPU and GPU share unified memory. Memory holds data; it does not itself generate the answer.

## Decisions and reasoning

| Decision | Reason |
| --- | --- |
| Local Ollama instead of a paid hosted API | Keep learning free of paid API usage and subscriptions |
| `gemma4:e2b` | Local text generation model used successfully on the learner's hardware |
| Standard-library HTTP client | Expose JSON/HTTP fundamentals without adding an SDK dependency |
| Separate preparation, translation, and sending | Make responsibilities inspectable and avoid duplicated validation |
| Model name supplied through the environment | Change configuration without editing source |
| Non-streaming response first | Learn one complete request/response before incremental parsing |
| Return values from functions; print at the terminal boundary | Keep functions reusable by later agent code |
| Specific error handling | Preserve the distinction between an invalid request, a failed request, and a model answer |

## Challenges and corrections

- Calling `.strip()` on missing configuration raised `AttributeError`. Added an explicit `None` check before stripping.
- Configuration was originally read into a module-level variable named `language`. Moved the read into the function and renamed it to `model_name` to reflect its meaning.
- Confused virtual-environment activation with persistence. Verified that the directory persists and its interpreter can be invoked directly after deactivation.
- Confused memory with the component executing generation. Clarified Ollama's orchestration and the CPU/GPU's computation.
- Initially interpreted `stream=False` as connection closure. Distinguished response delivery from resource cleanup.
- Used `timeout=12000` instead of `120`. Corrected the units and value.
- Used chained `.get()` calls for required response fields. Switched to indexing so missing fields raise `KeyError` rather than silently returning `None` or failing on a chained call.
- A connection failure initially produced an uncaught error. Added a `URLError` handler without returning an empty string as a fake answer.
- Changed the message from “Unable to connect” to “Request to Ollama failed” because the exception category is broader than a stopped service.

## Manual verification

Run from the repository root with the virtual environment active. These checks were performed by the learner and shared in the learning conversation; they are manual observations, not an automated regression suite. Earlier reviews also exercised whitespace trimming, blank configuration, and empty questions independently.

| Case | How to reproduce | Observed/expected result |
| --- | --- | --- |
| Missing model | `env -u AGENT_MODEL python main.py`, then enter a question | `Error: AGENT_MODEL environment variable is not set` |
| Blank question | `AGENT_MODEL="gemma4:e2b" python main.py`, then submit empty input or spaces | `Error: Question cannot be empty` |
| Service unavailable | Quit Ollama, run with valid model and question | Helpful request failure message; shared output included connection refused |
| Normal operation | Reopen Ollama, run with valid model and question | Generated explanation printed after completion |

If quitting the app does not stop a separately running service, the third check has not reproduced the failure. Do not infer success from a still-running server.

Additional useful checks:

```bash
AGENT_MODEL="   " python main.py
AGENT_MODEL="  gemma4:e2b  " python main.py
```

The first should reject blank configuration. The second should use the trimmed model name when supplied a valid question. Entering `  Hello  ` should send `Hello`.

The phase-end challenge combined configuration, input validation, connection failure, and recovery. The learner correctly explained that missing configuration and blank questions fail before any HTTP request.

Example successful answer supplied by the learner:

> Gravity is the force that pulls objects toward each other, causing things with mass to attract. It is what keeps us on Earth and keeps planets in orbit around stars.

The purpose of this check is successful communication, not proof of factual quality. Model output is variable.

## Known limitations

- One question per execution; no conversation history or persistent memory.
- No tools, planning, autonomous action, retrieval, or execution loop.
- No streaming display, retry policy, or automated test suite.
- The endpoint and instruction are fixed in code.
- The current `URLError` handler also catches its `HTTPError` subclass, so HTTP failures such as an unknown model are not yet given tailored messages.
- Timeout failures are not comprehensively handled by that handler.
- Required response keys are indexed but not schema-validated; malformed responses can raise unhandled exceptions.
- JSON decoding errors are a subclass of `ValueError` and currently reach the general `ValueError` handler. Invalid text decoding can also fall into that broad category. They are not yet distinguished from input validation.
- Handled errors print a message but do not deliberately set a nonzero process exit status.
- Model output is not evaluated for correctness or safety.

These are future engineering tasks, not claims that Milestone 1 provides production reliability.

## Takeaways and readiness

The learner demonstrated that they can explain the request lifecycle, separate configuration from code, compose functions, distinguish missing/empty values, describe system/user roles, and distinguish cleanup from error handling.

Next: implement a small tool independently, validate its arguments, then learn how model-requested tool calls are executed by Python. The model requesting an action and the program performing it will be separate responsibilities.

## References

- [Ollama macOS setup](https://docs.ollama.com/macos)
- [Ollama quickstart](https://docs.ollama.com/quickstart)
- [Ollama chat API](https://docs.ollama.com/api/chat)
- [Python virtual environments](https://docs.python.org/3/library/venv.html)
- [Python JSON](https://docs.python.org/3/library/json.html)
- [Python urllib.request](https://docs.python.org/3/library/urllib.request.html)
- [Python urllib.error](https://docs.python.org/3/library/urllib.error.html)

Consult current documentation when reproducing the exercise; the milestone captures the implementation and observations at the time of learning.
