import cv2
import numpy as np
import logging

logger = logging.getLogger(__name__)

# ------------------------------------------------------------
#  MEDIAPIPE GAZE TRACKING
# ------------------------------------------------------------
try:
    import mediapipe as mp
    mp_face_mesh = mp.solutions.face_mesh
    face_mesh = mp_face_mesh.FaceMesh(refine_landmarks=True)
    MEDIAPIPE_AVAILABLE = True
    logger.info("✅ MediaPipe loaded – real gaze tracking enabled")
except ImportError:
    logger.warning("⚠️ mediapipe not installed. Using deterministic dummy gaze tracker.")
    MEDIAPIPE_AVAILABLE = False
    face_mesh = None


def detect_gaze_direction(frame_bytes):
    """
    Detect gaze direction.
    Returns: 'center', 'looking_left', 'looking_right', 'up', 'down', or 'no_face'.
    """
    try:
        nparr = np.frombuffer(frame_bytes, np.uint8)
        frame = cv2.imdecode(nparr, cv2.IMREAD_COLOR)
        if frame is None:
            return "no_face"
    except Exception as e:
        logger.error(f"Gaze decode error: {e}")
        return "no_face"

    if MEDIAPIPE_AVAILABLE and face_mesh:
        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        results = face_mesh.process(rgb_frame)
        if results.multi_face_landmarks:
            for face_landmarks in results.multi_face_landmarks:
                landmarks = face_landmarks.landmark
                eye_specs = ((33, 133, 468), (362, 263, 473))
                horizontal_ratios = []
                for outer_idx, inner_idx, iris_idx in eye_specs:
                    outer, inner, iris = landmarks[outer_idx], landmarks[inner_idx], landmarks[iris_idx]
                    span = abs(inner.x - outer.x)
                    if span > 0.001:
                        horizontal_ratios.append((iris.x - min(outer.x, inner.x)) / span)

                if horizontal_ratios:
                    horizontal = sum(horizontal_ratios) / len(horizontal_ratios)
                    if horizontal < 0.34:
                        return "looking_left"
                    if horizontal > 0.66:
                        return "looking_right"

                vertical_ratios = []
                for top_idx, bottom_idx, iris_idx in ((159, 145, 468), (386, 374, 473)):
                    top, bottom, iris = landmarks[top_idx], landmarks[bottom_idx], landmarks[iris_idx]
                    span = abs(bottom.y - top.y)
                    if span > 0.001:
                        vertical_ratios.append((iris.y - min(top.y, bottom.y)) / span)

                if vertical_ratios:
                    vertical = sum(vertical_ratios) / len(vertical_ratios)
                    if vertical < 0.22:
                        return "up"
                    if vertical > 0.78:
                        return "down"

                return "center"
        return "no_face"

    # --- DUMMY FALLBACK ---
    return "center"
