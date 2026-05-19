from ultralytics import YOLO


class ObjectDetector:

    def __init__(self, model_path='models/yolov8n.pt'):

        self.model = YOLO(model_path)

    def detect(self, frame):

        results = self.model(frame)

        detections = []

        for result in results:

            boxes = result.boxes

            for box in boxes:

                cls = int(box.cls[0])

                label = self.model.names[cls]

                # --------------------------------
                # KEEP ONLY PERSON
                # --------------------------------

                if label != 'person':
                    continue

                x1, y1, x2, y2 = box.xyxy[0].tolist()

                conf = float(box.conf[0])

                detections.append({
                    'bbox': [
                        int(x1),
                        int(y1),
                        int(x2),
                        int(y2)
                    ],
                    'confidence': conf,
                    'label': label
                })

        return detections