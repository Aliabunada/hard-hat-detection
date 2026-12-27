from pathlib import Path
import xml.etree.ElementTree as ET

ANNOTATIONS = Path("data/annotations")
LABELS = Path("data/labels")
CLASSES = {"helmet": 0, "head": 1}

LABELS.mkdir(parents=True, exist_ok=True)
files = 0
heads = 0


# هتا لدنا نلف ع كل الملفات  وناخد الطول والعرض
for xml_file in ANNOTATIONS.glob("*.xml"):
    root = ET.parse(xml_file).getroot()
    img_w = float(root.findtext("size/width"))
    img_h = float(root.findtext("size/height"))

    lines = []
    # هنا بدنا نلف جوا الملف وندور على الراس وعلى الخوذة 
    for obj in root.iter("object"):
        name = obj.findtext("name")
        if name not in CLASSES:
            continue

        xmin = float(obj.findtext("bndbox/xmin"))
        ymin = float(obj.findtext("bndbox/ymin"))
        xmax = float(obj.findtext("bndbox/xmax"))
        ymax = float(obj.findtext("bndbox/ymax"))

        x_center = (xmin + xmax) / 2 / img_w
        y_center = (ymin + ymax) / 2 / img_h
        width = (xmax - xmin) / img_w
        height = (ymax - ymin) / img_h

        lines.append(f"{CLASSES[name]} {x_center:.6f} {y_center:.6f} {width:.6f} {height:.6f}")

    (LABELS / f"{xml_file.stem}.txt").write_text("\n".join(lines))
    files += 1
    heads += len(lines)

print("Files:", files)
print("Heads:", heads)
