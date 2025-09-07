import cv2
from collections import Counter, defaultdict
from object_detector import ObjectDetector
from utils import HOME_ITEMS, SHOP_ITEMS

class VideoAnalyzer:
    """
    Handles the core logic of processing the video, classifying the environment,
    and counting objects.
    """
    def __init__(self):
        self.detector = ObjectDetector()
        self.frame_processing_interval = 30  # Process one frame every 30 frames (e.g., ~1 per second for 30fps video)

    def analyze(self, video_path):
        """
        Analyzes a video file to detect objects, classify the environment, and count items.
        
        Args:
            video_path (str): The path to the video file.
            
        Returns:
            dict: A dictionary containing the analysis results, or None if an error occurs.
        """
        cap = cv2.VideoCapture(video_path)
        if not cap.isOpened():
            print(f"Error: Could not open video file {video_path}")
            return None

        frame_count = 0
        all_detections = []

        while cap.isOpened():
            ret, frame = cap.read()
            if not ret:
                break

            if frame_count % self.frame_processing_interval == 0:
                # Perform detection on the current frame
                detections = self.detector.detect_objects(frame)
                all_detections.append(detections)
            
            frame_count += 1
        
        cap.release()

        if not any(all_detections):
            return None

        # Process the aggregated detections
        return self._process_detections(all_detections)

    def _process_detections(self, all_detections):
        """Processes all detections to classify environment and count objects."""
        # 1. Get object counts per frame to determine the final count
        object_counts = self._count_objects(all_detections)

        # 2. Classify the environment
        environment, classified_items = self._classify_environment(object_counts)

        # 3. Structure the final report
        report_data = {
            "environment_type": environment,
            "analysis": {}
        }

        if environment == "Home":
            report_data["analysis"]["Furniture"] = {
                item: data for item, data in classified_items.items() if item in HOME_ITEMS["furniture"]
            }
            report_data["analysis"]["Appliances"] = {
                item: data for item, data in classified_items.items() if item in HOME_ITEMS["appliances"]
            }
        elif environment == "Shop":
            report_data["analysis"]["Infrastructure"] = {
                item: data for item, data in classified_items.items() if item in SHOP_ITEMS["infrastructure"]
            }
            report_data["analysis"]["Inventory"] = {
                item: data for item, data in classified_items.items() if item in SHOP_ITEMS["inventory"]
            }
        else:
             report_data["analysis"]["Detected Items"] = classified_items

        return report_data
    
    def _count_objects(self, all_detections):
        """
        A simple counting strategy: find the maximum number of instances of an
        object class seen in any single frame. This helps avoid counting the
        same object multiple times across frames. A more advanced solution
        would use object tracking.
        """
        max_counts = Counter()
        confidence_scores = defaultdict(list)

        for frame_detections in all_detections:
            current_frame_counts = Counter([d['label'] for d in frame_detections])
            for item, count in current_frame_counts.items():
                if count > max_counts[item]:
                    max_counts[item] = count
            
            for d in frame_detections:
                confidence_scores[d['label']].append(d['confidence'])

        # Prepare final counts with averaged confidence
        final_counts = {}
        for item, count in max_counts.items():
            avg_confidence = sum(confidence_scores[item]) / len(confidence_scores[item])
            final_counts[item] = {
                "count": count,
                "avg_confidence": round(avg_confidence, 2)
            }
        return final_counts

    def _classify_environment(self, object_counts):
        """
        Classifies the environment based on the types of objects detected.
        """
        home_score = 0
        shop_score = 0

        detected_items = set(object_counts.keys())
        
        # Simple rule-based classification
        for item in detected_items:
            if item in HOME_ITEMS["furniture"] or item in HOME_ITEMS["appliances"]:
                home_score += 1
            if item in SHOP_ITEMS["infrastructure"] or item in SHOP_ITEMS["inventory"]:
                shop_score += 1
        
        if home_score > shop_score:
            environment = "Home"
            relevant_items = {k: v for k, v in object_counts.items() if k in detected_items.intersection(set(HOME_ITEMS["furniture"] + HOME_ITEMS["appliances"]))}
        elif shop_score > home_score:
            environment = "Shop"
            relevant_items = {k: v for k, v in object_counts.items() if k in detected_items.intersection(set(SHOP_ITEMS["infrastructure"] + SHOP_ITEMS["inventory"]))}
        else:
            environment = "Unknown"
            relevant_items = object_counts

        return environment, relevant_items
