**NUCLIDE RESEARCH PUBLICATION** · March 2026

# RXVM: Reverse Engineering Amazon's Client-Side Behavioral Bot Detection System

**Nicholas Michael Kloster**  
[Nuclide Research](https://www.nuclide-research.com/research) · `nicholas@nuclide-research.com`

**[Download PDF (`paper.pdf`, 12 pp., 0.24 MB)](./paper.pdf)** · **[Web Reader](https://papers.nuclide-research.com/rxvm-client-side-behavioral-vm-analysis/)** · **[Companion Code (`ablation`)](https://github.com/Nicholas-Michael-Kloster/ablation)** · **[All Publications](../README.md)**

---

## Abstract

We present a comprehensive reverse engineering of RXVM, Amazon's proprietary bytecode virtual machine embedded in every amazon.com product page. RXVM executes 15 obfuscated bytecode payloads in the browser to silently collect behavioral telemetry, fingerprint automation tools, and run a client-side neural network that scores each session as human or bot. We fully disassemble all 15 payloads, extract the complete architecture and weights of the A10 behavioral scoring model (a 31-input, three-layer neural network), decrypt the rxc= telemetry cookie, and document the AES-128-CBC and RC4 encryption pipeline used to exfiltrate data to Amazon's servers. We further identify a payload specifically targeting AI browsing agents, including a regular-expression scan for Perplexity AI's browser extension. Our analysis reveals that the RC4 encryption key for the rxc= cookie is shipped in plaintext within the cookie itself, making all collected telemetry trivially decryptable by any observer. We release a complete disassembler, cookie decryptor, and neural network reimplementation. This work raises significant questions about transparency, user consent, and the technical arms race between e-commerce platforms and automated browsing agents.

---

## Visual Overview

![Manuscript preview for RXVM: Reverse Engineering Amazon's Client-Side Behavioral Bot Detection System](./preview.png)

---

## Directory Contents

* [`paper.pdf`](./paper.pdf) - Compiled manuscript (12 pages, 0.24 MB)
* [`preview.png`](./preview.png) - Two-page manuscript and figure overview card

## Citation

```bibtex
@techreport{kloster2026_rxvm_behavioral_vm_analysis,
  title       = {RXVM: Reverse Engineering Amazon's Client-Side Behavioral Bot Detection System},
  author      = {Kloster, Nicholas Michael},
  institution = {Nuclide Research},
  year        = {2026},
  month       = {mar},
  url         = {https://papers.nuclide-research.com/rxvm-client-side-behavioral-vm-analysis/}
}
```
