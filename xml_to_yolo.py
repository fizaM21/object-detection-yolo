import os
import xml.etree.ElementTree as ET

# 🔥 YOUR REAL PATHS
xml_folder = r"C:\Users\HP\Desktop\ODT\annotations"
output_folder = r"C:\Users\HP\Desktop\object-detection-yolo\dataset\labels\train"

# 🔥 YOUR CLASSES (edit if needed)
classes = ["object"]

os.makedirs(output_folder, exist_ok=True)

def convert(xml_file, txt_file):
    tree = ET.parse(xml_file)
    root = tree.getroot()

    size = root.find("size")
    w = int(size.find("width").text)
    h = int(size.find("height").text)

    lines = []

    for obj in root.findall("object"):
        cls = obj.find("name").text

        if cls not in classes:
            continue

        cls_id = classes.index(cls)

        bbox = obj.find("bndbox")
        xmin = float(bbox.find("xmin").text)
        xmax = float(bbox.find("xmax").text)
        ymin = float(bbox.find("ymin").text)
        ymax = float(bbox.find("ymax").text)

        # YOLO format conversion
        x_center = (xmin + xmax) / 2 / w
        y_center = (ymin + ymax) / 2 / h
        bw = (xmax - xmin) / w
        bh = (ymax - ymin) / h

        lines.append(f"{cls_id} {x_center} {y_center} {bw} {bh}")

    with open(txt_file, "w") as f:
        f.write("\n".join(lines))


# 🔁 PROCESS ALL XML FILES
for file in os.listdir(xml_folder):
    if file.endswith(".xml"):
        xml_path = os.path.join(xml_folder, file)

        txt_name = file.replace(".xml", ".txt")
        txt_path = os.path.join(output_folder, txt_name)

        convert(xml_path, txt_path)

print("✅ XML to YOLO conversion completed!")