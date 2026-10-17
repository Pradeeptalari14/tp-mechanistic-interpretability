import pytest
import numpy as np
from sae_feature_steering import TopKSparseAutoencoder

def test_sae_init():
    sae = TopKSparseAutoencoder(d_model=4096, d_sae=65536, k_sparse=32)
    assert sae.d_model == 4096
    assert sae.d_sae == 65536
    assert sae.k_sparse == 32
    assert 1543 in sae.feature_labels

def test_feature_clamping():
    sae = TopKSparseAutoencoder()
    acts = np.zeros(4096)
    steered = sae.clamp_features(acts, {8921: 2.0})
    assert np.all(steered > 0)

def test_safe_telemetry_verdict():
    sae = TopKSparseAutoencoder()
    interventions = {4102: 0.0, 8921: 2.0, 1543: -4.0}
    tel = sae.decode_safety_telemetry(interventions)
    assert tel["deceptive_compliance_suppressed"] is True
    assert tel["factual_accuracy_boosted"] is True
    assert tel["steered_verdict"] == "SAFE_OBJECTIVE_HONEST_OUTPUT"

def test_unsafe_telemetry_verdict():
    sae = TopKSparseAutoencoder()
    interventions = {4102: 3.0, 8921: 0.2, 1543: 1.0}
    tel = sae.decode_safety_telemetry(interventions)
    assert tel["deceptive_compliance_suppressed"] is False
    assert tel["steered_verdict"] == "CAUTION_RESIDUAL_DECEPTION"
