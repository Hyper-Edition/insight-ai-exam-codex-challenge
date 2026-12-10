import os
import cv2
import numpy as np
import logging

logger = logging.getLogger(__name__)

# ------------------------------------------------------------
#  LOAD YOLO MODEL – WITH EXPLICIT CHECKS AND LOUD ERRORS
# ------------------------------------------------------------
try:
    from ultralytics import YOLO
except ImportError:
    raise ImportError(
        "❌ ultralytics is not installed. Run: pip install ultralytics"
    )

MODEL_PATH = os.path.join(os.path.dirname(__file__), "yolov8n.pt")
logger.info("Loading object detection weights from %s", MODEL_PATH)

if not os.path.exists(MODEL_PATH):
    raise FileNotFoundError(
        f"❌ YOLO model file not found at: {MODEL_PATH}\n"
        "Please place yolov8n.pt in the ai_exam_app/ai/ folder."
    )

try:
    model = YOLO(MODEL_PATH)
    logger.info("✅ YOLO model loaded successfully from %s", MODEL_PATH)
except Exception as e:
    raise RuntimeError(f"❌ Failed to load YOLO model: {e}")

# Print class names once
COCO_CLASSES = model.names
logger.debug("Available object classes: %s", COCO_CLASSES)

# Restricted objects – use EXACT names from COCO
RESTRICTED_CLASSES = [
    "cell phone",   # class 67
    "book",         # class 84
    "laptop",       # class 63
]

def detect_objects_from_frame(frame_bytes, conf_threshold=0.4):
    """Detect restricted objects from a JPEG frame (bytes)."""
    # Decode frame
    try:
        nparr = np.frombuffer(frame_bytes, np.uint8)
        frame = cv2.imdecode(nparr, cv2.IMREAD_COLOR)
        if frame is None:
            logger.error("Failed to decode frame")
            return []
    except Exception as e:
        logger.error(f"Decode error: {e}")
        return []

    detections = []
    try:
        results = model(frame, verbose=False)
        for r in results:
            if r.boxes is None:
                continue
            for box in r.boxes:
                cls_id = int(box.cls[0])
                label = model.names[cls_id]
                conf = float(box.conf[0])
                if label in RESTRICTED_CLASSES and conf > conf_threshold:
                    detections.append({
                        "label": label,
                        "confidence": round(conf * 100, 2)
                    })
    except Exception as e:
        logger.error(f"YOLO inference error: {e}")
        return []   # NO FALLBACK – we want to know when it fails

    if detections:
        logger.info(f"Detected: {detections}")
    return detections


# ------------------------------------------------------------
#  TEST BLOCK – run this file directly to verify YOLO
# ------------------------------------------------------------
if __name__ == "__main__":
    import sys
    if len(sys.argv) > 1:
        image_path = sys.argv[1]
        try:
            with open(image_path, "rb") as f:
                img_bytes = f.read()
            dets = detect_objects_from_frame(img_bytes, conf_threshold=0.3)
            print("Detections:", dets)
        except FileNotFoundError:
            print(f"❌ File not found: {image_path}")
    else:
        print("Usage: python yolo_detector.py <image_path>")
