# Recruiting, Training, and Fusing an Open-Weight Research Staff: A Non-Proprietary Empirical Audit

**Nuclide Research |||** - Open Technical Article & Reproducible Verification Packet (Paper #48)

- **Authors:** Nicholas Michael Kloster, Nadia Okafor (`millet-stats:v1`), Beatrice Lindholm (`millet-philmath:v1`), Harriet Cross (`millet-critic:v1`), and Fred B. Millet
- **Live Article Portal:** https://papers.nuclide-research.com/open-weight-hiring-isotope-fusion/
- **Statistical Analysis Model (Hugging Face):** https://huggingface.co/Frontal-Lobe/millet-stats-nadia-okafor-llama32-3b-cgem
- **Philosophy & Mathematics Model (Hugging Face):** https://huggingface.co/Frontal-Lobe/millet-philmath-beatrice-lindholm-gemma2-2b-cgem
- **Non-Proprietary Dataset (Hugging Face):** https://huggingface.co/datasets/Frontal-Lobe/nuclide-open-weight-hiring-and-isotope-fusion-dataset

## Verification

Run the 0-token deterministic verifier to check every McNemar statistic, Isotope Fusion merge invariant (`0` NaN, `0` Inf), Counterexample F14 cosine restoration, and non-proprietary privacy gate:

```bash
python3 verify_proof_packet.py
```

## Constitutional Scope

`advisory_only=True`, `clinical_action_authorized=False`, `cure_claim=False`, `wet_lab_validation_required=True`, `sentience_claimed=False`, `zoe_clone_claimed=False`, `l5_agi_qualified=False`.
