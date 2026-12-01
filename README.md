# System One Model Demo

A demo of a **decision model** used through the System One API (`/v1/systemone`).

Instead of asking a model to write text, we give it some text (the `state`) and a few typed questions with explicit rules. It answers with probabilities and scores that our code can use directly. The demo applies this to incident reports and proposes how to route them.

Docs and request format:
- LM Studio: https://lmstudio.ai/docs/developer/jev-compat/systemone
- llama.cpp server: https://github.com/ggml-org/llama.cpp/blob/master/tools/server/README.md#post-v1systemone-typesafe-compatible-system-one-api

## The decision model

| | |
|---|---|
| Model | Bespoke Nimble 9B v3 (`bespoke-nimble-9b-v3` in LM Studio) |
| Source | `ggml-org/Bespoke-Nimble-9B-v3-GGUF` |
| Size | 9 billion parameters, `Q4_K_M` quantization, a 5.9 GB file |

Nimble is a decision model, not a chat model. It is meant for `/v1/systemone`, not `/v1/chat/completions`. It doesn't write text. It scores the answers to each question, which is why `output_tokens` is always 0 and each request takes about 1.5 seconds.

The three question types it answers are `choice`, `noul` and `score` (see below).

## What it does

The program sends five short incident reports to a local model. For each report, it asks three questions in one request and gets back typed answers with probabilities. At the end it prints a summary table.

| Question | Type | Answer |
|---|---|---|
| `owner`: which team should investigate first? | `choice` | One of `application`, `platform`, `security`, with a probability for each |
| `notify_now`: should we notify the on-call engineer? | `noul` | A probability from 0 to 1 that the answer is "yes" |
| `severity`: how bad is the current impact? | `score` | A score from 0 to 3 |

## How each type is used

Each question has a `type`, `instructions` (the rule), and `criteria` (what the answers mean).

**`choice`**: pick one option. `criteria` is a dictionary of option name to description.

```python
"owner": {
    "type": "choice",
    "instructions": "Which team should investigate first, based on the evidence?",
    "criteria": {
        "application": "Application logic, code defects, or API behavior",
        "platform": "Database capacity, infrastructure, networking, or shared runtime resources",
        "security": "Suspected attacks, unauthorized access, or data exposure",
    },
}
```

Returns `choice` (the winner), `probabilities` for every option, and `confidence`.

**`noul`**: a yes/no condition. `criteria` has a `false` and a `true` description.

```python
"notify_now": {
    "type": "noul",
    "instructions": "Does this report justify notifying the on-call engineer now? ...",
    "criteria": {
        "false": "No immediate notification is warranted",
        "true": "Immediate on-call attention is warranted",
    },
}
```

Returns `noul`: the probability that the condition is true.

**`score`**: a rating on a scale. `criteria` is a list, and each item's position is its score (0, 1, 2, 3).

```python
"severity": {
    "type": "score",
    "instructions": "Rate the current impact, not historical impact.",
    "criteria": [
        "No current production impact",
        "Minor degradation with a practical workaround",
        "Significant production impact affecting some customers",
        "Critical production impact blocking a core customer workflow",
    ],
}
```

Returns `score` (a number from 0 to 3), a `legend`, `probabilities` per level, and `confidence`.

All three go in one `questions` dictionary, so a single request answers all of them.

## The reports

The first three reports all mention failing checkout and exhausted database connections, but they mean different things. The last two cover a self-healing alert and a security incident.

| Report | What happened | Expected result |
|---|---|---|
| `production_outage` | Customers can't buy, still ongoing | Notify: high. Severity: about 3 |
| `staging_only` | Same failure, only in a load test | Notify: low. Severity: about 0 |
| `resolved_outage` | Production failure, already fixed | Notify: low. Severity: about 0 |
| `production_self_healing` | Alarming spike after a failover, recovered on its own | Notify: low. Severity: about 0 |
| `security_incident` | Stolen admin key downloading customer data | Owner: security. Notify: high. Severity: about 2 |

The model reads the meaning and our rules, not just the keywords. Our application can then use the numbers to propose a routing decision.

The program only prints the results. It doesn't notify anyone.

## Project layout

Each file has one job.

| File | Responsibility |
|---|---|
| `main.py` | Entry point, calls `run()` |
| `sys_one/config.py` | Loads `.env`; holds the URL, model and timeout |
| `sys_one/reports.py` | The incident reports |
| `sys_one/questions.py` | The `choice`, `noul` and `score` questions |
| `sys_one/analysis.py` | `Analysis` dataclass with token and speed calculations |
| `sys_one/client.py` | Makes the HTTP request and times it |
| `sys_one/printer.py` | Prints results, `[performance]` lines and the summary table |
| `sys_one/demo.py` | Loops over the reports and ties the pieces together |

## Run it

1. Start LM Studio's server on port 1234 and load the Nimble model.
2. Put the model identifier in `.env`:
   ```
   LMSTUDIO_MODEL=bespoke-nimble-9b-v3
   ```
3. Run:
   ```
   uv run python main.py
   ```
