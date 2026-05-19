import cv2
from utils.pose_estimator import MoveNetPoseEstimator

pose = MoveNetPoseEstimator()

cap = cv2.VideoCapture('input/h1.mp4')

while True:

    ret, frame = cap.read()

    if not ret:
        break

    keypoints = pose.estimate_pose(frame)

    print(keypoints.shape)

    cv2.imshow("Frame", frame)

    if cv2.waitKey(1) == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()