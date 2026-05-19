import math


class GraspDetector:

    def detect(self, keypoints, detections):

        left_wrist = keypoints[0][0][9]
        right_wrist = keypoints[0][0][10]

        wrist_x = (left_wrist[1] + right_wrist[1]) / 2
        wrist_y = (left_wrist[0] + right_wrist[0]) / 2

        for detection in detections:

            x1, y1, x2, y2 = detection['bbox']

            object_center_x = (x1 + x2) / 2
            object_center_y = (y1 + y2) / 2

            distance = math.sqrt(
                (wrist_x - object_center_x / 1280) ** 2 +
                (wrist_y - object_center_y / 720) ** 2
            )

            if distance < 0.1:
                return 'grasp'

        return 'no_interaction'