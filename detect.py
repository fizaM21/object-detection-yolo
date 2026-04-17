from ultralytics import YOLO
import glob
import os

model = YOLO("yolov8n.pt")

os.makedirs("outputs", exist_ok=True)

for i, img in enumerate(glob.glob("test_images/*.jpg")):
    results = model(img)
    results[0].save(filename=f"outputs/result_{i}.jpg")