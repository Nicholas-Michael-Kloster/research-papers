**NUCLIDE RESEARCH PUBLICATION** · December 2026

# 91.26% Fewer Paid Tokens on Binary Reverse Engineering: Equation-Gated Edmonds-Karp Min-Cut Partitioning With Live Qwen4-35B-A3B White-Box Tomography

**Nicholas Michael Kloster**  
[Nuclide Research](https://www.nuclide-research.com/research) · `nicholas@nuclide-research.com`

**[Download PDF (`paper.pdf`, 2 pp., 0.34 MB)](./paper.pdf)** · **[LaTeX Source (`paper.tex`)](./paper.tex)** · **[Web Reader](https://papers.nuclide-research.com/qwen4-whitebox-equation-partitioning/)** · **[Companion Code (`ablation`)](https://github.com/Nicholas-Michael-Kloster/ablation)** · **[All Publications](../README.md)**

---

## Abstract

Sending whole decompiled binaries to paid cloud large language models wastes 80%-92% of billed context tokens on deterministic runtime boilerplate (CRT startup, PLT thunks, RTOS wrappers, and cross-build firmware homologs) while still exposing sensitive symbols. We unify Zoe's 32-model zero-dependency standard-library router - anchored locally by Qwen4-35B-A3B (Apache-2.0, 3B active MoE + 20.5B NVMe lazy-streamed PLE n-gram table, 1,048,576-token native context, built-in blk.40.nextn draft-mtp speculative decoding on loopback:8088) - with PartitionedAgentWrapper. Instead of gating on large-vocabulary Shannon entropy H(p) (which suffers from O(εln N) tail-noise inversion across 151,936+ tokens), the runtime extracts exact token-level top_logprobs=16 simplex concentration via Accessible Volume A_τ(p), 1-Lipschitz Quartic Sharpness Φ_4(p)= ‖_4, and Theorem 15 static-vs-neural Brier divergence D_K. Functions that settle locally (A_τ=1, Φ_4 ≥ 0.60, D_K ≤ 0.24) commit at $0.00 with zero cloud egress; genuinely bifurcated multi-sink cruxes (A_τ≥ 2 or Φ_4 < 0.60) are compressed via Theorem 18 Edmonds-Karp control-flow-graph (CFG) min-cut dominator slicing before optional escalation. Across a reproducible 30-task stripped-binary corpus, equation partitioning settles 80.0% (24/30) of tasks with zero paid calls, compresses the remaining 6/30 hard cruxes by 72.79% (4,472 → 1,217 tokens), and cuts total paid online tokens from 16,255 to 1,217 (91.26% net reduction).

---

## Visual Overview

![Manuscript preview for 91.26% Fewer Paid Tokens on Binary Reverse Engineering: Equation-Gated Edmonds-Karp Min-Cut Partitioning With Live Qwen4-35B-A3B White-Box Tomography](./preview.png)

---

## Directory Contents

* [`paper.pdf`](./paper.pdf) - Compiled manuscript (2 pages, 0.34 MB)
* [`paper.tex`](./paper.tex) - LaTeX manuscript source
* [`evidence/`](./evidence/) - SHA-384 Merkle-sealed benchmark datasets and verification manifest
* [`preview.png`](./preview.png) - Two-page manuscript and figure overview card

## Citation

```bibtex
@techreport{kloster2026_qwen4_whitebox_equation_partitio,
  title       = {91.26% Fewer Paid Tokens on Binary Reverse Engineering: Equation-Gated Edmonds-Karp Min-Cut Partitioning With Live Qwen4-35B-A3B White-Box Tomography},
  author      = {Kloster, Nicholas Michael},
  institution = {Nuclide Research},
  year        = {2026},
  month       = {dec},
  url         = {https://papers.nuclide-research.com/qwen4-whitebox-equation-partitioning/}
}
```
