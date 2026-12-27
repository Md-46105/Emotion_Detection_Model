from ultralytics import YOLO
model = YOLO("runs/detect/train/weights/best.pt")
model.export(format="onnx", imgsz=320)

# I'm just running this seperatly from main.ipynb because I didn't want to run the training again.
# I felt like this was a clean way to just do this together.