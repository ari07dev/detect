import math


class ActionClassifier:

    def __init__(self):
        self.previous_hip_x = None
        self.previous_hip_y = None

    def classify(self, keypoints):

        left_hip = keypoints[0][0][11]
        right_hip = keypoints[0][0][12]

        hip_x = (left_hip[1] + right_hip[1]) / 2
        hip_y = (left_hip[0] + right_hip[0]) / 2

        if self.previous_hip_x is None:
            self.previous_hip_x = hip_x
            self.previous_hip_y = hip_y
            return 'standing'

        distance = math.sqrt(
            (hip_x - self.previous_hip_x) ** 2 +
            (hip_y - self.previous_hip_y) ** 2
        )

        self.previous_hip_x = hip_x
        self.previous_hip_y = hip_y

        if distance > 0.02:
            return 'walking'

        return 'standing'