class StepCounter:

    def __init__(self):

        self.previous_left_ankle_y = None
        self.previous_right_ankle_y = None
        self.step_count = 0

    def update(self, keypoints):

        left_ankle = keypoints[0][0][15]
        right_ankle = keypoints[0][0][16]

        left_y = left_ankle[0]
        right_y = right_ankle[0]

        if self.previous_left_ankle_y is not None:

            left_diff = abs(left_y - self.previous_left_ankle_y)
            right_diff = abs(right_y - self.previous_right_ankle_y)

            if left_diff > 0.03 or right_diff > 0.03:
                self.step_count += 1

        self.previous_left_ankle_y = left_y
        self.previous_right_ankle_y = right_y

        return self.step_count