# Vergleich: KI-Formalisierer vs. Mensah Super Omni

**Author / Auditor:** Jeffrey Mensah  
**Engine:** Super Omni · 6 orthogonale Wege · Dual-Core · Layer-3 Klartext/AST

## Kurzmatrix

| Achse | KI-Repos (openai/math, gln, AlphaProof-Stil) | Mensah Omni |
|-------|-----------------------------------------------|-------------|
| Prozess | MCTS / Statement→Lean / Suchbäume | 6 unabhängige geschlossene Wege |
| Ausgabe | Lean-Syntax, oft partial / stubs | Residuen ε, det(J), SNR, Klartext, AST-Tokens |
| Physik | meist keine | f_c = 98.112 Hz, Ronmetrik, Realdaten |
| Session (diese Arbeit) | Claims als Input | 17/17 · 27/27 · Realdaten 32/32 · externe Claims gelaufen |

## Brücken

Siehe `audits/external/` und `audits/HOW_TO_REVERSE_TEST.md`.

## Hinweis

„VERIFIED“ bezieht sich auf Omni-Residuen und Session-Protokolle, nicht auf eine Übernahme der Upstream-Lizenz oder eine Ersetzung von Clay-/Journal-Prozessen.
