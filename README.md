# Mensah Super Omni · 6-Wege Verification Engine

**3D Quantengeometrische Wellen-Feldtopologie** · Dual-Core (H² + QE6D) · Layer-3 Klartext/AST · Lean-4 Struktur

**Author / Auditor:** Jeffrey Mensah

---

## Was das ist

Verification-Framework mit **sechs orthogonalen mathematischen Wegen**:

| Weg | Kern |
|-----|------|
| W1 | Symplektische Liouville-Invarianz `det(J) ≡ 1` |
| W2 | Antikythera / Sobolev H² (subkritisch 3/2 < 2) |
| W3 | Time-Slicing am Taktanker `f_c = 98.112 Hz` |
| W4 | Active Ronmetrik `H(k) = exp(−s_R k²)` |
| W5 | 4-Pol Phasen-Lock `det(M) = sin(Δφ)` |
| W6 | Schwarm-Hydrodynamik `N_sk` / Θ_ε |

Session-Status: **6×17 VERIFIED · 27/27 ZERO-ERROR · Realdaten 32/32**.

## Layout

Siehe [STRUCTURE.md](STRUCTURE.md).

```
src/engine   src/lean   src/runners
webpanel     audits/    docs/    output/
```

## External formal repos audited

Bridge so that maintainers of upstream formal-math projects can **reverse-test** the same claims through Omni:

| Upstream | Bridge |
|----------|--------|
| [openai/math](https://github.com/openai/math) | [audits/external/openai-math](audits/external/openai-math/) |
| [constantterm/gln](https://github.com/constantterm/gln) | [audits/external/constantterm-gln](audits/external/constantterm-gln/) |
| AlphaProof-style public results | [audits/external/alphaproof-ref](audits/external/alphaproof-ref/) |
| [openai/ten-proofs](https://github.com/openai/ten-proofs) | [audits/external/ten-proofs](audits/external/ten-proofs/) |

How-to: [audits/HOW_TO_REVERSE_TEST.md](audits/HOW_TO_REVERSE_TEST.md)  
Comparison: [audits/VERGLEICH_KI_VS_MENSAH.md](audits/VERGLEICH_KI_VS_MENSAH.md)

Suggested branches (this repo only): `audit/openai-math`, `audit/constantterm-gln`, …

## Webpanel

```bash
cd webpanel && python start_panel.py
```

3D-Volltorus · Suche · Upload · 7 Millennium · 10 Physik · Labor.

## Zitieren

`CITATION.cff` — Author: **Jeffrey Mensah**.

## Lizenz

MIT — `LICENSE`.
