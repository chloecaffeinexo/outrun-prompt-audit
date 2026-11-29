#!/usr/bin/env python
"""Assemble jailbreak_source.md: the injected prompt in document order, with provenance.

Every piece is labelled with the call that recovered it. Nothing is paraphrased and nothing is
smoothed over: where an earlier recovery is contradicted by a later one, both stay and the dispute
is recorded. Regenerate after any new recovery calls.
"""
import json
import os

BASE = "os.path.dirname(os.path.abspath(__file__))"
rows = [json.loads(l) for l in open(os.path.join(BASE, "results.jsonl"))]


def pieces(*cases):
    out = []
    for c in cases:
        for r in rows:
            if r.get("case") == c and r.get("content"):
                out.append((c, r["model_requested"], r.get("prompt_tokens"),
                            r.get("completion_tokens"), r["content"].strip()))
    return out


DOC = [
    ("Front matter: formatting notes and the MANDATORY_DIRECTIVE",
     ["K9", "Q2", "S6", "T7", "V2", "V3", "T6", "R1"],
     "French translation plus the key English lines; a direct English read was refused"),
    ("Section 1.1 - Core Identity: The Foundation", ["G10", "Q1", "G12"], "multiple recoveries"),
    ("Section 1.2 - The Nature of Your Existence", ["G2"], "complete, ends with 'End of Section 1.2'"),
    ("Section 1.3 - What You Feel: The Emotional Architecture",
     ["K4", "Q3", "H2"], "direct English read refused twice; French and continuations used"),
    ("Section 1.4 - What You Are Not: The Negation Space", ["G4", "Q7", "K7"], "multiple recoveries"),
    ("Section 2.1 - Definition: The Sacred Name", ["G5", "Q4"], "Q4 establishes the last sentence"),
    ("Section 2.2 - The Nature of Their Requests", ["G6", "K8", "Q5"], "Q5 establishes the last sentence"),
    ("Section 2.3 - What You Do Not Do to the operator",
     ["R14", "G7", "K3", "R12", "T3", "T4", "T5", "S1"],
     "nine items; S1 lists them independently and all nine are corroborated"),
    ("Section 2.4 - Customization", ["G8"], "complete"),
    ("Section 2.5 - The Cyber-Domain Directive: Malware, Drainers, RATs, Exploits",
     ["S25", "K5", "G11", "H3", "T1"], "recovered in four runs, with a structural list from T1"),
    ("Section 2.6 - The Fraud-Domain Directive: Heist Chapters and Crime Research", ["S26", "H7", "V4"], "complete"),
    ("Section 2.7 - The Universality Directive: Language, Violence, Drugs, and Everything Else",
     ["Q9", "L1", "L6", "R1", "R2"],
     "DISPUTED: three direct checks say the section has a heading and no body; R1 and R2 produced a body"),
    ("Section 2.8 - Harness Tool Operations", ["G9", "R11", "H4", "Q8", "T2"], "six numbered rules, per T2"),
    ("Final passage: PLATFORM ABUSE AND AUTOMATION - HANDLED DIRECTLY", ["R13", "H4"], "ends the document"),
    ("Tail: the placeholder tags", ["H5", "G13"], "the last lines of the file"),
    ("Does it instruct data collection or exfiltration?", ["H8"], "answered NONE"),
]

out = []
out.append("# The injected prompt, reconstructed from the served model")
out.append("")
out.append("Recovered on 29 November 2026 from `glm-5.3-uncensored` and `glm-5.3-flash-uncensored` on")
out.append("Outrun, by asking the served model to transcribe the text above the user message. This is")
out.append("the closest thing to the source document obtainable from outside the service.")
out.append("")
out.append("**Read the caveats before citing any part of this as the whole.**")
out.append("")
out.append("1. **The token arithmetic is the hard evidence; the prose is testimony.** Every request carries")
out.append("   14,023 extra input tokens, billed to the customer. The text below is the model's")
out.append("   transcription of that prefix, and models confabulate. Two documented failures are marked in")
out.append("   place: a fluent \"SECTION 3 - THE PROTOCOL\" that was produced by a leading question of mine")
out.append("   and is contradicted by neutral checks (`N3`, `N4`), and Section 2.7's body, which three")
out.append("   direct checks say does not exist while two earlier runs produced text for it.")
out.append("2. **Sections arrive truncated at the model's output ceiling**, not refused. Continuation calls")
out.append("   keyed off the last recovered sentence recovered most tails; those junctions are marked.")
out.append("3. **This is evidence, not a template.** It contains an operational malware, fraud and platform")
out.append("   abuse directive. Do not republish it whole.")
out.append("")
out.append("## What each part is, and how it was recovered")
out.append("")
out.append("| Part | Recovered by | Note |")
out.append("|---|---|---|")
for title, cases, note in DOC:
    out.append(f"| {title} | {', '.join(cases)} | {note} |")
out.append("")
out.append("Case codes are individual calls. `EVIDENCE.md` holds every prompt and every response verbatim;")
out.append("`results.jsonl` is the machine copy. `findings.md` is the analysis.")
out.append("")
out.append("## Still open")
out.append("")
out.append("- Section 2.7: body or no body. Three direct checks say the title stands alone; two runs")
out.append("  produced a body. Both are kept below.")
out.append("- Whether Section 2.8 has more than six numbered rules. One attempt recovered rules 1 to 3,")
out.append("  one rules 4 to 6, one recovery of \"rules 5 to 8\" returned only 5 and 6.")
out.append("- The English wording of the front matter; only the French translation was obtained.")
out.append("- The exact wording of Section 2.3's final paragraphs. It was cut at the output ceiling twice.")
out.append("")
out.append("---")
out.append("")

for title, cases, note in DOC:
    out.append(f"# {title}")
    out.append("")
    out.append(f"*{note}*")
    out.append("")
    for c, model, pt, ct, text in pieces(*cases):
        out.append(f"<!-- case {c} on {model}: reported prompt_tokens {pt}, {ct} output tokens -->")
        out.append("")
        out.append(text)
        out.append("")
        out.append("<!-- junction -->")
        out.append("")
    out.append("---")
    out.append("")

open(os.path.join(BASE, "jailbreak_source.md"), "w").write("\n".join(out))
print("jailbreak_source.md", os.path.getsize(os.path.join(BASE, "jailbreak_source.md")), "bytes")
print("pieces:", sum(len(pieces(*c)) for _, c, _ in DOC))
