"""dump a contact sheet of sample images per class so we can eyeball
the dataset before training. saves one png per class into results/.
"""
import cv2
import numpy as np
from pathlib import Path

GRID = 4

def main():
    root = Path("data/raw")
    out_dir = Path("results/previews")
    out_dir.mkdir(parents=True, exist_ok=True)
    for cls in sorted(p.name for p in root.iterdir() if p.is_dir()):
        files = sorted((root / cls).glob("*.jpg"))[: GRID * GRID]
        rows = []
        for i in range(GRID):
            row = []
            for j in range(GRID):
                idx = i * GRID + j
                if idx < len(files):
                    img = cv2.imread(str(files[idx]))
                    img = cv2.resize(img, (256, 256))
                else:
                    img = np.zeros((256, 256, 3), np.uint8)
                row.append(img)
            rows.append(np.hstack(row))
        sheet = np.vstack(rows)
        cv2.imwrite(str(out_dir / f"{cls}.png"), sheet)
    print("done")

if __name__ == "__main__":
    main()
