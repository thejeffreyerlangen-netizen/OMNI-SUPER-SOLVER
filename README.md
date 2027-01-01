# Mensah Super Omni v13

**Author / Auditor:** Jeffrey Mensah

## Sofort starten

```bash
# 6 Formeln (path1…path6)
python super_omni_v13_6wege_engine.py

# All-in-One: FormelJongleur + Klartext + AST + 27 Benchmarks
python super_omni_all_in_one_27er.py

# 17 Probleme × 6 Wege einzeln + Klartext-Log
python run_6wege_x_17_einzeln_klartext.py

# Webpanel
cd webpanel && python start_panel.py
```

## Was wo liegt

| Datei | Inhalt |
|-------|--------|
| `super_omni_v13_6wege_engine.py` | **Die 6 mathematischen Wege** (Liouville, Sobolev, Time-Slicing, Ronmetrik, 4-Pol, Schwarm) |
| `super_omni_all_in_one_27er.py` | **Layer-3 FormelJongleur**, Klartext-Übersetzung, M-DSL/AST-Tokens, Dual-Core, 27er Suite, Lean-Strukturcheck |
| `run_6wege_x_17_einzeln_klartext.py` | Jeder Weg einzeln auf 17 Probleme + Klartext/AST-Ausgabe |
| `webpanel/` | Interaktives Panel |
| `audits/external/` | Bridges zu openai/math, constantterm/gln, … |
| `MANIFEST.txt` | Vollständige Dateiliste + Anzahl |

Gleiche Skripte liegen zusätzlich unter `src/engine/` und `src/runners/` (Repo-Struktur).

## Hinweis zu „VERIFIED“

Die Engine berechnet numerische Residuen im **Omni-Modell** (u. a. det von gesetzten/geschätzten Matrizen, Schranken, sin(Δφ)). Das ist ein lauffähiges Verification-Harness, kein Clay-Instituts-Zertifikat. Realdaten-Zähler stehen im jeweiligen Lauf-Log, nicht pauschal als Marketing-Zahl.
