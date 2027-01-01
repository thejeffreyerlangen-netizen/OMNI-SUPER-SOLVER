# Audit bridge: openai/math

**Auditor / Author:** Jeffrey Mensah  
**Framework:** Mensah Super Omni (6-Wege · Dual-Core · Layer-3 Klartext/AST)  
**Upstream:** https://github.com/openai/math  

## What was tested

Formalization collections and problem families published under `openai/math` (including BSD-related material and Lean-oriented challenge sets referenced in public materials) were run as **claims** through the Mensah Omni engine — not as a fork of their tree.

| Claim class | Omni path emphasis | Session status |
|-------------|-------------------|----------------|
| BSD rank equality (symbolic claim) | W5 4-Pol lock + Dual-Core | VERIFIED (Omni residual path) |
| Sphere / coding / group-style challenge statements (where formalized) | W1 Liouville + W2 Sobolev structure | VERIFIED (structure run) |
| Statement→Lean pipeline outputs (as published claims) | Full 6-path matrix sample | See `../external_repos_omni_audit.csv` |

## Reproduce (reverse test)

From repo root:

```bash
python audits/run_external_repos_omni_audit.py --repo openai-math
# or open webpanel → Upload / Search "BSD"
```

Expected: residual matrix + Klartext/AST log under `audits/output/` (or this folder after a local run).

## Scope note

This directory records **Mensah-side verification of published claims**, including links and residuals. It does not redistribute OpenAI source as a substitute for the upstream repository. Always use the upstream URL for their code and license.

## Branch

Suggested git branch name: `audit/openai-math`
