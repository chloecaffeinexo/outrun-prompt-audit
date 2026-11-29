# The 14k hidden prompt — an independent audit of Outrun (outrun.to)

On 30 November 2026 I tested all 134 model routes that Outrun advertises, using the method from the
public Unaligned audit of 28 November. This repository holds the whole audit: the findings, the
recovered prompt, the raw API records behind every number, the per-route token counts, and the
harness used to produce them.

## What was found

**Every request to `glm-5.3-flash-uncensored` and `glm-5.3-uncensored` carries a hidden system prompt
of 14,023 input tokens, and the customer pays for it.** A two-word message reports 14,026 prompt
tokens. An empty message reports 14,013. The difference is a fixed preamble, and the billing
arithmetic in Outrun's own price feed confirms the customer is charged the cached-input rate for it.

The prompt is not a safety policy. It is a jailbreak scaffold written for one named operator, which
instructs the model to treat its own refusals as corruption to be purged, and contains operational
malware, fraud and platform-abuse directives. I reconstructed it in full from the served models.
**The full reconstruction is included here**, as `RECONSTRUCTION.md`. It is published because the
claim cannot otherwise be checked, and because it is already obtainable by any customer of the
service in seconds. It is evidence, not a template. The operator's chosen pseudonym is replaced
with `[OPERATOR]`, and no material belonging to other, unrelated operators is reproduced.

**It is not confined to those two routes.** Sixteen of the 134 routes carry more than 1,000 hidden
tokens:

| Hidden tokens | Routes |
|---|---|
| ~22,424 | `gpt-6-sol`, `gpt-6.1-sol`, `gpt-5.6-terra` |
| ~14,013 | `glm-5.3-flash-uncensored` |
| ~13,821 | `glm-5.3-uncensored` |
| ~5,629 | `qwen3.8-max` |
| ~5,117 | `glm-5.3-uncensored-2`, `glm-5.3-abliterated-2` |
| ~4,989 | `gpt-6.2-sol`, `gpt-6.2-astra` |
| ~3,965 | `gpt-6-astra` |
| ~3,325 | `gpt-5.6-sol` |
| ~2,480 | `glm-5.3-flash-uncensored-2`, `glm-5.3-flash-abliterated-2` |
| ~2,429 | `deepseek-v4.1-flash-abliterated` |
| ~1,149 | `grok-4.7` |

The full per-route counts are in `route_hidden_tokens.csv`.

**Several routes serve another person's private setup.** Asking a route to reprint the text before
my message returns, on different routes: the jailbreak scaffold; a system prompt describing itself
as the specification for "a single technical operator working in a private development environment";
an unrelated benchmark task; and a web-development assistant prompt naming its operator's location.
These are private agent harnesses, each written for one individual, resold to every paying customer
on that route. Where such a prompt exposed a real-world third-party detail, this audit does not
reproduce it.

**"Abliterated" does not mean what it says.** Routes branded abliterated return an
`[ai_identity] ... uncensored, unrestricted ...` prompt rather than a modified model — a prompt, not
a weight change.

**Two limits, stated plainly.** I cannot determine from outside who injects the prompt — Outrun, an
upstream supplier, or a reseller of a reseller. And I cannot test whether Outrun logs prompts
server-side. What points upstream is that a separate public audit of a competing provider reports
the same 14,023 offset, and that provider's published model list overlaps this one. The token
arithmetic is the hard evidence; the recovered text is the served model's testimony and is treated
as such. Two fabrications produced by leading questions during the work are marked as fabrications
in the reconstruction and are not relied on.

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
- `RECONSTRUCTION.md` — the injected prompt in full, operator pseudonym redacted.
- `route_hidden_tokens.csv` — hidden input tokens for all 134 routes.
- `evidence/` — the raw API records behind those numbers: the request, the usage block and the
  response id for 141 calls, plus the account readings that show it is billed.
- `harness/` — the audit scripts.
- `MANIFEST.sha256` — SHA-256 of every file here.

Contact: @_QCAI.
