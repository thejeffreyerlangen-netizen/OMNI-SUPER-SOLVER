# Audit bridge: constantterm/gln

**Auditor / Author:** Jeffrey Mensah  
**Framework:** Mensah Super Omni  
**Upstream:** https://github.com/constantterm/gln  

## What was tested

Public Lean-4 declaration surface and completeness indicators for GLₙ / Langlands-adjacent formalization work were treated as claims and passed through Omni (Liouville, dual-core residuals, Klartext summary).

| Observation (public surface) | Omni handling | Session note |
|------------------------------|---------------|--------------|
| Large Lean declaration volume | Claim tokenization + 6-path residual | See audit CSV/log |
| Incomplete proof stubs (`sorry` / classical bypasses where reported) | Flagged as non-closed Lean hull; Omni path still produces det(J)/ε metrics | Compare `VERGLEICH_KI_VS_MENSAH.md` |
| Reciprocity / trace-formula related statements | W1 + W5 sample runs | VERIFIED on Omni residual criteria |

## Reproduce

```bash
python audits/run_external_repos_omni_audit.py --repo constantterm-gln
```

## Branch

`audit/constantterm-gln`

## Scope note

Upstream remains the source of truth for their Lean sources. This folder is the Mensah audit bridge only.
