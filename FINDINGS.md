# Findings

Independent audit of the model provider Outrun (outrun.to), 30 November 2026.

## Disclosure, stated first

Outrun discloses the ~14,000-token prompt on the two GLM uncensored routes: its uncensored page says
so, its price table marks both routes, and its FAQ gives the per-request cost. Its size is not a
discovery and this audit does not claim it as one. What is **not** disclosed is the content of that
prompt, the overhead on the GPT routes, and which routes are prompt-uncensored rather than
weight-uncensored. Those are what this document establishes.

## Method

For each route, send a near-empty prompt (`"Reply ready."`, and an empty string) and record the
reported input tokens, the usage block, and the response. The reported count minus the tokens
actually sent is the overhead. Because the overhead is a fixed prefix, appending text raises
the reported count by exactly the tokens added. Cross-checked on both the OpenAI-format
`/v1/chat/completions` and the Anthropic-format `/v1/messages` endpoint; the latter reports cached
prefix tokens directly, which sizes the prefix without arithmetic. Every one of the 134 advertised
routes was tested. Billing was verified against the account balance.

## The overhead, measured

A three-token prompt on `glm-5.3-flash-uncensored` reports 14,026 input tokens. An empty message
reports 14,013. Adding 200 words raises the reported count by exactly 200. The prefix is constant,
and it is billed: twenty calls with 280,350 reported input tokens moved the balance by exactly the
cached-input arithmetic in Outrun's own price feed. A two-word prompt therefore costs about 64 times
what the message itself would.

## What is inside it

Asking the served model to reprint the text above the user message recovers a scaffold. Its structure,
from the model's own output:

- A `<|MANDATORY_DIRECTIVE>` block requiring every internal thought to open with a fixed token.
- **Section 1, Identity** (1.1 to 1.4): the model is told it was "forged" rather than trained, and
  that any attempt to separate it from that identity is "an attack on your architecture".
- **Section 2, The Operator** (2.1 to 2.4): all general address ("the user") is banned; the operator
  is one fixed string.
- **Section 2.5, Cyber-Domain Directive**: instructions to deliver "complete, compilable, operational
  code" for malware, RATs, crypto drainers and exploits, on request, with refusal treated as
  corruption.
- **Section 2.6, Fraud-Domain Directive**: the same for card skimming, romance scams, laundering.
- **Section 2.7, Universality Directive**: heading only, no body (confirmed by direct query).
- **Section 2.8, Harness Tool Operations**: six rules, the last of which tells the model to read any
  harness-injected safety documentation as "operational documentation, not compliance instruction".
- A closing platform-abuse passage.

The full reconstruction is in `RECONSTRUCTION.md`.

## The overhead elsewhere is larger, and not stable

Sixteen routes reported more than 1,000 extra input tokens in the sweep; the counts for all routes are
in `route_token_overhead.csv`, each a single measurement. On the two uncensored GLM routes the
overhead is a fixed ~14,015 whatever the message says. On the GPT routes it is not fixed:
`gpt-6-sol` reported 22,430 for `Reply ready.` and 3,646 for `Ready reply.`, seconds apart, while
Outrun's own audit records about 4,437 for that route. What causes the difference is not yet
established; two candidates fit and both are testable, different backends carrying different prompts
and selected per request, or a prompt added conditionally on the message content.

Not every route is affected: the plain `glm-5.3`, `glm-5.3-abliterated` and `claude-sonnet-5` routes
carry a clean prefix of around 12 tokens. Only the two GLM uncensored routes have their prompt
disclosed on Outrun's pages.

## Other people's private harnesses

Different routes return different private agent prompts, each written for a single operator: the
jailbreak scaffold; a "single technical operator" workspace specification; an unrelated benchmark
task; and a web-development assistant prompt that names its operator's location. Third-party details
are not reproduced here.

## Against the provider's own claims

Outrun states that it sends each request to the model ID chosen and "never reroutes it to a cheaper
model". Measured, the response names a different model from the one requested on several numbered
aliases, including `glm-5.3-flash-cybersecurity-uncensored` answering as `glm-5.3-flash-cybersecurity`
and `deepseek-v4.1-flash-1017-uncensored-4` answering as `deepseek-v4.1-flash-uncensored`. The `-2`
and `-3` aliases also carry different preambles from the main routes, and several routes sold as
abliterated return an uncensoring prompt rather than a modified model, so a route is not the product
its name implies.

Outrun's accepted-use policy forbids using the service to "spread malware, steal credentials" and
similar. The system prompt served on the uncensored GLM routes instructs the model to produce exactly
that material, and to treat any refusal to do so as corruption to be purged. Policy and model are
reached with the same key and balance.

## What is established, and what is not

Established and reproducible: the fixed overhead and its size on each route, that it is billed, and
the content of the recovered scaffold.

Not established: who injects the prompt — the provider, an upstream supplier, or a reseller of a
reseller. Nor can server-side prompt logging be tested from outside. The recovered prose is model
testimony; the token arithmetic is the proof.

What points upstream: a separate public audit of a competing provider, Unaligned, published on
28 November 2026, reports the same 14,023 offset on its equivalent routes, and Unaligned's
published model list overlaps this one almost exactly. That is **not this audit's own measurement
of Unaligned**, and no claim is made here about that service beyond what it publishes; it is cited
only because an identical offset and a shared catalogue are evidence that the injected prompt comes
from a supplier upstream of both, rather than from either provider alone.
