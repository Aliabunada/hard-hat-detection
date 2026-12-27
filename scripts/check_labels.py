from pathlib import Path
import random

import cv2

IMAGES = Path("data/images")
LABELS = Path("data/labels")
RESULTS = Path("results")
NAMES = {0: "helmet", 1: "head"}
COLORS = {0: (0, 255, 0), 1: (0, 0, 255)}  # BGR: أخضر = لابس، أحمر = مش لابس

RESULTS.mkdir(exist_ok=True)
all_images = sorted(IMAGES.glob("*.png"))

for img_path in random.sample(all_images, min(4, len(all_images))):
    img = cv2.imread(str(img_path))
    img_h, img_w = img.shape[:2]

    label_path = LABELS / f"{img_path.stem}.txt"
    for line in label_path.read_text().splitlines():
        class_id, x_center, y_center, width, height = line.split()
        class_id = int(class_id)

        # من نسبة لـ Pixels
        x_center = float(x_center) * img_w
        y_center = float(y_center) * img_h
        width = float(width) * img_w
        height = float(height) * img_h

        # من المركز للزاويتين
        x1 = int(x_center - width / 2)
        y1 = int(y_center - height / 2)
        x2 = int(x_center + width / 2)
        y2 = int(y_center + height / 2)

        cv2.rectangle(img, (x1, y1), (x2, y2), COLORS[class_id], 2)
        cv2.putText(img, NAMES[class_id], (x1, max(y1 - 5, 12)),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.4, COLORS[class_id], 1)

    out_path = RESULTS / f"check_{img_path.name}"
    cv2.imwrite(str(out_path), img)
    print("Saved:", out_path)