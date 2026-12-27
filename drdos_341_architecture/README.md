# Layered Dual-Kernel Emulation, V86 Paging, and Capability Access Control in DR-DOS 3.41

**Nicholas Michael Kloster** · December 2026

This monograph analyzes the layered architecture of DR-DOS 3.41 across empirical static triage, headless QEMU i386 telemetry, and clean-room synchronous reactive models. It pairs a `v1 -> flaw -> v2` formal verification framework with four SymPy zero-residual theorems covering sector deblocking, LIM EMS 4.0 window injectivity, finite handle-and-lock conservation, and attenuated HMAC-SHA384 capability lattices.

Companion repository: [`Nicholas-Michael-Kloster/kildall-frontier`](https://github.com/Nicholas-Michael-Kloster/kildall-frontier) (`papers/drdos-341-architecture/` and `src/drdos_cleanroom/`)

```text
  EMM386 / DRBIOS ---> [ DRBDOS: PCMODE || FDOS ] <--- COMMAND / Utilities
                               |
                        Halbwachs Observer B
                    (never leak / never dirty evict)
                               |
                              OK
```

## Contents

- [`paper.pdf`](./paper.pdf) and [`paper.tex`](./paper.tex): Publication-grade single-column LaTeX manuscript.
- [`figures/`](./figures/): Four monochrome symmetric Halbwachs figures (`fig1`..`fig4`, PDF and 300-DPI PNG).
- [`verify_proof_packet.py`](./verify_proof_packet.py): Machine-checks Theorems 1-4 in SymPy to exact zero symbolic residual and verifies [`evidence/proof_packet_receipt.json`](./evidence/proof_packet_receipt.json).

## Scope and Deterministic Verification

Contains zero proprietary Digital Research source code, disassembly listings, or binary payloads; formal invariants hold under stated assumptions (`A1-A4`), while unisolated 16-bit real-mode memory overwrites and self-modifying TSR hooks fall outside the verified boundary.

```bash
python3 verify_proof_packet.py
```

Non-clinical computational research (`advisory_only=True`, `clinical_action_authorized=False`, `cure_claim=False`, `wet_lab_validation_required=True`, `sentience_claimed=False`, `zoe_clone_claimed=False`, `l5_agi_qualified=False`).
