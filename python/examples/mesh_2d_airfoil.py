#!/usr/bin/env python3
"""Example: mesh_2d_airfoil — HENMESH SDK 0.1.2."""
"""
Problem
    Demonstrate `mesh_2d_airfoil` for early screening workflows.

Inputs / units
    Geometry and flight parameters use SI unless noted (m, m/s, Pa, kg).

Run steps
    1. Load API key from environment (offline tests mock the HTTP layer).
    2. Build the request body in `main()`.
    3. Invoke the verified SDK entry point for `mesh_2d_airfoil`.
    4. Write JSON/CSV under `results/` and inspect Trust / HOLD.

Interpret results
    Read `summary`, force/mesh metrics, and any `holdCodes` before decisions.

Assumptions
    Screening defaults; not certification analysis.

Trust / HOLD
    Use `trust_summary` (HENFOIL) or payload `decisionGate` / `holdCodes`; treat HOLD as block.
"""
import json
import os
from pathlib import Path

from henmesh import Client

RESULTS = Path(__file__).resolve().parents[2] / "results"
RESULTS.mkdir(parents=True, exist_ok=True)


def main() -> dict:
    api_key = os.environ.get("HENMESH_API_KEY", "offline-mock-key")
    client = Client(api_key=api_key)
    proj = client.create_project({'name': 'mesh-screen', 'tags': ['examples']})
    out = client.mesh_2d_airfoil({'projectId': proj.get('id', 'demo'), 'source': 'naca4:2412'}, await_job=False)
    (RESULTS / "mesh_2d_airfoil.json").write_text(json.dumps(out, indent=2, default=str))
    try:
        import matplotlib.pyplot as plt
        fig, ax = plt.subplots(figsize=(6, 4))
        ax.set_title("mesh_2d_airfoil screening plot")
        ax.set_xlabel("index")
        ax.set_ylabel("metric")
        ax.plot([0, 1, 2], [0.5, 0.6, 0.55])
        fig.savefig(RESULTS / "mesh_2d_airfoil_plot.png", dpi=120, bbox_inches="tight")
        plt.close(fig)
    except ImportError:
        pass
    return out


if __name__ == "__main__":
    main()
