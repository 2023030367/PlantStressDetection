# quick check: does contrast enhancement help the mobilenet classifier
# on early blight images? a lot of the photos come out pretty dark.
import cv2
import numpy as np
from pathlib import Path

def main():
    root = Path("data/raw/Potato___Early_blight")
    out = Path("results/contrast")
    out.mkdir(parents=True, exist_ok=True)

    files = sorted(root.glob("*.jpg"))[:20]
    for i, p in enumerate(files):
        img = cv2.imread(str(p), cv2.IMREAD_GRAYSCALE)
        clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8, 8)).apply(img)
        grid = np.hstack([img, clahe])
        cv2.imwrite(str(out / f"cmp_{i:03d}.png"), grid)
    print(f"saved {len(files)} comparisons")

if __name__ == "__main__":
    main()
