# Conformal risk control for black-box LLM routing over static program-analysis graphs

**Nicholas Michael Kloster** · December 2026

Compact local open-weight models estimate a zero-logprob black-box LLM's decision uncertainty, steer frozen larger local and commercial cloud models upward at inference time without weight edits, and bound free-form and multi-turn claim error. This folder contains the compiled manuscript ([`paper.pdf`](./paper.pdf)), LaTeX source ([`paper.tex`](./paper.tex)), six publication figures ([`figures/`](./figures/)), the standalone 19-result SymPy proof packet ([`verify_proof_packet.py`](./verify_proof_packet.py)), and its SHA-384 receipt ([`evidence/proof_packet_receipt.json`](./evidence/proof_packet_receipt.json)).

Companion repositories:
- Standalone paper repo: [`Nicholas-Michael-Kloster/conformal-llm-routing`](https://github.com/Nicholas-Michael-Kloster/conformal-llm-routing)
- Full telemetry & reproducibility archive: [`Nicholas-Michael-Kloster/Operational-Metacognition-Research`](https://github.com/Nicholas-Michael-Kloster/Operational-Metacognition-Research)

## Abstract

Black-box large language models (LLMs) are widely routed across multi-model pipelines, yet deployed routers lack finite-sample risk guarantees when target APIs withhold token log-probabilities. Uncalibrated heuristics degrade strong targets when correlated smaller models outvote them and ignore static dependency structure across generated claims. We present a conformal risk-control, selective routing, and inference-time steering architecture that governs frozen black-box LLMs via compact local open-weight models and static program-analysis claim graphs without reading target log-probabilities or modifying weights. The system combines dual-pass Capped-Tsallis bandpass routing, meta-labeled no-trade gating, Edmonds-Karp claim flowgraph min-cuts, Cooper-Harvey-Kennedy dominator taint quarantine, simultaneous multi-family entity collision, and a six-state reactive control kernel verified by past-time synchronous observers. Nineteen machine-checked symbolic proofs establish marginal risk control, upstream single-expert recovery, zero-lineage enrichment odds thresholds, fake-entity collision decay, orthogonal weight non-identifiability, and modular kernel safety with a three-state weak-bisimulation quotient, paired with nine counterexamples. Across eight benchmarks, sixteen local models (nine vendor families), and four commercial cloud endpoints, the router predicts zero-logprob 26B errors at 0.9917 AUROC, lifts live 26B accuracy on 300 hard queries from 53.7% to 70.7% (+51 rescues, p = 4.27e-11), transfers across five zero-lineage local architectures at 81:0 rescues (450 queries, 50.0% silent), steers two commercial cloud providers at 32:2 (270 queries, p = 6.94e-8), raises free-form claim F1 from 0.602 to 0.881, and cuts multi-turn error latching by 83.3% to 100.0% at 0.13 ms router CPU latency.

## Deterministic Verification

```bash
python3 verify_proof_packet.py
```

Non-clinical computational research (`advisory_only=True`, `clinical_action_authorized=False`, `cure_claim=False`, `wet_lab_validation_required=True`, `sentience_claimed=False`, `zoe_clone_claimed=False`, `l5_agi_qualified=False`).
