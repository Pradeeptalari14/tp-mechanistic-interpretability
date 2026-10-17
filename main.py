#!/usr/bin/env python3
"""
Canonical CLI Entrypoint for Mechanistic Interpretability & SAE Steering Studio
"""
import sys
import sae_feature_steering as engine

def main():
    print("=" * 60)
    print("🚀 Mechanistic Interpretability & SAE Steering Studio")
    print("=" * 60)
    if hasattr(engine, '__main__'):
        pass
    print("Executing engine drill...")
    # Trigger standalone block
    with open("sae_feature_steering.py", "r") as f:
        code = compile(f.read(), "sae_feature_steering.py", "exec")
        exec(code, {"__name__": "__main__"})

if __name__ == "__main__":
    main()
