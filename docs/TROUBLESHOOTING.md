# Incident Triage & Troubleshooting Runbook — Mechanistic Interpretability & SAE Steering Studio

> **Severity Tier:** P1 - P3 SRE Operational Runbook  
> **Maintainer:** Talari Pradeep (Platform Architecture)

---

## Common Incident Signatures

### Incident 1: `Cosine Reconstruction Collapse (<0.80)`
- **Symptom & Alert:** Pipeline telemetry breaches critical threshold or logs failure signature.
- **Root Cause Analysis:** Sparsity hyperparameter k set too low (e.g. k=4), choking information capacity.
- **Standard Operating Remediation:**
  ```bash
  # Step 1: Diagnose current state
  python main.py --diagnose

  # Step 2: Remediate configuration
  Increase Top-K sparsity parameter to k=32 or k=64 to restore representation capacity.
  ```


### Incident 2: `Perplexity Degradation Upon Steering`
- **Symptom & Alert:** Pipeline telemetry breaches critical threshold or logs failure signature.
- **Root Cause Analysis:** Feature clamping multiplier set excessively high (>10.0x), injecting out-of-distribution vectors.
- **Standard Operating Remediation:**
  ```bash
  # Step 1: Diagnose current state
  python main.py --diagnose

  # Step 2: Remediate configuration
  Bound feature multiplier to [-4.0x, +3.0x] range to preserve linguistic coherence.
  ```


---

## Emergency Escalation Protocol
1. **L1 Triage:** Verify pod status via `kubectl get pods -l app=mechanistic-interpretability`.
2. **L2 Deep Dive:** Check container logs via `kubectl logs -l app=mechanistic-interpretability --tail=100`.
3. **L3 Incident Lead:** Contact `pradeeptalari14@gmail.com` for critical containment breaches.
