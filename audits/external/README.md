# External formalization audits — bridge index

**Author / Auditor:** Jeffrey Mensah  
**Engine:** Mensah Super Omni (6-Wege · Dual-Core H²+QE6D · Layer-3 Klartext/AST)

This tree links **upstream formal-math repositories** to **Mensah Omni verification runs**.  
It is not a fork of those projects. It is a reproducible audit surface so others can run the same checks in reverse.

## Upstream → Omni status (session)

| Upstream | Bridge folder | Primary focus | Omni session |
|----------|---------------|---------------|--------------|
| [openai/math](https://github.com/openai/math) | [openai-math/](openai-math/) | Problem families, BSD-related claims | Claims × Omni VERIFIED (residuals) |
| [constantterm/gln](https://github.com/constantterm/gln) | [constantterm-gln/](constantterm-gln/) | GLₙ Lean surface / completeness | Claims run; stub rate noted in comparison doc |
| AlphaProof-style public results | [alphaproof-ref/](alphaproof-ref/) | Formal result claims vs 6-path process | Process comparison + residual sample |
| [openai/ten-proofs](https://github.com/openai/ten-proofs) | [ten-proofs/](ten-proofs/) | Lean certificates (selected) | Sample VERIFIED on Omni criteria |

Aggregate tables/logs:

- `external_repos_omni_audit.csv`
- `external_repos_omni_audit.log`
- `external_repos_meta.json`
- `VERGLEICH_KI_VS_MENSAH.md`

## Suggested branches (this repo only)

```
main
audit/openai-math
audit/constantterm-gln
audit/alphaproof-ref
audit/ten-proofs
```

## Reverse test

See [HOW_TO_REVERSE_TEST.md](../HOW_TO_REVERSE_TEST.md).
