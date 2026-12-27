# Formal verification and architectural reconstruction of a 1982 multitasking microkernel

**Nicholas Michael Kloster** · December 2026

Reconstructs the complete binary architecture of Digital Research Concurrent CP/M-86 1.0 (1982) from two untouched 160 KiB ImageDisk floppy archives and formalizes its scheduling, mutual-exclusion, paragraph-allocation, virtual-console, and software-interrupt invariants inside a loop-free Halbwachs synchronous reactive microkernel verified across eight SymPy and Z3 theorems (`T1`-`T8`, exact zero symbolic residual) and a deterministic 1,000-operation lockstep run.

Companion repository: [`Nicholas-Michael-Kloster/ablation`](https://github.com/Nicholas-Michael-Kloster/ablation) (`docs/papers/ccpm86-1.0/` and `ablation/ccpm86/`)

```text
  INT E0h? (256-slot SYSDAT+00A0h) --> [ P: SUP + RTM + MEM + CIO + BDOS ]
                                                     |
                                            Halbwachs Observer B
                                   (never_deadlock, never_orphan_mutex,
                                    never_mem_overlap, never_vc_overflow)
                                                     |
                                                    OK!
```

## Mechanized Theorems (`T1`-`T8`, SymPy + Z3 Zero Residual)

- `T1`: `SUP` 256-slot `INT E0h` dispatch totality and module-presence mask (`043Fh`) fail-closed safety.
- `T2`: Strict `MX*` lock hierarchy (`MXLoad`, `MXcli`, `MXmemory`, `MXdisk`) deadlock freedom (`v1` Z3 deadlock witness -> `v2` cycles 2-4 UNSAT).
- `T3`: `ABORT` RSP bounded mutex release and waiter handoff (`never_orphan_mutex`).
- `T4`: `MEM` disjoint paragraph allocation and exact paragraph conservation (`z3_overlap_unsat`).
- `T5`: `CIO` virtual-console `BUFFERED` ring bound and `DYNAMIC` foreground liveness.
- `T6`: `RTM` System Flag single-waiter exclusion and overrun detection.
- `T7`: Track-0 128 KiB boot floor vs. `CCPM.SYS` (`0x1742`, 95,264 B) footprint and `ASM86` TPA impossibility on 128 KiB machines.
- `T8`: Deterministic 1,000-operation Halbwachs kernel lockstep equivalence (`0` divergences, `23` lock-order inversions caught, `5` aborts verified).

## Contents & Failure Boundaries

- [`paper.pdf`](./paper.pdf) and [`paper.tex`](./paper.tex): Single-column LaTeX monograph.
- [`figures/`](./figures/): Four monochrome architectural and empirical figures (`fig1`..`fig4`).
- [`verify_proof_packet.py`](./verify_proof_packet.py) and [`evidence/proof_packet_receipt.json`](./evidence/proof_packet_receipt.json): Proof packet verifier (requires the `ablation.ccpm86.formal_verify` module from [`ablation`](https://github.com/Nicholas-Michael-Kloster/ablation)) and canonical SHA-384 receipt.
- Zero proprietary Digital Research code, manuals, or floppy images are distributed. Hardware execution findings document exact 1981 hardware-interface boundaries (missing `55AAh` boot signature, SeaBIOS `06F00h` stack collision, and direct-FDC read limits).

Non-clinical computational research (`advisory_only=True`, `clinical_action_authorized=False`, `cure_claim=False`, `wet_lab_validation_required=True`, `sentience_claimed=False`, `zoe_clone_claimed=False`, `l5_agi_qualified=False`).
