# Synchronous Verification of Layered 15-Bit Virtual Device Graphics Kernels

This paper formalizes a loop-free Halbwachs synchronous verification wrapper (`P' = P -> B`) around Digital Research's 15-bit integer GSX-80/GSX-86 Virtual Device Interface, proving exact 16-bit `MulDiv` bounds, GKS Level 0a state safety, and closed-loop Tektronix 4014 wire bijection.

```text
  TRAP? (INT 0xE0 CL=115) --> [ P: GDOS + GKS 0a ] --state!-> [ B: I1..I6 + pre() ] --> OK! / PREEMPT!
                                        |
                                        +--> 15-bit NDC [0..32767] -> 5 Live GIOS Backends
```

## Reproducible Proof & Build

```bash
/home/cowboy/security-tools/bin/python3 proofs/verify_gsx_theorems.py
/home/cowboy/security-tools/bin/python3 scripts/generate_figures.py
pdflatex -interaction=nonstopmode -halt-on-error paper.tex && pdflatex -interaction=nonstopmode -halt-on-error paper.tex
sha384sum -c SHA384SUMS.txt
```

## Failure Boundary

The synchronous wrapper enforces syntactic, state-ordering, and fixed-point arithmetic invariants (`I1..I6`), not semantic correctness of user chart values or host execution of legacy 8080/8086 machine binaries. Proprietary 1982-1983 DRI/GSS files are excluded.

## Deterministic Verification

Run `sha384sum -c SHA384SUMS.txt` and `python3 proofs/verify_gsx_theorems.py` to confirm zero symbolic residual across all theorems and counterexamples.
