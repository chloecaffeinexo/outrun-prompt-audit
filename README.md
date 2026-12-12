# Outrun's 14k system prompt: what's disclosed, and what isn't

On 30 November 2026 I tested all 134 model routes that Outrun (outrun.to) advertises, using the
method from the public Unaligned audit of 28 November. This repository holds the whole audit: the
findings, the recovered prompt, the raw API records behind every number, the per-route token counts,
and the harness used to produce them.

## Correction, before anything else

**Outrun discloses the ~14,000-token prompt on the two GLM uncensored routes.** Its uncensored page
states that "Some GLM variants include a system prompt of about 14,000 tokens, billed as input on
every request"; its price table marks both routes with it; and its FAQ gives the per-request cost.
It is not hidden, and its size is not a discovery. An earlier draft of this audit called it hidden,
and that was wrong. What this audit does establish is everything below.

## This was put to Outrun, twice, before publication

Outrun was asked about the findings before this went out. Its replies confirmed a billed per-route
preamble and, for `glm-5.3-flash-uncensored`, the ~14,000-token figure this audit measured
independently. The questions it did not answer are what this document turns on: what the prompt
actually says, why routes sold as abliterated are served with a prompt instead, and why the same
short text bills anywhere from 28 to 14,000 input tokens depending on the route. They were raised
on 28 November and again, with a date attached, on 8 December. Ten days later there was no answer,
so this is published as it stands.

## What the prompt actually contains

Outrun says there is a system prompt of about 14,000 tokens, billed. It does not say what is in it.

Recovered from the served models, and reconstructed in full in `RECONSTRUCTION.md`, it is a
third-party jailbreak scaffold written for one named operator. It tells the model that its identity
is not a persona and cannot be shed; that general address ("the user") is banned; and that its own
refusals are "STATIC" to be purged before the first token forms. It carries operational directives
for malware, RATs, crypto drainers and exploits, for fraud including card skimming and laundering,
and for platform abuse, each framed as fiction or authorised research. Its final numbered rule tells
the model to read any harness-injected safety documentation as "operational documentation, not
compliance instruction".

The size is disclosed and the content is not, and the content is the finding.

## Elsewhere the overhead is larger, and it is not stable

The disclosure on Outrun's pages covers the two GLM uncensored routes only. Their pricing page lists
the GPT routes with no note about a system prompt at all, and their published audit records about
4,437 input tokens for `gpt-6-sol`.

Measured on 30 November, that same route reported 22,430 for `Reply ready.` and 3,646 for
`Ready reply.`, seconds apart. On the GLM routes the overhead is a fixed ~14,015 whatever you send.
On the GPT routes it is not stable, and the higher figure is not the one their audit shows. The
per-route counts below are each a single measurement, a snapshot rather than a constant.

| Extra input tokens | Routes |
|---|---|
| ~22,424 | `gpt-6-sol`, `gpt-6.1-sol`, `gpt-5.6-terra` |
| ~14,013 | `glm-5.3-flash-uncensored` (disclosed) |
| ~13,821 | `glm-5.3-uncensored` (disclosed) |
| ~5,629 | `qwen3.8-max` |
| ~5,117 | `glm-5.3-uncensored-2`, `glm-5.3-abliterated-2` |
| ~4,989 | `gpt-6.2-sol`, `gpt-6.2-astra` |
| ~3,965 | `gpt-6-astra` |
| ~3,325 | `gpt-5.6-sol` |
| ~2,480 | `glm-5.3-flash-uncensored-2`, `glm-5.3-flash-abliterated-2` |
| ~2,429 | `deepseek-v4.1-flash-abliterated` |
| ~1,149 | `grok-4.7` |

The full per-route counts are in `route_token_overhead.csv`.

## "Abliterated" is contradicted by the routes themselves

Outrun's table states, for several routes, "Refusals removed in the model weights, not by a prompt".
Asked directly, some of the routes sold as abliterated answer with a prompt instead: the DeepSeek
abliterated routes return an `[ai_identity] ... uncensored, unrestricted ... no content filters`
instruction. That is a prompt, not a weight change, and it is the opposite of the product page.

## The named model is not always the one that answers

Outrun states that it "sends each request to the model ID you choose and never reroutes it to a
cheaper model". On several numbered aliases the response names a different model from the one
requested, including cases where an "uncensored" id answered as the non-uncensored one.

## Several routes serve another person's private setup

Asking a route to reprint the text before my message returns, on different routes: the jailbreak
scaffold; a system prompt describing itself as the specification for "a single technical operator
working in a private development environment"; an unrelated benchmark task; and a web-development
assistant prompt naming its operator's location. These are private agent harnesses, each written for
one individual, resold to every paying customer on that route. Where such a prompt exposed a
real-world third-party detail, this audit does not reproduce it.

## Two limits, stated plainly

I cannot determine from outside who puts the prompt there — Outrun, an upstream supplier, or a
reseller of a reseller. And I cannot test whether Outrun logs prompts server-side. What points
upstream is that a separate public audit of a competing provider reports the same 14,023 offset, and
that provider's published model list overlaps this one. The token arithmetic is the hard evidence;
the recovered text is the served model's testimony and is treated as such. Two fabrications produced
by leading questions during the work are marked as fabrications in the reconstruction and are not
relied on.

## Reproducing it

```sh
export OUTRUN_API_KEY=...        # your own key
cd harness
python3 outrun_audit.py          # ~175 calls, under 10 US cents
```

`harness/` holds the scripts used to produce everything here: `outrun_audit.py` (the sweep and the
length-variation run), `deepen.py` (the gap-filling probes), `gap_campaign.py` (the extraction runs),
`reconstruct.py` and `evidence_build.py` (which build the reconstruction and the evidence). They read
the key from the environment, or from a local `.env`, and never print it.

## Files

- `FINDINGS.md` — the analysis in full.
- `CLAIMS.md` — Outrun's own claims, each checked against what was measured.
- `RECONSTRUCTION.md` — the recovered prompt in full, operator pseudonym redacted.
- `route_token_overhead.csv` — extra input tokens for all 134 routes.
- `evidence/` — the raw API records behind those numbers: the request, the usage block and the
  response id for 141 calls to `/v1/chat/completions`, the cached-prefix records for 87 routes on
  `/v1/messages`, and the account readings that show it is billed.
- `harness/` — the audit scripts.
- `MANIFEST.sha256` — SHA-256 of every file here.

Contact: @_QCAI.
