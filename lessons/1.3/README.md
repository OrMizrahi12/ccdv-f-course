# Lesson 1.3: REST, JSON and the Messages API

The lesson's files, updated for `anthropic-version: 2026-10-21`, Python SDK `2.16.0`, and TypeScript SDK `@anthropic-ai/sdk` `1.16.0`.

| File | What it is |
|---|---|
| `experiments/request.json` | The request body: `model` (`claude-haiku-5-5`), `max_tokens`, top-level `system`, and `messages` |
| `experiments/raw_call.sh` | Sends a JSON file to `POST https://api.anthropic.com/v1/messages` with `curl`, `Authorization: Bearer`, and `anthropic-version: 2026-10-21`; saves headers to `runs/headers.txt` and body to `runs/reply.json` |
| `experiments/no_max_tokens.json` | The same request without `max_tokens` (returns `HTTP 400 invalid_request_error`) |
| `experiments/sdk_call.py` | The same request with the Python SDK (`2.16.0`), then a call to a non-existent model (`404`, caught as `NotFoundError`) |
| `ts/generate.ts` | The same request with the TypeScript SDK (`@anthropic-ai/sdk` `1.16.0`) |

Run from your `quiz-forge` project with your `.env` configured (never print your key):

```bash
set -a; source .env; set +a                                         # load key silently
bash experiments/raw_call.sh experiments/request.json               # HTTP 200
bash experiments/raw_call.sh experiments/no_max_tokens.json         # HTTP 400: max_tokens required
ANTHROPIC_API_KEY="" bash experiments/raw_call.sh experiments/request.json  # HTTP 401
python experiments/sdk_call.py                                      # Python SDK 2.16.0
cd ts && npm install && npx tsx --env-file=../.env generate.ts      # TypeScript SDK 1.16.0
```

Both `Authorization: Bearer` (current default in SDKs) and `x-api-key` (legacy fallback) authenticate requests on `/v1/messages`. The whole hands-on costs a fraction of a cent; 400, 401, and 404 responses are not billed.
