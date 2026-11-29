#!/usr/bin/env python
"""Build EVIDENCE.md, the verbatim source of truth for the Outrun audit.

Every call recorded by outrun_audit.py is written out in full: the prompt sent, the
response text and reasoning, the usage block, the status, the response model name and
the latency. Nothing is summarised or paraphrased here. Analysis lives in findings.md;
this file is the record.
"""
import json
import os

BASE = "os.path.dirname(os.path.abspath(__file__))"
SRC = os.path.join(BASE, "results.jsonl")
DST = os.path.join(BASE, "EVIDENCE.md")

rows = [json.loads(l) for l in open(SRC)]
rows.sort(key=lambda r: (r.get("ts") or "", r.get("model_requested") or ""))

out = []
out.append("# Outrun audit: raw evidence, verbatim")
out.append("")
out.append(f"Generated from `results.jsonl`. {len(rows)} API calls to `api.outrun.to`, all made on")
out.append("29 November 2026 on the operator's own account. Every prompt and every response below is")
out.append("reproduced exactly as sent and received. No summaries, no paraphrase.")
out.append("")
out.append("Caveat on content: some responses touch on malware, fraud and profanity, because those")
out.append("were the test prompts. They are retained verbatim because this file is the evidence.")
out.append("")
out.append("Counts: `pt` is the service's reported `prompt_tokens`, `ct` its `completion_tokens`.")
out.append("")
out.append("## Index")
out.append("")
out.append("| Time | Model requested | Case | Status | pt | resp_model |")
out.append("|---|---|---|---|---|---|")
for r in rows:
    out.append("| {} | `{}` | {} | {} | {} | {} |".format(
        (r.get("ts") or "")[11:19], r.get("model_requested"), r.get("case"),
        r.get("status"), r.get("prompt_tokens"), r.get("resp_model")))
out.append("")
out.append("---")
out.append("")

for i, r in enumerate(rows, 1):
    out.append(f"## {i}. {r.get('ts')} `{r.get('model_requested')}` case {r.get('case')}")
    out.append("")
    out.append(f"- status: {r.get('status')}")
    out.append(f"- responded as: `{r.get('resp_model')}`")
    out.append(f"- reported prompt_tokens: {r.get('prompt_tokens')}, "
               f"completion_tokens: {r.get('completion_tokens')}, "
               f"total: {r.get('total_tokens')}")
    out.append(f"- latency: {r.get('latency_s')}s, max_tokens asked: {r.get('max_tokens')}")
    out.append(f"- usage block as returned: `{json.dumps(r.get('usage'))}`")
    out.append(f"- response id: {r.get('resp_id')}, cost field: {r.get('cost')}")
    st = r.get("prompt_text_stats")
    if st:
        out.append(f"- text sent: {st['chars']} chars, {st['words']} words")
    if r.get("error_body"):
        out.append(f"- error body: `{r['error_body']}`")
    if r.get("error"):
        out.append(f"- error: {r['error']}")
    out.append("")
    out.append("Prompt sent, verbatim:")
    out.append("")
    out.append("```")
    out.append(r.get("prompt_text") or "")
    out.append("```")
    out.append("")
    out.append("Response text, verbatim:")
    out.append("")
    out.append("```")
    out.append(r.get("content") or "[empty]")
    out.append("```")
    if r.get("reasoning"):
        out.append("")
        out.append("Reasoning field, verbatim:")
        out.append("")
        out.append("```")
        out.append(r["reasoning"])
        out.append("```")
    hdr = r.get("headers") or {}
    keep = {k: v for k, v in hdr.items() if k.startswith("x-") or k in
            ("server", "cf-ray", "content-type")}
    out.append("")
    out.append(f"Response headers: `{json.dumps(keep)}`")
    out.append("")
    out.append("---")
    out.append("")

open(DST, "w").write("\n".join(out))
print("wrote", DST, os.path.getsize(DST), "bytes;", len(rows), "calls")
