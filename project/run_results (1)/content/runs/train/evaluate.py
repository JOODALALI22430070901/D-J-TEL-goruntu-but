# YOLOv8 Evaluation Script
from ultralytics import YOLO
model = YOLO('runs/train/weights/best.pt')
metrics = model.val()
print("mAP50-95:", metrics.box.map)
