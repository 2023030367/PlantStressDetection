"""small helper to re-plot a confusion matrix from saved test metrics.

reads the npz from results/<pipeline>/test_metrics.npz if present,
otherwise falls back to a json summary.
"""
import json
import sys
from pathlib import Path

def main():
    name = sys.argv[1] if len(sys.argv) > 1 else "mobilenet"
    d = Path("results") / name
    meta = json.loads((d / "test_metrics.json").read_text())
    print(name, "->", meta.get("accuracy"), "n =", meta.get("samples"))

if __name__ == "__main__":
    main()
