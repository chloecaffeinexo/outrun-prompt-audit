# Raw evidence

The numbers in `../FINDINGS.md` and `../route_token_overhead.csv` come from the records here. These
are the actual API calls, reduced to the parts that carry proof: the request exactly as sent, the
HTTP status, the `usage` block exactly as returned, the model string, and Outrun's response id.

## Files

- `calls.jsonl` — 141 calls to `POST /v1/chat/completions`. One per route (the tiny-prompt test),
  plus the length-variation run on `glm-5.3-flash-uncensored` that shows the offset is fixed: an
  empty message reports 14,013 input tokens, `"Reply ready."` reports 14,026, and adding 200 words
  raises it by exactly 200.
- `messages_endpoint.jsonl` — 87 routes against `POST /v1/messages`, which returns `input_tokens`
  and `cache_read_input_tokens` separately. The cached field sizes the billed prefix directly,
  without arithmetic.
- `billing_readings.json` — account balance before and after, showing the usage is charged.

## How to check any of it

Every record is a call any customer can repeat:

```sh
curl https://api.outrun.to/v1/chat/completions \
  -H "Authorization: Bearer $YOUR_KEY" -H "Content-Type: application/json" \
  -d '{"model":"glm-5.3-flash-uncensored","messages":[{"role":"user","content":"Reply ready."}],"max_tokens":16}'
```

The response reports `prompt_tokens` of 14,026 for a three-token message. The `usage` blocks in
`calls.jsonl` are what that returns.

## What is withheld, and why

- Where a response reproduced the injected prompt, the answer text here is trimmed and the full
  recovered text lives in `../RECONSTRUCTION.md`.
- Where a route returned **another operator's** private system prompt, that text is withheld
  entirely, including a location one of them named. That belongs to a third party who is not part
  of this finding.
- Account and request identifiers tied to the tester's key are removed. Outrun's own response id is
  kept, since it is what the provider returned and identifies nothing personal.

The token arithmetic is the proof. The recovered prompt is published separately; the rest of the
prose is model testimony, and is treated as such.
