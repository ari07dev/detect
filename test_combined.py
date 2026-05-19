import cv2
import numpy as np

from utils.detector import ObjectDetector
from utils.pose_estimator import MoveNetPoseEstimator
from utils.walking_analyzer import WalkingAnalyzer


# ---------------------------------------------------
# INITIALIZE
# ---------------------------------------------------

detector = ObjectDetector()

pose_estimator = MoveNetPoseEstimator()

walking_analyzer = WalkingAnalyzer()


# ---------------------------------------------------
# MOVENET CONNECTIONS
# ---------------------------------------------------

KEYPOINT_CONNECTIONS = [

    (0, 1), (0, 2),
    (1, 3), (2, 4),

    (5, 6),

    (5, 7), (7, 9),
    (6, 8), (8, 10),

    (5, 11), (6, 12),

    (11, 12),

    (11, 13), (13, 15),
    (12, 14), (14, 16)

]


# ---------------------------------------------------
# LOAD VIDEO
# ---------------------------------------------------

cap = cv2.VideoCapture('input/h1.mp4')


# ---------------------------------------------------
# MAIN LOOP
# ---------------------------------------------------

while True:

    ret, frame = cap.read()

    if not ret:
        break

    height, width, _ = frame.shape

    # ---------------------------------------------------
    # YOLO PERSON DETECTION
    # ---------------------------------------------------

    detections = detector.detect(frame)

    # ---------------------------------------------------
    # DRAW PERSON BOXES
    # ---------------------------------------------------

    for detection in detections:

        x1, y1, x2, y2 = detection['bbox']

        cv2.rectangle(
            frame,
            (x1, y1),
            (x2, y2),
            (0, 255, 0),
            2
        )

        cv2.putText(
            frame,
            "person",
            (x1, y1 - 10),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.7,
            (0, 255, 0),
            2
        )

    # ---------------------------------------------------
    # MOVENET POSE ESTIMATION
    # ---------------------------------------------------

    keypoints = pose_estimator.estimate_pose(frame)

    keypoints = keypoints[0][0]

    # ---------------------------------------------------
    # WALKING ANALYSIS
    # ---------------------------------------------------

    motion_data = walking_analyzer.analyze(keypoints)

    current_action = motion_data["action"]

    steps = motion_data["steps"]

    points = []

    # ---------------------------------------------------
    # DRAW KEYPOINTS
    # ---------------------------------------------------

    for kp in keypoints:

        y, x, confidence = kp

        px = int(x * width)

        py = int(y * height)

        points.append((px, py))

        if confidence > 0.3:

            cv2.circle(
                frame,
                (px, py),
                5,
                (0, 0, 255),
                -1
            )

    # ---------------------------------------------------
    # DRAW SKELETON
    # ---------------------------------------------------

    for p1, p2 in KEYPOINT_CONNECTIONS:

        if p1 < len(points) and p2 < len(points):

            cv2.line(
                frame,
                points[p1],
                points[p2],
                (255, 0, 0),
                2
            )

    # ---------------------------------------------------
    # DISPLAY ACTION
    # ---------------------------------------------------

    cv2.putText(
        frame,
        f'Action: {current_action}',
        (20, 40),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (0, 255, 255),
        2
    )

    cv2.putText(
        frame,
        f'Steps: {steps}',
        (20, 80),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (255, 255, 0),
        2
    )

    # ---------------------------------------------------
    # DISPLAY
    # ---------------------------------------------------

    cv2.imshow("Industrial MTM Pose Analysis", frame)

    if cv2.waitKey(1) == ord('q'):
        break


# ---------------------------------------------------
# RELEASE
# ---------------------------------------------------

cap.release()

cv2.destroyAllWindows()