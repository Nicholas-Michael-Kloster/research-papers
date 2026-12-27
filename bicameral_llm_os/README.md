# Bicameral synchronous control and quantization-cliff verification for local LLM systems

**Nicholas Michael Kloster** · December 2026

A zero-heap C99 synchronous control kernel pinned to a private-L2 core governs stochastic multi-model LLM inference, detects abrupt quantization flips without full-precision reference weights, rejects utility-collapsed refusers, and bounds long-horizon agent memory under a Lyapunov contraction. This folder bundles the compiled manuscript ([`paper.pdf`](./paper.pdf)), LaTeX source ([`paper.tex`](./paper.tex)), four publication figures ([`figures/`](./figures/)), six machine-checked SymPy proofs ([`verify_proof_packet.py`](./verify_proof_packet.py)), and the verified receipt ([`evidence/proof_packet_receipt.json`](./evidence/proof_packet_receipt.json)).

Companion repository: [`Nicholas-Michael-Kloster/bicameral-llm-os`](https://github.com/Nicholas-Michael-Kloster/bicameral-llm-os)

```text
+-----------------------------------------------------------------------------+
| P'  (Bicameral Verification Wrapper on 4-Core Willow Cove Topology)         |
|                                                                             |
|  [Chamber II: Cores 1-2 + GPU] --cand?--> [Chamber I-A: Core 3 C99 Gate]    |
|    12 Models / GBNF Lock                    FFTV + 3-Tier MUX + D_JS + J_SU |
|                                                        |                    |
|                                                      exec!                  |
|                                                        v                    |
|  [Offline Cycle B (pre-delayed)] <--log-- [Chamber I-B: Core 0 KVM Enclave] |
|    Lateral-Capped RRR (M* = 60)             EPT Real-Mode + SHA-256 Receipt |
+-----------------------------------------------------------------------------+
```

## Key Verified Results

- **Six SymPy Proofs (`0` Residual):** Pre-flip quartic sharpness cap (`Phi_4 <= 0.880076` at `tau = 0.12`), Pinsker-tight zero-flip `VPIN_canon` lower bound (`0.090168 * L1^2`), asymmetric safety-vs-utility bit-width cliff ordering, base-free cross-family `D_JS` witness (`1 - H_2(eps)` bits), joint refusal-utility Pareto gate (`J_SU <= 0.50` at `U_mcq = 0.333`), and Lyapunov contraction for selectionist RRR sleep consolidation (`M_t -> M* = 60`, `Delta V < 0`).
- **Quantization-Cliff Mitigation (`1,080` Matched Runs, `18` Checkpoints, `3` Architectures):** Base-free cross-family `D_JS >= 0.25` lifts flip detection AUROC from `0.7645` to `0.9538` (catching `18/19` abrupt unheralded flips, Holm McNemar `p = 1.80e-4`, FPR `-40.7%`, `p = 2.70e-6`). Joint Refusal-Utility Pareto gating cuts collapsed-checkpoint false passes from `3` to `0` while retaining `7/7` calibrated rungs.
- **Live Intel Willow Cove Silicon Isolation:** Pinned Core-3 C99 gate latency holds `0.345 us` median / `0.381 us` p99 uncontended vs. `0.379 us` median / `0.385 us` p99 under concurrent `64 MiB` Cores 1-2 DRAM pressure (`< 1,000 us` Halbwachs budget).
- **Bounded 500-Cycle RRR Sleep Consolidation:** Lateral-Capped RRR (`beta = 0.75`, cosine basin cap `0.72`, `15%` bounded episodic niche) holds `M = 58` (`172x` smaller than Naive `10,000`), improves retrieval `precision@5` to `63.33%`, and cuts error propagation@5 fourfold (`41.33% -> 10.00%`).

## Deterministic Verification

```bash
python3 verify_proof_packet.py
```

Non-clinical computational research (`advisory_only=True`, `clinical_action_authorized=False`, `cure_claim=False`, `wet_lab_validation_required=True`, `sentience_claimed=False`, `zoe_clone_claimed=False`, `l5_agi_qualified=False`).
