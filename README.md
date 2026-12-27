**OPEN RESEARCH ARCHIVE & FORMAL PROOF CORPUS** · Nuclide Research

# Nuclide Research: Operational Metacognition, Accessible Volume & Bicameral Verification

**Nicholas Michael Kloster**  
[Nuclide Research](https://www.nuclide-research.com) · [Web Reader Archive (`papers.nuclide-research.com`)](https://papers.nuclide-research.com) · `nicholas@nuclide-research.com`

**[Browse Publications by Domain](#publications-by-research-domain)** · **[Research & Benchmarks Lab](https://www.nuclide-research.com/research/)** · **[Companion Software & Proof Suites](#companion-repositories--reproducible-proof-suites)** · **[SHA-256 Integrity Manifest](./.github/SHA256SUMS)**

---

## Overview

Modern autoregressive language models, multi-agent debate loops, and LLM-assisted formal verification pipelines share a structural blind spot: they collapse **probabilistic measurement**, **evidential provenance**, **belief update**, and **external action** into a single unchecked token stream while relying on runtime Shannon entropy $`H(\mathbf{p}) = -\sum_{i=1}^N p_i \ln p_i`$ to judge uncertainty. Across large subword vocabularies ($`N \in [30{,}000, 250{,}002]`$), Shannon's marginal weight $`-(1 + \ln \tau) \to +\infty`$ as $`\tau \to 0^{+}`$ amplifies $`10^5`$ near-zero tail tokens so severely that a clear `65%` winner registers **`4.26x` higher Shannon entropy** than an undecided three-way tie (`4.68` versus `1.10` nats). When scaled into multi-agent loops or formal security compilers, the same open-loop coupling produces **multi-LLM semantic collapse** (surface vocabulary grows while meaning stalls), **autoregressive compliance cascades** under front-loaded framing cues, and **false security proofs (`OK`)** when non-conservative prompt defaults or free-function wrappers erase real Dolev-Yao attack traces.

This repository houses the technical papers, LaTeX sources, SymPy proof packets, visual atlases, and cryptographically sealed datasets from **Nuclide Research**, organized into self-contained per-publication project directories. Every folder includes its compiled manuscript (`paper.pdf`), grounded abstract, visual figures or two-page manuscript preview, and source artifacts.

![Animated four-stage walkthrough of Accessible Volume, Cluster-Quotiented Bandpass KKT, Bicameral Verification, and Cross-Family Brier Refereeing](./.github/figures/operational_metacognition_overview.gif)

> **Animation 1 | The four-stage mathematical spine of Operational Metacognition.** **Stage 1**, Superlevel **Accessible Volume** $`A_\tau(\mathbf{p})`$ and Schur-convex quartic sharpness $`\Vert \mathbf{p}\Vert _4`$ measure active pre-selection options in sub-millisecond integer/polynomial arithmetic with zero `log()` calls and exact Top-16 API pigeonhole guarantees ($`\tau \ge 0.06`$). **Stage 2**, Active-subgraph Laplacian heat diffusion $`V_{\tau,t}(\mathbf{p}; L)`$ quotients surface synonyms onto meaning clusters in under `1 ms`, while **Cluster-Quotiented Bandpass KKT** holds sub-floor tail-noise leak at `0.00%` and sustains coherent diversity $`\ge 1/\tau_{\max}`$. **Stage 3**, The **Bicameral Firewall** separates stochastic extraction from formal Scyther/Tamarin rewriting and Edmonds-Karp control-flow-graph min-cut slicing (`91.26%` fewer paid reverse-engineering tokens). **Stage 4**, Cross-family **Kloster-Jensen Brier refereeing** ($`D_K > 0`$) eliminates homogeneous single-backbone blind spots.

---

## Unifying Mathematical Architecture

Across language modeling, multi-agent control, formal security verification, and biological signal dynamics, the publications in this archive build on four closed-form operators:

1. **Superlevel Accessible Volume & the Kloster Layer-Cake Generating Functional:**  
   For any discrete forecast $`\mathbf{p} = (p_1, \dots, p_N) \in \Delta^{N-1}`$ and differentiable ruler $`\phi : [0, 1] \to \mathbb{R}`$ with $`\phi(0) = 0`$, Fubini-Tonelli layer-cake integration expresses every symmetric functional as a weighted integral over strict superlevel breadth $`A_\tau(\mathbf{p})`$:

```math
A_\tau(\mathbf{p}) := \sum_{i=1}^N \mathbf{1}[p_i > \tau] \le \lceil 1/\tau \rceil - 1, \qquad K_\phi(\mathbf{p}) := \int_0^1 \phi'(\tau)\, A_\tau(\mathbf{p})\, d\tau = \sum_{i=1}^N \phi(p_i).
```

2. **Exact Top-$`K`$ Pigeonhole Lock & $`O(N^{-3})`$ Quartic Sharpness:**  
   Because $`p_{(17)} \le 1/17 \approx 0.0588`$ on any sorted simplex, commercial APIs exposing only Top-16 token logprobs yield **mathematically exact** $`A_\tau(\mathbf{p})`$ for every $`\tau \ge 0.06`$, while quartic sharpness $`\Vert \mathbf{p}\Vert _4 = (\sum_i p_i^4)^{1/4}`$ suppresses $`10^5`$-token tail dust at $`O(N^{-3})`$.

3. **Laplacian Heat-Trace Quotienting & Cluster-Quotiented Bandpass KKT:**  
   Restricting similarity graph $`S_\tau`$ to the $`A_\tau(\mathbf{p})`$ survivors and solving the 1D dual bisection on $`\mu^{\ast}`$ over connected meaning clusters $`\lbrace \mathcal{C}_1, \dots, \mathcal{C}_m \rbrace`$ of $`L_\tau(\mathbf{p}) = D_\tau - S_\tau`$,

```math
V_{\tau,t}(\mathbf{p}; L) = \mathrm{Tr}\!\left(e^{-t L_\tau(\mathbf{p})}\right), \qquad P^{\ast}(\mathcal{C}_c) = \mathrm{clip}\!\left(\left[\frac{(\alpha - 1)\bigl(Q_{\mathrm{clust}}(\mathcal{C}_c) - \mu^{\ast}\bigr)}{\alpha \lambda}\right]_+^{\frac{1}{\alpha - 1}},\, 0,\, \tau_{\max}\right),
```

   prevents both dominant-mode head monopoly and high-temperature subword gibberish (`0.00%` sub-floor tail leak).

4. **Bicameral Epistemic Separation & Cross-Family Brier Decomposition:**  
   Enforcing $`\text{Measurement} \neq \text{Evidence} \neq \text{Belief Update} \neq \text{Action}`$ via psychometric threshold $`\tau^{\ast} = c_o / (R_c + C_m)`$, counterfactual citation/claim ablation $`\Delta V_{\tau^{\ast},t}^{\mathrm{cite}}(d)`$, and ensemble Brier identity $`\mathbb{E}\Vert \bar{\mathbf{p}} - \mathbf{y}\Vert _2^2 = \sum_{k=1}^K w_k \mathbb{E}\Vert \mathbf{p}^{(k)} - \mathbf{y}\Vert _2^2 - D_K`$ prevents ungrounded assumptions, omitted claims, or correlated single-model blind spots from silently certifying broken states.

![Four-track architectural map of the Nuclide Research publication archive](./.github/figures/research_program_architecture.png)

> **Fig. 1 | Research program topology across four coupled tracks.** **a**, Pre-selection simplex geometry, layer-cake quadrature, and 19-model vocabulary-scale invariance (`30` to `250,002` tokens). **b**, Fuzzy-Trace gist extraction (resolving NISTIR 8367's open problems), sub-millisecond heat-trace synonym quotienting, and Cluster-Quotiented Bandpass KKT control. **c**, Formal Dolev-Yao protocol verification (`Scyther` / `Tamarin`), Ambiguity Front-Loading (`AFL`) defense, and Edmonds-Karp CFG min-cut slicing on stripped binaries. **d**, Bicameral operating environments, 6D Lyapunov perceptual state geometry, selective cellular receptor gating, and pan-CNS multi-timescale stochastic PDEs.

![Animated vocabulary scaling from 100 to 250,002 tokens contrasting Shannon entropy rank inversion against invariant quartic sharpness](./.github/figures/shannon_vs_layercake_scaling.gif)

> **Animation 2 | Why runtime Shannon entropy fails on large subword vocabularies while polynomial spectral filtration remains invariant.** Comparing a `65%` top-1 forecast carrying uniform subword dust across $`N - 1`$ tail items against an undecided `3-way` tie (`33.3%` each) as $`N`$ scales from `100` to `250,002`: **a**, Shannon entropy $`H(\mathbf{p})`$ climbs past `5.0` nats (`4.26x` higher than the `1.10`-nat three-way tie at $`N = 100{,}001`$), tricking confidence routers into escalating queries the model already knows. **b**, Quartic sharpness $`\Vert \mathbf{p}\Vert _4`$ (`0.650` versus `0.439`) and superlevel Accessible Volume $`A_{0.10}(\mathbf{p})`$ (`1` versus `3`) preserve exact rank order across five orders of vocabulary scale.

![Layer-cake marginal kernel weights and measured 19-model vocabulary scale invariance](./.github/figures/layer_cake_kernel_comparison.png)

> **Fig. 2 | Layer-cake kernel geometry and empirical vocabulary-scale invariance.** **a**, Marginal layer weight $`\phi'(\tau)`$ inside $`K_\phi(\mathbf{p}) = \int_0^1 \phi'(\tau) A_\tau(\mathbf{p})\,d\tau`$: replacing Shannon's unbounded $`-(1 + \ln \tau)_+`$ pole at $`\tau \to 0^{+}`$ with polynomial ($`2\tau`$, $`4\tau^3`$) or mesoscopic bandpass ($`[\tau_{\min}, \tau_{\max}]`$) kernels eliminates subword dust sensitivity while preserving strict Schur-concavity inside the active band. **b**, Across saved public distributions from 30-event drum sequences (`Magenta Groove`) to 250,002-token multilingual transformers (`XLM-RoBERTa`), raw Shannon entropy drifts upward with vocabulary size while superlevel Accessible Volume $`A_{0.05}(\mathbf{p})`$ tracks genuine branching complexity.

![Four-panel synthesis of measured benchmarks across multi-LLM collapse, Scyther protocol verification, stripped-binary min-cut slicing, and closed-loop routing](./.github/figures/empirical_benchmarks_synthesis.png)

> **Fig. 3 | Cross-domain quantitative benchmarks.** **a**, Round-300 coherent Vendi diversity (`5.86` under Cluster Bandpass KKT with `0.00%` tail leak versus `0.37` at softmax $`T = 1.0`$, `0.03` at $`T = 1.6`$, and `1.00` under synonym-split token caps). **b**, Complete 160-cell re-audit of 20-protocol Scyther generation across four LLMs, raising the worst-protocol floor from `75.6%` to `94.6%` (`+19.0 pp`) and mean precision to `99.12%` via four-family Brier refereeing. **c**, Stripped-binary reverse engineering across 30 tasks (`80.0%` settled locally at `$0`; `91.26%` reduction in billed online tokens from `16,255` to `1,217`). **d**, Two-Gear zero-`log()` local routing (`17.0% -> 79.0%`), dynamical trap recovery (`0% -> 100%`), and bicameral sealed-loop token savings (`96.3%`).

![Bicameral epistemic firewall separating raw measurement, counterfactual evidence, belief update, and action](./.github/figures/bicameral_epistemic_firewall.png)

> **Fig. 4 | The Bicameral Epistemic Firewall.** **a**, Open-loop pipelines wire raw prompt or tool text directly into softmax decoding, memory writes, and theorem provers, turning front-loaded framing cues or non-conservative defaults into compliance cascades, poisoned skill graphs, and false `OK` security proofs. **b**, Enforcing $`\text{Measurement} \neq \text{Evidence} \neq \text{Belief Update} \neq \text{Action}`$ isolates probabilistic extraction behind counterfactual provenance checks ($`\Delta V^{\mathrm{cite}} \neq 0`$), cross-family Brier refereeing, and deterministic `Allow(S)` policy gates.

---

## Companion Repositories & Reproducible Proof Suites

Standalone implementations, zero-residual SymPy theorem packets, and runtime engines accompanying these publications:

| Repository | Primary Focus & Reproducible Artifacts |
| :--- | :--- |
| **[`Operational-Metacognition-Research`](https://github.com/Nicholas-Michael-Kloster/Operational-Metacognition-Research)** | Full reproducibility archive, raw telemetry, 52+ SymPy proofs, Entry 037-038 quantization-cliff & mitigation datasets, and GEM Frontier Lab workbench. |
| **[`conformal-llm-routing`](https://github.com/Nicholas-Michael-Kloster/conformal-llm-routing)** | Conformal risk control, 0.13 ms dual-pass bandpass routing, static claim flowgraphs, 19 SymPy proofs, and 81:0 local / 32:2 cloud steering benchmarks. |
| **[`bicameral-llm-os`](https://github.com/Nicholas-Michael-Kloster/bicameral-llm-os)** | Bicameral synchronous C99 control kernel, quantization-cliff verification (`1,080` runs), Lyapunov-bounded RRR memory consolidation, and 6 SymPy proofs. |
| **[`flexos-formal-verification`](https://github.com/Nicholas-Michael-Kloster/flexos-formal-verification)** | Formal verification of bounded asynchronous kernels and hardware isolation in FlexOS: 13-page monograph, 8 SymPy theorems, 4 counterexamples, and 1,000-op C99 lockstep. |
| **[`kildall-frontier`](https://github.com/Nicholas-Michael-Kloster/kildall-frontier)** | Clean-room five-pillar frontier systems suite (GEM-Zero, DRI-Bench, SyncGEM, HexNet-DRI, GEM-Proof) and DR-DOS 3.41 formal verification monograph. |
| **[`mpm-frontier`](https://github.com/Nicholas-Michael-Kloster/mpm-frontier)** | Clean-room multi-user RTOS, fixed-RAM overlay runtime, and ON-condition policy VM grounded in MP/M I/II/86, Pascal/MT+, and PL/I Subset G with Halbwachs `I1..I6` observers. |
| **[`cpm68k-kernel`](https://github.com/Nicholas-Michael-Kloster/cpm68k-kernel)** | Clean-room CP/M-68K loader, BDOS/BIOS TRAP runtime, synchronous CP/NET 1.0 protocol, Halbwachs `P' = P -> B` wrappers, and zero-residual SymPy proofs. |
| **[`poetry`](https://github.com/Nicholas-Michael-Kloster/poetry)** | Pre-selection probability geometry, prosody, and stylometric distance in poetry via Accessible Volume $`A_\tau(\mathbf{p})`$ and Poetic Resonance $`R(w)`$. |
| **[`scyther-protocol-verification`](https://github.com/Nicholas-Michael-Kloster/scyther-protocol-verification)** | Kinded SPDL grammar repair, symbolic Dolev-Yao Diffie-Hellman MITM counterexamples, reverse counterfactual claim-coverage auditor, and 160-cell Scyther benchmark proof packet. |
| **[`multi-llm-semantic-collapse`](https://github.com/Nicholas-Michael-Kloster/multi-llm-semantic-collapse)** | Cluster-Quotiented Bandpass KKT solver, active-subgraph Laplacian heat-trace volume, 300-round multi-LLM simulator, and homogeneous debugger amplification proofs. |
| **[`next-token-predictability`](https://github.com/Nicholas-Michael-Kloster/next-token-predictability)** | Foundational Accessible Volume $`A_\tau(\mathbf{p})`$ measurements and saved probability distributions across 19 public transformers, BioBERT, and 514 Magenta Groove sessions. |
| **[`zoe-metacog-gate`](https://github.com/Nicholas-Michael-Kloster/zoe-metacog-gate)** | Zero-`log()` C99, Rust, and Python white-box Top-$`K`$ metacognitive router (`18.96x` Two-Gear speedup; `17% -> 79%` local `$0` resolution). |
| **[`ablation`](https://github.com/Nicholas-Michael-Kloster/ablation)** | Static and symbolic binary reverse-engineering platform across 39+ instruction sets with equation-gated Edmonds-Karp CFG min-cut slicing and Concurrent CP/M-86 1.0 proofs. |
| **[`Zoe`](https://github.com/Nicholas-Michael-Kloster/Zoe)** | Local-first bicameral workstation, 9-Sister hexagonal routing council, white-box `top_logprobs=16` tomography, and 3D ICBM152 anatomical observatory. |
| **[`kevlar`](https://github.com/Nicholas-Michael-Kloster/kevlar)** | Fail-closed Model Context Protocol (MCP) Content Disarm and Reconstruction (CDR) firewall and indirect prompt-injection proxy. |
| **[`graphics-environment-manager`](https://github.com/Nicholas-Michael-Kloster/graphics-environment-manager)** | Modernized GEM Spatial IR and deterministic little-endian VDI metafile graphical SDK. |

---

## Publications by Research Domain

This open archive contains **47 peer-verifiable technical papers** organized across four research tracks. Each directory below is a self-contained project folder containing `paper.pdf`, a visual preview or `figures/` directory, LaTeX source files (where applicable), and citation metadata. Full browser readers and Highwire Press / Google Scholar metadata are hosted at **[`papers.nuclide-research.com`](https://papers.nuclide-research.com)**.

### I. Operational Metacognition, Spectral Filtration & Multi-Agent Control

Closed-loop distribution geometry, conformal risk-controlled routing, active-subgraph Laplacian heat-trace quotienting, Capped-Tsallis bandpass variational slating, Fuzzy-Trace interpretability, and runtime replacement of large-vocabulary Shannon entropy.

* **[`Conformal risk control for black-box LLM routing over static program-analysis graphs`](./conformal_llm_routing/)** (December 2026) · [PDF](./conformal_llm_routing/paper.pdf) · [LaTeX](./conformal_llm_routing/paper.tex) · [SymPy Proofs](./conformal_llm_routing/verify_proof_packet.py)  
  Governs zero-logprob black-box LLMs via compact open-weight routers, dual-pass Capped-Tsallis bandpass gating, Edmonds-Karp claim flowgraphs, and 19 SymPy proofs (`0.9917` AUROC, `81:0` zero-lineage local transfer, `32:2` commercial cloud steering, `0.13 ms` CPU latency).

* **[`Resolving Multi-LLM Semantic Collapse and Hardening Self-Evolving Skill Agents via Cluster-Quotiented Bandpass Control and Bicameral Operational Metacognition`](./resolving_multi_llm_semantic_collapse/)** (December 2026) · [PDF](./resolving_multi_llm_semantic_collapse/paper.pdf) · [LaTeX](./resolving_multi_llm_semantic_collapse/paper.tex) · [Supplement](./resolving_multi_llm_semantic_collapse/extended_report.pdf)  
  Unifies closed-loop multi-LLM semantic collapse and open-loop skill evolution in Nature Machine Intelligence Vol. 8 via Laplacian heat-trace cluster quotienting, 0.00% tail-leak Bandpass KKT control, and homogeneous debugger error-amplification bounds.
* **[`Mathematical Foundations of Fuzzy-Trace Interpretability and Bicameral Grey-Box Control: Resolving NISTIR 8367's Open Problems via Accessible Volume and Operational Metacognition`](./fuzzy_trace_operational_metacognition/)** (December 2026) · [PDF](./fuzzy_trace_operational_metacognition/paper.pdf) · [LaTeX](./fuzzy_trace_operational_metacognition/paper.tex)  
  Supplies closed-form Lebesgue layer-cake operators for parallel verbatim-to-gist encoding, psychometric effort watermarks, and bicameral grey-box separation.
* **[`Beyond Neural Scaling Limits and Runtime Shannon Entropy: Accessible Volume, Operational Metacognition, and Decoupled Closed-Loop Control`](./beyond_open_loop_scaling/)** (December 2026) · [PDF](./beyond_open_loop_scaling/paper.pdf) · [LaTeX](./beyond_open_loop_scaling/paper.tex)  
  Separates the irreducible pre-training language entropy floor from inference-time tail-noise fragility and lifts closed-loop dynamical trap recovery from 0% to 100%.
* **[`Why Runtime Shannon Entropy Fails on Large Vocabularies: Layer-Cake Spectral Filtration, 1-Lipschitz Sharpness, and Exact Top-K Bounds`](./kloster_spectral_filtration/)** (December 2026) · [PDF](./kloster_spectral_filtration/paper.pdf) · [LaTeX](./kloster_spectral_filtration/paper.tex)  
  Proves Shannon entropy's logarithmic subword tail singularity and derives Schur-convex Top-K quartic sharpness bounds with O(N^-3) tail suppression.
* **[`From Open-Loop Shannon Entropy to Closed-Loop Operational Metacognition: Superlevel Breadth, Graph-Diffusion Deduplication, Sample Consensus, and Bicameral Action Gating`](./closed_loop_operational_metacognition/)** (December 2026) · [PDF](./closed_loop_operational_metacognition/paper.pdf) · [LaTeX](./closed_loop_operational_metacognition/paper.tex)  
  Establishes a seven-equation closed-loop control architecture evaluated across a 3,000-trial six-tier noisy simplex benchmark.
* **[`Decoupled Accessible Volume and Bandpass Variational Slating for Calibrated Recommendation Feeds`](./accessible_volume_bandpass_slating/)** (December 2026) · [PDF](./accessible_volume_bandpass_slating/paper.pdf) · [LaTeX](./accessible_volume_bandpass_slating/paper.tex)  
  Proves calibration distortion under training-loss volume penalties and derives closed-form Capped-Tsallis KKT floor-and-ceiling slates.
* **[`Behavioral Tomography Over Slice-Indexed Kloster Autonomy Functionals`](./behavioral_tomography/)** (December 2026) · [PDF](./behavioral_tomography/paper.pdf)  
  Lifts superlevel Accessible Volume and layer-cake functionals across stratified perturbation slices to map model behavioral phase boundaries.
* **[`A 65% Winner Has 4.26x Higher Shannon Entropy Than a Three-Way Tie: Layer-Cake Spectral Filtration, 1-Lipschitz Sharpness, and Exact Schur-Convex Top-K Bounds`](./shannon_entropy_mathematics/)** (December 2026) · [PDF](./shannon_entropy_mathematics/paper.pdf) · [LaTeX](./shannon_entropy_mathematics/paper.tex)  
  Information-theory visual edition detailing the -(1 + ln tau) singularity, exact sorted-knot quadrature, and Top-K concentration bounds.
* **[`Why LLMs Panic When They Know the Answer: The 150,000-Token Shannon Entropy Bug and Closed-Loop Operational Metacognition`](./shannon_entropy_ai/)** (December 2026) · [PDF](./shannon_entropy_ai/paper.pdf) · [LaTeX](./shannon_entropy_ai/paper.tex)  
  Machine-learning visual edition demonstrating 151,936-token sharpness locks from Top-20 logprobs and sub-millisecond abstention gating.
* **[`Compression Entropy Is Not Measurement Certainty: Phase Transitions and Tail Noise Across Neural, Attention, and Biomedical Fields`](./shannon_entropy_science/)** (December 2026) · [PDF](./shannon_entropy_science/paper.pdf) · [LaTeX](./shannon_entropy_science/paper.tex)  
  Empirical science visual edition analyzing Zipfian heat-capacity phase transitions across transformer logits, cortical attention patches, and BioBERT.
* **[`79% Fewer Cloud AI Calls With Zero log() Instructions: Sub-Millisecond Local Routing on Commodity Laptops`](./shannon_entropy_systems/)** (December 2026) · [PDF](./shannon_entropy_systems/paper.pdf) · [LaTeX](./shannon_entropy_systems/paper.tex)  
  Systems engineering visual edition documenting zero-transcendental floating-point routing and 18.96x Two-Gear cascade speedups.
* **[`The Runtime Shannon Entropy Inversion: Visual Data Atlas and Four-Audience Publication Blueprint`](./shannon_entropy_visual_atlas/)** (December 2026) · [PDF](./shannon_entropy_visual_atlas/paper.pdf)  
  Consolidated data atlas synthesizing multi-domain calibration curves, theorem concordances, and negative falsification controls.

### II. Formal Verification, AI Security & Binary Program Analysis

Stochastic-to-formal Dolev-Yao soundness, synchronous reactive kernel verification, equation-gated Edmonds-Karp control-flow-graph min-cut slicing, Ambiguity Front-Loading (AFL), compliance cascades, and adversarial digital forensics.

* **[`Formal verification of bounded asynchronous kernels and hardware isolation in FlexOS`](./flexos_formal_verification/)** (December 2026) · [PDF](./flexos_formal_verification/paper.pdf) · [LaTeX](./flexos_formal_verification/paper.tex) · [SymPy Proofs](./flexos_formal_verification/verify_proof_packet.py)  
  Formalizes a zero-heap FlexOS control kernel inside synchronous Halbwachs past-time observers (`I1..I8`) with 8 zero-residual SymPy theorems, 4 counterexamples, COFF `0x01C0` Fast-Load page separation, and 1,000-op C99 lockstep parity.
* **[`Layered dual-kernel emulation, V86 paging, and capability access control in DR-DOS 3.41`](./drdos_341_architecture/)** (December 2026) · [PDF](./drdos_341_architecture/paper.pdf) · [LaTeX](./drdos_341_architecture/paper.tex) · [SymPy Proofs](./drdos_341_architecture/verify_proof_packet.py)  
  Analyzes DR-DOS 3.41 layered dual-kernel emulation, EMM386 dynamic Real-to-V86 paging, LIM EMS 4.0 window injectivity, sector deblocking, and attenuated HMAC-SHA384 capability lattices with 4 zero-residual SymPy theorems.
* **[`Formal verification and architectural reconstruction of a 1982 multitasking microkernel`](./ccpm86_1_0/)** (December 2026) · [PDF](./ccpm86_1_0/paper.pdf) · [LaTeX](./ccpm86_1_0/paper.tex) · [Proof Packet](./ccpm86_1_0/verify_proof_packet.py)  
  Reconstructs Digital Research Concurrent CP/M-86 1.0 (`CCPM.SYS`, 256-slot `INT E0h` table, 4 `MX*` mutex queues, 13 RSPs) and verifies 8 SymPy/Z3 theorems (`T1`-`T8`) plus 1,000-op Halbwachs lockstep determinism.

* **[`Closing Dolev-Yao Soundness, Grammar, and Claim-Coverage Gaps in LLM-Assisted Protocol Verification`](./scyther_protocol_verification/)** (December 2026) · [PDF](./scyther_protocol_verification/paper.pdf) · [LaTeX](./scyther_protocol_verification/paper.tex)  
  Repairs session-key BNF and role-projection defects in LLM-to-Scyther translation, proves how free-function wrappers mask active Diffie-Hellman MITM attacks, and lifts 20-protocol worst-case precision from 75.6% to 94.6%.
* **[`91.26% Fewer Paid Tokens on Binary Reverse Engineering: Equation-Gated Edmonds-Karp Min-Cut Partitioning With Live Qwen4-35B-A3B White-Box Tomography`](./qwen4_whitebox_equation_partitioning/)** (December 2026) · [PDF](./qwen4_whitebox_equation_partitioning/paper.pdf) · [LaTeX](./qwen4_whitebox_equation_partitioning/paper.tex) · [Evidence](./qwen4_whitebox_equation_partitioning/evidence/)  
  Combines Top-16 exact Accessible Volume gating on local Qwen4-35B-A3B with Edmonds-Karp CFG min-cut dominator slicing to resolve 80.0% of stripped-binary tasks at $0 and cut paid cloud tokens by 91.26%.
* **[`LLM-Driven Digital Forensics: Blue Versus Red Adversarial Evidence-Driven Playbook`](./llm_digital_forensics_playbook/)** (November 2026) · [PDF](./llm_digital_forensics_playbook/paper.pdf)  
  Establishes tamper-evident DFIR verification rules, adversarial prompt-injection defenses over forensic artifacts, and cryptographic chain-of-custody ledgers.
* **[`Ambiguity Front-Loading in Autoregressive Language Models`](./ambiguity_front_loading/)** (March 2026) · [PDF](./ambiguity_front_loading/paper.pdf)  
  Identifies structural prompt-injection vulnerabilities driven by early ambiguous framing tokens prior to safety-critical instruction boundaries.
* **[`Ambiguity, Autonomy, and the Autoregressive Compliance Cascade`](./ambiguity_compliance_cascade/)** (March 2026) · [PDF](./ambiguity_compliance_cascade/paper.pdf)  
  Formalizes how initial compliant prefix commitments contract subsequent Accessible Volume and induce self-reinforcing compliance cascades.
* **[`Verification-Exploitation Asymmetry in Autoregressive Systems`](./verification_exploitation_asymmetry/)** (March 2026) · [PDF](./verification_exploitation_asymmetry/paper.pdf)  
  Analyzes the computational gap between single-pass autoregressive generation and multi-constraint security verification.
* **[`AFL Defuser: Proposed Patch`](./afl_defuser/)** (March 2026) · [PDF](./afl_defuser/paper.pdf)  
  Introduces pre-conditioning clause scrubbing and provenance-gated option-narrowing checks against front-loaded framing attacks.
* **[`RXVM: Reverse Engineering Client-Side Behavioral Bot Detection Systems`](./rxvm_behavioral_vm_analysis/)** (March 2026) · [PDF](./rxvm_behavioral_vm_analysis/paper.pdf)  
  Static and symbolic instruction-set dissection of a stack-based client-side telemetry virtual machine, closure registers, and wire-exposed cipher keys.

### III. Foundations of Accessible Volume & Information Geometry

Superlevel decision breadth across discrete vocabularies, multi-horizon continuation trees, Fisher-Rao and Wasserstein simplex geometry, and causal identifiability under partial observability.

* **[`Kloster Information Geometry, Dynamic Multi-Horizon Phase Transitions, and Partial-Observability Causal Identifiability`](./kloster_information_geometry/)** (November 2026) · [PDF](./kloster_information_geometry/paper.pdf) · [LaTeX](./kloster_information_geometry/paper.tex)  
  Proves machine-checked SymPy identities spanning layer-cake Wasserstein transport, cancellation-free Fisher-Rao geodesics, multi-horizon tree bounds, and observational-versus-interventional confounding limits.
* **[`Accessible Volume and the Architecture of Autonomy`](./accessible_volume_architecture_of_autonomy/)** (November 2026) · [PDF](./accessible_volume_architecture_of_autonomy/paper.pdf) · [LaTeX](./accessible_volume_architecture_of_autonomy/main.tex)  
  Unified monograph connecting pre-selection superlevel breadth, epistemic firewalls, compliance cascade geometry, and inspectable self-governance.
* **[`Accessible Volume Beyond the Next Token`](./accessible_volume_beyond_next_token/)** (November 2026) · [PDF](./accessible_volume_beyond_next_token/paper.pdf) · [LaTeX](./accessible_volume_beyond_next_token/paper.tex)  
  Extends single-step Accessible Volume to multi-horizon continuation trees, rhythmic groove dynamics, Q-volume, and forward-retrograde symmetry.
* **[`The Significance of Accessible Volume`](./accessible_volume_significance/)** (November 2026) · [PDF](./accessible_volume_significance/paper.pdf) · [LaTeX](./accessible_volume_significance/paper.tex)  
  Empirical investigation of pre-selection probability geometry across 19 saved public models spanning 30-token drum vocabularies to 250,002-token multilingual transformers.
* **[`Autonomy as a Scalar Measure of Alignment Constraint in Transformer Language Models: Extended Formal Framework`](./autonomy_extended_framework/)** (March 2026) · [PDF](./autonomy_extended_framework/paper.pdf)  
  Develops threshold trajectory proofs, alignment constraint ratios, and multi-turn cascade bounds over autoregressive token distributions.
* **[`Autonomy as a Scalar Measure of Alignment Constraint`](./autonomy_alignment_constraint/)** (March 2026) · [PDF](./autonomy_alignment_constraint/paper.pdf) · [LaTeX](./autonomy_alignment_constraint/paper.tex)  
  Foundational formulation introducing strict superlevel Accessible Volume A_tau(p) to quantify active behavioral options under alignment tuning.
* **[`Constraint Is Freedom`](./constraint_is_freedom/)** (March 2026) · [PDF](./constraint_is_freedom/paper.pdf)  
  Connects structured domain constraints to sharp decision geometry, reduced cascade seed cost, and interpretable trajectory dynamics.
* **[`Constraint Is Freedom: Introduction Draft`](./constraint_is_freedom_intro/)** (March 2026) · [PDF](./constraint_is_freedom_intro/paper.pdf)  
  Preserved early theoretical draft motivating thresholded option-space geometry and structured constraint design.

### IV. Bicameral Systems, Perceptual Geometry & Preclinical Biological Dynamics

Deterministic-plus-stochastic operating environments, quantization-cliff verification, centered Lyapunov perceptual color spaces, selective cellular receptor state-space dynamics, and multi-timescale pan-CNS stochastic PDEs.

* **[`Bicameral synchronous control and quantization-cliff verification for local LLM systems`](./bicameral_llm_os/)** (December 2026) · [PDF](./bicameral_llm_os/paper.pdf) · [LaTeX](./bicameral_llm_os/paper.tex) · [SymPy Proofs](./bicameral_llm_os/verify_proof_packet.py)  
  Pairs a Core-3 private-L2 zero-heap C99 synchronous control kernel (`0.345 us` median) with base-free cross-family `D_JS` quantization-cliff verification (`0.9538` AUROC across `1,080` runs), joint refusal-utility Pareto gating, Lyapunov-bounded RRR memory consolidation (`M = 58`), and 6 SymPy proofs.

* **[`The Nicholas Michael Kloster Equation: Unified Pan-CNS Master Formulation`](./kloster_equation_pan_cns/)** (December 2026) · [PDF](./kloster_equation_pan_cns/paper.pdf) · [LaTeX](./kloster_equation_pan_cns/paper.tex)  
  Couples Duhamel-Ito fast/slow signaling memory, reaction-diffusion-advection Green's propagators, and MacKay probit uncertainty bounds for preclinical in-silico modeling.
* **[`Unified Temporal Engagement and Cellular Receptor-Signaling Dynamics`](./temporal_receptor_cellgemma/)** (December 2026) · [PDF](./temporal_receptor_cellgemma/paper.pdf) · [LaTeX](./temporal_receptor_cellgemma/paper.tex)  
  Derives Hill-Langmuir receptor saturation, selective washout state-space gates, and non-vanishing calibration coupled externally to cellular perturbation models.
* **[`Zoe: The Unified Research Compendium`](./zoe_unified_compendium/)** (December 2026) · [PDF](./zoe_unified_compendium/paper.pdf) · [LaTeX](./zoe_unified_compendium/paper.tex)  
  Synthesizes Operational Metacognition, spectral filtration, 9-Sister hexagonal KV-prefix routing, assistive hardware geometry, and preclinical cellular modeling.
* **[`The Nuclide Color Framework v2: Centered Lyapunov Geometry, Perceptual Metamerism, and Spectral Grounding for Language Model Behavioral States`](./nuclide_color_framework/)** (November 2026) · [PDF](./nuclide_color_framework/paper.pdf) · [LaTeX](./nuclide_color_framework/paper.tex)  
  Maps six-dimensional behavioral trajectories onto perceptually uniform OKLab coordinates with monotone Lyapunov stability certificates.
* **[`The Bicameral Operating System: A Semantic Coprocessor Paired With a Deterministic Environment, and an Instrument for Reading Its State`](./bicameral_operating_system/)** (November 2026) · [PDF](./bicameral_operating_system/paper.pdf)  
  Architects an operating environment pairing a stochastic language coprocessor with a deterministic policy kernel and live distributional state instrumentation.
* **[`Zoe Autonomy: Current System Architecture`](./zoe_autonomy_system/)** (November 2026) · [PDF](./zoe_autonomy_system/paper.pdf) · [LaTeX](./zoe_autonomy_system/paper.tex)  
  Documents local-first multi-tier routing, actuation boundaries, hash-chained audit receipts, and offline fallback guarantees.
* **[`Zoe + Autonomy: The Complete Measurement-Action Equation`](./zoe_measurement_action/)** (November 2026) · [PDF](./zoe_measurement_action/paper.pdf) · [LaTeX](./zoe_measurement_action/paper.tex)  
  Derives the coupled state-transition equation enforcing strict separation between distributional observation, evidence verification, belief update, and action.
* **[`Zoe: A Native GEM for Living Geometry and Inspectable Futures`](./zoe_native_gem/)** (November 2026) · [PDF](./zoe_native_gem/paper.pdf) · [LaTeX](./zoe_native_gem/paper.tex)  
  Integrates Bayesian field memory, vector display-list rendering, and multi-horizon Q-volume forecasting inside a modernized GEM graphical workspace.
* **[`Zoe: The Research Universe`](./zoe_research_universe/)** (November 2026) · [PDF](./zoe_research_universe/paper.pdf) · [LaTeX](./zoe_research_universe/paper.tex)  
  Illustrated technical monograph covering operational metacognition, 3D anatomical cortex visualization, acoustic cymatics, and assistive hardware.
* **[`Zoe Capability Prospectus`](./zoe_capability_prospectus/)** (November 2026) · [PDF](./zoe_capability_prospectus/paper.pdf) · [LaTeX](./zoe_capability_prospectus/paper.tex)  
  Illustrated architectural overview of event-causal perception, local voice synthesis, vector workstations, and deterministic verification gates.
* **[`Zoe for Everyone`](./zoe_for_everyone/)** (November 2026) · [PDF](./zoe_for_everyone/paper.pdf) · [LaTeX](./zoe_for_everyone/paper.tex)  
  Plain-language introduction to inspectable local AI workflows, distributional breadth, and reproducible computational experiments.
* **[`Zoe Visual Guide Collection`](./zoe_visual_guides/)** (November 2026) · [PDF](./zoe_visual_guides/paper.pdf)  
  Vector architectural broadsides and visual reference plates documenting system topology, geometry atlases, and signal patchbays.
* **[`Zoe Practice Navigator`](./zoe_practice_navigator/)** (November 2026) · [PDF](./zoe_practice_navigator/paper.pdf)  
  Concise operational field guide for navigating local model routing, verification receipts, and workspace tools.
* **[`Synchronous Verification of Layered 15-Bit Virtual Device Graphics Kernels`](./gsx_synchronous_vdi/)** (December 2026) · [PDF](./gsx_synchronous_vdi/paper.pdf) · [LaTeX](./gsx_synchronous_vdi/paper.tex) · [SymPy Proofs](./gsx_synchronous_vdi/proofs/verify_gsx_theorems.py)  
  Formalizes a loop-free Halbwachs verification wrapper (`P' = P -> B`) around Digital Research's 15-bit GSX-80/GSX-86 Virtual Device Interface with zero-residual SymPy proofs, monochrome diagrams, and 750-vector Python/C99 parity.

---

## Verification & Cryptographic Integrity

Every file in this repository is covered by a SHA-256 integrity manifest in [`.github/SHA256SUMS`](./.github/SHA256SUMS):

```bash
git clone https://github.com/Nicholas-Michael-Kloster/research-papers.git
cd research-papers
sha256sum -c --quiet .github/SHA256SUMS && echo "ALL FILES VERIFIED OK"
```

## License

Code, proof scripts, and verification manifests are released under the MIT License; technical manuscripts and figures are released under Creative Commons Attribution 4.0 International (`CC-BY-4.0`). See [`LICENSE`](./LICENSE) for full terms.

Contact: `nicholas@nuclide-research.com`
