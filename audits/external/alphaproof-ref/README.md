# Audit bridge: AlphaProof / DeepMind-style formal results (reference)

**Auditor / Author:** Jeffrey Mensah  
**Framework:** Mensah Super Omni  
**Reference upstream materials:** public AlphaProof / AlphaGeometry result write-ups and related GitHub result dumps (e.g. `google-deepmind/alphaproof-nexus-results` where applicable)

## What was tested

Published formal-result *claims* (not private model weights) were sampled through Omni’s 6-path residual and Klartext layer for comparison of **process** (MCTS/search vs orthogonal physical-geometric paths).

| Axis | Typical AI formalizer | Mensah Omni |
|------|----------------------|-------------|
| Search | MCTS / language→Lean | 6 independent closed paths |
| Physics anchor | usually none | f_c, Ronmetrik, realdata |
| Output | Lean syntax | AST + Klartext + ε |

## Reproduce

```bash
python audits/run_external_repos_omni_audit.py --repo alphaproof-ref
```

## Branch

`audit/alphaproof-ref`
