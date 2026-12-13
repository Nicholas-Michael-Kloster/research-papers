# Paper #26 — SHA-384 White-Box Equation Partitioning Dataset

Companion verification manifest for **[Paper #26: 91.26% Fewer Paid Tokens on Binary Reverse Engineering](../../papers/26-qwen4-whitebox-equation-partitioning.pdf)** ([LaTeX](../../sources/26-qwen4-whitebox-equation-partitioning.tex)).

- **CNSA 2.0 SHA-384 Merkle Root:** `4b174fa33735b8eb37e5ee3b76145102f26e5d12a4be2243b8fc403113fca671fe17dee3438881d6fc643ef89362230d`
- **Local White-Box Anchor (`:8088`):** `Qwen4-35B-A3B` (`UD-Q3_K_XL`, `draft-mtp`, `top_logprobs=16`, `steps_measured=48`, `tau=0.16`, `mean_a_tau=1.2708`, `mean_phi4=0.7982`, `min_phi4=0.2324`)
- **30-Task Stripped-Binary Benchmark:** `24/30` (`80.0%`) zero paid calls (`20/30` `$0.00` local commit + `4/30` SHA-256 slice cache); `6/30` escalated cruxes compressed `72.79%` (`4,472 -> 1,217` tokens) via Theorem 18 Edmonds-Karp CFG min-cut slicing; total paid online tokens reduced `91.26%` (`16,255 -> 1,217`).
- **Commercial Engine:** Licensed `ABL∀TION + GEM` builds and offline verifier suites are available at [nuclide-research.com/ablation](https://www.nuclide-research.com/ablation).
