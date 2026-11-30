from ultralytics import YOLO

model = YOLO("../models/best.pt")     # pretrained model

def detect_objects(frame):
    results = model(frame, conf=0.9, verbose=False)
    
    annotated_frame = results[0].plot()
    
    return annotated_frame;