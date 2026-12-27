from pathlib import Path
import random
import shutil

IMAGES = Path("data/images")
LABELS = Path("data/labels")
OUT = Path("data/dataset")

images = sorted(IMAGES.glob("*.png"))
random.seed(42)
random.shuffle(images)

n_train = int(len(images) * 0.8)
n_val = int(len(images) * 0.1)

splits = {
    "train": images[:n_train],
    "val": images[n_train:n_train + n_val],
    "test": images[n_train + n_val:],
}

for split_name, split_images in splits.items():
    img_dir = OUT / "images" / split_name
    lbl_dir = OUT / "labels" / split_name
    img_dir.mkdir(parents=True, exist_ok=True)
    lbl_dir.mkdir(parents=True, exist_ok=True)

    for img_path in split_images:
        label_path = LABELS / f"{img_path.stem}.txt"
        shutil.copy(img_path, img_dir / img_path.name)
        shutil.copy(label_path, lbl_dir / label_path.name)

    print(split_name, len(split_images))