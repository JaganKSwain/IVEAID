import random

class ObjectDetector:
    """
    A mock object detector class.
    In a real application, this class would load a deep learning model
    (e.g., YOLO, SSD, Faster R-CNN) and perform inference.
    
    This simulation returns pre-defined objects to mimic real-world detection
    for testing the overall pipeline.
    """
    def __init__(self):
        # In a real scenario, you would load your model here.
        # e.g., self.model = torch.hub.load('ultralytics/yolov5', 'yolov5s')
        print("Initializing Mock Object Detector...")
        self.possible_items = [
            'sofa', 'chair', 'table', 'tv', 'refrigerator', 'bed',
            'shelf', 'bottle', 'box', 'person', 'car', 'laptop'
        ]

    def detect_objects(self, frame):
        """
        Simulates object detection on a single frame.

        Args:
            frame: A numpy array representing the image frame (unused in this mock).

        Returns:
            list: A list of dictionaries, where each dictionary represents a
                  detected object with its label, confidence, and bounding box.
        """
        # This is a simulation. A real implementation would run the model:
        # results = self.model(frame)
        # and then parse the results into the desired format.

        num_detections = random.randint(3, 10)
        detections = []
        for _ in range(num_detections):
            label = random.choice(self.possible_items)
            confidence = round(random.uniform(0.65, 0.98), 2)
            
            # Simulate bounding box coordinates
            x1 = random.randint(10, 300)
            y1 = random.randint(10, 300)
            x2 = x1 + random.randint(50, 200)
            y2 = y1 + random.randint(50, 200)

            detections.append({
                "label": label,
                "confidence": confidence,
                "box": [x1, y1, x2, y2]
            })
        return detections
