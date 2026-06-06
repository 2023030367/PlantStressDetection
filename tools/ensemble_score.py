"""combine the per-pipeline scores into one final stress score.

weighted average of the normalized scores, weights picked on the val fold.
"""
import json
from pathlib import Path

WEIGHTS = {
    "mobilenet": 0.4,
    "texture_svm": 0.2,
    "entropy_drift": 0.25,
    "regression": 0.15,
}

def main():
    total = 0.0
    for name, w in WEIGHTS.items():
        meta = json.loads((Path("results") / name / "test_metrics.json").read_text())
        total += w * meta["score"]
    print(f"ensemble score: {total:.3f}")

if __name__ == "__main__":
    main()
