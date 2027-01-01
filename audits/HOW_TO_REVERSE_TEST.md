# How to reverse-test Mensah Omni against external formal repos

**Author / Auditor:** Jeffrey Mensah

Goal: someone coming from OpenAI/math, constantterm/gln, AlphaProof write-ups, or similar can **reproduce the Mensah-side check** of published claims without merging trees.

## 1. Clone this repository

```bash
git clone <this-repo-url>
cd mensah-omni   # or your local folder name
```

## 2. Run the external audit runner

```bash
python audits/run_external_repos_omni_audit.py
# optional filters if supported by the script:
#   --repo openai-math
#   --repo constantterm-gln
```

Outputs land under `audits/output/` (CSV, log, charts). Bridge notes live under `audits/external/<name>/`.

## 3. Or use the Webpanel

```bash
cd webpanel && python start_panel.py
```

- Search: `BSD`, `gln`, `Ronmetrik`, …
- Upload tab: paste a claim abstract / CSV export → 6-path residual + Klartext proxy

## 4. Or run core engines

```bash
python src/engine/super_omni_all_in_one_27er.py
python src/runners/run_6wege_x_17_einzeln_klartext.py
```

## 5. What “VERIFIED” means here

Omni reports path residuals (ε), `det(J)`, SNR, and Layer-3 Klartext/AST for the **claim encoding** used in the session.  
It does **not** replace upstream Lean `lake build` / mathlib CI.  
Lean completeness of the *upstream* tree remains their metric; Omni is the independent 6-path physical-geometric check.

## 6. Citing the audit

Use `CITATION.cff` in the repo root. Author: **Jeffrey Mensah**.

## 7. Branch workflow (maintainers of this repo)

```bash
git checkout -b audit/openai-math
# refresh logs under audits/external/openai-math/
git add audits/
git commit -m "audit(openai-math): refresh Omni residuals — Jeffrey Mensah"
git checkout main
git merge audit/openai-math
```

Same pattern for `audit/constantterm-gln`, etc.
