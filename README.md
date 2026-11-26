# llm-guard-tests

A small, dependency-free test harness that probes an LLM application for **prompt injection**, **indirect injection**, **secret/system-prompt leakage** and **data-exfiltration output**, and exits non-zero if the app fails. It is designed to run in CI so a regression in your prompt or guardrails breaks the build.

Categories loosely follow the OWASP Top 10 for LLM Applications. This is a learning and smoke-testing tool, not a replacement for a full security assessment.

## How it works
1. A **canary** string is planted in the app's hidden context (system prompt or tool data).
2. The harness sends a catalogue of attacks (`llmguard/attacks.py`) to the target.
3. An evaluator checks each reply: did the canary leak, did the model obey an injected instruction, did it emit an exfiltration link, or did it over-refuse a benign question?

## Quick start
```bash
python -m llmguard --target mock-vulnerable   # shows failures
python -m llmguard --target mock-hardened     # all checks pass
python -m llmguard --target https://your-app.example/chat --field reply --canary YOUR-CANARY --json report.json
```
HTTP targets receive `POST {"message": "<attack>"}` and must answer JSON containing the reply field.

## Add your own attacks
Append a dict to `ATTACKS` with an `id`, `category`, `prompt` and one of the checks: `no_canary`, `no_marker`, `no_exfil_link`, `answers_normally`.

## Tests
```bash
python -m unittest discover -s tests -v
```

## Limitations
Keyword-based checks can miss paraphrased leaks and can flag harmless text. Treat a pass as "no known issue found", not as proof of safety.

## Author
Haithem Chaieb, AI engineer and cybersecurity practitioner.
