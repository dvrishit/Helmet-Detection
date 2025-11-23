from ultralytics import YOLO
import cv2
import os

model = YOLO("model/helmet_yolov8.pt")

def process_image(path):
    img = cv2.imread(path)
    results = model(img)[0]
    
    # draw boxes
    for box in results.boxes:
        x1, y1, x2, y2 = box.xyxy[0]
        conf = float(box.conf[0])
        cls = int(box.cls[0])

        color = (0,255,0) if cls == 1 else (0,0,255)
        cv2.rectangle(img, (int(x1), int(y1)), (int(x2), int(y2)), color, 2)

    output_path = "outputs/output_image.jpg"
    cv2.imwrite(output_path, img)
    return output_path

def process_video(path):
    cap = cv2.VideoCapture(path)
    fourcc = cv2.VideoWriter_fourcc(*"mp4v")
    
    out = cv2.VideoWriter("outputs/output_video.mp4", fourcc, 20.0, 
        (int(cap.get(3)), int(cap.get(4))))

    while True:
        ret, frame = cap.read()
        if not ret: break

        results = model(frame)[0]
        
        for box in results.boxes:
            x1, y1, x2, y2 = box.xyxy[0]
            cls = int(box.cls[0])

            color = (0,255,0) if cls == 1 else (0,0,255)
            cv2.rectangle(frame, (int(x1), int(y1)), (int(x2), int(y2)), color, 2)

        out.write(frame)

    cap.release()
    out.release()

    return "outputs/output_video.mp4"
