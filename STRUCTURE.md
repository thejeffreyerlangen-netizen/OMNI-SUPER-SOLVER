# Repository Structure

**Author / Auditor:** Jeffrey Mensah

```
mensah-omni/
├── README.md
├── STRUCTURE.md
├── CITATION.cff
├── LICENSE
├── pyproject.toml
├── requirements.txt
├── start_omni.bat / start_omni.py
│
├── src/
│   ├── engine/          # Super Omni cores
│   ├── lean/            # Lean-4 structure
│   └── runners/         # 6×17, realdata batches
│
├── webpanel/            # Proof Atlas UI
│
├── audits/
│   ├── HOW_TO_REVERSE_TEST.md
│   ├── VERGLEICH_KI_VS_MENSAH.md
│   ├── run_external_repos_omni_audit.py
│   ├── external/
│   │   ├── README.md              # index table Upstream → Omni
│   │   ├── openai-math/
│   │   ├── constantterm-gln/
│   │   ├── alphaproof-ref/
│   │   └── ten-proofs/
│   └── output/
│
├── docs/
├── output/
├── assets/
├── data/
└── .github/workflows/ci.yml
```

## Branches (this repository)

| Branch | Purpose |
|--------|---------|
| `main` | Stable engine + panel + docs |
| `audit/openai-math` | Refresh openai/math Omni residuals |
| `audit/constantterm-gln` | gln bridge |
| `audit/alphaproof-ref` | AlphaProof-style claim samples |
| `audit/ten-proofs` | ten-proofs samples |
| `panel/v4` | Webpanel snapshots (optional) |
