"""split the plantvillage subset into train/val with a fixed seed.

usage: python tools/split_data.py --ratio 0.85
"""
import argparse
import random
from pathlib import Path

CLASSES = ["Potato___Early_blight", "Potato___Late_blight", "Potato___healthy"]

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--ratio", type=float, default=0.85)
    args = ap.parse_args()

    raw = Path("data/raw")
    for c in CLASSES:
        imgs = sorted((raw / c).glob("*.jpg"))
        random.Random(42).shuffle(imgs)
        split = int(len(imgs) * args.ratio)
        print(c, "train", split, "val", len(imgs) - split)

if __name__ == "__main__":
    main()
