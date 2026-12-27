# Formal verification of bounded asynchronous kernels and hardware isolation in FlexOS

**Nicholas Michael Kloster** · December 2026

A zero-heap FlexOS control kernel wrapped in synchronous past-time observers bounds interrupt-to-callback drain latency, preserves 31-bit event subsets, enforces hardware privilege and network locality walls, and couples directly to exact-quadrature metacognition metrics across eight machine-checked SymPy theorems and four counterexamples. This folder contains the compiled 13-page manuscript ([`paper.pdf`](./paper.pdf)), LaTeX source ([`paper.tex`](./paper.tex)), five monochrome Halbwachs vector figures ([`figures/`](./figures/)), the standalone SymPy verifier ([`verify_proof_packet.py`](./verify_proof_packet.py)), and its SHA-384 receipt ([`evidence/proof_packet_receipt.json`](./evidence/proof_packet_receipt.json)).

Companion repository: [`Nicholas-Michael-Kloster/flexos-formal-verification`](https://github.com/Nicholas-Michael-Kloster/flexos-formal-verification)

```text
+---------------------------------------------------------------------------+
| P' (Halbwachs Verification Wrapper)                                       |
|                                                                           |
|  IRQ?, SVC?,   +------------------------+        +---------------------+  |
|  NET?, V86? -->| P: FlexOS Kernel (PL0) |------->| B: Past-Time Safety |-----> OK!
|                |  64-slot ASR, 31b EVB  | state, |   Observers I1..I8  |  |
|                |  RWED, W^X, sm: mid=0  | masks  |   (never, since)    |  |
|                +-----------+------------+        +----------+----------+  |
|                            ^                                |             |
|                            |           pre(state)           | CANCEL! /   |
|                            +--------------------------------+ PREEMPT!    |
+---------------------------------------------------------------------------+
```

## Mechanized Theorems and Counterexamples

- **Theorems (`T1`-`T8`, exact zero residual in SymPy 1.14.0):**
  - `T1`: Bounded ISR-to-ASR and `NEXTASR` drain latency (`<= min(N * L, 64) * t_max`, zero heap growth).
  - `T2`: 31-bit EVB subset invariants (`p_evwait <= p_evbits`, `p_evflg <= p_evbits`) and `O(k)` `TZCNT`/`BLSR` scan.
  - `T3`: Authentic `wmex.h` 16-bit `RWEDMask` Boolean lattice (`0x088F`) and `A_REDUCE` deflationary monotonicity.
  - `T4`: Two-ring `PL0`/`PL3` `W^X` non-overlap and 64-bit wraparound-safe `mrange()` non-interference.
  - `T5`: FlexNet `sm:` `mid == 0` locality firewall and `128 B/op` bounded `NOIP` memory pool.
  - `T6`: FlexOS 386 COFF `0x01C0` Fast-Load 4 KiB page separation (`align4k(0x1000 + 0x11c78) + align4k(0x1000) = 0x14000`, `0`-byte residual).
  - `T7`: 80386 V86/DAE `CPL = 3, IOPL < 3` containment over `[0, 0x10FFEF]` (`272` pages).
  - `T8`: Kloster Operational Metacognition `A_tau`, `Phi_4`, and Theorem 15 `D_K` coupling via exact sorted-knot Lebesgue quadrature and zero-mutation `pi:` `A_NODESCT` peeks.
- **Counterexamples (`E1`-`E4`):** cyclic `NEXTASR` starvation (`E1`), inverted `RWEDMask` nibble leak (`E2`), unbounded `NOIP` pool flood (`E3`), and `IOPL = 3` V86 interrupt escape (`E4`).

## Scope and Deterministic Verification

Contains zero proprietary Digital Research source code, binaries, or manuals. Run `python3 verify_proof_packet.py` to confirm zero symbolic residual across all 8 theorems and 4 counterexamples.

Non-clinical computational research (`advisory_only=True`, `clinical_action_authorized=False`, `cure_claim=False`, `wet_lab_validation_required=True`, `sentience_claimed=False`, `zoe_clone_claimed=False`, `l5_agi_qualified=False`).
