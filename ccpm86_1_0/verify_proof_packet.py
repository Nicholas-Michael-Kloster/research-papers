#!/usr/bin/env python3
"""Offline deterministic verifier for the Concurrent CP/M-86 1.0 SymPy/Z3 Proof Packet.

Runs all 8 formal theorems (T1-T8) and the 1,000-op Halbwachs kernel lockstep
from `ablation.ccpm86.formal_verify`, asserts zero symbolic residual across all
theorems, and writes `evidence/proof_packet_receipt.json`.
"""
from __future__ import annotations

import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
REPO_ROOT = HERE.parents[2]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from ablation.ccpm86.formal_verify import run_all_formal_proofs


def main() -> int:
    report = run_all_formal_proofs(lockstep_ops=1000, seed=20261227)
    assert report["all_passed"], f"Proof failure: {report}"
    assert report["all_zero_sympy_residual"], "Non-zero SymPy residual detected"
    assert report["passed_theorems"] == 8, f"Expected 8 theorems, got {report['passed_theorems']}"

    ev_dir = HERE / "evidence"
    ev_dir.mkdir(parents=True, exist_ok=True)
    out_path = ev_dir / "proof_packet_receipt.json"
    out_path.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")

    print(
        f"PROOF_PACKET_OK | theorems={report['passed_theorems']}/{report['total_theorems']} | "
        f"zero_residual={report['all_zero_sympy_residual']} | sha384={report['receipt_sha384'][:24]}..."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
