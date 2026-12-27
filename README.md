# Hard Hat Detection with YOLO

A YOLO object detection model that finds every head in a construction-site image and decides whether it is wearing a safety helmet.

| Class | Meaning |
|---|---|
| `helmet` (0) | Head wearing a hard hat |
| `head` (1) | Head without a hard hat |

> **Status:** the results below come from a short trial run (10% of the training images, 5 epochs). Training on the full training set (30 epochs) is the next step, and the results will be updated.

## Why object detection?

A site photo can show many workers, so one answer for the whole image is not enough. Detection returns a box and a class for each head, which shows who is not wearing a helmet and where they are.

## Dataset

[Safety Helmet Detection](https://www.kaggle.com/datasets/andrewmvd/hard-hat-detection) on Kaggle: 5,000 images with bounding boxes in Pascal VOC format (CC0: Public Domain).

The dataset has three classes: `helmet`, `head` and `person`. I kept `helmet` and `head` because they directly answer the question "is this worker wearing a helmet?".

### Preparation

1. **Convert the labels** (`scripts/convert_to_yolo.py`): from Pascal VOC XML (corner coordinates in pixels) to YOLO TXT (class, box center and box size, as fractions of the image size).
2. **Check the labels** (`scripts/check_labels.py`): draw the converted boxes on random images to confirm that the conversion is correct.
3. **Split the data** (`scripts/split_data.py`): shuffle with a fixed seed, then split 80/10/10.

| Split | Images | Purpose |
|---|---|---|
| train | 4,000 | Learning |
| val | 500 | Tracking progress and choosing the best weights |
| test | 500 | Final evaluation only |

![Converted labels drawn on an image](results/label_check.png)

## Training

The model is fine-tuned from pretrained YOLOv5s weights.

| Setting | Trial run | Full run |
|---|---|---|
| Training images | 400 | 4,000 |
| Epochs | 5 | 30 |
| Image size | 640 | 640 |
| Batch size | 8 | 8 |
| Device | Apple M3 (MPS) | Apple M3 (MPS) |

```bash
# Trial run
yolo detect train data=data.yaml model=yolov5s.pt epochs=5 imgsz=640 batch=8 fraction=0.1 device=mps name=check5

# Full run
yolo detect train data=data.yaml model=yolov5s.pt epochs=30 imgsz=640 batch=8 device=mps name=hardhat
```

## Results (trial run, validation set)

| Class | Precision | Recall | mAP50 | mAP50-95 |
|---|---|---|---|---|
| all | 0.870 | 0.738 | 0.848 | 0.490 |
| helmet | 0.926 | 0.694 | 0.850 | 0.501 |
| head | 0.815 | 0.782 | 0.845 | 0.480 |

![Precision-recall curve](results/pr_curve.svg)

![Predictions on validation images](results/val_predictions.jpg)

### Choosing the confidence threshold

The best F1 score is at a confidence of 0.463. For safety, missing a worker without a helmet is worse than a false alarm, so a lower threshold such as 0.3 fits this use case better: it catches more bare heads at the cost of more false alarms.

## Limitations

- Some heads in the dataset appear to be unlabeled, so a correct detection can be counted as an error.
- `helmet` is about three times as common as `head` in the validation set.

## How to run

```bash
git clone https://github.com/Aliabunada/hard-hat-detection.git
cd hard-hat-detection
python3 -m venv .venv
source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

Download the dataset from Kaggle and place it as `data/images` and `data/annotations`, then run:

```bash
python scripts/convert_to_yolo.py
python scripts/check_labels.py
python scripts/split_data.py
```

`device=mps` is for Apple Silicon. Use `device=0` for an NVIDIA GPU.

## Next steps

- [ ] Train on the full training set
- [ ] Evaluate once on the test set
- [ ] Try the model on new images and on a webcam

## Credits

- Dataset: Make ML, *Hard Hat Dataset*, published on Kaggle by Larxel
- Model: [Ultralytics YOLO](https://github.com/ultralytics/ultralytics)
